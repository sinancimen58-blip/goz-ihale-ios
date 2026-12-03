# Ankara İl Sağlık Müdürlüğü — Doğrudan Temin ilanları

**İnceleme tarihi:** 2 Aralık 2026  
**Resmî liste:** https://ankaraism.saglik.gov.tr/TR,185202/dogrudan-temin.html

## Doğrudan gözlenen kanıt

Resmî Ankara İl Sağlık Müdürlüğü alan adındaki **Satın Alma → Doğrudan Temin** sayfası 2 Aralık 2026 tarihinde açıldı. Tablo şu alanları gösteriyor:

- İlgili kişi
- İşin adı
- Son teklif verme tarihi
- Teklif cetveli (XLSX)
- Teknik şartname (PDF)

Sayfanın resmî arama indeksinde 2 Aralık tarihli görünümünde **“GÖLBAŞI İSM İÇİN TIBBİ CİHAZ ALIMI İŞİ”** kaydı ve **03.12.2026** son teklif tarihi ile “Teklif Cetveli-Tıbbi Cihaz.xlsx” ve “Tıbbi Cihaz Teknikşartnameler.pdf” ekleri listeleniyor. Bu satır doğrudan fırsat bildirimi yapılmadan önce sayfadan yeniden yakalanmalı; indeks özeti tek başına güncel teklif durumunu garanti etmez.

Aynı resmî sayfanın 22.09.2026 tarihli geçmiş **“İSM'ler için Mal/Malzeme ve Tıbbi Cihaz Alımı İşi”** kaydında “TEKNİK ŞARTNAME (EL TİPİ OFTALMOSKOP).pdf” eki listeleniyor. Bu, Ankara İl Sağlık Müdürlüğü satın alma akışında doğrudan oftalmik cihaz ilgisini gösteren geçmiş bir örnektir.

Kaynak kanıtı: [Ankara İl Sağlık Müdürlüğü Doğrudan Temin](https://ankaraism.saglik.gov.tr/TR-185202/dogrudan-temin.html)

## Sınıflandırma

- Yayıncı: T.C. Sağlık Bakanlığı / Ankara İl Sağlık Müdürlüğü.
- Resmî kaynak: evet.
- Public listing: **verified** — resmî sayfa doğrudan açıldı ve ilan tablosu/ek sütunları görüldü.
- Registry key: ankara_ism_direct_purchase.
- Hedef kurum: ism_ankara.
- Adapter: yok.
- Enabled: false.
- Runtime allowlist: değişmedi.
- Production scan: yapılmadı.

## Duplicate ve kaynak eşleştirme

- Main ve PR #97 dalındaki registry, source catalogue ve target inventory kontrol edildi; aynı endpoint, ankara_ism_direct_purchase anahtarı veya ism_ankara hedefi bulunmadı.
- bb_ankara Ankara Büyükşehir Belediyesi Sağlık İşleri hedefidir; bu kayıt ayrı bir kamu idaresi olan Ankara İl Sağlık Müdürlüğü'dür.
- Ankara Bilkent ve Etlik şehir hastaneleri ayrı hastane satın alma kaynaklarıdır; il müdürlüğünün ortak doğrudan temin ilanlarıyla aynı kaynak sayılmamalıdır.
- İl müdürlüğü adına veya bağlı tesis adına yayımlanan aynı alımlar, mümkün olduğunda yayıncı/harcama birimi + ihale/Doğrudan Temin numarası + EKAP İKN ile tekilleştirilmelidir.

## Adapter öncesi doğrulama kapısı

1. Sayfanın aynı URL'de en az iki farklı zamanda aynı şema ile açıldığını doğrulayın.
2. XLSX ve PDF bağlantılarının gerçek dosya URL'lerini çıkarıp indirme ve metin çıkarma davranışını test edin.
3. Gölbaşı İSM tıbbi cihaz satırını doğrudan tekrar yakalayarak son teklif tarihini ve ekleri doğrulayın.
4. Bağlı tesis/hastane ve EKAP kayıtlarıyla çapraz eşleştirme yapın.
5. Tekrarlı liste değişimi ve arşiv davranışı doğrulanmadan adapter veya runtime yapılandırması eklemeyin.

Bu PR değişikliği yalnızca resmî katalog ve hedef envanteri kaydıdır; çalışan adapter, production taraması veya deployment değildir.
