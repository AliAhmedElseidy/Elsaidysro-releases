# Release History

See `releases/catalog.json`, `manifests/manifest.json`, and `checksums/SHA256SUMS.txt`.

## Uploading APKs to GitHub Releases (Owner Action)
Because no `gh` CLI or GitHub API token exists on the VPS, upload the historical and current test APKs manually (or with `gh` after `gh auth login`):

```bash
gh release create apk-v0.7.0 /var/www/jobsro-downloads/JOBSRO_ELSAIDY_TEST_v7.apk   --repo AliAhmedElseidy/Elsaidysro-releases   --title "JOBSRO_ELSAIDY_TEST_v7 (Historical)" --notes-file release-notes/v7.md --prerelease

gh release create apk-v0.8.0 /var/www/jobsro-downloads/JOBSRO_ELSAIDY_TEST_v8.apk   /var/www/godot/production/elsaidy_s6_phase16_stabilization.pck   --repo AliAhmedElseidy/Elsaidysro-releases   --title "JOBSRO_ELSAIDY_TEST_v8 + Phase 16 Stabilization PCK" --notes-file release-notes/v8.md --prerelease

gh release create apk-v0.9.0 /var/www/jobsro-downloads/JOBSRO_ELSAIDY_TEST_v9.apk   --repo AliAhmedElseidy/Elsaidysro-releases   --title "JOBSRO_ELSAIDY_TEST_v9 (PvP HUD + Cape Window)" --notes-file release-notes/v9.md --prerelease
```

After uploading, verify asset SHA-256 matches `checksums/SHA256SUMS.txt` and flip `uploaded_to_github_releases: true` in `releases/catalog.json`.

## Live CDN & Staging Pack Sync (2026-12-30)
- **APK v9 (`v0.9.0+9`, UNCHANGED):** SHA-256 `37494f046fa272c6174f21cccd81007322f6412d8b7440973c6f8e13125de64b`.
- **Live `manifest.json` (`9` packs, `717.09 MiB` `e.gz`):** SHA-256 `62fcc53405e3a2eca9fe5519a11e690494884c5985698437e6f68b6be7ce4641`.
  - `elsaidy_s6_p25_detail_fx.pck` (`8,813,860 B`, `69562624...`) / `.pck.gz` (`8,535,746 B`, `f99bf71e...`)
  - `elsaidy_s6_p25_arenas.pck` (`32,887,748 B`, `8817b870...`) / `.pck.gz` (`24,750,945 B`, `fc7c82f2...`)
- **Staging Batch D (NOT live yet):** `elsaidy_s6_p25_hd_icons.pck` (`11,164,452 B`, `f99c204cef6f792fddd0f6e406a06d37359e2ba897ac24c7abec0c41c73b00b4`) / `.pck.gz` (`10,553,242 B`, `afb6f353f83d683c475168a682c8a70d9a6740bf4bbdaa4de89d7f45f92a880d`).

## Final Live CDN Baseline (2026-12-30 — 10 Packs)
- **Live `manifest.json` (`10` packs, `1,040.74 MiB` raw / `727.16 MiB` `e.gz`):** SHA-256 **`5a2a6e7f7104c3057d71318ebd20778a7a5be4ae33f89139f46e756702bcb031`**.
- **Batch D deployed LIVE:** `elsaidy_s6_p25_hd_icons.pck` (`11,164,452 B`, `f99c204cef6f792fddd0f6e406a06d37359e2ba897ac24c7abec0c41c73b00b4`) / `.pck.gz` (`10,553,242 B`, `afb6f353f83d683c475168a682c8a70d9a6740bf4bbdaa4de89d7f45f92a880d`).

## Server Arena / CTF Fix Sync (2026-12-30)
- **APK v9 (`v0.9.0+9`, UNCHANGED):** SHA-256 `37494f046fa272c6174f21cccd81007322f6412d8b7440973c6f8e13125de64b` (no new release artifact needed).
- **Live `manifest.json` (UNCHANGED, `10` packs):** SHA-256 `5a2a6e7f7104c3057d71318ebd20778a7a5be4ae33f89139f46e756702bcb031`.
- **Live backend:** `sistem_arena.js` UTC scheduler + APK v9 Events/CTF/Survival/Sook contract fix deployed (`PID 155919`, `ALL_AUTOMATED_PASS` `11/11`). Physical `SM-A165F` test: `NOT TESTED`.

## Master Audit P0/P1 & Job Engine Sync (2026-12-30)
- **APK v9 (`v0.9.0+9`, UNCHANGED):** SHA-256 `37494f046fa272c6174f21cccd81007322f6412d8b7440973c6f8e13125de64b` (no rebuild required).
- **Live `manifest.json` (`10` packs, UNCHANGED):** SHA-256 `5a2a6e7f7104c3057d71318ebd20778a7a5be4ae33f89139f46e756702bcb031` (external `HTTP/2 200` + `Range 206` verified).
- **Live backend (`PID 213345`):** P0/P1 hardening + clean-room `sistem_job.js` (`WebCharJob`), `13/13` `ALL_AUTOMATED_PASS`, live `400 KiB` -> `1009` probe PASS, `error_log = 0 B`. Physical `SM-A165F` test: **`NOT TESTED`**.

- **v10 (`0.10.0`, `versionCode=10`, 2026-12-30 UTC — `Latest`):** `JOBSRO_ELSAIDY_TEST_v10.apk` (`35,667,616 B`, SHA-256 `c63520c7d40748c24f43e89c1c4e4fdaabbdf5d68290c9156445a89e9003a85b`, same cert `4950f922...`). Phase 32 Open-World PK & Karma client integration, bilingual EN/AR UI, `PK_PURPLE` `#FF58FE`. `v9` preserved as `Previous`.

- **v11 (`0.11.0`, `versionCode=11`, 2026-12-31 UTC — `Latest`):** `JOBSRO_ELSAIDY_TEST_v11.apk` (`35,671,881 B`, SHA-256 `364bc3609ecf63acf6ebdeb7b960551e85fe51c73fe2a8c4e142adf36f783b89`, same cert `4950f922...`). Phase 33 Login Roc continuity, `+plus`/Devil Spirit char preview, and `return_confirm.gd` Return Buff confirmation dialog. `v10` & `v9` preserved as `Previous`.
