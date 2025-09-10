import os
import gdown

MODEL_PATH = "best_bert_ner_model.extension"
MODEL_ID = "13jvJsz2m7bQjSia7zPGp_ocwHSpHcCH_"  # вставь свой ID

if not os.path.exists(MODEL_PATH):
    url = f"https://drive.google.com/uc?id={MODEL_ID}"
    print("Скачиваем модель...")
    gdown.download(url, MODEL_PATH, quiet=False)
else:
    print("Модель уже есть")
