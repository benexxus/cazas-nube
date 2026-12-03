#!/usr/bin/env bash
# nube-sync.sh — clon/pull → comando → skill PC→repo → commit → push → verificación, contra benexxus/cazas-nube.
# El clon queda en el scratchpad para el resto de la sesión: se borra recién al final, y solo si origin/main tiene el commit.
#
# Uso: SCRATCH=<scratchpad> bash nube-sync.sh "<mensaje>" <comando que corre dentro del clon> [args...]
# Ej.: bash nube-sync.sh "Cae por el gate = 🚫" python -I "$SCRATCH/../simbolos.py" --map "❌=🚫" \
#        --contexto '\s*\**\s*(\[?gate|WhatsApp|LINE|«?local|marca personal|físico)' --aplicar .
#      bash nube-sync.sh "Skill cazar = PC" true          (solo sincroniza la skill)
# Requisitos: Git Bash, git con acceso al repo (GitHub App de Claude instalada).
set -euo pipefail
: "${SCRATCH:?Definí SCRATCH con la ruta del scratchpad}"
REPO="$SCRATCH/cazas-nube"
SKILL_PC="/d/Mi Negocio/CEREBRO NEGOCIO/.claude/skills/cazar/SKILL.md"
MSG="$1"; shift
if [ -d "$REPO/.git" ]; then
  git -C "$REPO" pull -q --rebase
else
  git clone -q -c core.autocrlf=input https://github.com/benexxus/cazas-nube.git "$REPO"
  git -C "$REPO" config user.name benexxus
  git -C "$REPO" config user.email benexxus@users.noreply.github.com
fi
( cd "$REPO" && "$@" )
cp "$SKILL_PC" "$REPO/skills/cazar/SKILL.md"
if [ -z "$(git -C "$REPO" status --porcelain)" ]; then echo "sin cambios"; exit 0; fi
git -C "$REPO" add -A
git -C "$REPO" commit -q -m "$MSG" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git -C "$REPO" pull -q --rebase
git -C "$REPO" push -q
if [ "$(git -C "$REPO" ls-remote origin main | cut -f1)" = "$(git -C "$REPO" rev-parse HEAD)" ]; then
  echo "subido $(git -C "$REPO" rev-parse --short HEAD)"
else
  echo "origin/main NO tiene el commit: no borrar el clon"; exit 1
fi
