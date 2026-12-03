# Static inspection report — CapCut v20.4.0 APK

## Input identity
- File: `Capcut-v20.4.0.apk`
- Size: 330,630,280 bytes (about 315.24 MiB)
- SHA-256: `ad3ec2f61ffd0dc29c519a3d49c53119494765411ecf7a6e3684bb25fc5d2445`
- ZIP entries: 27,270
- DEX files: `classes.dex` through `classes40.dex` (41 DEX files)

## Confirmed findings
The archive contains `assets/bhadva.json` with these fields:
- `title`: `UPDATE REQUIRED`
- `description`: says the app has expired and asks the user to download the latest version
- `expire_date`: `2026-09-30`
- `join_url`: `https://t.me/Badshahmodz`
- `join_btn_text`: `UPDATE`
- `exit_btn_text`: `EXIT`
- `logo_file_name`: `channel_logo.jpg`

The DEX files contain repeated references to the `com/badshah` namespace and strings including `ModController`, `ModDialogProvider`, `fetchConfig`, and in `classes36.dex`, `fetchDomainFromGithub`. These references are consistent with a bundled third-party modification component, but static string matches alone do not prove the exact runtime call path.

Other Telegram-related URLs were also found in DEX data, including `https://t.me/best_video_editings` in `classes40.dex`. This may be separate from the forced startup/update dialog and needs contextual review.

## Assessment
The JSON configuration directly explains the displayed update/expiry message and supplies a Telegram channel URL. The APK also contains code identifiers associated with the mod component. This strongly indicates the Telegram prompt belongs to the third-party modified build rather than the normal CapCut app.

## Limits
- This was read-only archive/string inspection.
- The APK was not executed.
- The Android binary manifest was not decoded into readable XML.
- No signature verification, malware verdict, or full control-flow analysis was performed.
- No APK changes, re-signing, or rebuild were performed.

## Recommended safe action
Do not enter credentials or download additional APKs from the forced Telegram flow. Prefer uninstalling this modified package and installing CapCut from a trusted official distribution channel. This repository does not provide a patch to bypass the third-party mod's expiry, authorization, or update gate.


## Additional archive checks (follow-up)
- ZIP integrity test: passed (no corrupt entry reported).
- SHA-256 independently recorded: `ad3ec2f61ffd0dc29c519a3d49c53119494765411ecf7a6e3684bb25fc5d2445`.
- Archive size: 330,630,280 bytes; 27,270 entries; 41 DEX files.
- Telegram URL strings found in the scanned DEX/assets: three occurrences across two unique channel URLs:
  - `assets/bhadva.json` → `https://t.me/Badshahmodz`
  - `assets/fontawesome.ttf` → `https://t.me/badshahmodz`
  - `classes40.dex` → `https://t.me/best_video_editings`
- `assets/bhadva.json` is valid JSON and is the only filename in the archive containing `bhadva` or `channel_logo`.
- APK signing-related files are present under `META-INF/` (including `ANDROID.RSA`, `ANDROID.SF`, and `MANIFEST.MF`). Their presence alone does not establish signer identity or that the signature is valid.

## Follow-up limitations
The environment does not currently have apktool, JADX, or baksmali installed, and no Android DEX disassembler library is available. Therefore the actual method bodies and call graph for `ModController` / `ModDialogProvider` have not yet been decompiled. The string and archive findings above are confirmed; exact runtime control flow remains unverified.
