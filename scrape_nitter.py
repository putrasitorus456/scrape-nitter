import time, pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- Setup Chrome ---
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# --- Buka pencarian di Nitter ---
query = "buna teddy"
instance = "https://nitter.salastil.com"   # coba ganti jika down
url = f"{instance}/search?f=tweets&q={query.replace(' ', '%20')}"
driver.get(url)

# --- Tunggu timeline muncul ---
try:
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.timeline-item"))
    )
    print("✅ Feed tweet berhasil dimuat dari Nitter")
except:
    print("❌ Tidak ada tweet muncul")
    driver.quit()
    exit()

# --- Scroll & ambil data ---
tweets_data = []
seen = set()

for i in range(5):  # scroll 5 halaman
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    tweets = driver.find_elements(By.CSS_SELECTOR, "div.timeline-item")
    print(f"🔎 Iterasi {i+1}: {len(tweets)} tweet terdeteksi")

    for t in tweets:
        try:
            user = t.find_element(By.CSS_SELECTOR, ".username").text
            content = t.find_element(By.CSS_SELECTOR, ".tweet-content").text
            date = t.find_element(By.CSS_SELECTOR, "span.tweet-date > a").get_attribute("title")
            key = (date, user, content)
            if key not in seen:
                tweets_data.append([date, user, content])
                seen.add(key)
        except:
            continue

# --- Simpan hasil ---
df = pd.DataFrame(tweets_data, columns=["Tanggal", "User", "Konten"])
print("Jumlah tweet terkumpul:", len(df))
df.to_csv("onepiece_nitter.csv", index=False, encoding="utf-8-sig")
print("💾 Data disimpan ke onepiece_nitter.csv")

driver.quit()