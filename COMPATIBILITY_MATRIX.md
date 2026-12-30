# Compatibility Matrix

| Release | Server Baseline | Android APK | `PROTO` | Min Shell | PCK Manifest SHA-256 | Android Payload | Device Status | Rollback |
|---|---|---|---|---:|---|---:|---|---|
| **Phase 16 Baseline** (`2026-12-30`) | `Elsaidysro-server` PID `2510009` | `JOBSRO_ELSAIDY_TEST_v8.apk` (`0.8.0+8`) | `10` | `6` | `066f5e453c8dc7d757d1c5491eafe3669a86cfe164304877238ad678f21c5ef2` | `1,074,042,791 B` (`1,024.29 MiB`) | `PENDING SM-A165F` | `v7.apk` + prior `manifest.json` |
| **Phase 13 / v8** (`2026-12-29`) | Pre-Phase 16 `sro-mobile` | `JOBSRO_ELSAIDY_TEST_v8.apk` (`0.8.0+8`) | `10` | `6` | `26969d40a30761241c71dc81b3ddc4ad18ee0602510403a30b36fec22c94c4db` | `1,074,022,179 B` (`1,024.27 MiB`) | Partial (`SM-A165F` PCK OK) | `v7.apk` |
| **Phase 8 / v7** (`2026-12-29`) | Pre-Phase 10 `sro-mobile` | `JOBSRO_ELSAIDY_TEST_v7.apk` (`0.7.0+7`) | `10` | `6` | Prior manifest | `~1,024 MiB` | Historical (`inGameCrash` pause bug) | N/A |
