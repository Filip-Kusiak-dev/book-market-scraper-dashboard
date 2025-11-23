# pip install requests beautifulsoup4 pandas openpyxl

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

books = []
for article in soup.find_all("article", class_="product_pod"):
    title = article.h3.a["title"]
    price = article.find("p", class_="price_color").text.strip()
    books.append({
        "Tytuł": title,
        "Cena": price
    })

df = pd.DataFrame(books)
df.to_excel("ksiazki.xlsx", index=False)

print("Zrobione! Plik ksiazki.xlsx został utworzony.")