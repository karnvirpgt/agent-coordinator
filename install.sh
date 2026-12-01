#!/bin/sh
# Install the coordinator for this user. Safe to run again.
set -e
ROOT=$(CDPATH= cd -- "$(dirname "$0")" && pwd)

mkdir -p "$HOME/.agents/skills" "$HOME/.config/opencode/commands" "$ROOT/memory"
ln -sfn "$ROOT" "$HOME/.agents/coordinator"
ln -sfn "$ROOT/adapters/opencode" "$HOME/.agents/skills/coordinator"
ln -sfn "$ROOT/adapters/opencode/commands/coordinator-start.md" \
  "$HOME/.config/opencode/commands/coordinator-start.md"

if git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1; then
  git -C "$ROOT" config core.hooksPath hooks
fi

for name in PREFERENCES PROJECTS FAILURES LEARNED; do
  dest="$ROOT/memory/$name.md"
  src="$ROOT/framework/templates/memory/$name.md"
  if [ ! -f "$dest" ]; then
    cp "$src" "$dest"
    echo "created memory/$name.md"
  fi
done

echo "installed: $ROOT"
echo "Say: Read ~/.agents/coordinator/framework/PLAYBOOK.md and memory/PREFERENCES.md, then continue <project>."
