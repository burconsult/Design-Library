#!/bin/sh
# Make a writable, offline rendering workspace. No project files are changed.
set -eu
case "${1-}" in
  copy-post-style|get-device-frames|x-strips) ;;
  *) echo 'Usage: sh prepare-posts.sh copy-post-style|get-device-frames|x-strips' >&2; exit 2 ;;
esac
root=$(CDPATH= cd -P "$(dirname "$0")/.." && pwd)
src="$root/references/posts-design"
node -e 'if (Number(process.versions.node.split(".")[0]) < 20) { console.error("Use Node 20 or newer for the pinned Playwright runtime."); process.exit(1) }'
work=$(mktemp -d "${TMPDIR:-/tmp}/design-$1.XXXXXXXX")
cp "$src/package.json" "$src/package-lock.json" "$root/licenses/posts-design-LICENSE.txt" "$work/"
cp "$src/$1/"*.mjs "$work/"
if [ "$1" = x-strips ]; then
  # Keep the upstream template intact. Remove its remote stylesheet in the working copy.
  sed '/<link .*fonts\.googleapis\.com/d' "$src/$1/template.html" > "$work/strips.html"
fi
cd "$work"
if ! npm ci --offline --ignore-scripts --omit=optional --no-fund --no-audit --no-bin-links >&2; then
  echo "Offline setup failed in $work. Check the npm cache before considering a network install." >&2
  exit 1
fi
pwd -P

