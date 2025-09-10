from app.ner_model import NERModel
from app.parsers import extract_yandex_patent_abstract_selenium, extract_google_patent_abstract
from app.property_extractor import extract_technical_property
from app.excel_saver import save_patent_to_excel
from app.utils import check_internet_connection
from tkinter import messagebox


class PatentController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.ner = NERModel('models/best_bert_ner_model.pt')

        # Привязка событий к функциям
        self.view.button_extract.config(command=self.on_extract_clicked)
        self.view.combo_source.bind("<<ComboboxSelected>>", self.on_source_changed)

    def on_source_changed(self, event=None):
        # Очищаем поле ссылки и статус при смене источника
        self.view.entry_link.delete(0, 'end')
        self.show_status("")

    def on_extract_clicked(self):
        if not check_internet_connection():
            messagebox.showerror("Ошибка подключения", "❌ Нет подключения к интернету. Проверьте соединение.")
            self.view.show_status("Нет интернета. Операция отменена.")
            return

        source = self.view.combo_source.get()
        link = self.view.entry_link.get().strip()

        # 1. Проверка: выбран ли источник и введена ли ссылка
        if not source:
            self.show_status("Пожалуйста, выберите источник патента!")
            return
        if not link:
            self.show_status("Пожалуйста, вставьте ссылку на патент!")
            return

        # 2. Проверка соответствия ссылки и источника
        if source == "Google Patents" and not link.startswith("https://patents.google.com/"):
            self.show_status("Ошибка: вставьте ссылку на Google Patents!")
            return
        if source == "Яндекс Патенты" and not link.startswith("https://yandex.ru/patents/"):
            self.show_status("Ошибка: вставьте ссылку на Яндекс Патенты!")
            return

        # 3. Парсим текст патента из выбранного источника
        if source == "Google Patents":
            text = extract_google_patent_abstract(link)
        else:  # Яндекс Патенты
            text = extract_yandex_patent_abstract_selenium(link)

        # 4. Показываем спарсенный текст пользователю
        self.view.text_patent.config(state='normal')
        self.view.text_patent.delete("1.0", "end")
        if not text or text.startswith("Ошибка") or len(text.strip()) < 10:
            self.view.text_patent.insert("end", "Не удалось получить текст патента.\nПроверьте ссылку и структуру страницы.")
            self.view.text_patent.config(state='disabled')
            self.show_status("Ошибка: текст патента не найден или слишком короткий.")
            self.show_result("")  # очищаем прошлые результаты
            return
        else:
            self.view.text_patent.insert("end", text)
            self.view.text_patent.config(state='disabled')
            self.show_status("Текст патента успешно получен.")

        # 5. Извлекаем технические свойства с помощью регулярных выражений
        properties = extract_technical_property(text)

        # 6. Извлекаем состав через BERT-модель
        data = self.ner.extract_materials(text)
        self.model.result = data

        # 7. Формируем строку для вывода результата
        result = ""
        if not data:
            result += "Ничего не найдено по составу.\n"
        else:
            for row in data:
                result += f"{row['Материал']} — {row['Количество/Диапазон']}\n"

        # Добавляем свойства
        if properties:
            result += "\nТехнические свойства:\n"
            for prop in properties:
                result += f"- {prop}\n"
        else:
            result += "\nТехнические свойства не найдены."

        # 8. Показываем результат пользователю
        self.show_result(result)
        save_patent_to_excel(
            source=source,
            link=link,
            materials=data,
            properties=properties
        )
        self.show_status("Результат добавлен в extracted_patents.xlsx")

    def show_result(self, text):
        # Вывод в поле "Извлечённые материалы и количества"
        self.view.text_result.config(state='normal')
        self.view.text_result.delete("1.0", "end")
        self.view.text_result.insert("end", text)
        self.view.text_result.config(state='disabled')


    def show_status(self, message):
        # Короткое информационное сообщение (подсказка или ошибка)
        self.view.label_status.config(text=message)
