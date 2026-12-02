# Expanded source registry

The runner registry includes national procurement portals, agencies, institutional portals, international funding/procurement portals, and discovery aggregators.

- Main SHA `9d7cfa0` has six runtime-configured sources.
- PR #12 adds Sivas Cumhuriyet CÜBAP as a seventh reviewed official-HTML source, with an explicit URL and config/audit regression tests.
- PR #12 official-source smoke (#43) passed on 29 November 2026: CÜBAP fetched 95 links in isolated CI, 0 ophthalmology-relevant notices. This proves public fetch/adapter behavior in CI only; it does not prove a production scan or notice saved in the VPS database.
- Aggregators are marked non-official and are discovery-only; every lead should be verified at the original publisher.
- Metadata expansion is not live collection.
- Hospital, university, city-hospital and provincial-directorate URLs can be added as configured institution-specific entries after URL/access review.
- Kızılay public listing is included as a live smoke probe; supplier portal registration may be needed for bidding.
- USHAŞ, TİKA and Presidency-support entries remain metadata/discovery-only until their public procurement endpoints and access conditions are reviewed.
- Adapters must honor public access, terms, rate limits, and avoid authentication or anti-bot bypass.
- Ağrı Valiliği İhale Yönetim Sistemi (`agri_provincial_ihale_system`) was added as a public-verified, catalog-only provincial health procurement source on 2026-12-02. Its public list and one detail page expose a Doğubayazıt State Hospital eye-absorbent-sponge purchase (D.Temin No 336243294) with a technical-specification PDF link. No adapter/runtime configuration/production scan is enabled; reconcile shared-portal notices by issuer and D.Temin No/İKN against hospital pages and EKAP.
- Trabzon Kanuni Eğitim ve Araştırma Hastanesi (`trabzon_kanuni_hospital_purchase`) was added as a public-verified, catalog-only hospital procurement listing on 2026-12-02. The official index exposes dated purchase records and notice IDs; examples include 2027 equipment-maintenance and operating-room supply requests. No ophthalmology-specific item was confirmed in the sampled notices. Pagination, attachments and feed continuity remain unverified; no adapter/runtime configuration/production scan is enabled.
- Ankara İl Sağlık Müdürlüğü Doğrudan Temin (ankara_ism_direct_purchase) was added as a public-verified, catalog-only provincial health-directorate source on 2026-12-02. The public table exposes offer deadlines and XLSX/PDF documents; the official indexed snapshot includes a Gölbaşı İSM medical-device purchase due 2026-12-03 and a 2026-09-22 medical-device notice with a handheld-ophthalmoscope specification. No adapter/runtime configuration/production scan is enabled; recapture the current row before opportunity notification and deduplicate by issuer plus procurement number/EKAP İKN.
