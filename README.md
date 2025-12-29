# Data Science Internship @ Datahut --- Assignment Round (Jan 2026)

## Project Overview

This project involves scraping structured product data from the **Nike
India Women's Footwear** category and storing it in CSV format for
analysis.

Target Page:

https://www.nike.com/in/w/womens-shoes-5e1x6zy7ok

The script collects product-level attributes using **Python, Playwright,
BeautifulSoup, pandas, and regex-based cleaning**.

------------------------------------------------------------------------

## Data Extracted

-   Product URL\
-   Product Name\
-   Brand\
-   Sale Price\
-   MRP (Original Price)

------------------------------------------------------------------------

## Tools & Libraries Used

-   Python\
-   Playwright\
-   BeautifulSoup\
-   pandas\
-   Regular Expressions (re)

------------------------------------------------------------------------

## Scraping Approach

1.  Open the Nike Women's Footwear page using Playwright\
2.  Scroll to load dynamically-rendered products\
3.  Parse product cards using BeautifulSoup\
4.  Extract:
    -   URL
    -   Product Name
    -   Sale Price
    -   MRP
5.  Clean text and prices using regex\
6.  Save clean structured data to CSV\
7.  Remove duplicates by URL

------------------------------------------------------------------------

## 🧩 Real Issues Faced and How They Were Solved

### 1️⃣ Product Count Lower Than Site Total

Nike shows **\~1600+ products**, but the scraper captured only
**\~40--120 visible items**.

#### ✔️ Technical Reason

-   Nike uses **virtualized lists**
-   only a **small visible window** of products exists in the DOM at one
    time
-   when the user scrolls, **previous items are removed and replaced**
-   therefore, the entire catalog is **never present simultaneously in
    the HTML**

#### ✔️ Decision

-   did **not** attempt to bypass protections\
-   scraped **only publicly rendered content**\
-   **documented limitation clearly rather than evading controls**

------------------------------------------------------------------------

### 2️⃣ Page Timeout Error

Playwright occasionally raised:

    Page.goto: Timeout 30000ms exceeded

#### ✔️ Fix Applied

-   increased timeout from 30 seconds to **120 seconds**\
-   used:

```{=html}
<!-- -->
```
    wait_until="domcontentloaded"

This allowed the dynamic page to load fully before scraping.

------------------------------------------------------------------------

### 3️⃣ Product Names Contained Unwanted Text

Example of incorrect product name:

    Nike Cortez Textile Women's Shoes 1 Colour MRP ₹6,995.00

#### ✔️ Fix Applied

Custom regex-based text cleaning removed:

-   "1 Colour / 2 Colours" text\
-   "MRP" label\
-   price fragments such as:
    -   695\
    -   6,995.00\
    -   ₹ 6995

Final cleaned result example:

    Nike Cortez Textile Women's Shoes

------------------------------------------------------------------------

## How to Run the Project

### 1️⃣ Create and activate a Python virtual environment

``` bash
python -m venv scraperenv
```

Activate it:

**Windows CMD:**

``` bash
scraperenv\Scripts\activate.bat
```

**PowerShell (alternative):**

``` bash
scraperenv\Scripts\Activate.ps1
```

------------------------------------------------------------------------

### 2️⃣ Install required libraries

``` bash
pip install playwright pandas beautifulsoup4 lxml
```

------------------------------------------------------------------------

### 3️⃣ Install Playwright browsers

``` bash
playwright install
```

------------------------------------------------------------------------

### 4️⃣ Run the scraper

``` bash
python scraper.py
```

------------------------------------------------------------------------

### 5️⃣ Output file created

    nike_womens_shoes.csv

------------------------------------------------------------------------

## Conclusion

This project demonstrates:

-   handling **dynamic and virtualized webpages**
-   Playwright-based automated scrolling
-   robust text and price cleaning with regex
-   clear documentation of **realistic scraping limitations**
-   ethical scraping practices without bypassing protections
