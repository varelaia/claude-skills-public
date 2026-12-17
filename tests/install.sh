#!/usr/bin/env bash
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export HOME="$work/home" CLAUDE_CONFIG_DIR="$work/home/.claude"
mkdir -p "$HOME/.claude/skills/decision-matrix" "$HOME/.gemini/config/skills/refutar"
touch "$HOME/.claude/skills/decision-matrix/mis-notas"
touch "$HOME/.gemini/config/skills/refutar/personal"
"$repo/install.sh" decision-matrix
"$repo/install.sh"
"$repo/install.sh"
test -f "$HOME/.claude/skills/decision-matrix/mis-notas"
test -f "$HOME/.gemini/config/skills/refutar/personal"
for target in .claude/skills .agents/skills .gemini/config/skills; do
  test -r "$HOME/$target/matriz-de-decision/SKILL.md"
done
test "$(find "$HOME/.agents/skills" -type l | wc -l)" -eq 17
renderer="$HOME/.agents/skills/matriz-de-decision/scripts/render_matrix.py"
python3 "$renderer" <<'JSON' | grep 'Mayor'
{"criterios":[{"nombre":"Costo","peso":100}],"opciones":[{"nombre":"Mayor","puntuaciones":{"Costo":5}},{"nombre":"Menor","puntuaciones":{"Costo":1}}]}
JSON
if "$repo/install.sh" '../inventado'; then exit 1; fi
