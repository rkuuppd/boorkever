#!/bin/sh
# Zet een nieuwe spelversie op GitHub Pages.
# Gebruik: sh tools/update.sh pad/naar/boorkever.html "korte omschrijving"
set -e
SRC="$1"; MSG="${2:-Nieuwe versie}"
[ -f "$SRC" ] || { echo "Bestand niet gevonden: $SRC"; exit 1; }
cd "$(dirname "$0")/.."
git pull -q --rebase origin main || true
cp "$SRC" index.html
if git diff --quiet -- index.html; then echo "Geen verschil, niets te doen."; exit 0; fi
git add index.html
git commit -q -m "$MSG"
git push -q origin main
echo "Bijgewerkt: https://rkuuppd.github.io/boorkever/"
