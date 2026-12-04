#!/bin/sh
# Started by wtts-host.bat through wsl.exe. Runs the bridge with the GPU env's python when it exists,
# else the CPU env's, as the VS Code reader does.
here=$(dirname "$0")
for p in "$HOME/miniconda3/envs/wicked-reader-gpu/bin/python" "$HOME/miniconda3/envs/wicked-reader/bin/python"; do
  if [ -x "$p" ]; then exec "$p" -u "$here/bridge.py" "$@"; fi
done
echo "wtts-host: no wicked-reader python found" >&2
exit 5
