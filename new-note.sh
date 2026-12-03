#!/usr/bin/env bash
set -e

LAB=~/projects/ml-lab
NOTES=$LAB/notes
BANDITS=$LAB/bandits
DATE=$(date +%Y-%m-%d)

# --- 1. Get input ---
if [ -z "$1" ]; then
  read -rp "Note name (e.g., MonteCarlo): " NAME
else
  NAME="$1"
fi

if [ -z "$2" ]; then
  read -rp "Topic (e.g., Module 3: MC Learning): " TOPIC
else
  TOPIC="$2"
fi

if [ -z "$3" ]; then
  read -rp "Links to (comma-separated, e.g., 'TD Learning, Policy Gradients'): " LINKS
else
  LINKS="$3"
fi

if [ -z "$NAME" ] || [ -z "$TOPIC" ]; then
  echo "Usage: ./new-note.sh \"Name\" \"Topic\" \"Links to (comma-sep)\""
  exit 1
fi

FILE="$NOTES/${NAME}.md"

if [ -f "$FILE" ]; then
  echo "⚠️  $FILE already exists. Aborting."
  exit 1
fi

# --- 2. Create the note ---
cat > "$FILE" << EOF
# ${NAME}

${TOPIC}

## Content

(Write here)

## See Also

$(echo "$LINKS" | tr ',' '\n' | sed 's/^/ - [[/' | sed 's/$/]]/')
EOF

echo "✓ Created: $FILE"

# --- 3. Update index.md ---
# Insert before the last line (or at end of table)
echo "| $NAME | $TOPIC | → $LINKS |" >> "$NOTES/index.md"
echo "✓ Updated: index.md"

# --- 4. Update log.md ---
# Insert new entry after the "# Log" header line
sed -i "0,/^# Log/s//# Log\n\n## [$DATE] ingest | ${NAME}.md\n- Added $TOPIC\n- Backlink: → $LINKS/" "$NOTES/log.md"
echo "✓ Updated: log.md"

# --- 5. Re-embed ---
cd "$BANDITS"
source "$LAB/.venv/bin/activate"
echo "✓ Re-embedding..."
python embed.py 2>&1 | tail -1

# --- 6. Commit + push ---
cd "$LAB"
git add notes/
git commit -m "notes: add ${NAME}.md ($TOPIC)"
git push

echo ""
echo "Done. Open $FILE and start writing."
