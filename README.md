# 🛒 CityMall Product Price Scraper (Myanmar)

## 📌 Project Overview

This project is a **Python web scraping tool** that extracts product information from the CityMall Myanmar website and exports the data to an Excel file.

The scraper collects:

* Product Name
* Final Product Price
* Original Price (if available)
* Seller Name

It automatically handles **multiple pages**, **sale prices**, and **network retries** to ensure reliable data extraction.

---

## 🧰 Technologies & Libraries Used

* **Python 3**
* `requests` – HTTP requests
* `BeautifulSoup (bs4)` – HTML parsing
* `urllib3` – retry mechanism for failed requests
* `pandas` – data processing and Excel export
* `tqdm` – progress bar
* `html5lib` – HTML parser

---

## 📂 Project Structure

```
Final_Name_Price_Extractor.py
README.md
OutputHH-MM-SS.xlsx
```

---

## ⚙️ How It Works

1. Sends HTTP requests with browser-like headers
2. Detects total available pages automatically
3. Loops through all pages
4. Extracts:

   * Product name
   * Normal price
   * Sale price (if exists)
   * Original price (if exists)
   * Seller name
5. Stores the data in a Pandas DataFrame
6. Exports results to a timestamped Excel file

---

## ▶️ How to Run the Project

### 1️⃣ Install Required Libraries

```bash
pip install requests beautifulsoup4 pandas tqdm html5lib
```

### 2️⃣ Run the Script

```bash
python Final_Name_Price_Extractor.py
```

### 3️⃣ Output

An Excel file will be generated automatically:

```
OutputHH-MM-SS.xlsx
```

Example columns:

* Product Name
* Product Price
* Product Original Price
* Product Seller

---

## 📊 Example Output (Excel)

| Product Name | Product Price | Product Original Price | Product Seller |
| ------------ | ------------- | ---------------------- | -------------- |
| Item A       | 4500          | 6000                   | CityMall       |
| Item B       | 3200          | None                   | Partner Shop   |

---

## 🛡️ Error Handling

* Automatic retry for HTTP errors (429, 500, 502, 503, 504)
* Graceful handling of missing sale/original prices
* Skips broken or incomplete product entries safely

---

## ⚠️ Disclaimer

This project is created **for educational and learning purposes only**.
Please review CityMall’s website terms of service before using this script for large-scale or commercial scraping.

---

## 👤 Author

**Cho Zin Zin Aye**
Python Web Scraping | Data Extraction | Capstone Project

---

