#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
: "${PREFIX:?Run this installer inside Termux}"
SRC="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/.local/share/ytd-pro"
pkg update -y
pkg install -y python python-pip ffmpeg curl
pkg install -y deno || echo 'Warning: Deno unavailable; YouTube extraction may be limited.'
mkdir -p "$APP" "$PREFIX/bin"
cp "$SRC/repair.sh" "$APP/repair.sh"
bash "$APP/repair.sh"
cp "$SRC/ytd.py" "$SRC/neon.py" "$APP/"
cat > "$PREFIX/bin/ytd" <<'LAUNCH'
#!/data/data/com.termux/files/usr/bin/bash
exec python "$HOME/.local/share/ytd-pro/ytd.py" "$@"
LAUNCH
chmod +x "$PREFIX/bin/ytd"
termux-setup-storage || true
echo 'Installed. Run ytd'
