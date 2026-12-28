#!/usr/bin/env bash
# Installe OpenMontage (AGPL-3.0) hors du dépôt, à une version fixée.
set -euo pipefail
DIR="${OPENMONTAGE_DIR:-$HOME/OpenMontage}"
REV=cdf36a075870201b164c1d865c00dbf7243c9ac0
if [ ! -d "$DIR/.git" ]; then
  git init -q "$DIR"
  git -C "$DIR" remote add origin https://github.com/OpenMontageInc/OpenMontage.git
fi
if [ "$(git -C "$DIR" rev-parse -q --verify HEAD || true)" != "$REV" ]; then
  git -C "$DIR" fetch -q --depth 1 origin "$REV"
  git -C "$DIR" checkout -q --detach "$REV"
fi
make -C "$DIR" setup
echo "OpenMontage : $DIR"
