import requests
from bs4 import BeautifulSoup

URL = "https://www.kernel.org/doc/html/latest/"

def scrape_kernel():
    res = requests.get(URL)
    soup = BeautifulSoup(res.text, "lxml")
    return soup.get_text()

if __name__ == "__main__":
    text = scrape_kernel()
    with open("data/raw_html/kernel.txt", "w", encoding="utf-8") as f:
        f.write(text)