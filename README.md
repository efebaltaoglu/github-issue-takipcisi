# GitHub Issue Takipçisi

Python ve Yapay Zeka dersi final ödevi (Senaryo B).
Hazırlayan: Efe Taha Baltaoğlu

## Ne yapar?
1. GitHub API'den `pandas-dev/pandas` reposunun açık issue'larını canlı çeker.
2. Pandas ile tabloya çevirir, etiketlere göre sayar.
3. Matplotlib ile filigranlı çubuk grafik çizer (`grafik.png`).
4. Gemini API ile issue başlıklarını Türkçe özetler.
5. Raporu Telegram botuna gönderir.

## Kurulum
```
pip install -r requirements.txt
```

## Gizli dosyalar
Anahtarlar GitHub'a yüklenmedi. Çalıştırmak için kodun yanına şu dosyaları oluşturun:
- `anahtar.txt`: Gemini API anahtarı
- `telegram_token.txt`: Telegram bot token'ı
- `telegram_chat_id.txt`: Telegram sohbet numarası

## Çalıştırma
```
python github_issue_takipcisi.py
```
Grafik penceresi açılır, kapatınca kod devam eder.

## Videolar ve bağlantılar
- YouTube anlatım videosu: (buraya eklenecek)