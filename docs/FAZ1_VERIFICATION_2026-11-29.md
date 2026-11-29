# Gözİhale — Faz 1 doğrulama snapshot'ı

**Snapshot:** 29 Kasım 2026, 05:43 TRT  
**Kod main commit:** `6738eef2f38269b38a82de2510ae90293b94a21c`  
**Bu belge:** GitHub Actions ve üretim tarama loglarına dayalı durum özeti. Bu snapshot, fiziksel iPhone üzerinde test yapıldığı anlamına gelmez.

## Kabul kriterleri

| Kriter | Durum | Kanıt / sınır |
|---|---|---|
| API, backend ve depolama | **Doğrulandı (son başarılı deploy)** | Deploy #111, `fb11f8411d5fa18e43f68813f3a7ebae8d4c72d8` için public HTTPS health `ok`, primary/ingestion/scan-ledger DB `ok`, deployment SHA doğrulandı. Daha yeni #112, 6738 kod commit'inde deploy doğrulamasını yürütüyor. |
| Çalışan kaynaklar ve katalog ayrımı | **Kısmi — 3 üretim kaynak adapter'ı** | KHGM Merkezi Satın Alma, DMO ve Pamukkale Üniversitesi Hastane Satın Alma. Target/registry entries canlı adapter veya başarılı scan sayılmaz. |
| İlgililik, dedup ve kalıcı kayıt | **CI ve canlı örnek doğrulandı** | Backend CI #416: 196 test geçti. Son üretim taramasında 1 KHGM ilgili kayıt döndü, yeni kayıt 0, kayıt değişmedi. Official smoke #26 izolasyonlu DB'de 1 ilgili KHGM adayını kaydetti. |
| iOS build | **Doğrulandı — simulator** | iOS build #12, commit `157a1fb9884e6789c5db5cd42d8004698d6a0992` başarılı. Bu commit ile 6738 arasındaki compare iOS dosyası değişikliği göstermiyor. Fiziksel cihaz E2E yok. |
| iOS ↔ canlı API E2E | **Doğrulanmadı** | Gerçek iPhone, pagination/search, link açma, kullanıcı oturumu ve hata durumları test edilmedi. Demo oturum gerçek kimlik doğrulaması değil. |
| Telegram | **Konfigürasyon doğrulandı; E2E/read receipt sınırlı** | Son üretim outbox: pending 0, failed 0, sent 1 önceki kayıt. Bu, kullanıcı okuma/aksiyon veya iOS E2E kanıtı değildir. |
| Deploy / HTTPS | **Doğrulandı (fb commit); 673 deploy bekliyor** | #111 deploy, HTTPS health, 3 DB kontrolü, SHA ve Certbot dry-run doğruladı. #112 (6738) deploy step'i snapshot anında sürüyor. |
| Türkiye geneli kaynak kapsamı | **Açık — MVP kapsam eksiği** | Üretimde yalnız 3 canlı kaynak. EKAP, ilan.gov.tr, Resmî Gazete, KİK, USHAŞ, TİKA, Cumhurbaşkanlığı, Kızılay, belediyeler, şehir hastaneleri, vakıf/özel hastaneler ve diğer kurumların tamamı aktif taranmıyor. |

## Son üretim taraması

[Five-minute live collection #30](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217004419) — 29 Kasım 2026, 02:42:05 UTC (05:42 TRT). VPS üzerinde:

- KHGM Merkezi Satın Alma: success, 187 link, 1 ilgili, 0 yeni, 1 unchanged.
- DMO: success, 86 link, 0 ilgili.
- Pamukkale Üniversitesi: success, 151 link, 0 ilgili.
- Scan ledger: 3 kaynak, 3 success.
- Priority API: 1 kayıt.
- Telegram configured; pending 0, failed 0; dispatch 0 yeni gönderim.

## Son official source smoke

[Official source smoke #26](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217004423) başarılı; izolasyonlu CI DB:

| Kaynak | Son smoke sonucu | Not |
|---|---|---|
| KHGM Merkezi Satın Alma | success; 187 link; 1 ilgili; 1 new | CI DB'ye aday kaydedildi, üretim DB'si değil |
| DMO | success; 86 link; 0 ilgili | İlgili aday yok |
| PAÜ Hastane Satın Alma | success; 151 link; 0 ilgili | İlgili aday yok |
| Kızılay | success; 28 link; 0 ilgili | Probe; üretim allowlist'te değil |
| KHGM Supply | adapter missing/invalid | Adapter/config review gerekli |
| Dokuz Eylül | error | Tekrar doğrulama gerekli |
| EKAP | error | Erişim/adapter engeli; bypass yok |

## CI / deploy

- Backend tests [#416](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217004420): **196 passed, 3 warnings**; operational scripts ve Docker build başarılı.
- Deploy [#111](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46216316069): SHA `fb11f8411d5fa18e43f68813f3a7ebae8d4c72d8` başarıyla deploy edildi; public HTTPS health/DB/SHA doğrulandı.
- Deploy #112: kod commit `6738eef2`; test başarılı, deploy/health doğrulaması snapshot anında sürüyor.
- iOS build #12: `BUILD SUCCEEDED`; simulator, fiziksel cihaz değil.

## Kaynak kapsamı genişlemesi (katalog / discovery only)

Private target API inventory şimdi 35 hedef içeriyor: 7 göz hastanesi/merkezi, 11 özel hastane grubu ve 17 vakıf üniversitesi sağlık hedefi. Alias arama planları eklendi; Güven, Hisar, Bayındır ve Koru grupları ile Başkent, Bezmiâlem/Vakıf Gureba, Yeditepe, Koç, Acıbadem, Medipol, Biruni, İstinye, Lokman Hekim, Aydın, Okan, Maltepe, Nuh Naci Yazgan, TOBB ETÜ, Ufuk, KTO Karatay ve Demiroğlu Bilim hedefleri kapsama alındı. Tüm bu hedefler `procurement_channel_unverified`; aktif adapter veya tarama iddiası yok.

Source coverage audit artık allowlist'i process environment, backend/.env veya setup defaults üzerinden okuyabiliyor; runtime-configured ve catalog-only ayrımı korunuyor.

## Faz 1 için kalan blocker / kapsam

1. **Kaynak kapsamı:** 3 üretim adapter'ı Türkiye geneli kamu/özel alım hedefini karşılamıyor; erişim/adapter doğrulaması ve tarama kapsamı genişletilmeli.
2. **iOS E2E:** Gerçek cihaz üzerinde HTTPS, ilan listesi, arama/pagination, bağlantı hataları ve kaynak linkleri test edilmeli.
3. **Kimlik doğrulama:** Demo login gerçek kullanıcı/rol sistemi değil.
4. **Bildirim E2E:** Yeni/önemli ilan üzerinde Telegram teslim, iOS aksiyon ve kullanıcı okuma zinciri doğrulanmalı; read receipt mevcut değil.
5. **Relevans:** Canlı örneklem sınırlı; false positive/negative ölçümü devam etmeli.
6. **Güvenlik/hardening:** Rate limiting, read endpoint erişim politikası, Swagger kısıtlaması, CORS, backup/restore ve gerçek auth/authorization tamamlanmalı.

## Faz 2 — kapsam dışında

Yönetici kontrollü manuel dağıtım: ilan yönetici ekranında seçilip onaylanmadan saha personeline otomatik gönderim yapılmaz. Telegram+iPhone; uygulama içi açılış/aksiyon kayıtları. Faz 1 kapsamı büyütülmemeli.

## Teslim kararı

**Faz 1 tamamlandı olarak işaretlenemez.** Backend CI, dedup/filter/persistence, 3 kaynaklı live collection, Telegram konfigürasyonu, VPS health ve simulator build doğrulanmıştır. Türkiye geneli kaynak kapsaması, fiziksel iPhone E2E, gerçek kullanıcı authentication ve notification/read-receipt E2E açık kalmaktadır.
