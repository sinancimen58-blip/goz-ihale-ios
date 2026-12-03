# Malatya Eğitim ve Araştırma Hastanesi — doğrudan temin kaynağı

**İnceleme tarihi:** 2 Aralık 2026  
**Kaynak anahtarı:** `malatya_eah_direct_purchase`  
**Hedef kurum:** `malatya_eah`  
**Sınıflandırma:** resmî, public listing verified, catalog-only

## Resmî endpoint

- Satın Alma → Doğrudan Teminler: https://malatyaeah.saglik.gov.tr/TR,23761/dogrudan-teminler.html
- Yayıncı: T.C. Sağlık Bakanlığı / Malatya İl Sağlık Müdürlüğü alan adındaki Malatya Eğitim ve Araştırma Hastanesi.
- Sayfa 2 Aralık 2026 tarihinde doğrudan açıldı ve aynı tarihli güncel ilan listesi gösterdi.
- Liste, numaralı satın alma kayıtlarını ayrı PDF bağlantıları olarak yayımlıyor. Ayrıca ayrı bir **22-F hasta bazlı malzeme alımı** bölümü var; sayfada Açık İhaleler ve Piyasa Araştırmaları bağlantıları da bulunuyor.

## Doğrudan gözlenen ilan örnekleri

- **800 — Taşınabilir Mobil USG Cihazı Alımı:** Teknik şartname güncellemesi notu ve 30.11.2026 saat 13:00'e kadar uzatılmış teklif süresi görünüyor. Bu süre inceleme tarihinde geçmişti; açık fırsat olarak sunulmuyor.
- **772 — Otoklav Cihazı Yıllık Bakım Onarım İşi.**
- **814 — Hastabaşı monitör güncellenmesi (Nihon Kohden).**
- **827 — Yıkama-dezenfeksiyon cihazı kontrol paneli LCD ekran alımı.**
- **828 — Akıllı monitör ve IPS monitör alımı.**
- 22-F bölümünde ortopedi servisine ait hasta bazlı tıbbi sarf ilanları listeleniyor.

Bu örnekler düzenli sağlık tesisi satın alma faaliyeti ve cihaz/sarf alımlarını doğrular; **incelenen 2 Aralık listesindeki örneklerde oftalmolojiye özgü bir kalem doğrulanmadı.**

## Duplicate ve hedef uzlaştırması

- `malatya_eah_direct_purchase`, tam URL ve `malatya_eah` hedefi PR dalındaki registry, source catalogue ve target CSV'de bu eklemeden önce bulunmuyordu.
- Mevcut `bb_malatya` satırı Malatya Büyükşehir Belediyesi hedefidir; Malatya Eğitim ve Araştırma Hastanesi'nden farklı bir idaredir ve değiştirilmedi.
- EKAP'ta aynı alım yayımlanıyorsa hastane ilan numarası, idare ve EKAP İKN birlikte kullanılarak tekilleştirilmelidir.

## Uygulama sınırı

- Registry ve resmî kaynak kataloğuna eklendi; public access `verified`.
- Disabled by default; `adapter_kind="none"`.
- Runtime allowlist/configuration değişmedi.
- Adapter geliştirilmedi ve production taraması yapılmadı.
- PDF bağlantıları listede mevcut; bu incelemede PDF indirme/metin çıkarımı başarıyla doğrulanmadı.
- Adapter öncesinde en az iki farklı tarihte feed sürekliliği, sayfalama, stabil ilan numarası, ek indirme ve metin çıkarımı doğrulanmalı.

## Kanıt

- Resmî liste: https://malatyaeah.saglik.gov.tr/TR,23761/dogrudan-teminler.html
- 2 Aralık 2026 sayfa görünümü: güncel ilan listesi; 772, 800, 814, 827, 828 numaralı kayıtlar ve 22-F bölümü.
