#!/bin/sh
# Chạy trang hướng dẫn trên máy: mở http://127.0.0.1:8000 (Ctrl+C để tắt)
cd "$(dirname "$0")" || exit 1
if [ ! -x .venv/bin/mkdocs ]; then
  echo "Cài môi trường lần đầu..."
  python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt || exit 1
fi
( sleep 4 && open "http://127.0.0.1:8000" ) &
SITE_URL=http://127.0.0.1:8000/ exec .venv/bin/mkdocs serve --dirty -a 127.0.0.1:8000
