import pandas as pd
import re
from datetime import datetime

# Baca data asli
df = pd.read_csv("onepiece_nitter.csv")

# --- Bersihkan kolom Tanggal ---
def clean_date(x):
    try:
        return datetime.fromisoformat(str(x).replace(" UTC","")).strftime("%Y-%m-%d %H:%M:%S")
    except:
        return x

df["Tanggal"] = df["Tanggal"].apply(clean_date)

# --- Bersihkan kolom User ---
def clean_user(u):
    u = str(u).strip()
    if not u.startswith("@"):
        u = "@" + u
    return u

df["User"] = df["User"].apply(clean_user)

# --- Bersihkan kolom Konten ---
def clean_text(text):
    text = str(text)
    text = re.sub(r"http\S+", "", text)         # hapus URL
    text = re.sub(r"@\w+", "", text)            # hapus mention
    text = re.sub(r"#\w+", "", text)            # hapus hashtag
    text = re.sub(r"\s+", " ", text)            # rapikan spasi
    return text.strip()

df["Konten"] = df["Konten"].apply(clean_text)

# Simpan versi rapi
df.to_csv("onepiece_nitter_clean.csv", index=False, encoding="utf-8-sig")

print("✅ Data sudah diformat & disimpan ke onepiece_nitter_clean.csv")
print(df.head())