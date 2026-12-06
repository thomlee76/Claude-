#!/bin/bash
# Send JS (stdin) to the live browser and print the result. Usage: run.sh <workdir> <<'JS' ... JS
W="${1:-.}"
rm -f "$W/out.txt"; cat > "$W/cmd.tmp"; mv "$W/cmd.tmp" "$W/cmd.js"
for i in $(seq 1 150); do [ -f "$W/out.txt" ] && { cat "$W/out.txt"; echo; exit 0; }; sleep 0.5; done
echo TIMEOUT
