#!/bin/bash
# Sets up what the narrated-motion-graphics skill needs on this Mac. Safe to run again.
#
#   ~/.claude/skills/narrated-motion-graphics/install.sh
#
# It checks ffmpeg and Node, and makes one Python environment in ~/.cache/reels-edit/venv (once).
# It installs no other skills and touches nothing else.
set -euo pipefail
NAME="narrated-motion-graphics"
REPO="https://github.com/ManthanChokshi/$NAME"
HERE="$(cd "$(dirname "$0")" && pwd -P)"
WANT="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/$NAME"
VENV="$HOME/.cache/reels-edit/venv"

# Claude Code only finds the skill inside its skills folder.
if [ "$HERE" != "$(cd "$WANT" 2>/dev/null && pwd -P || true)" ]; then
  if [ -e "$WANT" ]; then
    echo "Another copy of $NAME is already at $WANT."
    echo "Move that folder out of the skills folder first, then run:"
  else
    echo "This folder is not where Claude Code looks for skills. Run this instead:"
  fi
  echo
  echo "  git clone $REPO \"$WANT\""
  echo "  \"$WANT/install.sh\""
  exit 1
fi

MISSING=0
missing() { echo "missing: $1"; echo "  fix it with: $2"; MISSING=1; }

[ "$(uname)" = Darwin ] || echo "note: this is not a Mac. The skill was built and tested on macOS only."
{ command -v ffmpeg && command -v ffprobe; } >/dev/null || missing "ffmpeg" "brew install ffmpeg"
if ! { command -v node && command -v npx; } >/dev/null; then
  missing "Node 22.19 or newer" "brew install node"
elif ! node -e 'const [a, b] = process.versions.node.split(".").map(Number); process.exit(a > 22 || (a === 22 && b >= 19) ? 0 : 1)'; then
  missing "Node 22.19 or newer (you have $(node -v))" "brew upgrade node"
fi

if ! "$VENV/bin/python" -c "import cv2, faster_whisper, numpy, PIL" 2>/dev/null; then
  if [ -e "$VENV" ] && ! "$VENV/bin/python" -c "" 2>/dev/null; then
    missing "a working Python in $VENV" "deleting that folder and running this again"
  elif command -v uv >/dev/null; then
    echo "setting up Python in $VENV (once, a few minutes)"
    [ -e "$VENV" ] || uv venv -q --python 3.11 "$VENV"
    uv pip install -q --python "$VENV/bin/python" -r "$HERE/requirements.txt"
  else
    PY=""; for c in python3.12 python3.11 python3.10; do command -v "$c" >/dev/null && PY="$c" && break; done
    if [ -n "$PY" ]; then
      echo "setting up Python in $VENV (once, a few minutes)"
      [ -e "$VENV" ] || "$PY" -m venv "$VENV"
      "$VENV/bin/python" -m pip install -q -r "$HERE/requirements.txt"
    else
      missing "uv, which sets up Python" "brew install uv"
    fi
  fi
fi

echo
if [ "$MISSING" = 0 ]; then
  echo "Ready. Start a new Claude Code session and type  /$NAME"
  echo "Your videos go in ${REELS_HOME:-$HOME/reels}."
else
  echo "Fix what is listed as missing, then run this again."
  exit 1
fi
