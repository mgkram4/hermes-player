# Android → offline Spotify music player

Turn an old Android phone into a stripped-down device that only plays
downloaded Spotify music (USB-C headphones or Bluetooth).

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

TODO: fill in once completed on the Moto G Pure: Aurora Store → Spotify,
disable extra apps, download quality, airplane-mode routine.

Plan:
- Setup wizard: Wi-Fi only, skip everything else.
- Install Aurora Store (Play Store client, anonymous login), then Spotify.
- Spotify: Settings > Audio quality > Download = Very high; download playlists.
- Airplane mode most of the time; Wi-Fi every ~2-3 weeks (30-day check-in).
- Optional: Screen/App pinning to lock to Spotify.
- USB-C headphones: if no sound, use a USB-C dongle with a DAC.

## Known trade-offs

- Boot warning screen on every boot (unlocked bootloader). Harmless.
- Banking / Play Integrity apps may refuse to run. Spotify is fine.
- Don't relock the bootloader on a custom ROM (can brick).
- Back to stock = manufacturer firmware tools (per-device, a hassle).

## Repo layout

- `scripts/check-device.sh`: read-only phone identification + support check
- `scripts/fetch-lineage.sh`: download + SHA-256 verify latest official build
- `devices/<codename>-<name>.md`: exact log per phone (commands, gotchas)
