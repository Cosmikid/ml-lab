#!/usr/bin/env bash
LAB=~/projects/ml-lab
NOTES=$LAB/notes

echo "=== Vault Status ==="
echo ""

# Count .md files in notes/ (excluding index and log)
TOTAL=$(ls "$NOTES"/*.md 2>/dev/null | grep -v "index.md\|log.md" | wc -l)
echo "Notes: $TOTAL"

# Count chunks in ChromaDB
cd "$LAB/bandits"
source "$LAB/.venv/bin/activate"
CHUNKS=$(python -c "
import chromadb
c = chromadb.PersistentClient(path='$LAB/checkpoints/vector_db')
col = c.get_collection('wiki')
print(col.count())
" 2>/dev/null || echo "?")
echo "ChromaDB chunks: $CHUNKS"

# Git status
cd "$LAB"
DIRTY=$(git status --porcelain | wc -l)
AHEAD=$(git rev-list --count origin/main..main 2>/dev/null || echo 0)
echo "Uncommitted changes: $DIRTY"
echo "Unpushed commits: $AHEAD"

# Lint
echo ""
echo "=== Vault lint ==="
python "$LAB/bandits/lint_vault.py" 2>/dev/null || true

# Check for orphan notes (in notes/ but not in index.md)
echo ""
echo "=== Orphan check (in notes/ but missing from index.md) ==="
ORPHANS=""
for f in "$NOTES"/*.md; do
  base=$(basename "$f" .md)
  if [ "$base" = "index" ] || [ "$base" = "log" ] || [ "$base" = "NOTES" ] || [ "$base" = "CHANGELOG" ]; then continue; fi
  if ! grep -q "$base" "$NOTES/index.md" 2>/dev/null; then
    ORPHANS="$ORPHANS  ⚠️  $base.md\n"
  fi
done
if [ -z "$ORPHANS" ]; then
  echo "  ✓ All notes cataloged"
else
  echo -e "$ORPHANS"
fi
