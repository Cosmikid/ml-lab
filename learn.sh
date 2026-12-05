#!/usr/bin/env bash
set -e

LAB=~/projects/ml-lab
NOTES=$LAB/notes/Corrections.md
BANDITS=$LAB/bandits

# --- 1. Get the correction ---
if [ -z "$1" ]; then
  read -rp "What did Z3PO get wrong? " WRONG
  read -rp "What's the correct answer? " RIGHT
else
  WRONG="$1"
  RIGHT="$2"
fi

if [ -z "$WRONG" ] || [ -z "$RIGHT" ]; then
  echo "Usage: ./learn.sh \"what Z3PO got wrong\" \"the right answer\""
  exit 1
fi

DATE=$(date +%Y-%m-%d)
ENTRY="> [$DATE] User corrected: $WRONG → $RIGHT"

# --- 2. Append to Corrections.md ---
echo "$ENTRY" >> "$NOTES"
echo "✓ Logged: $ENTRY"

# --- 3. Re-embed ---
cd "$BANDITS"
source "$LAB/.venv/bin/activate"
echo "✓ Re-embedding..."
python embed.py 2>&1 | tail -1

# --- 4. Test retrieval ---
echo "✓ Testing retrieval..."
python retrieve.py "$WRONG" 2>&1 | head -5

echo ""
echo "Done. Z3PO now knows: $RIGHT"

# Self-annotation: propose new concept if correction introduces one
source .venv/bin/activate
python bandits/annotate.py "$1" "$2" 2>/dev/null || true
