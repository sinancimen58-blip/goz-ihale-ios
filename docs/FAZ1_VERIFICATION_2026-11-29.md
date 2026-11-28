# Gözİhale — Faz 1 doğrulama snapshot'ı

**Tarih:** 29 Kasım 2026 (02:24 TRT itibarıyla eldeki son CI/deploy kayıtları)  
**Main commit:** `ef5044df11ee6f443ea57791cce68f607b523052`  
**Bu belge:** CI, smoke-test ve deployment loglarına dayalı durum özeti; bu çalışma sırasında sunucuya/cihaza doğrudan yeni test yapılmış olduğu anlamına gelmez.

## Kabul kriterleri

| Kriter | Durum | Kanıt / sınır |
|---|---|---|
| API, backend ve depolama | **Doğrulandı (son deploy kaydı)** | Deploy workflow'su public HTTPS health kontrolünde `status=ok`, primary DB, ingestion DB ve scan ledger DB `ok`; live collection configured; deployed SHA main commit ile eşleşti. |
| Çalışan kaynaklar ve katalog ayrımı | **Kısmi — 3 canlı kaynak** | Son canlı tarama kaydı: KHGM Merkezi Satın Alma, DMO, Pamukkale Üniversitesi Hastane Satın Alma. Kaynak katalog/registry girdilerinin çoğu yalnız keşif/planlama kaydı; aktif adapter olarak sayılmamalı. |
| İlgililik, dedup ve kalıcı ilan kaydı | **Test suite içinde doğrulandı; sınırlı canlı örnek** | Backend CI: 189 test geçti. Live smoke test izolasyonlu SQLite üzerinde ilgili aday kaydetme akışını doğruladı. Son VPS taramasında 1 ilgili kayıt mevcut, yeni kayıt 0 (önceden kayıtlı). |
| iOS build | **Doğrulandı — simulator** | iOS Prototype Build başarılı (`157a1fb9884e6789c5db5cd42d8004698d6a0992`). Main bu commit'ten 2 backend/workflow odaklı commit ileride; compare çıktısında iOS dosyası değişmemiş. Fiziksel cihaz E2E doğrulanmadı. |
| iOS ↔ canlı API E2E | **Doğrulanmadı** | iOS prototipi HTTPS health ve notice API çağrısı yapacak şekilde; gerçek kullanıcı/cihaz üzerinden canlı akış teyidi yok. Demo giriş gerçek kimlik doğrulaması değil. |
| Telegram | **Konfigürasyon doğrulandı; E2E/read receipt sınırlı** | Son canlı scan logu Telegram configured=true; outbox pending=0, failed=0, sent=1 (önceki teslim kaydı). Bu log gerçek kullanıcının mesajı gördüğünü veya iOS bildiriminin uçtan uca çalıştığını kanıtlamaz. |
| Deploy / HTTPS | **Doğrulandı (son deploy kaydı)** | VPS deploy başarılı; public HTTPS health, SHA, 3 SQLite kontrolü ve Certbot renewal dry-run başarılı. |
| Türkiye geneli kaynak kapsamı | **Açık / Faz 1'in en büyük eksiği** | Henüz 3 canlı üretim tarayıcısı. Ulusal, özel, belediye, diğer üniversite/şehir hastaneleri ve kurumlar için katalog girdileri ile çalışan adapter'lar birbirinden ayrılmalı. |

## Son canlı üretim taraması

Workflow: [Five-minute live collection run #23](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46199725154) — 28 Kasım 2026, 23:03 UTC.

- KHGM Merkezi Satın Alma: success, 187 link, 1 ilgili, 0 yeni.
- DMO: success, 86 link, 0 ilgili.
- Pamukkale Üniversitesi Hastane Satın Alma: success, 151 link, 0 ilgili.
- Ledger: 3 kaynak, 3 success.
- API: 1 öncelikli kayıt döndü.
- Telegram: configured; pending 0, failed 0.

## Son resmi kaynak smoke testi

[Official source live smoke run #23](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46197659279) başarılı (CI probe; VPS sürekli taraması ile karıştırılmamalı):

| Kaynak | Son smoke sonucu | Not |
|---|---|---|
| KHGM Merkezi Satın Alma | Başarılı; 187 link; 1 ilgili | Adayı izole test DB'ye kaydetti |
| DMO | Başarılı; 86 link; 0 ilgili | Erişim/test başarılı, örneklemde ilgili aday yok |
| PAÜ Hastane Satın Alma | Başarılı; 151 link; 0 ilgili | Erişim/test başarılı, örneklemde ilgili aday yok |
| Kızılay | Başarılı; 28 link; 0 ilgili | Smoke probe; üretim aktif tarama listesinde değil |
| KHGM Supply | Adapter missing/invalid | Endpoint/configuration review gerekir; probe request yapılmadı |
| Dokuz Eylül | Error | Tekrar doğrulama ve adapter review gerekir |
| EKAP | Error | Erişim/adapter engeli; bypass yok |

## CI ve deployment kayıtları

- Backend tests: [run #405](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46197659175) — **189 passed**, 3 warning.
- Deploy VPS: [run #102](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46197659215) — test ve deploy başarılı; HTTPS health ve SHA doğrulandı.
- Five-minute live collection: [run #23](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46199725154) — başarılı.
- iOS simulator build: [run #23](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46186520768) — `BUILD SUCCEEDED`.

## Faz 1 için kalan gerçek blocker / kapsam

1. **Kaynak kapsaması:** 3 canlı kaynak MVP'nin Türkiye geneli hedefini karşılamıyor. EKAP, ilan.gov.tr, Resmî Gazete, KİK, USHAŞ, TİKA, Cumhurbaşkanlığı, belediyeler, Kızılay, şehir hastaneleri ve diğer üniversiteler için endpoint/adapter/erişim doğrulaması ve aktif tarama planı sürmeli.
2. **iOS E2E:** Gerçek cihazda HTTPS API, notice list, pagination/search, link açma ve bağlantı hatası test edilmeli.
3. **Kimlik doğrulama:** Demo login placeholder; gerçek kullanıcı/rol sistemi Faz 1 teslimi olarak kabul edilmemeli.
4. **Bildirim E2E:** Gerçek yeni/önemli ilan üzerinde Telegram mesajı, kullanıcı callback'i ve (uygulama içi) açılış/aksiyon zinciri doğrulanmalı. Telegram teslimi read receipt değildir.
5. **Kaynak relevansı:** Canlı ilan örneklemi az; yanlış pozitif/negatif performansı gerçek veri üzerinde ölçülmeli.

## Faz 2 — kapsam dışında, roadmap'e kayıtlı

Yönetici kontrollü manuel dağıtım: ilan önce yönetici ekranına gelir; otomatik saha dağıtımı yok. Yönetici bölge/personel seçip onayla gönderir, bekletir veya atlar. Telegram + iPhone; uygulama içi açılış, buton aksiyonları, zaman ve satış pipeline kayıtları. Faz 1 kapsamını büyütmemeli.

## Teslim kararı

**Faz 1, şu an “tamamlandı” olarak işaretlenemez.** Backend, depolama, 3 kaynaklı canlı tarama, test suite, VPS deploy ve simulator build doğrulanmış. Türkiye geneli kaynak kapsaması, iOS canlı E2E, gerçek kullanıcı kimlik doğrulaması ve bildirim E2E henüz tamamlanmış/kanıtlanmış değil.
