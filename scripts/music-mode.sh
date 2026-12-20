#!/usr/bin/env bash
# Apply "fast music player" settings over adb, or undo them.
# Usage: scripts/music-mode.sh apply <disabled-apps.txt>
#        scripts/music-mode.sh undo  <disabled-apps.txt>
# Only DISABLES apps (reversible). Never uninstalls system apps.
set -euo pipefail
mode="${1:?apply|undo}"; list="${2:?path to disabled-apps list}"
adb get-state >/dev/null

if [[ "$mode" == apply ]]; then
  adb shell '
  settings put global window_animation_scale 0
  settings put global transition_animation_scale 0
  settings put global animator_duration_scale 0
  settings put global adb_wifi_enabled 0
  settings put global stay_on_while_plugged_in 0
  settings put global wifi_scan_always_enabled 0
  settings put global ble_scan_always_enabled 0'
  cmd=disable-user
else
  adb shell '
  settings put global window_animation_scale 1
  settings put global transition_animation_scale 1
  settings put global animator_duration_scale 1'
  cmd=enable
fi

grep -vE '^\s*(#|$)' "$list" | while read -r p; do
  printf '%-48s ' "$p"
  adb shell -n pm "$cmd" --user 0 "$p" 2>&1 | tr -d '\r' | tail -1
done
adb shell 'echo "enabled packages: $(pm list packages -e | wc -l)"'
