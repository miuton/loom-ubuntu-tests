#!/usr/bin/env bash
set -euo pipefail
umask 077
ulimit -c 0

if [[ $# != 1 || ! -f "$1" || ! -x "$1" ]]; then
    echo "Usage: bash scripts/check-wheel.sh PATH_TO_DEBUG_TELEGRAM_HOST" >&2
    exit 2
fi
program="$(realpath -- "$1")"
output="$(mktemp -d -- "${TMPDIR:-/tmp}/loom-wheel.XXXXXXXX")"
printf 'Private test directory: %s\n' "$output"
mkdir "$output"/{config,data,home,media,root,cache}
export HOME="$output/home" XDG_CONFIG_HOME="$output/config"
export XDG_DATA_HOME="$output/data" XDG_CACHE_HOME="$output/cache"
unset TELEGRAM_API_ID TELEGRAM_API_HASH WAYLAND_DISPLAY
args=(--root "$output/root" --sample "$output/media" --size 900x640 --scale 1
      --wait 3 --click 118,123 --wait 3)
for ((i=0; i<120; i++)); do
    args+=(--scroll 608,325,0,40 --scroll 608,325,0,-40)
done

timeout 100s "$program" "${args[@]}" --wait 2 --shot "$output/after.png" \
    --tree "$output/after.json" >"$output/run.log" 2>&1 || {
    status=$?
    printf 'FAIL: TelegramHost or timeout exited with status %s. Inspect run.log locally.\n' "$status" >&2
    exit "$status"
}
python3 - "$output" <<'PY'
import json
import sys
from pathlib import Path

folder = Path(sys.argv[1])
if "offline account" not in (folder / "run.log").read_text(errors="replace"):
    sys.exit("INCONCLUSIVE: offline sample startup was not confirmed")
if not (folder / "after.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
    sys.exit("INCONCLUSIVE: no PNG screenshot")
nodes = json.loads((folder / "after.json").read_text())
texts = [n.get("text") for n in nodes]
if not any(n.get("id") == "title|title" and n.get("text") == "Lab Channel" for n in nodes):
    sys.exit("INCONCLUSIVE: sample channel header not found. Check fixture and click position.")
if "The rig is calibrated, results tomorrow" not in texts or "Results are in: every sample passed" not in texts:
    sys.exit("INCONCLUSIVE: expected sample messages missing from the final tree")
print("PASS: Lab Channel and both sample messages present after 240 scroll commands")
PY
