# Manual steps (the things only your hands can do)

The agent/scripts run everything on the Mac. These are the phone-side steps,
in order. Tick them off as you go.

## Before you start
- [ ] Charge the phone to 50%+.
- [ ] Back up anything you want. The phone WILL be erased.
- [ ] Have a USB data cable (some cables only charge; if the Mac sees nothing,
      swap cables).
- [ ] Mac has adb/fastboot: `brew install android-platform-tools`.

## 1. Get the phone to a usable state
- [ ] If you see "Hi there", that's the setup screen. Go through it: Wi-Fi
      yes, skip Google account, skip PIN/fingerprint/backup.
- [ ] Settings > About phone > Android version. Tell the agent the number
      (the wiki needs a specific stock version; update via
      Settings > System > System updates if it's too old).
- [ ] Remove any Google account (Settings > Accounts).

## 2. Connect it to the Mac (pick one)
- **USB debugging**: Settings > About phone > tap "Build number" 7 times >
  back > System > Developer options > USB debugging ON. Plug in, tap
  **Allow** (tick "Always allow").
  - On some phones also turn on "OEM unlocking" there.
- **Fastboot (easier if debugging won't connect)**: Power off. Hold
  **Volume Down + Power** until a text screen with an Android robot shows.
  Leave it plugged in.

## 3. Say "go" (only after the agent shows you the plan)

## 4. In Lineage Recovery (purple menu, LineageOS logo = 3 connected dots)
Touch works; otherwise volume keys move, power selects.
- [ ] Factory reset > **Format data / factory reset** > confirm. Wait.
- [ ] Back arrow (top-left) to the main menu.
- [ ] **Apply update > Apply from ADB**. Tell the agent "ready".
- [ ] Wait. The Mac shows progress, may stop near ~47%. That's fine.
- [ ] If asked "reboot to recovery to install add-ons?" > **No**.
- [ ] **Reboot system now**.

## 5. First boot
- [ ] Manufacturer logo, then an unlocked-bootloader warning, then the
      LineageOS animation. Normal. Up to 15 min. Don't unplug or press
      anything. Stuck >15 min or boot-looping = tell the agent.
- [ ] Setup: Wi-Fi only, skip everything else.
- [ ] Turn USB debugging on again (same steps as 2), plug in, tap Allow.

## 6. Music-player setup
- [ ] Log in to Spotify (the agent installs it).
- [ ] Spotify > Settings > Audio quality > Download: Very high.
- [ ] Download your playlists on Wi-Fi.
- [ ] Airplane mode on. Turn Wi-Fi on every 2-3 weeks so Spotify can check in
      (downloads stop working after 30 days offline).
- [ ] Plug in USB-C headphones. No sound = buy a USB-C-to-3.5mm dongle with
      a built-in DAC (the ~$9 Apple one works).
