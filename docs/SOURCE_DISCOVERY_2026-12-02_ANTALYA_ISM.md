# Antalya İl Sağlık Müdürlüğü — resmî ihale portalı keşfi

**İnceleme tarihi:** 2 Aralık 2026  
**Public listing:** https://antalyasm.gov.tr/ihale-portali  
**Authenticated portal entry:** https://ihaleportal.antalyasm.gov.tr/Security/Login?ReturnUrl=/

## Doğrudan gözlenen kanıt

Antalya İl Sağlık Müdürlüğünün resmî sitesindeki **İhale Portalı** sayfası doğrudan açıldı. Public summary table şu alanları yayımlıyor:

- İhale tipi
- İhale numarası
- İhale adı
- İhale tarihi ve bitiş tarihi
- Yetkili kişi / iletişim
- Durum

2 Aralık 2026 incelemesinde listede aşağıdaki örnekler görünüyordu:

- **2026/403846** — 2026/2027 yılı kalibrasyon hizmet alımı; ihale tarihi 14.04.2026, bitiş 12.06.2028.
- **2025/1607570** — laboratuvar sarf malzeme alımı; ihale tarihi 18.11.2025, listede süreç devam ediyor.
- **Doğrudan Temin 764** — 25 kalem malzeme alımı; ihale tarihi 02.12.2026.

Public listing, il sağlık müdürlüğünün gerçek satın alma/ihale duyurularını tarih ve durum alanlarıyla yayımladığını doğrular. Bu kayıtların tamamı oftalmolojiye özgü değildir.

## Public erişim sınırı

Sayfadaki **İhale Portal Giriş** bağlantısı ayrı bir uygulamaya yönlendiriyor ve kullanıcı adı/şifre isteyen login ekranına ulaşıyor. Bu nedenle:

- Public summary listing: **verified**.
- Ayrıntılı uygulama ve oturum gerektiren kayıtlar: public erişim doğrulanmadı.
- Bu keşif, login arkasındaki tüm kayıtların anonim olarak okunabildiği anlamına gelmez.

## Duplicate ve kurum ayrımı

- Yeni registry key: `antalya_ism_tender_portal`.
- Yeni target: `ism_antalya`.
- Mevcut `bb_antalya`, Antalya Büyükşehir Belediyesi hedefidir; Antalya İl Sağlık Müdürlüğü farklı bir idaredir.
- Mevcut `alanya_hospital_procurement`, aynı portal altyapısında Alanya Eğitim ve Araştırma Hastanesi için ayrı bir iframe endpoint'idir. Yeni kayıt, genel İl Sağlık Müdürlüğü public ihale özet sayfasını temsil eder; aynı URL veya aynı hedef değildir.
- İlanlar EKAP'ta da bulunabilir. EKAP İKN'si varsa aynı satın alımı iki ayrı ihale olarak saymayın.

## Registry ve adapter kararı

- Resmî kaynak registry'ye eklendi.
- Resmî source catalogue'ya eklendi.
- Public summary listing verified.
- Adapter: **none**.
- Enabled: **false**.
- Runtime allowlist: değişmedi.
- Production scan: yapılmadı.

Adapter öncesinde liste sürekliliği, sayfalama, ayrıntı sayfası ve doküman erişimi tekrar edilebilir biçimde doğrulanmalı. Login arkasındaki uygulamaya erişim varsayılmamalı.

## KPI etkisi — PR #97 dalı

Main ile karşılaştırma, kaynak registry / public listing / source catalogue / target inventory metriklerini ayrı tutar. Kurum hedefi tek başına kaynak sayılmaz. Bu kayıt bir yeni registry tanımı, bir yeni resmî katalog girdisi, bir public-verified listing ve bir source-catalogued kurum hedefi ekler; adapter ve runtime yapılandırmasını değiştirmez.

## EKAP erişim notu

EKAP'ın kendi resmî bülten indirme sayfası web erişiminde açıldı ve 02.12.2026 tarihli bülten başlığını gösterdi. GitHub Actions Python/OpenSSL probe'unda ise DNS başarılı olmasına rağmen TLS handshake hatası sürüyor. Bu fark, EKAP'ın genel olarak kapalı olduğunu kanıtlamaz; runner'ın TLS istemci/egress yolu ayrı teşhis edilmelidir. Sertifika doğrulaması kapatılmamalı.
