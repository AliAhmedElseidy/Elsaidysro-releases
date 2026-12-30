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
