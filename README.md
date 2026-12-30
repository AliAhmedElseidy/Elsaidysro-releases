# ELSAIDY SRO — Releases and Artifacts

Central release ledger for Android APKs, PCK resource packs, manifests, checksums, compatibility and release notes.

## Storage policy
- APKs and small patch files: GitHub Releases.
- Large immutable PCK packs: object storage/CDN; do not put multi-hundred-MiB assets in normal Git history or Git LFS without a verified quota/cost decision.
- This repository stores release metadata, SHA-256 hashes, sizes, compatibility and stable artifact URLs.

## Release discipline
Every release must identify:
- client version and APK SHA-256;
- manifest version and required PCK names/hashes;
- minimum shell/client compatibility;
- backend version/protocol compatibility;
- test status and known limitations;
- rollback target.

## Import status
Release metadata is being bootstrapped. Binary APK/PCK files have not yet been uploaded to GitHub Releases or object storage.

## Release Ledger Baseline (2026-12-30)
- Exact live `manifests/manifest.json` (`sha256: 066f5e453c8dc7d757d1c5491eafe3669a86cfe164304877238ad678f21c5ef2`) imported.
- Complete `checksums/SHA256SUMS.txt` covers `v7.apk`, `v8.apk`, all `7` immutable PCKs (`990.30 MiB`), and `manifest.json`.
- See `COMPATIBILITY_MATRIX.md`, `RELEASE_HISTORY.md`, `releases/catalog.json`, and `release-notes/`.
- Binary APK upload to GitHub Releases requires owner `gh` CLI authentication (`RELEASE_HISTORY.md`).
