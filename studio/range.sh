#!/bin/bash
# range.sh : depose les fichiers fabriques dans la branche « sons » (remplacee a chaque fois)
set -e
git config user.name "studio"; git config user.email "studio@users.noreply.github.com"
mkdir -p /tmp/recu; cp -r recu/. /tmp/recu/ 2>/dev/null || true
git checkout -q --orphan sons; git rm -rfq --cached . >/dev/null 2>&1 || true; find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r /tmp/recu/. .; echo "$GITHUB_SHA" > commande.txt; git add -A; git commit -qm "fabrique ${GITHUB_SHA:0:7}"; git push -qf origin sons
