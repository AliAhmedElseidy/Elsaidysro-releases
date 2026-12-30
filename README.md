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
