#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
APP="$HOME/.local/share/ytd-pro"
mkdir -p "$APP"
# Prefer the pure Python package, without optional native dependencies.
if python -m pip install --no-cache-dir -U yt-dlp && python -m yt_dlp --version; then
    rm -f "$APP/yt-dlp"
    exit 0
fi
# Official platform-independent Python zipapp, not a Linux executable.
tmp=$(mktemp "$APP/yt-dlp.XXXXXX")
trap 'rm -f "$tmp"' EXIT
curl --fail --location --retry 3 --connect-timeout 20 \
  https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o "$tmp"
python "$tmp" --version
mv -f "$tmp" "$APP/yt-dlp"
echo 'Standalone yt-dlp installed successfully.'
