# Gözİhale — Faz 1 doğrulama snapshot'ı

**Snapshot:** 29 Kasım 2026, 07:20 TRT  
**Main commit:** `ac5d967555a7ba348ed24877a0c1bd08a19a8a43` (verification-doc refresh öncesi)  
**Production code SHA:** `6738eef2f38269b38a82de2510ae90293b94a21c`  
**Bu belge:** GitHub Actions ve üretim tarama loglarına dayalı durum özeti. Fiziksel iPhone üzerinde test edildiği anlamına gelmez.

## Kabul kriterleri

| Kriter | Durum | Kanıt / sınır |
|---|---|---|
| API, backend ve depolama | **Doğrulandı** | Deploy #112 public HTTPS health `ok`, primary/ingestion/scan-ledger DB `ok), deployed SHA 6738 doğrulandı; Certbot renewal dry-run geçti. |
| Çalışan kaynaklar ve katalog ayrımı | **Kısmi — 3 üretim kaynak adapter'ı** | KHGM Merkezi Satın Alma, DMO ve Pamukkale Üniversitesi Hastane Satın Alma. Registry hedefleri canlı adapter veya başarılı scan sayılmaz. |
| İlgililik, dedup ve kalıcı kayıt | **CI ve canlı örnek doğrulandı** | Backend CI #417: 196 test geçti. Son canlı tarama 1 KHGM ilgili kayıt döndürdü, 0 yeni, 1 unchanged. |
| iOS build | **Doğrulandı — simulator** | iOS build #12, commit `157a1fb9884e6789c5db5cd42d8004698d6a0992` başarılı. Fiziksel cihaz E2E yok; iOS dosyaları bu backend/doc değişikliklerinde güncellenmedi. |
| iOS ↔ canlı API E2E | **Doğrulanmadı** | Gerçek iPhone, pagination/search, link açma, kullanıcı oturumu ve hata durumları test edilmedi. Demo oturum gerçek kimlik doğrulaması değil. |
| Telegram | **Konfigürasyon doğrulandı; E2E/read receipt sınırlı** | Son üretim outbox: pending 0, failed 0; sent 1 önceki kayıt. Bu, kullanıcı okuma/aksiyon veya iOS E2E kanıtı değildir. |
| Deploy / HTTPS | **Doğrulandı** | Deploy #112, SHA 6738; public HTTPS, DB kontrolleri, Certbot renewal dry-run ve container durumu doğrulandı. |
| Türkiye geneli kaynak kapsamı | **Açık — MVP kapsam eksiği** | Üretimde yalnız 3 canlı kaynak. EKAP, ilan.gov.tr, Resmî Gazete, KİK, USHAŞ, TİKA, Cumhurbaşkanlığı, Kızılay, belediyeler, şehir/vakıf/özel hastaneler ve diğer kurumlar bütünü aktif taranmıyor. |

## Son üretim taraması

[Five-minute live collection #31](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46221290205) — 29 Kasım 2026, 06:38 TRT civarı. VPS üzerinde:

- KHGM Merkezi Satın Alma: success, 187 link, 1 ilgili, 0 yeni, 1 unchanged.
- DMO: success, 86 link, 0 ilgili.
- Pamukkale Üniversitesi: success, 151 link, 0 ilgili.
- Scan ledger: 3 kaynak, 3 success.
- Priority API: 1 kayıt.
- Telegram configured; pending 0, failed 0; dispatch 0 yeni gönderim.

## Son official source smoke

[Official source smoke #26](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217004423) başarılı; izolasyonlu CI DB:

| Kaynak | Smoke sonucu | Not |
|---|---|---|
| KHGM Merkezi Satın Alma | success; 187 link; 1 ilgili; 1 new | CI DB'ye aday kaydedildi, üretim DB'si değil |
| DMO | success; 86 link; 0 ilgili | İlgili aday yok |
| PAÜ Hastane Satın Alma | success; 151 link; 0 ilgili | İlgili aday yok |
| Kızılay | success; 28 link; 0 ilgili | Probe; üretim allowlist'te değil |
| KHGM Supply | adapter missing/invalid | Adapter/config review gerekli |
| Dokuz Eylül | error | Tekrar doğrulama gerekli |
| EKAP | error | Erişim/adapter engeli; bypass yok |

## CI / deploy

- Backend tests [#417](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217153494): **196 passed, 3 warnings**; operational scripts ve Docker build başarılı.
- Deploy [#112](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217004438): code SHA `6738eef2f38269b38a82de2510ae90293b94a21c` başarıyla deploy edildi; public HTTPS health, storage checks ve Certbot dry-run doğrulandı.
- Autonomous repository maintenance [#117](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46217153495): başarılı; 196 test ve Docker build.
- iOS build #12: `BUILD SUCCEEDED`; simulator, fiziksel cihaz değil.

## Kaynak kapsamı genişlemesi (katalog / discovery only)

Private target inventory 35 hedef içeriyor: 7 göz hastanesi/merkezi, 11 özel hastane grubu ve 17 vakıf üniversitesi sağlık hedefi. Alias arama planları eklendi; Güven, Hisar, Bayındır, Koru grupları ve Başkent, Bezmiâlem/Vakıf Gureba, Yeditepe, Koç, Acıbadem, Medipol, Biruni, İstinye, Lokman Hekim, Aydın, Okan, Maltepe, Nuh Naci Yazgan, TOBB ETÜ, Ufuk, KTO Karatay ve Demiroğlu Bilim hedefleri kapsamda. Bu hedefler `procurement_channel_unverified`; aktif adapter veya tarama iddiası yok.

Source coverage audit kodu allowlist'i process environment, backend/.env veya setup defaults üzerinden okumayı destekliyor ve runtime-configured ile catalog-only ayrımını koruyor. Bu çalışmada audit CLI'nin production runtime üzerinde yeniden çalıştırılması ayrıca doğrulanmadı.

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


## Sonraki doğrulama — 29 Kasım 2026, 11:47–11:39 TRT

Bu ek, önceki snapshot'ın tarihsel verisini korur ve daha yeni deployment/scan kanıtını kaydeder.

- **Production deployment:** Deploy VPS #137 başarılı. Public HTTPS health kontrolü `deployment_sha=6006d8c7d521cfc9e914de762378ecf82ff12d57` değerini döndürdü; primary, ingestion ve scan-ledger SQLite kontrolleri `ok`; live collection configured true; 1 kalıcı notice.
- **Dört-source live scan:** Five-minute live collection #48 başarılı (29 Kasım 2026 11:39 TRT). KHGM: 187 fetched, 1 relevant, 0 new, 0 updated, 1 unchanged. DMO: 86 fetched, 0 relevant. PAÜ: 151 fetched, 0 relevant. Kızılay: 28 fetched, 0 relevant. Ledger: 4 source runs, 4 success. API: 1 priority notice.
- **Alert outbox:** Telegram configured true; pending 0, sending 0, sent 1 (önceden gönderilmiş kayıt), failed 0. Son scan dispatch 0 yeni gönderim. Bu, iPhone/APNs teslimi, kullanıcı açılışı veya read receipt E2E kanıtı değildir.
- **Source coverage audit (deploy #137):** Runtime-configured 4; public access verified 7; adapter implemented 6; adapter configured 4; catalog-only 38; latest scan successful 4. Audit metadata/local ledger raporudur; katalog girdileri aktif tarama olarak sayılmaz.
- **Public erişimi doğrulanmış ama aktif taranmayan örnekler:** Bezmialem ihale, Sivas Cumhuriyet CÜBAP satın alma ve Hacettepe hastaneleri; bu snapshot'ta adapter/config/scan tamamlanmış sayılmaz.
- **CI:** Backend tests #449, five-minute collection push #47/#48 ve deploy #137 başarılı. iOS simulator build #17 de başarılı; fiziksel iPhone E2E yok.

### Güncel teslim kararı

Faz 1 hâlâ **tamamlandı** olarak işaretlenemez. Dört kaynaklı production taraması, 4/4 scan ledger success, 6006 deployment SHA ve storage health doğrulandı. Türkiye geneli katalogdaki 38 catalog-only hedef, gerçek kullanıcı auth, iPhone API E2E ve remote APNs E2E açık kapsam/blocker olarak kalır.

### Kanıt bağlantıları

- [Five-minute live collection #48](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46243655153)
- [Backend tests #449](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46243587122)
- [Deploy VPS #137](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46243585036)
- [iOS simulator build #17](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46238891438)


## 29 Kasım 2026 — 14:19 TRT progress snapshot

- **Main:** current code commit `7124d871a25e1bd0a30c61eb78b597c70ad864ab` (source-list placement correction). This section is a progress snapshot; deployment #139 is still running and its public HTTPS health result is pending.
- **Backend CI:** [#456](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46256478560) passed; backend tests, operational scripts, Docker Compose validation and container build passed.
- **Live collection:** [#52](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46256478562) passed on the VPS. KHGM: 187 fetched, 1 relevant, 0 new, 0 updated, 1 unchanged; DMO 86/0; PAÜ 151/0; Kızılay 28/0. Scan ledger: 4 source runs, 4 successful. Priority API still returns 1 persisted notice; Telegram outbox pending 0, failed 0, and no new delivery was generated by this run.
- **Official source smoke:** [#38](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46256478553) passed in an isolated CI database. KHGM, DMO, PAÜ and Kızılay public probes succeeded; EKAP returned error; KHGM Supply and Dokuz Eylül were adapter-missing/invalid in this smoke configuration. The isolated CI run persisted one relevant KHGM notice; it is not evidence of a new production record.
- **Source catalogue expansion:** newly researched targets added to catalogue, registry and private-target inventory: İstanbul Yeni Yüzyıl Üniversitesi E-İhale (public list fetched), İzmir Tınaztepe Üniversitesi purchase-unit/public notice page (fetched), and İstanbul Atlas Üniversitesi purchasing link (search-discovered; direct fetch timed out, status remains not verified). All remain disabled; no new adapter or live scan is claimed.
- **Registry counts in the repository:** 9 public-access verified entries, 6 adapter kinds implemented, 4 runtime-configured, 41 catalog-only targets after the additions. Production source-coverage audit after deployment is still pending.
- **Private target inventory:** 7 specialist eye-hospital targets + 11 private hospital groups + 20 foundation-university hospital targets = 38 discovery targets. They are metadata/search-plan targets only; no automatic live scanning is implied.
- **iOS CI:** PR #2's cloud simulator build/artifact workflow was fixed, merged and validated. [iOS build #23 on main](https://github.com/sinancimen58-blip/goz-ihale-ios/actions/runs/46256258046) succeeded. The simulator artifact is not installable on a physical iPhone. Real-device signing, Developer Mode, API flow and local notification test remain unverified.
- **APNs:** no push entitlement, remote token registration, authenticated device-token endpoint, provider credentials or remote push/deep-link E2E exists yet. Checklist remains in `ios/DEVICE_SIGNING_AND_NOTIFICATION_CHECKLIST.md`.

### Current acceptance decision

Faz 1 is **not complete**. Backend CI, four-source production collection, isolated official-source smoke, source catalogue/alias expansion and simulator build are verified. Deployment #139 and public HTTPS health for commit `7124d871a25e1bd0a30c61eb78b597c70ad864ab` remain pending. Physical iPhone and remote APNs E2E, real authentication and broader active source coverage remain blockers.


## 29 Kasım 2026 — 16:57 TRT source-runner audit

- **Main/deployment:** documentation merge PR #4 landed as `1d8ad381cd73e581fc291b69fe14f9943dbf0232`. Deploy VPS #142 succeeded; public HTTPS health returned that SHA and primary, ingestion and scan-ledger storage checks were `ok`.
- **Source configuration vs scan:** production audit reports six runtime-configured sources and six adapter-configured entries, but the production scan ledger still has only four latest successful sources. Bezmialem and İstanbul Yeni Yüzyıl have no scan-ledger record.
- **Root cause confirmed in code:** `backend/scripts/run_live_scan.py` had a hard-coded four-source `SOURCE_KEYS` tuple, so it did not invoke the two newly configured sources. This is a runner bug, not proof that either source scanned successfully.
- **Fix proposed:** PR #5 expands the runner to all six keys, continues after source-level failures, performs summary/outbox checks, and exits non-zero if any source fails. Regression tests cover the six-key list and continuation after one source failure.
- **CI for PR #5:** Backend tests step passed in run #467; Docker image build is still in progress. PR is not merged and no production scan is claimed for the new keys.
- **Current production scan evidence:** four sources only (KHGM, DMO, PAÜ, Kızılay), 4/4 success; one existing relevant KHGM notice, no new record in the latest scan. Telegram outbox pending/failed are zero; no new delivery in that scan.

### Delivery status

The six-source activation remains incomplete until PR #5 passes CI, is merged/deployed, and production scan-ledger evidence separately confirms the Bezmialem and Yeni Yüzyıl results. Catalog entries are not active scan proof.


## Deployment #143 — six-source runner verification (29 Nov 2026, 17:04 TRT)

- Main/deployed SHA: `8f550a4873c0908ce2df1b539dbb5cc816bea939`; VPS fast-forward pull succeeded and the six-source runner executed.
- Production API health returned `status=ok`, `api_version=0.2.0`, deployed SHA above; primary DB, ingestion DB and scan-ledger DB were all `ok`. Runtime collection was configured.
- Production scan ledger: six source runs, five success and one error. KHGM, DMO, PAÜ, Kızılay and İstanbul Yeni Yüzyıl succeeded; Bezmialem failed with DNS `gaierror` after two retries. The source error is recorded; no bypass was attempted.
- Yeni Yüzyıl fetched 25 public list items and screened zero relevant notices. KHGM retained one relevant notice (unchanged). Telegram outbox pending 0, failed 0; no new dispatch.
- Nginx HTTPS health was verified locally through the TLS server block; Certbot renewal dry-run succeeded. The separate public HTTPS workflow step was skipped because the collection runner returned non-zero.
- Deployment workflow #143 therefore concluded failure due the source-runner exit status, not because the git pull, container health, storage health or TLS renewal check failed. Public-from-runner HTTPS verification for this exact SHA remains pending.
- Production source audit in the deploy log: runtime configured 6, adapter configured 6, adapter implemented 7, public access verified 9, catalog-only 39. Audit counts do not imply successful scans.

**Status:** six-source production execution is confirmed, but only 5/6 sources succeeded. Bezmialem remains an open DNS/access issue; external public HTTPS verification remains unconfirmed in this run.
