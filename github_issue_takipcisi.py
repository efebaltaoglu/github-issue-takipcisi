import requests
import pandas as pd
import matplotlib.pyplot as plt
from google import genai

# 1) GitHub API'den canlı veri çek
url = "https://api.github.com/repos/pandas-dev/pandas/issues"
cevap_gh = requests.get(url, params={"state": "open", "per_page": 30})
issue_listesi = cevap_gh.json()
print("Çekilen kayıt sayısı:", len(issue_listesi))

# 2) Pandas: tabloya çevir ve filtrele
df = pd.DataFrame(issue_listesi)

# Filtre: pull request'leri çıkar, sadece gerçek issue'lar kalsın
if "pull_request" in df.columns:
    df = df[df["pull_request"].isna()]
print("Filtre sonrası issue sayısı:", len(df))

tablo = df[["number", "title", "state", "created_at"]]
print(tablo.head())

# 3) Gruplama ve özetleme: etiketlere göre say
etiketler = []
for etiket_listesi in df["labels"]:
    for etiket in etiket_listesi:
        etiketler.append(etiket["name"])

sayim = pd.Series(etiketler).value_counts()
print(sayim.head(10))

# 4) Filigranlı grafik
fig, ax = plt.subplots(figsize=(8, 5))
sayim.plot(kind="bar", ax=ax, color="steelblue")

ax.set_title("pandas-dev/pandas: Etiketlere Göre Açık Issue Sayısı")
ax.set_xlabel("Etiket")
ax.set_ylabel("Issue sayısı")

fig.text(0.5, 0.5, "Efe Taha Baltaoğlu", fontsize=30, color="gray",
         alpha=0.3, ha="center", va="center", rotation=30)

plt.tight_layout()
plt.savefig("grafik.png")
plt.show()

# 5) LLM analizi (Gemini)
anahtar = open("anahtar.txt").read().strip()
istemci = genai.Client(api_key=anahtar)

basliklar = "\n".join(tablo["title"].head(10))
istek = ("Şu başlıklar GitHub'da henüz çözülmemiş AÇIK issue'lar. "
         "Hangi konularda sorun olduğunu 3 cümlede Türkçe özetle:\n" + basliklar)

cevap = istemci.models.generate_content(model="gemini-3.5-flash-lite", contents=istek)
print(cevap.text)

# 6) Telegram'a rapor gönder
token = open("telegram_token.txt").read().strip()
chat_id = open("telegram_chat_id.txt").read().strip()

en_cok = sayim.index[0]
mesaj = f"GitHub Issue Raporu\nEn çok etiket: {en_cok} ({sayim.iloc[0]})\n\n{cevap.text}"

requests.post(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data={"chat_id": chat_id, "text": mesaj},
)
print("Telegram mesajı gönderildi.")
