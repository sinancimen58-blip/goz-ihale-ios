# Gözİhale API testleri

Bu testler demo API'sinin temel davranışlarını doğrulamak içindir. Canlı ihale toplama test edilmez.

## Çalıştırma

Backend klasöründe:

```bash
pip install -r requirements.txt
pytest -q
```

Testler ayrı bir geçici SQLite dosyası kullanır.

## Kontroller

- Sağlık uç noktası, SQLite storage checks ve live-data status
- Demo kayıtların listelenmesi, kategori filtresi ve metin araması
- Olmayan kayıt için 404
- Yeni kayıt ekleme ve aynı ID ile tekrar ekleme durumunda 409
- Priority notices stable fingerprint/ID, query/category/city/status/source filters ve offset forwarding
- **iOS API Codable contract:** `/api/health` payload'ındaki `APIHealth` alanları; `/api/priority-notices` içindeki `Tender` required/optional alanları, nullable deadline/source/summary, `days_remaining` ve `urgency` tipleri

## iOS API contract testinin sınırları

Bu testler API JSON şeklinin Swift modelleriyle eşleşen alan/tip sözleşmesini kontrol eder; gerçek Swift `JSONDecoder` çalıştırmaz, production API'ye network request atmaz ve fiziksel cihaz E2E değildir. Simulator build ayrı iOS workflow'unda doğrulanır. Production HTTPS health ve canlı scan kanıtı deploy/scan workflow'larından alınır.
