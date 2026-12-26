import requests

url = "https://api.github.com/repos/pandas-dev/pandas/issues"
cevap = requests.get(url, params={"state": "open", "per_page": 30})
issue_listesi = cevap.json()

print(len(issue_listesi))
print(issue_listesi[0]["title"])

import pandas as pd

df = pd.DataFrame(issue_listesi)
tablo = df[["number", "title", "state", "created_at"]]
print(tablo.head())

etiketler = []
for issue in issue_listesi:
    for etiket in issue["labels"]:
        etiketler.append(etiket["name"])

sayim = pd.Series(etiketler).value_counts()
print(sayim.head(10))

import matplotlib.pyplot as plt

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

from google import genai

anahtar = open("anahtar.txt").read().strip()
istemci = genai.Client(api_key=anahtar)

basliklar = "\n".join(tablo["title"].head(10))
istek = ("Şu başlıklar GitHub'da henüz çözülmemiş AÇIK issue'lar. "
        "Hangi konularda sorun olduğunu 3 cümlede Türkçe özetle:\n" + basliklar)
cevap = istemci.models.generate_content(model="gemini-3.5-flash-lite", contents=istek)
print(cevap.text)

token = open("telegram_token.txt").read().strip()
chat_id = open("telegram_chat_id.txt").read().strip()

en_cok = sayim.index[0]
mesaj = f"GitHub Issue Raporu\nEn çok etiket: {en_cok} ({sayim.iloc[0]})\n\n{cevap.text}"

requests.post(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data={"chat_id": chat_id, "text": mesaj},
)
print("Telegram mesajı gönderildi.")