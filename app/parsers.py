import requests
from bs4 import BeautifulSoup
import re

# Для Google Patents (requests)
def extract_google_patent_abstract(patent_url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(patent_url, headers=headers)
        response.raise_for_status()
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        meta_desc = soup.find("meta", {"name": "description"})
        if meta_desc and meta_desc.get("content"):
            return meta_desc.get("content")
        abstract = soup.find("div", class_=re.compile("abstract"))
        if abstract:
            return abstract.get_text(separator="\n", strip=True)
        return None
    except Exception:
        return None

# Для Яндекс Патентов (Selenium)
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

def extract_yandex_patent_abstract_selenium(patent_url):
    try:
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        driver = webdriver.Chrome(options=options)
        driver.get(patent_url)
        time.sleep(3)
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        driver.quit()
        abstract_title = soup.find("div", {"id": "doc-abstract"})
        if abstract_title:
            abstract_text_div = abstract_title.find_next_sibling("div", class_="doc-text")
            if abstract_text_div:
                return abstract_text_div.get_text(separator=" ", strip=True)
        return None
    except Exception as e:
        return f"Ошибка: {e}"
