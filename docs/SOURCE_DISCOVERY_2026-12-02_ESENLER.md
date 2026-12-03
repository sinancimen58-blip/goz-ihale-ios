# Esenler Belediyesi E-İhale — resmî satın alma kaynağı keşfi

**İnceleme tarihi:** 2 Aralık 2026  
**Resmî ilan indeksi:** https://esenler.bel.tr/e-belediye/ihale/  
**Örnek tıbbi sarf ilanı:** https://esenler.bel.tr/tibbi-sarf-malzeme-satin-alinacaktir/

## Doğrudan gözlenen kanıt

Belediyenin resmî sitesindeki E-Belediye menüsünden **E-İhale** sayfası doğrudan açıldı. Sayfa, çok sayıda tarihli ihale/alıma ait ayrı detay bağlantılarını listeliyor. Listede “Tıbbi Sarf Malzeme Satın Alınacaktır” ilanı da bulunuyor.

Ayrıntı sayfasında şu bilgiler yer alıyor:

- **İKN:** 2026/1247268
- **İdare:** Esenler Belediye Başkanlığı Sosyal Destek Hizmetleri Müdürlüğü
- **Konu:** Medikal Malzeme Alımı İşi (7 kalem)
- **İhale tarihi:** 03.08.2026, 10:00
- **Doküman ve e-teklif platformu:** EKAP

Bu örnek tarihsel bir ilandır; açık/halen teklif verilebilir ilan olarak değerlendirilmemelidir. Kaynağın public listing niteliği doğrulandı, ancak sayfalama, feed sürekliliği ve ek dosya indirme davranışı henüz tekrarlı olarak test edilmedi.

## Registry ve hedef envanteri

- Yeni registry key: `esenler_municipal_e_tender`
- Yeni resmi katalog kaydı: evet
- Yeni kurum hedefi: `bb_esenler`
- Hedef türü: ilçe belediyesi sağlık/medikal satın alma hedefi
- Public listing status: `verified`
- Adapter: none
- Enabled: false
- Runtime allowlist: unchanged
- Production scan: none

## Duplicate ve kaynak eşleştirme

- PR branch üzerinde `esenler_municipal_e_tender`, `bb_esenler` ve aynı E-İhale endpoint'i için mevcut kayıt/PR aranmış; eşleşme bulunmadı.
- İlan dokümanı ve elektronik teklif EKAP üzerinden yürütülüyor. Bu nedenle belediye indeksindeki ilanlar EKAP kayıtlarıyla aynı satın alımı temsil edebilir.
- İlan düzeyinde EKAP İKN'si bulunduğunda dedup anahtarı olarak kullanılmalı; belediye sayfası ayrı bir işlem platformu olarak sayılmamalıdır.

## Adapter kapısı

Adapter geliştirmeyin. Önce liste sıralaması/sayfalama, yeni ilanların listeye eklenme davranışı, detay alanları, PDF eklerinin indirilmesi ve ilanların arşivden kalkma davranışı tekrarlı olarak doğrulanmalıdır.

## KPI farkı — PR #97 dalı üzerine

| KPI | PR #97 dalı öncesi bu ek | Bu ek sonrası |
|---|---:|---:|
| Registry source definitions | 122 | 123 |
| Official source catalogue | 86 | 87 |
| Aggregator catalogue | 2 | 2 |
| Public-listing verified | 67 | 68 |
| Adapter implemented | 7 | 7 |
| Runtime configured | 7 | 7 |
| Target institutions | 103 | 104 |
| Source-catalogued targets | 67 | 68 |
| Target-only institutions | 36 | 36 |

Bu değişiklik bir katalog ve hedef envanteri eklemesidir; adapter, production scan veya yeni deployment değildir.

## Operasyonel durum ve blocker'lar

- PR #97 source smoke #234, gerekli `sivas_cumhuriyet_bap_purchase` kaynağından HTTP 503 aldığı için başarısız oldu.
- Aynı run'da KHGM Central, DMO ve PAU başarılı oldu; smoke script'i zorunlu CÜBAP hatasında durduğu için sonraki opsiyonel kaynakları çalıştırmadı.
- EKAP DNS çözümlemesi 94.55.123.183'e başarılı; environment/direct HTTPS ve default/TLS 1.2/TLS 1.3 handshake başarısız. Sertifika doğrulaması kapatılmamalı.
- Gazi bağımsız geçmiş ilan örneği 0/8 capture recall ve 0/8 end-to-end recall, sekiz false negative olarak kalıyor; bu Gazi'ye özgü örnektir, Türkiye geneli tahmini değildir.
- Bağımsız dedup benchmark henüz yok; oran üretilmedi.
- Bezmialem bu sprintte araştırılmadı veya değiştirilmedi; öncelik sırasının en sonunda kalacak.
