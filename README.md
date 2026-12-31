# ELSAIDY SRO — Releases and Artifacts

Central release ledger for Android APKs, PCK resource packs, manifests, checksums, compatibility, and release notes.

## Storage Policy
- **APKs and small patch files:** GitHub Releases (uploaded by owner via `gh` CLI or web UI).
- **Large immutable PCKs (`990.30 MiB`):** External CDN / object storage (Cloudflare R2 planned in `M3`); **never** committed to Git history.
- **Joymax PK2 archives & secrets:** Strictly forbidden (see `.gitignore`).

## Release Ledger Baseline (2026-12-30 — Phase 23)
- Live `manifests/manifest.json` (`sha256: 066f5e453c8dc7d757d1c5491eafe3669a86cfe164304877238ad678f21c5ef2`, `7` PCKs, `1,038,424,880 B` ≈ `990.30 MiB`).
- Complete `checksums/SHA256SUMS.txt` covers `v7.apk`, `v8.apk`, **`v9.apk`**, all `7` immutable PCKs, and `manifest.json`.
- Staging-only `Elsaidy-JOBSRO-Parity-Test.apk` is recorded as **unpublished** in `release-notes/v9.md` and `COMPATIBILITY_MATRIX.md`.
- See `COMPATIBILITY_MATRIX.md`, `RELEASE_HISTORY.md`, `releases/catalog.json`, and `release-notes/`.
- Full Phase 23 reports & roadmap live in `AliAhmedElseidy/Elsaidysro-server` (`docs/reports/PHASE23_UNIFIED_ASSET_ARCHITECTURE/`).

## Automatic Android APK Publishing
- Live Download Page: https://hag.elsaidy.org/download
- Live Latest APK: https://hag.elsaidy.org/downloads/latest.apk
- Live Metadata JSON: https://hag.elsaidy.org/downloads/releases.json
- Full CI/CD, Rollback & Secrets Guide: [APK_AUTO_PUBLISH_GUIDE.md](APK_AUTO_PUBLISH_GUIDE.md)

## Master Documentation
- **Repository Responsibility:** Release metadata, SHA-256 checksums, release notes, CI/CD guide, and live `website-releases.json` mirror.
- **Central Master Index:** [PROJECT_MASTER_INDEX.md](https://github.com/AliAhmedElseidy/Elsaidysro-server/blob/main/docs/PROJECT_MASTER_INDEX.md)
