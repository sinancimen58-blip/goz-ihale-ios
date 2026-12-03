# Kayseri Devlet Hastanesi — satın alma ilanları kaynak keşfi

**İnceleme tarihi:** 2 Aralık 2026  
**Karar:** Resmî kaynak adayı olarak kataloğa ekle; public listing durumu `not_verified`, adapter ve production scan yok.

## Resmî kanıtlar

- [Kayseri Devlet Hastanesi resmî site ağacı](https://kayseridh.saglik.gov.tr/siteagaci) arama indeksindeki görünümde **Satın Alma İlanları** altında çok sayıda tarihli ilan listeliyor. Örnekler: 836 tek poşlu göz örtü alımı, 544 Göz Kliniği için 5 kalem sarf malzeme alımı ve 663 tonometreli biyomikroskop cihazı onarımı.
- [663 — Tonometreli Biyomikroskop Cihazı Onarımı](https://kayseridh.saglik.gov.tr/TR-1594540/663-tonometreli-biyomikroskop-cihazi-onarimi.html) başlıklı resmî detay sayfası doğrudan açıldı; tarih 10.09.2026 ve bir DOC ilan eki bağlantısı bulunuyor.
- [Kayseri Devlet Hastanesi resmî satın alma sayfası görünümü](https://kayseridh.saglik.gov.tr/TR-972650/) doğrudan açıldığında eski 20 Mayıs kayıtlarını gösterdi. Güncel site-ağacı/ilan indeksi ise bu inceleme ortamında doğrudan alınamadı; arama indeksi daha yeni kayıtları gösteriyor.

## Sınıflandırma

- Registry key: `kayseri_state_hospital_purchase`
- Target ID: `kayseri_state_hospital`
- Public listing status: `not_verified`
- Inventory URL status: `catalog_only`
- Adapter: `none`
- Runtime configured: `no`
- Production scan: `no`

## Teknik karar

Bu kaynak göz cihazı ve göz kliniği sarfı bakımından yüksek değerli bir adaydır. Ancak doğrudan liste endpoint'inin güncel ve tekrarlanabilir davranışı doğrulanmadan public-verified sayılmamalı ve adapter yazılmamalıdır. Önce site ağacındaki satın alma bağlantılarının güncel URL/HTML davranışı, sayfalama ve ek indirme biçimi doğrulanmalıdır. 663 gibi tekil detay sayfaları kaynak liste endpoint'inin yerine geçmez.

Mükerrer kayıtlar için hastane idaresi ve ilan/iş numarası; EKAP'ta yayımlanıyorsa İKN üzerinden çapraz eşleştirme yapılmalıdır.
