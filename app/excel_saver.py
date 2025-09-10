import os
import pandas as pd
from datetime import datetime

EXCEL_FILE = "extracted_patents.xlsx"


def save_patent_to_excel(source, link, materials, properties):
    prop_str = "; ".join(properties) if properties else ""
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    data = []

    if not materials:
        materials = [{"Материал": "", "Количество/Диапазон": ""}]

    # Все строки с одинаковыми датой, источником, ссылкой и свойствами — это один патент
    for mat in materials:
        data.append({
            "Дата": date_str,
            "Источник": source,
            "Ссылка": link,
            "Материал": mat["Материал"],
            "Количество/Диапазон": mat["Количество/Диапазон"],
            "Технические свойства": prop_str,
        })

    df_new = pd.DataFrame(data)

    # Чтение существующего файла (если он есть)
    if os.path.exists(EXCEL_FILE):
        df_old = pd.read_excel(EXCEL_FILE)
        df = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df = df_new

    # Группируем по патенту (дата + источник + ссылка + свойства)
    group_cols = ["Дата", "Источник", "Ссылка", "Технические свойства"]
    df["№"] = None  # Новый столбец для номера патента
    pat_num = 1

    # Индексы строк первой строки каждой группы
    for _, group in df.groupby(group_cols, sort=False):
        idxs = group.index
        # В первой строке группы — заполняем, в остальных — обнуляем
        df.at[idxs[0], "№"] = pat_num
        pat_num += 1
        for col in group_cols:
            df.loc[idxs[1:], col] = ""

    # Переместим "№" в начало (по желанию)
    cols = ["№"] + [col for col in df.columns if col != "№"]
    df = df[cols]

    df.to_excel(EXCEL_FILE, index=False)
