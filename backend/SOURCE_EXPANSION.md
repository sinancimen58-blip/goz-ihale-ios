# GozIhale Nationwide Source Expansion

## Objective
Expand beyond the three pilot sources to nationwide Turkish public ophthalmology procurement notices. Three pilot sources validate the collection chain; they are not the coverage limit.

## Coverage tiers
1. National portals: EKAP (when accessible), ilan.gov.tr, DMO, KHGM central and procurement portals.
2. University hospitals: state and foundation university hospital purchasing pages, revolving-fund procurement, BAP-related procurement when relevant.
3. City hospitals: official hospital procurement/purchasing announcements and relevant affiliated procurement pages.
4. Training/research and large public hospitals: purchasing notices, direct procurement notices, official announcement pages.
5. Municipalities and municipal hospitals: metropolitan municipalities and their hospitals/health units, including İzmir Eşrefpaşa, Ankara municipal health procurement and other verified municipal healthcare purchasing.\n6. Other public/institutional organizations: USHAŞ, TİKA, Presidency and Presidential Administrative Affairs/Support Services (verify organizational naming and actual procurement endpoints), Türk Kızılay and Kızılay Logistics, plus other relevant public/charitable institutional purchasers.\n7. International organizations: TED/EU, UNDP, World Bank, EBRD and relevant Turkish-state-linked international organizations when ophthalmic procurement is in scope.\n8. Secondary discovery: aggregators may identify leads only; verify every notice against the original publisher before alerting.

## Registry states
- inventory: listed, not yet reviewed
- review: endpoint/content/terms being checked
- enabled: explicitly configured adapter and allowlist
- blocked: access or technical barrier documented
- retired: source no longer relevant or available

A registry entry alone does not imply active collection. Do not enable a source until the endpoint is reviewed and the adapter safely configured.

## Collector design
- Keep the existing explicit allowlist and adapter configuration.
- Reuse RSS/Atom and conservative official HTML adapters where suitable; add dedicated adapters only when required.
- Avoid auth, access-control bypass, redirect chains, private-network targets and unreviewed endpoints.
- Rotate source groups on a schedule rather than forcing all sources into every five-minute run.
- Persist per-source scan ledger, counts, status, timestamps and failure reason (without secrets).
- Deduplicate across sources; retain source observations and official origin links.
- Alert only relevant ophthalmology procurement notices and meaningful amendments/deadline/status changes.
- Aggregator-origin notices remain unverified until official-source corroboration.

## Priority subject terms
OCT/OCT-A, phacoemulsification (phaco) and cataract surgery devices/consumables, ophthalmic microscope, optical biometry, topography/tomography, tonometer, YAG/SLT laser, fundus camera, visual field/perimeter, refractometer/autorefractor-keratometer, lensmeter, microperimetry, slit lamp, probes, accessories, spare parts, ophthalmic examination units and related consumables.

## Expansion work sequence
1. Audit and group existing registry entries.
2. Build a nationwide institution inventory, starting with university and city hospitals.
3. Verify each official endpoint and adapter compatibility.
4. Activate reviewed sources in batches.
5. Validate live fetch, screening, persistence, dedupe, ledger and notification paths.
6. Publish coverage evidence and blockers; never report registry-only institutions as actively scanned.

## Reference discovery
Use official institution sites and authoritative institution directories as discovery aids. HealthTürkiye facility list, university-hospital directories and official institutional lists can help build the inventory, but procurement endpoints must be independently verified.
