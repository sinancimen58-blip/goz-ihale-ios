# iOS Build and Distribution Status

## Current files
- `ios/GozIhale.xcodeproj`: native Xcode project; Bundle ID: `com.sinevision.gozihale`.
- `ios/GozIhale/GozIhaleApp.swift`
- `ios/GozIhale/ContentView.swift`
- `.github/workflows/ios-build.yml`: simulator build workflow.

## Build path
- Build the simulator target with the repository's iOS CI workflow.
- The prototype uses HTTPS-only API configuration in Settings; an empty server address is intentionally not defaulted to localhost.
- Set the deployed API base URL after the server is deployed.
- The project no longer forces signing off at the target level. Simulator CI still passes `CODE_SIGNING_ALLOWED=NO`; Xcode can manage signing for a connected device.

## Device installation with a free Personal Team
- Open `ios/GozIhale.xcodeproj` in Xcode on macOS.
- Select the GozIhale target > Signing & Capabilities, enable Automatically manage signing, and select the Apple Account's Personal Team.
- Connect and trust the iPhone, enable Developer Mode, select the phone as run destination, register it if Xcode prompts, then Run.
- The free Personal Team profile/device/app limits and expiry are documented in `ios/DEVICE_SIGNING_AND_NOTIFICATION_CHECKLIST.md`.

## Notifications
- The Settings screen now includes a local-notification permission/test button. It requests notification permission and schedules a test notification after two seconds.
- The foreground delegate displays local notifications while the app is open.
- This test does not prove APNs remote push. Remote push requires Push Notifications capability/entitlement, device-token registration and secure backend registration/delivery, none of which are implemented or verified yet.

## MVP verification checklist
- [ ] Simulator build verified on the latest commit.
- [ ] Configure the app with the deployed HTTPS API URL.
- [ ] Confirm list refresh, search, deadline urgency and official-source links against live data.
- [ ] Install on a physical iPhone using Personal Team signing.
- [ ] Test notification permission and local notification on the physical device.
- [ ] Remote push/APNs and backend device-token registration remain a separate blocker and are not claimed complete.
- [ ] Demo login remains a UI placeholder, not real authentication.
