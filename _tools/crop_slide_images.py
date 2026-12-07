"""Cắt ảnh màn hình cho slide: lấy vùng nội dung chính thay vì cả khung màn hình.

- Ảnh có chú thích khoanh đỏ (khung chữ nhật viền đỏ / vòng tròn đỏ đánh số): cắt quanh vùng khoanh, giữ ngữ cảnh,
  tỉ lệ ~16:10.
- Ảnh không khoanh: bỏ phần nền trắng thừa quanh nội dung; ảnh quá cao thì lấy phần trên.
Ảnh gốc giữ nguyên; ảnh cắt lưu ở docs/slides/img/ (JPEG nét, rộng tối đa 1400 px).

Chạy: python3 crop_slide_images.py <thư mục docs> <danh sách.json>   (danh sách: [[ảnh gốc, ảnh ra], ...] tương đối docs)
Cần numpy + Pillow (python3 hệ thống macOS có sẵn).
"""
import json, os, sys
import numpy as np
from PIL import Image

AR = 1.75         # tỉ lệ khung cắt (rộng / cao), gần khung ảnh trong thẻ slide
MAX_W = 1400      # rộng tối đa ảnh ra
MIN_CROP_W = 720   # vùng cắt tối thiểu (px ảnh gốc, ảnh chụp thường ở mật độ 2x)


def red_marks(a):
    """Trả về bbox (x0, y0, x1, y1) gộp các khung/vòng khoanh đỏ, hoặc None."""
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    # màu chú thích khoanh đỏ của bộ ảnh (~ R225 G50 B45); hẹp để tránh chữ đỏ của giao diện
    red = (abs(R - 226) <= 22) & (G >= 30) & (G <= 80) & (B >= 25) & (B <= 75)
    h, w = red.shape
    h2, w2 = h // 2, w // 2
    m = red[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).any(axis=(1, 3))  # thu nửa để chạy nhanh
    pts = np.argwhere(m)
    if len(pts) == 0:
        return None
    seen = np.zeros_like(m, dtype=bool)
    boxes = []
    for y, x in pts:
        if seen[y, x]:
            continue
        stack = [(y, x)]; seen[y, x] = True; comp = []
        while stack:
            cy, cx = stack.pop(); comp.append((cy, cx))
            for ny in (cy - 1, cy, cy + 1):
                for nx in (cx - 1, cx, cx + 1):
                    if 0 <= ny < h2 and 0 <= nx < w2 and m[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True; stack.append((ny, nx))
        c = np.array(comp)
        y0, x0 = c.min(0); y1, x1 = c.max(0)
        bw, bh = x1 - x0 + 1, y1 - y0 + 1
        n = len(comp)
        fill = n / (bw * bh)
        # khung chữ nhật viền đỏ: điểm ảnh nằm sát 4 cạnh bbox
        edge = ((c[:, 0] - y0 <= 4) | (y1 - c[:, 0] <= 4) | (c[:, 1] - x0 <= 4) | (x1 - c[:, 1] <= 4)).mean()
        # khung viền (có thể dính vòng số ở góc nên không xét tỉ lệ sát cạnh); màu đã lọc hẹp nên ít nhầm chữ
        is_rect = bw >= 15 and bh >= 10 and fill < 0.5 and n >= 60 and (edge > 0.55 or fill < 0.3)
        is_badge = 10 <= bw <= 50 and abs(bw - bh) <= 5 and fill > 0.5
        if is_rect or is_badge:
            boxes.append((x0 * 2, y0 * 2, (x1 + 1) * 2, (y1 + 1) * 2))
    if not boxes:
        return None
    b = np.array(boxes)
    return int(b[:, 0].min()), int(b[:, 1].min()), int(b[:, 2].max()), int(b[:, 3].max())


def content_box(a):
    """bbox phần có nội dung (bỏ nền trắng/xám rất nhạt ở rìa)."""
    mn, mx = a.min(axis=2), a.max(axis=2)
    ink = (mn < 238) | ((mx - mn) > 18)
    rows = np.where(ink.sum(1) > 2)[0]
    cols = np.where(ink.sum(0) > 2)[0]
    if len(rows) == 0 or len(cols) == 0:
        return 0, 0, a.shape[1], a.shape[0]
    return int(cols[0]), int(rows[0]), int(cols[-1] + 1), int(rows[-1] + 1)


def fit_window(cx, cy, cw, ch, lo_x, lo_y, hi_x, hi_y):
    """Đặt khung (cw×ch) tâm (cx, cy), dịch cho nằm trong [lo, hi]."""
    cw, ch = min(cw, hi_x - lo_x), min(ch, hi_y - lo_y)
    x0 = min(max(cx - cw / 2, lo_x), hi_x - cw)
    y0 = min(max(cy - ch / 2, lo_y), hi_y - ch)
    return int(x0), int(y0), int(x0 + cw), int(y0 + ch)


def crop(src, dst):
    im = Image.open(src).convert('RGB')
    a = np.asarray(im).astype(np.int16)
    H, W = a.shape[:2]
    cx0, cy0, cx1, cy1 = content_box(a)
    pad = 24
    lo_x, lo_y, hi_x, hi_y = max(0, cx0 - pad), max(0, cy0 - pad), min(W, cx1 + pad), min(H, cy1 + pad)
    f = red_marks(a)
    if f:
        fx0, fy0, fx1, fy1 = f
        fw, fh = fx1 - fx0, fy1 - fy0
        cw = max(fw * 1.7, fh * 1.9 * AR, MIN_CROP_W)
        ch = cw / AR
        box = fit_window((fx0 + fx1) / 2, (fy0 + fy1) / 2, cw, ch, lo_x, lo_y, hi_x, hi_y)
        # vùng khoanh lớn hơn khung → mở rộng để không cắt mất
        box = (min(box[0], fx0 - 10), min(box[1], fy0 - 10), max(box[2], fx1 + 10), max(box[3], fy1 + 10))
        box = (max(0, box[0]), max(0, box[1]), min(W, box[2]), min(H, box[3]))
    else:
        x0, y0, x1, y1 = lo_x, lo_y, hi_x, hi_y
        if (x1 - x0) / max(1, y1 - y0) < 1.25:  # ảnh cao: lấy phần trên
            y1 = y0 + int((x1 - x0) / 1.25)
        box = (x0, y0, x1, y1)
    out = im.crop(box)
    if out.width > MAX_W:
        out = out.resize((MAX_W, round(out.height * MAX_W / out.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    out.save(dst, 'JPEG', quality=90, subsampling=0, optimize=True)
    return bool(f)


def main(docs, lst):
    pairs = json.load(open(lst, encoding='utf-8'))
    n_new = n_focus = 0
    for src, dst in pairs:
        s, d = os.path.join(docs, src), os.path.join(docs, dst)
        if os.path.exists(d) and os.path.getmtime(d) >= os.path.getmtime(s) and os.path.getmtime(d) >= os.path.getmtime(__file__):
            continue
        try:
            n_focus += crop(s, d)
        except Exception as ex:  # lỗi ảnh lạ: dùng nguyên ảnh
            print('  không cắt được', src, ex)
            Image.open(s).convert('RGB').save(d, 'JPEG', quality=90)
        n_new += 1
    print(f'ảnh slide: {len(pairs)} (cắt mới {n_new}, có khoanh đỏ {n_focus})')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
