import requests
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0")

driver = webdriver.Chrome(options=options)

data = {
    "author": [],
    "timestamp": [],
    "title": [],
    "disc_tag": []
}

try:
    for page in range(1, 4):
        url = f"https://www.espn.in/football/league/_/name/fifa.world/page/{page}"

        print(f"Opening ESPN Page {page}")
        driver.get(url)

        time.sleep(random.uniform(2, 5))  # wait for page load

        soup = BeautifulSoup(driver.page_source, "html.parser")

        articles = soup.select("div.text-container.no-headlines")

        for article in articles:
            author = article.select_one("span.author")
            timestamp = article.select_one("span.timestamp")
            title = article.select_one("a.realStory")
            desc = article.select_one("p")

            author_text = author.get_text(strip=True) if author else "N/A"
            timestamp_text = timestamp.get_text(strip=True) if timestamp else "N/A"
            title_text = title.get_text(strip=True) if title else "N/A"
            desc_text = desc.get_text(strip=True) if desc else "N/A"

            data["author"].append(author_text)
            data["timestamp"].append(timestamp_text)
            data["title"].append(title_text)
            data["disc_tag"].append(desc_text)

            print(f"Author: {author_text}")
            print(f"Title: {title_text}")
            print(f"Posted-Time: {timestamp_text}")
            print(f"Description: {desc_text}")
            print("-" * 50)

    df = pd.DataFrame(data)
    df.to_csv("espn.csv", index=False)
    df.to_excel("espn.xlsx", index=False)

    print("✅ Data saved in CSV & Excel")

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    driver.quit()
    print("✅ Scraping completed")