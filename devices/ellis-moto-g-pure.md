# Moto G Pure (ellis) — done Dec 20 2026

Phone: Motorola moto g pure, model XT2163DL (Tracfone), serial ends ...LVT.
Stock before: Android 12, build S3RHS32.20-42-13-3-12-4, bootloader oem_locked.
Installed: LineageOS 24.0 nightly 20261218 (Android 17), no Google apps.

Official guide: https://wiki.lineageos.org/devices/ellis/install

## Gotchas we hit

- Phone showed "Hi there" = setup screen after a reset. Developer options
  don't exist until setup is finished.
- USB debugging toggled on but adb still saw nothing (Mac only saw a single
  MTP-style USB interface). Skipped it: fastboot mode needs no debugging.
  Power off, hold Vol Down + Power.
- Tracfone (carrier) model still works: ellis is unlocked by flashing a
  patched `lk.img` from LineageOS, NOT a Motorola unlock code. Don't request
  one.
- After the lk flash, `fastboot getvar securestate` -> `flashing_unlocked`.
- `fastboot reboot recovery` went straight into Lineage Recovery (no need to
  pick it in the bootloader menu).
- Sideload progress stopped at ~47% then `Total xfer: 1.00x` = success
  (expected per the wiki).
- First boot shows the Motorola logo + an unlocked-bootloader warning, then
  the Lineage animation. Normal. Up to ~15 min.

## Exact commands (phone in fastboot, files from fetch-lineage.sh)

```
fastboot flash lk_a lk.img
fastboot flash lk_b lk.img
fastboot reboot bootloader
fastboot getvar securestate          # expect flashing_unlocked

fastboot flash dtbo dtbo.img
fastboot flash vbmeta vbmeta.img
fastboot reboot bootloader
fastboot flash boot boot.img          # Lineage Recovery lives in boot
fastboot reboot recovery

# On phone: Factory reset > Format data/factory reset > back
#           Apply update > Apply from ADB
adb -d sideload lineage-24.0-*-ellis-signed.zip
# On phone: add-ons prompt -> No; Reboot system now
```
