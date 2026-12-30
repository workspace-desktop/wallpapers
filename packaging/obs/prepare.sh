#!/usr/bin/env bash
# Makes the source package for the openSUSE Build Service from the current commit. One
# folder holds the recipes of all systems, and each system takes the one it knows.
#
#   packaging/obs/prepare.sh VERSION OUT_DIR
#
# Needs git, zstd and dpkg-dev.
set -euo pipefail
[ $# = 2 ] || { sed -n '5p' "$0" | sed 's/^# *//' >&2; exit 2; }
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; VERSION="$1"; NAME=workspace-wallpapers
[ -z "$(git -C "$ROOT" status --porcelain)" ] || { echo 'prepare: commit the changes first' >&2; exit 1; }
OUT="$(mkdir -p "$2/$NAME" && cd "$2/$NAME" && pwd)"
[ -z "$(ls -A "$OUT")" ] || { echo "prepare: $OUT is not empty" >&2; exit 1; }
WORK="$(mktemp -d)"; trap 'rm -rf -- "$WORK"' EXIT
TOP="$NAME-v$VERSION"; ARCHIVE="$OUT/$TOP.tar.zst"
git -C "$ROOT" archive --format=tar --prefix="$TOP/" HEAD | zstd -q -10 -o "$ARCHIVE"
# rpm and dpkg sort 1~alpha before 1.
SORTED="${VERSION//-/\~}"

sed -E -e "s/^(%global upstream ).*/\1$VERSION/" -e "s/^(Version: *).*/\1$SORTED/" \
    "$ROOT/packaging/fedora/$NAME.spec" > "$OUT/$NAME.spec"
# The service reads the version before it has pacman, so it has to stand there as it is.
sed -E -e "s/^_version=.*/_version=$VERSION/" -e "s/^pkgver=.*/pkgver=${VERSION//-/}/" \
    -e "s/^source=.*/source=($TOP.tar.zst)/" -e "s/^sha256sums=.*/sha256sums=($(sha256sum "$ARCHIVE" | cut -d' ' -f1))/" \
    "$ROOT/packaging/arch/PKGBUILD" > "$OUT/PKGBUILD"

TREE="$WORK/$NAME-$SORTED"; mkdir "$TREE"
tar --zstd -C "$TREE" --strip-components=1 -xf "$ARCHIVE"
mkdir -p "$TREE/debian/source"
cp "$ROOT"/packaging/debian/* "$TREE/debian/"
echo '3.0 (native)' > "$TREE/debian/source/format"
echo README.md > "$TREE/debian/docs"
TIME="$(git -C "$ROOT" log -1 --format=%ct)"
printf '%s (%s) unstable; urgency=medium\n\n  * See https://github.com/workspace-desktop/wallpapers\n\n -- Workspace <noreply@github.com>  %s\n' \
    "$NAME" "$SORTED" "$(date -u -R -d "@$TIME")" > "$TREE/debian/changelog"
(cd "$WORK" && SOURCE_DATE_EPOCH="$TIME" dpkg-source -b "$TREE" >&2)
mv "$WORK/${NAME}_$SORTED".{dsc,tar.xz} "$OUT/"
ls "$OUT"
