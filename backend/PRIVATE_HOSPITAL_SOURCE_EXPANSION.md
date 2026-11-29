# Türkiye Özel Hastane ve Hastane Grubu Kaynak Kapsamı — Gözİhale

**Amaç:** Türkiye'de kamuya açık özel hastane satın alma, ihale, teklif talebi, tedarikçi portalı ve duyuru sayfalarını Gözİhale kaynak keşif/adapter yol haritasına dahil etmek. Liste, her kurumun tarandığı anlamına gelmez.

## İşleme ilkeleri
- Önce kurumun resmi web sitesi, satın alma/ihale/tedarikçi sayfası, resmi e-ihale portalı ve açık RSS/API/sitemap/link yapısı araştırılır.
- Yalnız kamuya açık sayfalar ve izin verilen standart erişim kullanılır. CAPTCHA, login, WAF/anti-bot veya erişim engellerini aşmaya çalışmayın.
- Login/üyelik/tedarikçi kayıt gerektiren sayfalar keşif kaydı olarak işaretlenir, aktif adapter sayılmaz. Erişim gerekirse blocker kaydedilir.
- Bir grup adına ortak satın alma portalı varsa önce grup portalı, sonra bağlı hastaneler/markalar araştırılır; ilanlar dedupe edilir.
- Her kaynak için discovered, catalogued, public_access_verified, adapter_implemented, scan_success, blocked, needs_manual_review durumları ayrı tutulmalı.

## Türkiye çapında araştırılacak özel hastane grupları / markalar
- Acıbadem Sağlık Grubu
- Memorial Sağlık Grubu
- Medical Park / Liv Hospital / MLP Care
- Medicana Sağlık Grubu
- Anadolu Sağlık Merkezi
- Florence Nightingale Hastaneleri
- Koç Üniversitesi Hastanesi
- Başkent Üniversitesi sağlık kuruluşları ve bağlı hastaneler
- Güven Hastanesi
- Dünyagöz Hastaneleri
- Hisar Hospital Intercontinental
- Bayındır Sağlık Grubu
- İstinye Üniversitesi Hastaneleri
- Koru Sağlık Grubu
- Medipol sağlık kuruluşları
- Çok lokasyonlu grup markalarının ortak satın alma merkezleri ve bağlı tesisleri
- Özel bölgesel hastaneler, göz hastaneleri, cerrahi hastaneler ve klinik zincirleri

## Göz ve oftalmoloji özelinde
- Dünyagöz ve diğer göz hastanesi zincirleri
- Bağımsız göz hastaneleri ve göz merkezleri
- Çok şubeli göz klinikleri
- Genel özel hastanelerin oftalmoloji departmanları için cihaz, sarf, bakım, servis ve aksesuar alımları

## Açıkça keşfedilmiş örnekler
- MLP Care: https://www.medicalpark.com.tr/kurumsal/ihaleler — resmi sayfa ihale duyurularını platform üzerinden yayımladığını belirtiyor; platform erişimi ve adapter uygunluğu ayrıca doğrulanmalı.
- Özel Buhara Hastanesi satın alma portalı: https://ozelbuharasatinalma.com/ — satın alma portalı örneği; kayıt/login gerektiren içerikler açık kaynak olarak kabul edilmemeli.

## Araştırma ve adapter sırası
1. Grup ortak satın alma / tedarikçi portalı ve resmi ihale sayfaları.
2. Açık ilan listeleri, duyuru sayfaları, sitemap/RSS ve açık doküman bağlantıları.
3. Genel satın alma/teklif talebi sayfaları; RFQ duyuruları.
4. Grup ve bağlı kurumların lokasyonları; aynı sayfa varsa tek adapter ve kurum eşleştirmesi.
5. Portal login gerektiriyorsa katalog + blocker, login bypass yok.

## Kaynak denetim çıktısı
Her kurum/grup için kurum/grup ve markalar, resmi ana URL ve satın alma URL, portal URL, public-access durumu, adapter durumu, son scan sonucu/zaman, hata/blocker, ilan türleri (device, ophthalmology, consumable, service, maintenance) ve duplicate/group-parent mapping raporlanmalı.

## Faz 1 kapsam kontrolü
Bu doküman kaynak hedef listesini ve keşif standardını tanımlar. Yeni hedefler katalogda kayıtlı olsa bile adapter, tarama ve canlı başarı doğrulanmadan Faz 1 aktif kaynak sayısına eklenmez.
