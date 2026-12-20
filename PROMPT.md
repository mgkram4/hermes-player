# Agent prompt

Paste this into Hermes, Claude Code, or any agent with a terminal, on a Mac
(or Linux box) with the phone plugged in. Fill in the brackets. Anyone can
use it: it starts by cloning this repo.

---

I want to turn my old Android phone into a stripped-down offline Spotify
player with the Hermes theme. Phone: [brand/model if known].

Clone https://github.com/mgkram4/android-music-player (or use my local copy
if it already exists) and read README.md, MANUAL-STEPS.md and every file in
devices/ before doing anything. Make sure `adb` and `fastboot` are installed
(`brew install android-platform-tools` on a Mac).

Rules:
- Run `scripts/check-device.sh` first. It's read-only. If it says no
  official LineageOS build, stop and walk me through Path A (stock debloat)
  instead.
- Use ONLY the official LineageOS wiki install page for this codename for
  flashing commands. Confirm my exact model number is listed and the required
  stock firmware version matches before anything else. Quote the unlock
  method to me.
- Download with `scripts/fetch-lineage.sh <codename>` and show me the
  checksum results.
- Before ANY command that writes to the phone (unlock, flash, format,
  sideload), show me the full plan + what gets erased + risks and wait for my
  explicit "go". One "go" covers the plan you showed, not new steps.
- Run the fastboot/adb commands yourself. Tell me exactly what to tap on the
  phone when a step needs my hands (MANUAL-STEPS.md has the phone-side
  steps). Check `adb devices` / `fastboot devices` yourself instead of asking
  me.
- Stop on any failed command and explain; don't improvise workarounds.
- After first boot: install Aurora Store (from F-Droid, checksum-verified) +
  Spotify, run `scripts/music-mode.sh apply` with a disabled-apps list for
  this phone, allow Spotify in the background. Disable apps, never uninstall
  system apps.
- Hermes theme: generate the wallpaper at the phone's exact resolution
  (`adb shell wm size`) with `scripts/hermes-wallpaper-godly.py`, set it on
  home + lock, then apply the accent color, gesture nav, device name and
  status-bar cleanup from devices/ellis-moto-g-pure.md. Verify each with a
  screenshot (`adb exec-out screencap -p`).
- At the end, add `devices/<codename>-<name>.md` with the exact commands,
  build used, and gotchas, update README if anything was wrong, and commit
  locally. Don't push without asking me.
