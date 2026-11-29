# GozIhale — APNs / physical iPhone E2E test plan (preparation only)

Status: **Not implemented / not verified**. This document is test scaffolding, not a production push feature. Phase 2 distribution remains administrator-selected and manually approved; no staff recipient is auto-selected.

## Confirmed project identity from the current Xcode project
- Xcode project/target: `ios/GozIhale.xcodeproj` / `GozIhale`
- Bundle ID: `com.sinevision.gozihale`
- Minimum iOS: 17.0
- Device family: iPhone and iPad
- Local notification UI/test exists; remote APNs capability, token registration and server delivery are not confirmed.

## Required Apple setup (on the user's Mac/iPhone)
1. Xcode > Settings > Accounts: sign in with the Apple account and select the intended Team.
2. Open the project and select the `GozIhale` target > Signing & Capabilities. Enable Automatically manage signing; confirm the bundle ID and Team.
3. Add the Push Notifications capability only when the Team/App ID is eligible; verify the generated `aps-environment` entitlement.
4. Connect the iPhone, unlock and Trust the Mac. Select it as the run destination. Register the UDID if Xcode prompts.
5. On iPhone: Settings > Privacy & Security > Developer Mode > enable, restart and confirm. Run from Xcode.
6. Accept notification permission from the app. Test local notification separately before APNs.
7. Do not share Apple passwords, APNs keys, provisioning profiles or device tokens in chat or commit them.

## Proposed token-registration contract (not implemented)
- Endpoint: `POST /api/device-tokens`
- Require a real authenticated session and account-scoped authorization. The demo login is not sufficient.
- Proposed request (illustrative; no token included):
  ```json
  {
    "platform": "ios",
    "bundle_id": "com.sinevision.gozihale",
    "environment": "development",
    "device_token": "<token from APNs registration>",
    "app_version": "<version>",
    "token_updated_at": "<ISO-8601>"
  }
  ```
- Server: validate platform/bundle/environment; upsert and rotate token; never log token; provide revoke/delete; avoid duplicate device registrations; audit changes.
- This endpoint must not be exposed to unauthenticated demo sessions. Backend implementation and security review are pending.

## Proposed test payload and navigation contract (illustrative)
```json
{
  "aps": { "alert": { "title": "Gözİhale", "body": "Yeni fırsat: OCT alımı" }, "sound": "default" },
  "notice_id": "<stable-notice-id>",
  "route": "notice_detail"
}
```
- Use a stable notice ID, not a raw URL supplied by the sender.
- App should fetch the notice from its trusted HTTPS API and validate that the notice exists before navigation.
- If the notice is missing or the user is signed out, show a safe fallback; never use notification data to authorize access.
- Payload size and APNs headers/environment must be validated against Apple documentation; sample is not a production payload.

## E2E acceptance matrix
| Test | Expected | Evidence to record |
|---|---|---|
| Xcode signing | Team, bundle ID, profile resolve without signing errors | Xcode screenshot/log (no secrets) |
| Device install | App launches on registered physical iPhone | Device model/iOS and build |
| API HTTPS | Health and notice-list requests work; no write token in app | Result and sanitized log |
| Local notification | Permission prompt and foreground/background local notification work | Screen observation |
| APNs registration | APNs registration callback receives token | Pass/fail; token masked, never copied into report |
| Token backend | Authenticated token registration, update/rotation, revoke | API test IDs; sanitized |
| Remote delivery | Provider test push arrives in foreground/background | Timestamp, environment, status |
| Deep link | Tap opens intended notice ID via trusted fetch | Notice ID and result |
| Failure cases | Invalid token, expired session, missing notice, revoked token safe fallback | Sanitized logs |
| Phase 2 controls | Admin manually selects/approves; no automatic staff recipient | Workflow evidence; out of Phase 1 |

## Blockers / ownership
- User: Apple account/Team selection, physical iPhone, Trust prompt, Developer Mode, notification permission and running from Xcode.
- Project: Push Notifications capability/entitlement, token registration callback, secure backend token endpoint, APNs provider credentials, notification routing and tests remain unimplemented.
- Server/operator: APNs credential provisioning and secrets storage outside Git and logs; authenticated endpoint and delivery worker.
- **No APNs or physical-device test is passed by this document.**
