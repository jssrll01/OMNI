#!/bin/sh
set -u
REPO="${1:-/data/user/0/com.foxdebug.acodefree/files/public/OMNI}"
SCOPE_PATH="${2:-}"
BR="$(git -C "$REPO" rev-parse --abbrev-ref HEAD 2>/dev/null || echo main)"

try_push() {
  git -C "$REPO" push -u origin "$BR" 2>&1
}

echo "[PUSH] Attempt 0 (normal) -> origin/$BR"
if OUT=$(try_push); then echo "[PUSH OK]"; exit 0; fi

i=1
while [ "$i" -le 3 ]; do
  echo "[PUSH] Retry loop $i/3..."
  sleep 3
  if OUT=$(try_push); then echo "[PUSH OK on retry $i]"; exit 0; fi
  i=$((i + 1))
done

echo "[PUSH] Falling back to slow-internet HTTP/1.1 push..."
if OUT=$(git -C "$REPO" -c http.version=HTTP/1.1 -c http.postBuffer=524288000 -c http.lowSpeedLimit=0 -c http.lowSpeedTime=999999 push -u origin "$BR" 2>&1); then
  echo "[PUSH OK on slow-internet mode]"
  exit 0
fi

echo "[PUSH] Falling back to split TXT then ZIP push..."
cd "$REPO" || exit 1
TARGET="${SCOPE_PATH:-.}"

# Commit/push TXT files first if any unstaged/untracked TXT exists
TXT_FILES=$(git ls-files -m -o --exclude-standard -- "$TARGET" | grep -i '\.txt$' || true)
if [ -n "$TXT_FILES" ]; then
  printf '%s\n' "$TXT_FILES" | xargs -r git add --
  git commit -m "Push TXT files [skip ci]" 2>/dev/null || true
  if git -C "$REPO" -c http.version=HTTP/1.1 -c http.postBuffer=524288000 push -u origin "$BR"; then
    echo "[PUSH PARTIAL OK: TXT pushed]"
  fi
fi

# Commit/push ZIP files next if any unstaged/untracked ZIP exists
ZIP_FILES=$(git ls-files -m -o --exclude-standard -- "$TARGET" | grep -i '\.zip$' || true)
if [ -n "$ZIP_FILES" ]; then
  printf '%s\n' "$ZIP_FILES" | xargs -r git add --
  git commit -m "Push ZIP files [skip ci]" 2>/dev/null || true
  if git -C "$REPO" -c http.version=HTTP/1.1 -c http.postBuffer=524288000 push -u origin "$BR"; then
    echo "[PUSH OK: TXT + ZIP pushed]"
    exit 0
  fi
fi

echo "[PUSH FAILED] Diagnostics:"
echo "  Repo:   $REPO"
echo "  Branch: $BR"
echo "  Remote: $(git -C "$REPO" remote get-url origin 2>&1)"
echo "  Status: $(git -C "$REPO" status --short 2>&1 | head -n 15)"
echo "  Large (>10MB): $(find "$REPO" -not -path '*/.git/*' -type f -size +10M 2>/dev/null | head -n 10)"
echo "  Last git error:"
echo "$OUT"
exit 1
