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

## Music-player setup (done)

- Aurora Store 4.8.4 from F-Droid (SHA-256 checked against F-Droid index-v2),
  `adb install`; Spotify installed through Aurora (anonymous login).
- `scripts/music-mode.sh apply devices/ellis-disabled-apps.txt`
  (animations 0, 21 apps disabled, wireless debugging off, scans off).
  Note: it had wireless debugging ON from tapping "allow connections" in
  dev options. music-mode turns it off.
- Spotify allowed in background:
  `dumpsys deviceidle whitelist +com.spotify.music` and
  `cmd appops set com.spotify.music RUN_ANY_IN_BACKGROUND allow`.

## Hermes skin

- Accent: `settings put secure theme_customization_overlay_packages
  '{"android.theme.customization.system_palette":"E8AA42","android.theme.customization.theme_style":"TONAL_SPOT","android.theme.customization.color_source":"preset"}'`
  Dark + Lineage black theme were already on.
- Wallpaper: `uv run scripts/hermes-wallpaper.py 720x1600 out.png`, push to
  /sdcard/Pictures, media-scan. No shell command sets wallpapers, and the
  picker needs the Gallery (Glimpse) which music-mode disables. Worked:
  `pm enable org.lineageos.glimpse`, then
  `am start -n org.lineageos.glimpse/.SetWallpaperActivity -a android.intent.action.ATTACH_DATA -d content://media/external/images/media/<id> -t image/png --grant-read-uri-permission`
  (get <id> with `content query --uri content://media/external/images/media --projection _id:_display_name`),
  tap Set wallpaper > Home and lock screen, then disable Glimpse again.
  Gold accent stayed after setting the wallpaper.

## Hermes skin v2 ("godly", hermesagent.com style)

- `uv run scripts/hermes-wallpaper-godly.py 720x1600 blue|black out.png`
  Uses the engraved multi-armed Hermes hero art from hermesagent.com (Nous
  Research's art: downloaded at run time, personal use, gitignored).
- Set the blue one on home + lock (same Glimpse trick as above); accent
  palette 2B2BF0 (comes out as a soft periwinkle with TONAL_SPOT).
- Screen must be awake/unlocked before launching SetWallpaperActivity,
  otherwise it opens behind the lock screen and vanishes.

## Whole-phone theme pass

- Wallpaper v2: figure centered at 40% height, wordmark at 66.5% (clears
  the lock-screen charging text), round feathered mask (no square backdrop).
- Gesture navigation (pill instead of 3 buttons):
  `cmd overlay enable-exclusive --category com.android.internal.systemui.navbar.gestural`
- Device + Bluetooth name "Hermes": `settings put global device_name Hermes`,
  `cmd bluetooth_manager set-name Hermes`
- Status bar declutter: `settings put secure icon_blacklist rotate,headset,volume,vibrate,alarm_clock,ime,nfc,hotspot,cast`
- Doesn't work from adb: themed icons (launcher grid_control provider is
  signature-protected), lock screen owner text (no longer shown on A17).
- Boot animation needs root + remount of /system (userdebug build allows
  `adb root`), not done.

## Play-only mode (speed pass)

- Phone was 100% full from Lossless downloads (21.7 GB). Fix: Spotify
  download quality = Very high, Settings > Storage > Remove all downloads,
  re-download on Wi-Fi (1,300+ songs = 6.3 GB). The in-place "update existing
  downloads" swap stalls on a full phone.
- `cmd package compile -m speed -f` for com.spotify.music, launcher3, systemui.
- Aurora Store disabled (re-enable to update Spotify).
- Lower render resolution: `wm size 576x1280; wm density 224`
  (undo: `wm size reset; wm density reset`).
- `device_config put activity_manager max_cached_processes 8`,
  spell checker off, extra apps in `ellis-play-only-extra.txt` disabled.
- Battery saver auto-on at any level: `settings put global low_power_trigger_level 100`.
- Spotify: Autoplay, Canvas, music/other videos, Connect control and
  devices-on-other-networks off. Offline mode is greyed out while the phone
  is remote-controlling another Spotify device; toggle it when playing locally.
- Measured (am start -W, cold, 3 runs): Spotify open ~1.86 s before the
  play-only pass, ~1.87 s after; no change. Free RAM 0.90 -> 1.00 GB. The real
  win was storage (100% full -> 15.7 GB free), not launch time.
- Spotify Offline mode turned on (works once playback is local to the phone).
- Wallpaper & style > Icons = Minimal (themed icons). The launcher only themes
  home-screen icons; the app drawer stays full color, and this home screen
  has no icons, so there's no visible change.
- No SIM, so the empty signal bars were hidden: added
  `mobile,call_strength,ims_volte,volte,vowifi` to `settings secure icon_blacklist`
  (undo: remove those entries).
