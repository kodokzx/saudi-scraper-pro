import requests
from bs4 import BeautifulSoup

url = "https://studyinsaudi.sa/ar/Institutions/Details/7859b87a-a4d2-43e5-962e-55c5782fc1a1"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

cards = soup.select("div[onclick*='/ar/Programs/Details/']")
for i, card in enumerate(cards[:5]):
    # Try old method
    scholarship_elem = card.select_one("span.text-\\[\\#185fa5\\]")
    old_method = scholarship_elem.text.strip() if scholarship_elem else "None"
    
    # Try new method
    # It's inside the last child div (footer)
    footer = card.select_one("div.bg-\\[rgba\\(0\\,0\\,0\\,0\\.02\\)\\]")
    # Actually, let's just find any span with x-data
    xdata_span = card.find("span", {"x-data": "{ show: false }"})
    new_method = xdata_span.text.strip().split('\n')[0].strip() if xdata_span else "None"
    
    # Let's try finding the word "منحة" or "مدفوع"
    import re
    regex_span = card.find(string=re.compile(r"منحة|مدفوع"))
    regex_method = regex_span.strip() if regex_span else "None"
    
    print(f"Card {i}: Old={old_method}, New={new_method}, Regex={regex_method}")
