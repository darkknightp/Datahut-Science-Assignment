from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

URL = "https://www.nike.com/in/w/womens-shoes-5e1x6zy7ok"
OUTPUT_FILE = "nike_womens_shoes.csv"


def clean_price(text):
    if not text:
        return None
    return re.sub(r"[^\d]", "", text) or None


# >>> UPDATED FUNCTION (price fragments removed correctly) <<<
def clean_name(name):
    if not name:
        return None

    # remove marketing labels
    name = re.sub(r"\b(Just In|New)\b", "", name, flags=re.IGNORECASE)

    # remove “1 Colour / 2 Colours”
    name = re.sub(r"\b\d+\s*Colours?\b", "", name, flags=re.IGNORECASE)

    # remove MRP label
    name = re.sub(r"MRP\s*:?", "", name, flags=re.IGNORECASE)

    # remove any price-like tokens such as:
    # 695. | 6,995.00 | ₹6995 | ₹ 6,995
    name = re.sub(r"₹?\s*\d[\d,]*\.?\d*", "", name)

    # remove trailing leftover digits or dots
    name = re.sub(r"[\d\.,]+\s*$", "", name)

    # collapse extra spaces
    name = re.sub(r"\s{2,}", " ", name)

    return name.strip()


def scrape():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(URL, timeout=120000, wait_until="domcontentloaded")
        page.wait_for_timeout(3000)

        # scroll until nothing new loads
        prev_height = 0
        while True:
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(2000)
            new_height = page.evaluate("document.body.scrollHeight")
            if new_height == prev_height:
                break
            prev_height = new_height

        html = page.content()
        browser.close()

    soup = BeautifulSoup(html, "lxml")
    cards = soup.find_all("div", {"data-testid": "product-card"})

    products = []

    for c in cards:
        # URL
        link = c.find("a", href=True)
        url = None
        if link:
            if link["href"].startswith("/"):
                url = "https://www.nike.com" + link["href"]
            else:
                url = link["href"]

        # PRODUCT NAME (same working logic you had)
        name = None

        title = c.find("div", {"data-testid": "product-card__title"})
        if title:
            name = title.get_text(strip=True)

        if not name and link and link.get("aria-label"):
            name = link["aria-label"].strip()

        if not name:
            name = c.get_text(" ", strip=True)

        name = clean_name(name)

        # PRICES
        prices = c.find_all("div", {"data-testid": "product-price"})
        sale_price = None
        mrp = None

        if len(prices) == 1:
            mrp = clean_price(prices[0].get_text(strip=True))
        elif len(prices) >= 2:
            sale_price = clean_price(prices[0].get_text(strip=True))
            mrp = clean_price(prices[1].get_text(strip=True))

        products.append(
            {
                "url": url,
                "product_name": name,
                "brand": "Nike",
                "sale_price": sale_price,
                "mrp": mrp,
            }
        )

    return products


if __name__ == "__main__":
    data = scrape()

    df = pd.DataFrame(data)
    df.dropna(subset=["product_name"], inplace=True)
    df.drop_duplicates(subset=["url"], inplace=True)

    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    print("Total product cards found:", len(data))
    print("Final unique rows saved:", len(df))
    print("Saved to:", OUTPUT_FILE)
