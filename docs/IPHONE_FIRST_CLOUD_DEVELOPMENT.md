# iPhone-first cloud development workflow

## Goal
Use the iPhone to trigger and monitor repository work while GitHub-hosted macOS runners build the iOS simulator target. This removes the need for the user's older Mac for routine code changes and simulator CI.

## What is already available
- GitHub Actions runs the iOS simulator build on pushes, pull requests and manual workflow dispatch.
- Backend test, source-probe and deployment workflows remain separate.
- The cloud build workflow packages the simulator `.app` and build log as a short-lived artifact.

## Trigger from iPhone
1. Open the repository in GitHub mobile or Safari.
2. Open Actions and select **iOS Prototype Build**.
3. Choose **Run workflow** when manual triggering is needed.
4. Open the run to watch status and review the job log.
5. When successful, download the `GozIhale-iOS-Simulator-Build` artifact for inspection. The simulator app artifact cannot be installed directly on a physical iPhone.

## Physical iPhone distribution is a separate milestone
A physical-device build or TestFlight release requires Apple signing, a provisioning profile, and securely configured CI secrets or a managed signing workflow. Never commit certificates, private keys, provisioning profiles, Apple passwords, or API secrets into the repository. These credentials should only be added after an explicit setup and should be stored in GitHub Actions secrets.

## Next milestones
1. Verify simulator CI on the new workflow.
2. Add a secure signing/distribution workflow (TestFlight or ad-hoc) once Apple Developer access and signing strategy are confirmed.
3. Automate build notifications and release notes.
4. Keep backend source monitoring/deployment workflows independent from iOS release workflows.
