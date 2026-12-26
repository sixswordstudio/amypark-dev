#!/usr/bin/env bash
set -euo pipefail

EXPORT_ROOT="${KB_EXPORT_ROOT:-/Users/amypark/Education/_web_export}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="$REPO_ROOT/public/KnowledgeBase/Programming"

echo "==> Running Knowledge Base export + privacy audit..."
python3 "$EXPORT_ROOT/export_kb.py"

echo "==> Building static Knowledge Base pages..."
python3 "$EXPORT_ROOT/build_site.py"

echo "==> Verifying 0 privacy leaks..."
python3 - "$EXPORT_ROOT/output/data/privacy-audit.json" << 'EOF'
import json, sys
from pathlib import Path
audit = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
leaks = {k: v for k, v in audit.get("countsByCategory", {}).items() if v > 0}
if leaks:
    print("ERROR: Privacy audit detected leaks:", leaks, file=sys.stderr)
    sys.exit(1)
print(f"Privacy audit passed: 0 leaks across {audit.get('scannedNotes', 0)} notes.")
EOF

echo "==> Syncing static bundle into $TARGET_DIR..."
rm -rf "$TARGET_DIR"
mkdir -p "$(dirname "$TARGET_DIR")"
cp -R "$EXPORT_ROOT/site/KnowledgeBase/Programming" "$TARGET_DIR"
# The shared layout loads public/assets/site.js, which owns the site menu, search and theme.
rm -f "$TARGET_DIR/assets/kb.js"

HTML_COUNT=$(find "$TARGET_DIR" -name "*.html" | wc -l | tr -d ' ')
echo "==> Done! Synced $HTML_COUNT HTML pages into public/KnowledgeBase/Programming/."
