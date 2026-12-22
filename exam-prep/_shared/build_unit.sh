#!/bin/bash
# build_unit.sh <unit-dir> <EPUB-NAME> <EPUB TITLE>
set -e
# TeX lives here on this machine and is not on the default PATH; so does pandoc.
# NOTE: plain python3, never "python3 -I" -- isolated mode drops the user
# site-packages (~/Library/Python/3.9/...) where Pillow and numpy live, and
# build_epub.py then dies with "Pillow not found".
export PATH="/Library/TeX/texbin:/opt/homebrew/bin:/usr/local/bin:$PATH"
SK=/Users/raviteja/.claude/skills/make-lecture-kit-detailed
U="$1"; NAME="$2"; TITLE="$3"
[ -n "$U" ] && [ -n "$NAME" ] && [ -n "$TITLE" ] || { echo "usage: build_unit.sh <abs-unit-dir> <EPUB-NAME> <EPUB TITLE>"; exit 2; }
cd "$SK"
python3 scripts/build_pdf.py "$U/companion.tex" --out "$U/companion.pdf" 2>&1 \
  | grep -E "QA:|Overfull|Undefined|Unresolved|ok \] PDF|FAIL|err |error" || true
[ -f "$U/companion.pdf" ] || { echo "[HARD-FAIL] no companion.pdf was produced"; exit 1; }

# Record the epub's mtime BEFORE the build, so a silent failure cannot pass as a
# success by leaving yesterday's file in place for the linter to bless.
EPUB="$U/$NAME.epub"
BEFORE=0; [ -f "$EPUB" ] && BEFORE=$(stat -f %m "$EPUB")
python3 scripts/build_epub.py "$U/companion.tex" --out "$EPUB" \
  --title "$TITLE" --author "Exam Prep Companion" 2>&1 | grep -vE "^\[epub\] (fig|box|list)" | tail -8
AFTER=0; [ -f "$EPUB" ] && AFTER=$(stat -f %m "$EPUB")
if [ "$AFTER" -le "$BEFORE" ]; then
  echo "[HARD-FAIL] $NAME.epub was NOT rebuilt (stale or missing). Do not trust any lint result."
  exit 1
fi
python3 scripts/lint_epub.py "$EPUB" 2>&1 | tail -3
rm -f "$U"/companion.{aux,fdb_latexmk,fls,log,out}
