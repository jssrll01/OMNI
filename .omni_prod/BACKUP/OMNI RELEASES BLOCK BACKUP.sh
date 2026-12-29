#!/bin/sh
set -e

REPO="/data/user/0/com.foxdebug.acodefree/files/public/OMNI"
S="$(printf '%s' "$1" | tr '[:lower:]' '[:upper:]')"
M="$(printf '%s' "$2" | tr '[:lower:]' '[:upper:]')"

if [ -z "$S" ] || [ -z "$M" ]; then
  echo "[RELEASE STOP] Usage: sh ~/omni_release.sh <ULTRA|MAX> <MODEL>"
  exit 1
fi

QD="$REPO/OMNI QUICK DOWNLOAD/OMNI $S MODELS DOWNLOAD"
ZIP="$(ls -1 "$QD"/OMNI_"$S"_"$M"_V*.zip 2>/dev/null | sort | tail -n 1)"

if [ -z "$ZIP" ] || [ ! -f "$ZIP" ]; then
  echo "[RELEASE STOP] No zip found for $S $M in $QD"
  exit 1
fi

NAME="$(basename "$ZIP" .zip)"
VER="$(printf '%s' "$NAME" | sed -n 's/.*_\(V[0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)$/\1/p')"
if [ -z "$VER" ]; then
  echo "[RELEASE STOP] Could not read version from filename: $NAME.zip"
  exit 1
fi

VER_LOW="$(printf '%s' "$VER" | tr '[:upper:]' '[:lower:]')"
S_LOW="$(printf '%s' "$S" | tr '[:upper:]' '[:lower:]')"
M_LOW="$(printf '%s' "$M" | tr '[:upper:]' '[:lower:]')"

TAG="${S_LOW}-${M_LOW}-${VER_LOW}"
TITLE="OMNI ${S} — ${M} (${VER})"
NOTES="## ${TITLE}

- **Asset:** \`$(basename "$ZIP")\`
- **Suite:** OMNI ${S}
- **Model:** ${M}
- **Version:** ${VER}

Governed by the included \`LICENSE\` file."

cd "$REPO"

# If this tag already exists on GitHub, replace only the asset & update title/notes
if gh release view "$TAG" >/dev/null 2>&1; then
  echo "[RELEASE] Updating existing release: $TAG"
  gh release upload "$TAG" "$ZIP" --clobber
  gh release edit "$TAG" --title "$TITLE" --notes "$NOTES" --latest=false
else
  echo "[RELEASE] Creating new release: $TAG"
  gh release create "$TAG" "$ZIP" \
    --target main \
    --title "$TITLE" \
    --notes "$NOTES" \
    --latest=false
fi

echo "[RELEASE OK] $TITLE | Kept local zip: $(basename "$ZIP")"
