# Gazi University IHSIS hospital procurement portal — public listing verification (2026-12-02)

## Official endpoint

- Portal: https://ihsis.gazi.edu.tr/
- Institution: Gazi University Hospital
- Existing registry key: `gazi_ihsis_procurement`
- Existing source-catalogue entry: reused; no duplicate source record created.
- Existing target: `gazi_hospital`; no second institution row created.

## Directly observed listings

The official HTML page was opened directly on 2026-12-02. It identifies itself as an “İhale İlan Sayfası”, has unit filters including “Hastane”, and exposes “İlan Dosyası” and “Şartname Dosyası” links.

Dated eye-related entries visible in the listing:

| Reference | Listing | Publication date |
|---|---|---|
| 2026/16527 | Göz Poliklinik Ameliyathanesi Stoğu için 1 kalem malzeme alımı (3263) | 2026-11-26 |
| 2026/16520 | Göz Poliklinik Ameliyathanesi Stoğu için 1 kalem malzeme alımı (3260) | 2026-11-25 |
| 2026/16509 | Göz Poliklinik Ameliyathanesi İçin 1 Kalem Tıbbi Malzeme Alımı (3239) | 2026-11-25 |
| 2026/16475 | Göz Polikliniği için görme alanı cihazına ait lamba alımı (3167) | 2026-11-18 |

The portal itself warns that online information is intended for vendor information and does not have the status of an official legal notice. The requesting unit must be contacted to confirm details.

## Implementation boundary

- Public listing: verified by direct page review.
- Adapter: none.
- Runtime configured: no.
- Production scan: none.
- Extraction/pagination/attachment parsing and recurring-feed continuity: not yet verified.
- A read-only Python smoke probe is added to CI as non-blocking diagnostics. It does not ingest notices or alter production configuration.
- The probe checks HTTP 200, the official host, tender-list structure, eye-clinic wording and at least one dated 2026 notice reference.

The Gazi historical recall benchmark remains unchanged at 0/8 capture and 0/8 end-to-end until an adapter and independently reviewed re-run are completed. These eight examples remain a source-specific sample, not a nationwide recall estimate.

## Duplicate/conflict check

- Reused the existing `gazi_ihsis_procurement` registry and catalogue entries.
- Reused the existing `gazi_hospital` target row.
- No second Gazi institution target was created.
- No adapter or runtime source was added.
