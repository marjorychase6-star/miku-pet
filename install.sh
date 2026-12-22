#!/bin/sh
set -eu
cd "$(dirname "$0")"
dst="${CODEX_HOME:-$HOME/.codex}/pets/miku"
test -s pet.json && test -s spritesheet.png || exit 1
if [ ! -e "$dst" ]; then
  mkdir -p "$(dirname "$dst")"
  mkdir "$dst"
  cp pet.json spritesheet.png "$dst/"
fi
cmp pet.json "$dst/pet.json"
cmp spritesheet.png "$dst/spritesheet.png"
echo "Miku installed. Restart Codex and select Miku in Pets."
