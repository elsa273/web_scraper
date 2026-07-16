# ================================
# File: threat_scraper.py
# Simple Web Scraper for Threat Intelligence
# Beginner Project
# Requirements:
# pip install requests beautifulsoup4
# ================================

import requests
from bs4 import BeautifulSoup
import csv

# Public security news websites
URLS = [
    "https://thehackernews.com/",
    "https://www.bleepingcomputer.com/news/security/"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_the_hacker_news():
    data = []

    response = requests.get(URLS[0], headers=HEADERS, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("div", class_="body-post")

    for article in articles:
        title = article.find("h2")
        link = article.find("a")

        if title and link:
            data.append({
                "Source": "The Hacker News",
                "Title": title.get_text(strip=True),
                "URL": link["href"]
            })

    return data


def scrape_bleepingcomputer():
    data = []

    response = requests.get(URLS[1], headers=HEADERS, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("li", class_="bc_latest_news_text")

    for article in articles:
        link = article.find("a")

        if link:
            data.append({
                "Source": "BleepingComputer",
                "Title": link.get_text(strip=True),
                "URL": link["href"]
            })

    return data


def save_csv(data, filename="threat_intel.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Source", "Title", "URL"]
        )

        writer.writeheader()

        for row in data:
            writer.writerow(row)


def main():
    print("Collecting threat intelligence...\n")

    results = []

    try:
        results.extend(scrape_the_hacker_news())
        print("The Hacker News scraped.")
    except Exception as e:
        print("The Hacker News Error:", e)

    try:
        results.extend(scrape_bleepingcomputer())
        print("BleepingComputer scraped.")
    except Exception as e:
        print("BleepingComputer Error:", e)

    save_csv(results)

    print("\nDone.")
    print(f"Collected {len(results)} articles.")
    print("Saved to threat_intel.csv")


if __name__ == "__main__":
    main()
