import requests
from bs4 import BeautifulSoup

BASE_URL = "https://linux.die.net/man/"

def scrape_command(cmd):
    url = BASE_URL + cmd
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "lxml")
    return soup.get_text()

if __name__ == "__main__":
    commands = ["ls", "grep", "ps"]
    for cmd in commands:
        text = scrape_command(cmd)
        with open(f"data/raw_html/{cmd}.txt", "w") as f:
            f.write(text)