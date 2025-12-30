# SCRAPE-NITTER — Nitter Tweet Scraper & Dataset Cleaner

A lightweight web scraping project that collects tweets from **Nitter** (Twitter alternative frontend) using **Selenium browser automation**, then performs **post-processing and cleaning** to produce a structured CSV dataset ready for analysis.

---

## ✨ Key Features
- Scrape tweets from Nitter search results (dynamic website)
- Auto-scroll crawling to load more tweets
- Extract structured fields: date, username, and tweet content
- Deduplication to avoid duplicate entries
- Export raw data to `onepiece_nitter.csv`
- Clean & normalize dataset (remove URLs/mentions/hashtags, parse date, normalize username)
- Export cleaned data to `onepiece_nitter_clean.csv`

---

## 🧩 Tech Stack
- **Scraping / Automation:** Selenium, ChromeDriver, WebDriverWait  
- **Data Processing:** Pandas  
- **Text Cleaning:** Regex  
- **Output:** CSV  

---

## 📂 Project Structure
```
SCRAPE-NITTER/
├── scrape_nitter.py          # main scraping script
├── clean_csv.py              # dataset cleaning & normalization
├── requirements.txt          # dependencies
└── README.md
```

---

## 🚀 Getting Started

### 1) Install dependencies
```bash
pip install -r requirements.txt
```

### 2) Run the scraper
```bash
python scrape_nitter.py
```
Output: `onepiece_nitter.csv`

### 3) Clean the dataset
```bash
python clean_csv.py
```
Output: `onepiece_nitter_clean.csv`

---

## ⚠️ Notes
- Nitter instances can be down or rate-limited. If scraping fails, change the base URL inside `scrape_nitter.py` to another instance.
- Scraping may break if Nitter updates its HTML structure.

---

## 👤 Author
**Putra Agung A.M. Sitorus**  
GitHub: https://github.com/putrasitorus456  
LinkedIn: https://linkedin.com/in/putra-agung-a-m-sitorus