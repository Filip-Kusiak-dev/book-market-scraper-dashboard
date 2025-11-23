# 📚 Book Market Scraper & Dashboard

This project is an automated data extraction and visualization tool built with Python. It demonstrates an end-to-end data pipeline: from scraping raw data to presenting actionable insights.

## 🚀 Features

* **Automated Web Scraping:** Extracts book titles, prices, and availability from `books.toscrape.com` using `BeautifulSoup`.
* **Data Cleaning:** Processes raw currency strings into analysis-ready float format.
* **Excel Export:** Automatically generates a formatted `.xlsx` file.
* **Interactive Dashboard:** A `Streamlit` app allowing users to filter books by price range and view market distribution charts.

## 🛠️ Technologies Used

* **Python 3.x**
* **Pandas** (Data manipulation)
* **Streamlit** (Web App & Visualization)
* **BeautifulSoup4** (Web Scraping)
* **OpenPyXL** (Excel I/O)

## 📊 How to run this project

1.  Clone the repository:
    ```bash
    git clone [https://github.com/Filip-Kusiak-dev/book-market-scraper-dashboard.git](https://github.com/Filip-Kusiak-dev/book-market-scraper-dashboard.git)
    ```
2.  Install dependencies:
    ```bash
    pip install pandas streamlit beautifulsoup4 requests openpyxl plotly
    ```
3.  Run the scraper:
    ```bash
    python bot.py
    ```
4.  Launch the dashboard:
    ```bash
    streamlit run dashboard.py
    ```

---
*Created by [Filip Kusiak] - Data Science Student & Python Developer.*
