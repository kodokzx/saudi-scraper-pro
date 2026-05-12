import requests
from bs4 import BeautifulSoup

url = "https://studyinsaudi.sa/ar/Institutions/Details/7859b87a-a4d2-43e5-962e-55c5782fc1a1"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

cards = soup.select("div[onclick*='/ar/Programs/Details/']")
if cards:
    with open("card_html.txt", "w", encoding="utf-8") as f:
        f.write(cards[0].prettify())
        f.write("\n\n" + "-"*50 + "\n\n")
        if len(cards) > 1:
             f.write(cards[1].prettify())
