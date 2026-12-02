# Ağrı Valiliği İhale Yönetim Sistemi — kaynak keşfi

**İnceleme tarihi:** 2 Aralık 2026  
**Resmî portal:** https://agriihale.gov.tr/index.php  
**Örnek ilan ayrıntısı:** https://agriihale.gov.tr/index.php?s=incele&tid=25768

## Yayıncı ve kapsam

Ana sayfanın alt bilgisi Ağrı Valiliği atfını ve resmî Ağrı Valiliği sitesi bağlantısını gösteriyor. Portalda ayrı **İhale** ve **Doğrudan Temin** kategorileri ile sonuçlanan kayıtlar bölümü var. Liste satırları iş adı, tarih ve kurumu birlikte gösteriyor; aynı portal Ağrı Eğitim ve Araştırma Hastanesi, Diyadin Devlet Hastanesi, Doğubayazıt Doç. Dr. Yaşar Eryılmaz Devlet Hastanesi, Patnos Devlet Hastanesi ve Ağrı Ağız ve Diş Sağlığı Merkezi gibi sağlık tesislerinin alımlarını yayımlıyor.

## Doğrudan doğrulanan gözlemler

- Ana liste 2 Aralık 2026 tarihinde açıldı; güncel tarihli doğrudan temin ve ihale kayıtları görünüyordu.
- **100 ADET GÖZ İÇİN EMİCİ SÜNGER ALIM İŞİ** ayrıntı sayfası doğrudan açıldı.
- İdare: Doğubayazıt Kaymakamlığı — Doğubayazıt Doç. Dr. Yaşar Eryılmaz Devlet Hastanesi.
- Kayıt türü: Doğrudan Temin.
- D.Temin No: **336243294**.
- Alım tarihi: **20.11.2026, 10:00**.
- Yayınlanma: **17.11.2026, 10:56**.
- Durum: **Devam Ediyor**.
- Ayrıntı sayfasında “TEKLİFE DAVET VE TEKNİK ŞARTNAME” PDF bağlantısı var.
- Ana listede ayrıca Doğubayazıt ADSM için 122 kalem biyomedikal tıbbi cihaz kalibrasyonu, Ağrı EAH için tıbbi sarf/cihaz parçaları ve Patnos DH için tıbbi alımlar gibi kayıtlar görünüyordu.

Bu kanıtlar portalın yalnızca kurum tanıtım sayfası olmadığını; sağlık kurumlarının gerçek satın alma ilanlarını ve ayrıntı/doküman bağlantılarını yayımladığını doğrular. Göz için emici sünger kaydı oftalmoloji ile ilişkili bir satın alma örneğidir.

## Kaynak sınıflandırması ve sınırlar

- Resmî kaynak: **evet** — portal Ağrı Valiliği markalaması ve resmî valilik bağlantısı taşıyor.
- Public listing: **verified**.
- Ayrıntı sayfası: örnek kayıt için public erişim doğrulandı.
- PDF eki: bağlantı listede görünüyor; otomatik indirme/çıkarma henüz doğrulanmadı.
- Sayfalama ve sürekli feed davranışı: henüz doğrulanmadı.
- Adapter: **yok**.
- Enabled / runtime allowlist: **kapalı / değişmedi**.
- Production scan: **yapılmadı**.

Portal birden çok idare ve sağlık tesisi adına kayıt yayımladığı için aynı alım başka hastane sayfalarında veya EKAP'ta tekrar görünebilir. İdare adıyla birlikte D.Temin No veya İKN kullanılarak çapraz kaynak tekilleştirme yapılmalıdır. Bu keşif herhangi bir dedup başarı oranı iddiası değildir.

## Repository kararı

Yeni katalog anahtarı: `agri_provincial_ihale_system`.  
Hedef envanter kaydı: `agri_ism` — Ağrı İl Sağlık Müdürlüğü ve bağlı sağlık tesislerinin ortak il düzeyi satın alma kapsamı.

Kaynak yalnızca katalog/registry metadata olarak eklenir. Endpoint davranışı, sayfalama ve ek çıkarımı tekrarlanabilir biçimde test edilmeden adapter veya production yapılandırması açılmaz.
