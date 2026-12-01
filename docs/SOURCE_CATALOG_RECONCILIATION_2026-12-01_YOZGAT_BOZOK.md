# Yozgat Bozok University Hospital — source catalogue reconciliation

**Review date:** 2026-12-01  
**Classification:** Existing registry and target-inventory entry reconciled into the source catalogue. Public listing access was previously verified; this pass adds catalogue/test/evidence only.

## Official evidence

- [Hospital homepage and direct-purchase section](https://hastane.bozok.edu.tr/)
- [Ophthalmic device purchase: autorefractometer and pachymetry/non-contact tonometer](https://hastane.bozok.edu.tr/duyuru/otorefkeratometre-cihazigoz-pakimetrili-nonkontakt-tonometre-cihazigoz-alimi40744-ozel-butce%2Ctr-2869.aspx)
- [Eye clinic surgical instruments](https://hastane.bozok.edu.tr/duyuru/goz-klinigi-ameliyat-seti-cerrahi-el-alaetleri-alimi%2Ctr-2931.aspx)
- [Eye ultrasound and contact biometry service/repair](https://hastane.bozok.edu.tr/duyuru/goz-ultrason-ve-kontak-biyometri-cihazi-bakim-onarimi40689%2Ctr-2824.aspx)
- [Eye operating table purchase](https://hastane.bozok.edu.tr/duyuru/goz-ameliyat-masasi-alimi41219-ozel-butce%2Ctr-3136.aspx)

These dated public notices establish ophthalmology-relevant purchasing activity. They do not establish a stable, repeatable feed, pagination or document extraction.

## Reconciliation

- Registry key: `bozok_hospital_purchase` — already present and public-verified
- Target inventory: `bozok_hospital` — already source-catalogued/public-listing-verified
- Source catalogue: missing before this PR; added
- Adapter: none
- Configured allowlist: unchanged
- Production scan: not claimed

## Validation gate

No adapter or runtime configuration is added. Verify repeatable list/document extraction before implementing a collector.
