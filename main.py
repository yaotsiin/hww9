import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

book_titles = []

for page in range(1, 51):
    url = base_url.format(page)
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select("article.product_pod h3 a"):
        book_titles.append(book["title"])

for i, title in enumerate(book_titles, 1):
    print(f"{i}. {title}")

with open("book_titles.csv", "w", newline="",
          encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Назва книги"])
    for title in book_titles:
        writer.writerow([title])

print(f"Усього знайдено книг: {len(book_titles)}")
