# Gözİhale — iPhone Device Signing and Notification Checklist

## Project identity
- Scheme / target: `GozIhale`
- Bundle ID: `com.sinevision.gozihale`
- Minimum iOS: 17.0
- Device family: iPhone and iPad
- Signing: Xcode automatic signing; Personal Team is suitable for development-only device testing.
- Remote-push entitlement and APNs server/token flow: not yet implemented.

## Mac / Xcode steps
1. Install/open Xcode on the Mac and wait for initial components to finish.
2. Xcode > Settings > Accounts > add the user's Apple Account.
3. Open `ios/GozIhale.xcodeproj`; choose the GozIhale target > Signing & Capabilities.
4. Turn on **Automatically manage signing** and choose the Apple Account's **Personal Team**. Keep the Bundle ID unchanged.
5. Connect the iPhone by USB, unlock it, accept **Trust This Computer** and select it as the Run destination.
6. If Xcode prompts to register the device, approve the prompt. Manual UDID registration is only needed if Xcode cannot register it automatically.
7. On iPhone: Settings > Privacy & Security > Developer Mode > enable, restart when prompted, and confirm.
8. In Xcode, press Run. Confirm that GozIhale opens on the device.

## Local notification E2E
1. Open GozIhale > Settings.
2. Tap **İzin iste ve test bildirimi gönder**.
3. Accept the iOS permission dialog.
4. Keep the app open and verify the foreground banner, sound (if enabled) and status message.
5. Repeat with the app in the background to verify notification display.
6. If denied, open iPhone Settings > Notifications > GozIhale and enable alerts; retry.

This proves only local notification scheduling/display on that device, not remote APNs delivery.

## APNs remote push preparation (not yet complete)
- [ ] Apple Developer membership and Team entitlement/capability availability verified.
- [ ] Push Notifications capability added in Xcode and APS environment entitlement generated.
- [ ] App registers for remote notifications and receives a device token.
- [ ] Token is sent securely to a backend endpoint (proposed endpoint: `POST /api/device-tokens`; not implemented).
- [ ] Backend stores/rotates token without logging it, associates it only with an authenticated account, and supports revocation.
- [ ] APNs provider credentials stored outside repository and VPS logs.
- [ ] Notification payload includes stable notice ID and deep-link routing.
- [ ] APNs test from provider to device verified, foreground/background behavior tested, delivery/action/open metrics verified.

## Free Personal Team limitations
Apple's free Personal Team on-device provisioning is limited and profiles expire periodically. Apple's current documentation states App IDs and registered devices expire after 7 days; up to 10 App IDs and 3 devices are registered at a time, and up to 3 apps can be installed per device. Rebuild/reinstall is required after the profile expires. These limits are subject to Apple policy changes.

## Security and acceptance
- Do not paste Apple passwords, certificates, APNs keys, device tokens or private credentials into chat or the repository.
- Do not commit provisioning profiles or secret files.
- Never mark a physical-device, APNs or remote-delivery test as passed until observed on a real device.
- Keep Phase 2 distribution administrator-controlled; no staff recipients are automatically selected.


## Repo/Xcode configuration verified from main — 29 November 2026

- Project file: `ios/GozIhale.xcodeproj/project.pbxproj`; target/scheme: `GozIhale`.
- Bundle ID in Debug and Release: `com.sinevision.gozihale`.
- Deployment target: iOS 17.0; target device family: iPhone/iPad.
- Automatic signing can be enabled in Xcode; Personal Team is appropriate only for development/testing.
- Project currently has **no remote-push entitlement/capability file**. AppDelegate sets local notification center delegate and foreground banner presentation only. APNs token registration, token backend endpoint, remote payload/deep-link handling, and provider credentials are not implemented.
- The login is a demo-session prototype, not real authentication. Device testing must not imply production authentication or notification security.

### Device test acceptance record (not yet executed)

- [ ] Xcode 15.0.1 initial components finish; project opens and indexes.
- [ ] Target Signing & Capabilities: Automatically manage signing ON; Personal Team selected; no signing error.
- [ ] Bundle ID remains `com.sinevision.gozihale`; profile created by Xcode.
- [ ] iPhone connected/unlocked; Trust prompt accepted; Developer Mode enabled and restart confirmed.
- [ ] Run to device; app launches; API HTTPS health and list/search/detail link flow checked.
- [ ] Local notification permission and foreground/background display tested.
- [ ] Remote APNs remains blocked until membership/capability, entitlements, device-token endpoint and provider credentials exist; do not claim passed.
