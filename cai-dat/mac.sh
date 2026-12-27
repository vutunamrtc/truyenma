#!/bin/bash
# Chay: bash mac.sh
cd "$(dirname "$0")/.." || exit 1
fail() { echo; echo "CHUA XONG: $1"; exit 1; }
S=.agents/skills/ke-chuyen-ma; H="$HOME/.ke-chuyen-ma"; PY="$H/env/bin/python"
[ -f "$S/SKILL.md" ] || fail "Thieu file. Hay giai nen toan bo file zip roi chay lai."
[ "$(uname -s)" = Darwin ] && [ "$(uname -m)" != arm64 ] && fail "Can may Mac chip M (Apple Silicon)."
command -v brew >/dev/null || fail "Can cai Homebrew truoc: https://brew.sh"
if [ "$1" != "-y" ]; then
  read -r -p "Se cai uv, Node.js, FFmpeg, Python 3.12 rieng, HyperFrames va cac mo hinh giong (khoang 2 GB). Go Y de tiep tuc: " a
  case "$a" in [yY]*) ;; *) echo "Da dung, chua cai gi."; exit 1;; esac
fi
command -v uv >/dev/null || brew install uv || fail "uv"
node -e 'process.exit(parseInt(process.versions.node) < 22 ? 1 : 0)' 2>/dev/null || brew install node || fail "Node.js"
{ command -v ffmpeg && command -v ffprobe; } >/dev/null || brew install ffmpeg || fail "FFmpeg"
hash -r; mkdir -p "$H"
[ -x "$PY" ] || uv venv --no-config --python 3.12 "$H/env" || fail "Python 3.12"
uv pip install --no-config --python "$PY" -r "$S/requirements.txt" || fail "thu vien Python"
npx --yes hyperframes@0.10.62 browser ensure || fail "HyperFrames"
"$PY" "$S/scripts/doctor.py" --tai || fail "mo hinh giong"
"$PY" "$S/scripts/doctor.py" || fail "con muc THIEU o tren"
"$PY" "$S/scripts/doctor.py" --thu du-an/video-thu || fail "dung video thu. Chep thong bao loi gui cho agent."
echo; echo "XONG! Mo lai cong cu, mo thu muc nay, roi xem HUONG-DAN.txt"
