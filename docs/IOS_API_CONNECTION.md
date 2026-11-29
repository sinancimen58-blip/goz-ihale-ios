# iOS API connection prototype

The SwiftUI home screen requests `GET /api/priority-notices` from the configured API base URL. Settings allow changing and saving that URL. The app validates that the configured base URL is HTTPS before fetching. The Settings connection-test button now calls `GET /api/health`, reports storage and live-source configuration status, and then loads the notice list on a healthy response. The list includes collected notices, relevance/deadline ordering, and urgency enrichment when available.

- The prototype now defaults to the deployment verified by the VPS workflow: `https://89.251.18.186`. The Settings screen still permits changing the saved URL.
- `GET /api/health` is a read-only deployment diagnostic and can be used to check API storage and the latest recorded source scan.
- Health checks do not prove live collection is configured; inspect the separate `live_collection_configured` and scan-status fields.
- The default URL was added to the prototype. The iOS Simulator workflow passed on commit `e0f49a07` (run #23); subsequent main commits changed backend source registry/docs/tests only, not `ios/**`. Physical-device user session remains unverified.
- Deployment #139 verified public HTTPS health for backend commit `7124d871a25e1bd0a30c61eb78b597c70ad864ab`: status `ok`, primary/ingestion/scan-ledger SQLite checks `ok`, live collection configured, four source runs recorded.
- Live scan run #53 confirmed four-source scan-ledger success and no new relevant notices. This is server-side evidence only, not iOS client E2E.
- Backend API tests now explicitly check the JSON fields/types expected by the Swift `APIHealth` and `Tender` Codable models. These are contract tests using isolated test data, not an actual Swift decoder or production network test.

Do not expose the write token in the iOS app. Write/collection endpoints require server-side authentication and should only be called from trusted services.
