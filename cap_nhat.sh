#!/bin/sh
# Sinh lại trang từ bộ hướng dẫn gốc trên Google Drive (nội dung + ảnh), rồi build kiểm tra.
# Dùng: ./cap_nhat.sh  [đường_dẫn_hdsh_tasks]
cd "$(dirname "$0")" || exit 1
SRC="${1:-$HOME/Library/CloudStorage/GoogleDrive-ngodaoquan@sfin.vn/My Drive/11.VNPost/7.1. Dao tao 2/hdsh_tasks}"
DIGEST="$HOME/daotao2/digest"
[ -d "$SRC" ] || { echo "Không thấy thư mục nguồn: $SRC"; exit 1; }
[ -x .venv/bin/mkdocs ] || { python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt || exit 1; }
if [ -d "$DIGEST" ]; then
  .venv/bin/python _tools/build_site.py "$SRC" . _tools/videos.json "$DIGEST" || exit 1
else
  .venv/bin/python _tools/build_site.py "$SRC" . _tools/videos.json || exit 1
fi
.venv/bin/mkdocs build 2>&1 | grep -E "WARNING|ERROR|built in"
