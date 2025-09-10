import tkinter as tk
from tkinter import ttk, scrolledtext

class PatentView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Извлечение данных бетонных смесей (BERT NER)")
        self.geometry("650x650")

        self.label_source = ttk.Label(self, text="Источник патента:")
        self.label_source.pack(pady=3)
        self.combo_source = ttk.Combobox(self, values=["", "Google Patents", "Яндекс Патенты"], state="readonly")
        self.combo_source.current(0)
        self.combo_source.pack(pady=3)

        self.label_link = ttk.Label(self, text="Ссылка на патент:")
        self.label_link.pack(pady=3)
        self.entry_link = ttk.Entry(self, width=80)
        self.entry_link.pack(pady=3)

        self.button_extract = ttk.Button(self, text="Извлечь состав")
        self.button_extract.pack(pady=8)

        # Новый блок — для спарсенного текста патента
        self.label_patent_text = ttk.Label(self, text="Извлеченный текст патента:")
        self.label_patent_text.pack(pady=3)
        self.text_patent = scrolledtext.ScrolledText(self, width=80, height=10, state='disabled')
        self.text_patent.pack(pady=3)

        self.label_result = ttk.Label(self, text="Извлечённые материалы и количества:")
        self.label_result.pack(pady=3)
        self.text_result = scrolledtext.ScrolledText(self, width=80, height=8, state='disabled')
        self.text_result.pack(pady=3)

        # Поле для сообщений
        self.label_status = ttk.Label(self, text="", foreground="red")
        self.label_status.pack(pady=2)

        def show_status(self, message):
            self.label_status.config(text=message)
