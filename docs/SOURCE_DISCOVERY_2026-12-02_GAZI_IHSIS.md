# Source discovery — Gazi Üniversitesi İHSİS portal (2 December 2026)

- Official endpoint: https://ihsis.gazi.edu.tr/
- Search/index evidence on 2 December 2026 shows dated hospital notices including eye-clinic and operating-room material procurement entries dated 25–26 November 2026.
- The portal explicitly warns that online information is for vendors and does not constitute an official legal notice; confirm details with the requesting unit.
- Duplicate check: the existing `gazi_hospital_purchase` key points to `https://ihale.gazi.edu.tr/Public/Index`. This candidate is a separate domain/portal endpoint; no existing registry or catalogue key for `gazi_ihsis_procurement` was found. Institution target inventory already includes Gazi; no target row is added.
- Status: catalog-only, `public_access_status=not_verified`, adapter none, disabled, not configured, no production scan.
- Validation gate: direct HTML/notice extraction, attachment-link behavior, pagination/feed continuity, and legal notice status must be checked before any adapter/configuration.

Evidence: https://ihsis.gazi.edu.tr/
