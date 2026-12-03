# CapCut APK — Static Inspection Workspace

This repository is a **static-analysis workspace**, not a patched or rebuilt APK.

## Current status
- Repository initialized.
- No APK binary is stored here.
- No APK has been modified, signed, or rebuilt.
- `tools/scan_apk.py` extracts URL and configuration indicators for manual review.

## Scope and authorization
Only inspect APKs you own or are explicitly authorized to assess. This project does not bypass licensing, subscriptions, server-side access controls, or a third-party developer's update/authorization gate. If a modified APK forces an external Telegram login/update flow, the safest option is to stop using that build and obtain a clean, trusted release.

## Run the scanner
Requires Python 3.9+:

```bash
python3 tools/scan_apk.py /path/to/app.apk --output report.txt
```

The read-only scanner checks DEX files and common text assets for URL-like strings, Telegram links, and update/configuration indicators. These are leads for review, not proof of malicious behavior.

## Next step
Attach the exact APK you are authorized to inspect in the ChatGPT conversation. Do not publish the APK binary in this repository. The report can then be compared with the actual package contents.
