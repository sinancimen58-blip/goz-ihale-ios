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

## Vakıf üniversiteleri ve vakıf sağlık kuruluşları — genişletilmiş hedef kapsamı

Özel hastane gruplarıyla birlikte Türkiye genelindeki vakıf üniversitelerinin hastaneleri, sağlık uygulama/araştırma merkezleri, diş hastaneleri, göz merkezleri, ek hizmet binaları, bağlı klinik ve satın alma birimleri de tarama hedefidir. Üniversite merkezî satın alma sayfası ve bağlı hastane sayfaları birlikte araştırılır; mükerrer ilanlar kurum/parent eşlemesiyle birleştirilir.

Örnek/öncelikli keşif hedefleri (liste sınırlayıcı değildir):
- Başkent Üniversitesi: Ankara, Adana Dr. Turgut Noyan, Alanya, İstanbul, Konya, İzmir Zübeyde Hanım ve diğer sağlık merkezleri
- Bezmiâlem Vakıf Üniversitesi: Fatih ana hastane, Dragos, ek hizmet binaları ve ağız-diş merkezi (Vakıf Gureba tarihsel/alternatif adlarıyla arama eşlemesi)
- Yeditepe Üniversitesi Hastaneleri
- Koç Üniversitesi Hastanesi
- Acıbadem Üniversitesi bağlantılı sağlık merkezleri
- Medipol Üniversitesi hastaneleri ve sağlık merkezleri
- Biruni Üniversitesi Hastanesi ve ağız-diş merkezi
- İstinye Üniversitesi sağlık uygulama merkezleri
- Lokman Hekim Üniversitesi hastaneleri ve ağız-diş merkezi
- İstanbul Aydın Üniversitesi sağlık uygulama ve araştırma merkezleri
- İstanbul Okan Üniversitesi sağlık uygulama ve araştırma merkezi
- Maltepe Üniversitesi Tıp Fakültesi Hastanesi
- Nuh Naci Yazgan Üniversitesi sağlık birimleri
- TOBB ETÜ, Ufuk, KTO Karatay ve sağlık hizmeti sunan diğer vakıf üniversiteleri
- Demiroğlu Bilim Üniversitesi ve diğer vakıf üniversitelerinin tıp fakültesi hastaneleri/klinikleri

Araştırma listesi YÖK vakıf üniversiteleri listeleri, üniversitelerin resmi sağlık kuruluşu sayfaları, kamuya açık SGK/kurum listeleri ve hastane resmî siteleriyle düzenli olarak güncellenir. Hedef kurum eklenmesi, aktif tarama adapter'ı olarak doğrulandığı anlamına gelmez; kaynak statüsü ayrı tutulur.


## Yeni keşif — Trakya Üniversitesi

- Resmî ihale portalı: https://ihale.trakya.edu.tr/
- Portal, ihale ve doğrudan temin duyurularını birim ve Trakya Üniversitesi Hastanesi üzerinden listeliyor. 29.11.2026 web arama keşfinde açık ilan ve geçmiş sonuçlar görüldü; doğrudan sayfa erişimi bu turda zaman aşımına uğradı.
- Durum: katalog kaydı; public erişim/HTML yapısı doğrudan doğrulanamadı; adapter yok; canlı scan yok. Etkin allowlist'e alınmadı.
- İlerleme koşulu: doğrudan erişim, link/context yapısı ve kullanım şartları doğrulanınca adapter/test.

## 29 Kasım 2026 — resmi sayfa doğrulama notları

- **Bezmialem Vakıf Üniversitesi:** İhale sayfası ve sayfa menüsündeki 2026 ihale numaraları kamuya açık olarak doğrulandı. Örnek sayfa: https://bezmialem.edu.tr/tr/Sayfalar/ihaleler/BVU2026037.aspx. Bu, public-page verification'dır; canlı adapter/tarama başarısı değildir.


## 29 Kasım 2026 — vakıf üniversitesi satın alma kaynakları

- **İstanbul Yeni Yüzyıl Üniversitesi E-İhale:** https://ihale.yeniyuzyil.edu.tr/ — ana ilan listesi doğrudan public olarak fetch edildi; açık ilanların detay linkleri mevcut. İhale dokümanlarının bazıları login/ücret/tedarikçi koşulları gerektirebilir; yalnız public ilan listesi verified, adapter ve tarama yok.
- **İzmir Tınaztepe Üniversitesi:** https://tinaztepe.edu.tr/satin-alma-ve-ambar-birimi — resmî satın alma birimi sayfası ve bir public ilan sayfası doğrudan fetch edildi; adapter/tarama yok.
- **İstanbul Atlas Üniversitesi:** https://www.atlas.edu.tr/genel-sekreterlik-ve-idari-birimler — arama sonucu satın alma duyuruları linkini gösterdi; doğrudan fetch zaman aşımına uğradı. public access not_verified olarak kalır.

Bu üç hedef source registry/catalog ve özel hedef listesine eklendi; hiçbirisi canlı allowlist'e alınmadı. Alias/fingerprint eşlemesi test edildi. Atlas erişimi başarısız olarak kaydedildi, bypass denenmedi.
