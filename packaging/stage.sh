#!/usr/bin/env bash
# Lays out the package under a folder. Every recipe calls it, so they all ship the same files.
#
#   packaging/stage.sh DESTDIR [PREFIX]
set -euo pipefail
[ $# -ge 1 ] || { sed -n '4p' "$0" | sed 's/^# *//' >&2; exit 2; }
HERE="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$1${2-/usr}/share/workspace/wallpapers/workspace"
install -d "$OUT"
install -m644 "$HERE"/photos/*.jpg "$HERE/photos/wallpapers.json" "$OUT/"
