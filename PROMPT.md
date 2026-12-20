# Agent prompt

Paste this into Hermes / Claude Code (or any agent with a terminal on the Mac)
with the phone plugged in. Fill in the brackets.

---

I want to turn my old Android phone into a stripped-down offline Spotify
player. Use the repo at ~/side-work/projects/android-music-player (read
README.md and every file in devices/ first). Phone: [brand/model if known].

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
  phone when a step needs my hands (I'll follow MANUAL-STEPS.md). Check
  `adb devices` / `fastboot devices` yourself instead of asking me.
- Stop on any failed command and explain; don't improvise workarounds.
- After first boot: install Aurora Store + Spotify, apply the music-player
  setup in README.md, disable unneeded apps WITHOUT uninstalling system apps.
- At the end, add `devices/<codename>-<name>.md` with the exact commands,
  build used, and gotchas, update README if anything was wrong, and commit
  locally (don't push without asking).
