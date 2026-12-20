# Hermes Player

Turn an old Android into an offline Spotify player with LineageOS + a Hermes
theme. A stripped-down device that only plays downloaded Spotify music
(USB-C headphones or Bluetooth), fast, with the Hermes look.

Hand it to an agent: paste `PROMPT.md`. Phone-side steps: `MANUAL-STEPS.md`.

First done on a Moto G Pure, Dec 20 2026: see `devices/ellis-moto-g-pure.md`.

## Why Android at all?

Spotify downloads are DRM-locked to the Spotify app (Premium required, must go
online at least every 30 days). So the device must run Android. "Removing
Android" means replacing the phone's bloated stock Android with a minimal one
(LineageOS), not removing it entirely.

## Pick a path

- **Path A: stock debloat (safe, ~20 min).** Factory reset, skip Google
  account where possible, install Spotify, disable unused apps, airplane mode.
  Use this if the phone has no official LineageOS build or can't be unlocked.
- **Path B: LineageOS, no Google apps (this repo).** Cleaner, faster, better
  battery. Wipes the phone. Small brick risk. Bootloader must be unlockable.

## Path B steps

Requirements on the Mac: `brew install android-platform-tools` (adb + fastboot),
a USB **data** cable.

1. **Charge** the phone to 50%+ and back up anything on it (everything is wiped).
2. **Finish phone setup** if you see "Hi there". Skip accounts. Remove any
   Google account (avoids Factory Reset Protection).
3. **Identify the phone** (read-only):
   - Either enable USB debugging (Settings > About > tap Build number 7x;
     System > Developer options > USB debugging; tap Allow on popup),
   - or power off and boot to fastboot (usually Vol Down + Power).
   - Run `scripts/check-device.sh`. It prints model/codename/lock state and
     whether LineageOS officially supports it.
4. **Read the device's official wiki install page** (the script prints the
   URL). Check: exact model number is listed, required stock firmware version
   (update stock OS first if needed), and the unlock method. Unlock methods
   differ per phone (OEM code, `fastboot flashing unlock`, patched bootloader…).
   Follow the wiki, not this README, for flashing commands.
5. **Download + verify files**: `scripts/fetch-lineage.sh <codename>`.
   Every file is checked against LineageOS' published SHA-256.
6. **Flash** per the wiki: unlock bootloader → extra partitions (if listed) →
   Lineage Recovery → in recovery Format data → Apply update > Apply from ADB →
   `adb -d sideload lineage-*.zip` → add-ons prompt: **No** → Reboot.
   Stop at any failure.
7. **First boot**: manufacturer logo + unlocked-bootloader warning, then the
   Lineage animation. Up to ~15 min. Normal.
8. **Set up as music player** (see below).

## Music-player setup (after first boot)

Exact commands for the Moto G Pure are in `devices/ellis-moto-g-pure.md`.

- Setup wizard: Wi-Fi only, skip everything else. Re-enable USB debugging
  and set the USB mode to "File transfer".
- Install Aurora Store (Play Store client, anonymous login) from F-Droid with
  `adb install`, then Spotify through it.
- `scripts/music-mode.sh apply devices/<codename>-disabled-apps.txt`:
  animations off, unneeded apps disabled (reversible with `undo`), wireless
  debugging + background scans off.
- Let Spotify run in the background:
  `adb shell dumpsys deviceidle whitelist +com.spotify.music` and
  `adb shell cmd appops set com.spotify.music RUN_ANY_IN_BACKGROUND allow`.
- Spotify: Settings > Audio quality > Download = Very high; download playlists.
- Airplane mode most of the time; Wi-Fi every ~2-3 weeks (30-day check-in).
- Optional: Screen/App pinning to lock to Spotify.
- USB-C headphones: if no sound, use a USB-C dongle with a DAC.

## Known trade-offs

- Boot warning screen on every boot (unlocked bootloader). Harmless.
- Banking / Play Integrity apps may refuse to run. Spotify is fine.
- Don't relock the bootloader on a custom ROM (can brick).
- Back to stock = manufacturer firmware tools (per-device, a hassle).

## Hermes theme (optional)

- `uv run scripts/hermes-wallpaper-godly.py 720x1600 blue out.png`: engraved
  Hermes art in the hermesagent.com style (art is Nous Research's, downloaded
  at run time and not stored in this repo). `scripts/hermes-wallpaper.py` is
  an original black-and-gold alternative.
- Accent color, gesture nav, device name, status bar: see the device log.

## Repo layout

- `scripts/check-device.sh`: read-only phone identification + support check
- `scripts/fetch-lineage.sh`: download + SHA-256 verify latest official build
- `devices/<codename>-<name>.md`: exact log per phone (commands, gotchas)
