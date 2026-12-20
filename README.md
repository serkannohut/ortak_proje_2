# Ortak Hava Durumu CLI Aracı

Bu proje, kullanıcıdan alınan şehir adına göre Open-Meteo API üzerinden güncel konum, sıcaklık ve rüzgâr bilgilerini terminalde gösteren bir Python komut satırı (CLI) aracıdır.

## Özellikler

- Şehir adına göre coğrafi konum (enlem/boylam) ve güncel hava durumu sorgulama
- Boş şehir girdisi, bulunamayan konum, zaman aşımı, bağlantı kopması ve sunucu hataları için anlaşılır kullanıcı mesajları
- Terminalde okunaklı özet çıktı

## Kurulum

1. Depoyu bilgisayarınıza indirin ve proje klasörüne girin:
   ```bash
   cd ortak_proje_2



## Veri Saklama (`storage.py`)
- SQLite (`sqlite3`) ile `favorites` ve `history` tabloları (`ON CONFLICT` destekli CRUD işlemleri ve kod içi yorumlar)
- `data/assistant.db` yerel olarak tutulur, `.gitignore` ile hariç bırakılır; VS Code'da **SQLite Viewer** eklentisiyle incelenebilir