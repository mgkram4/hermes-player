#!/usr/bin/env bash
# Download the latest official LineageOS build + helper images for a codename
# and verify every file against the SHA-256 published by LineageOS.
# Usage: scripts/fetch-lineage.sh <codename> [outdir]
# Touches only your Mac, never the phone.
set -euo pipefail

codename="${1:?usage: fetch-lineage.sh <codename> [outdir]}"
outdir="${2:-$HOME/Downloads/lineage-$codename}"
mkdir -p "$outdir"
cd "$outdir"

curl -fsSL "https://download.lineageos.org/api/v2/devices/$codename/builds" -o builds.json
python3 - <<'PY'
import json
b = json.load(open("builds.json"))
if not b:
    raise SystemExit("No official builds for this codename.")
b = b[0]
print(f"Build: LineageOS {b['version']} {b['type']} {b['date']}")
with open("SHA256SUMS", "w") as s, open("urls.txt", "w") as u:
    for f in b["files"]:
        if f["filename"].endswith(".xml"):
            continue
        s.write(f"{f['sha256']}  {f['filename']}\n")
        u.write(f"{f['filename']} {f['url']}\n")
PY

while read -r name url; do
  if [[ -f "$name" ]] && grep " $name\$" SHA256SUMS | shasum -a 256 -c --status 2>/dev/null; then
    echo "have  $name"; continue
  fi
  echo "get   $name"
  curl -fSL --progress-bar -o "$name" "$url"
done < urls.txt

echo
shasum -a 256 -c SHA256SUMS
echo
echo "All files verified in: $outdir"
echo "Not every file is needed for every phone. Follow the device's wiki install page."
