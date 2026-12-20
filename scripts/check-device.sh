#!/usr/bin/env bash
# Read-only: identify a plugged-in Android phone and check LineageOS support.
# Works in normal Android (USB debugging on) or fastboot/bootloader mode.
# Never writes anything to the phone.
set -uo pipefail

codename=""

if adb devices | awk 'NR>1 && $2=="device"' | grep -q .; then
  echo "== Mode: Android (adb)"
  for p in ro.product.manufacturer ro.product.model ro.product.device \
           ro.build.version.release ro.boot.hardware.sku ro.carrier \
           ro.boot.flash.locked sys.oem_unlock_allowed; do
    printf '%-28s %s\n' "$p" "$(adb shell getprop "$p" | tr -d '\r')"
  done
  codename="$(adb shell getprop ro.product.device | tr -d '\r')"
elif fastboot devices | grep -q .; then
  echo "== Mode: fastboot (bootloader)"
  out="$(fastboot getvar all 2>&1)"
  echo "$out" | grep -iE 'product:|sku:|carrier|securestate|unlocked:|current-slot|fingerprint\[0\]|version-bootloader'
  codename="$(echo "$out" | sed -n 's/.*(bootloader) product: *//p' | head -1)"
elif adb devices | awk 'NR>1' | grep -q .; then
  echo "Phone seen by adb but not usable:"
  adb devices -l
  echo "If 'unauthorized': unlock the phone, tap Allow on the USB debugging popup."
  exit 1
else
  echo "No phone found by adb or fastboot."
  echo "macOS USB view (is the cable carrying data?):"
  ioreg -p IOUSB -l -w0 | grep -E '"USB Product Name"|"USB Vendor Name"' || true
  echo "Fix: enable USB debugging, or boot to fastboot (usually Vol Down + Power)."
  exit 1
fi

echo
if [[ -z "$codename" ]]; then
  echo "Could not read codename."; exit 1
fi
echo "== Codename: $codename"
n="$(curl -fsSL "https://download.lineageos.org/api/v2/devices/$codename/builds" 2>/dev/null \
     | python3 -c 'import json,sys
try: b=json.load(sys.stdin)
except Exception: b=[]
print(len(b)); 
if b: print(b[0]["version"], b[0]["date"])' 2>/dev/null)"
if [[ -z "$n" || "$(echo "$n" | head -1)" == "0" ]]; then
  echo "No official LineageOS builds for '$codename'. Stop here; stick to stock debloat (README, Path A)."
  exit 2
fi
echo "Official LineageOS builds found. Latest: $(echo "$n" | sed -n 2p)"
echo "READ the install guide first (model list, firmware, unlock method):"
echo "  https://wiki.lineageos.org/devices/$codename/install"
