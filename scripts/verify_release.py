#!/usr/bin/env python3
"""Verify manifest.json, catalog.json, and SHA256SUMS.txt consistency."""
import json, re, sys
from pathlib import Path

hex64 = re.compile(r"^[0-9a-f]{64}$")
m = json.loads(Path("manifests/manifest.json").read_text(encoding="utf-8"))
c = json.loads(Path("releases/catalog.json").read_text(encoding="utf-8"))
sums = {}
for line in Path("checksums/SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    parts = line.strip().split()
    if len(parts) == 2:
        sums[parts[1]] = parts[0]

assert hex64.match(c["manifest_sha256"]), "Invalid manifest_sha256"
assert sums.get("manifest.json") == c["manifest_sha256"], "manifest.json hash mismatch"

all_pcks = [m["shell6"]["base"]] + m["shell5"]["packs"]
seen = set()
total = 0
for p in all_pcks:
    fn = p["file"]
    assert fn not in seen, f"Duplicate PCK: {fn}"
    seen.add(fn)
    assert hex64.match(p["sha256"]), f"Bad hash for {fn}"
    assert sums.get(fn) == p["sha256"], f"SHA256SUMS mismatch for {fn}"
    total += int(p["size"])

assert total == int(m["meta"]["totalBytes"]), f"totalBytes mismatch: {total} != {m['meta']['totalBytes']}"
for a in c["artifacts"]:
    assert hex64.match(a["sha256"]), f"Bad catalog hash: {a['name']}"
    assert sums.get(a["name"]) == a["sha256"], f"Catalog/SUMS mismatch: {a['name']}"

print(f"RELEASE_VERIFY_PASS pcks={len(all_pcks)} totalBytes={total} catalogArtifacts={len(c['artifacts'])}")
