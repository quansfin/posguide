"""Dựng nội dung slide đào tạo theo đối tượng – bản trực quan, ngắn gọn.

Mỗi quy trình: 1 slide workflow (ô biểu tượng chạy zig-zag, tô màu theo cấp, bước của mình nổi bật)
→ 1–4 slide thẻ "Các bước của bạn" (2–3 thẻ/slide, có ảnh màn hình) → 1 slide câu hỏi + mã QR.
Biểu tượng lấy từ bộ Material Design Icons đi kèm mkdocs-material (nhúng SVG, chạy không cần mạng).
"""
import os, re, html, math, random

e = html.escape

try:
    import material
    ICON_DIR = os.path.join(os.path.dirname(material.__file__), 'templates', '.icons', 'material')
except ImportError:  # không có mkdocs-material: bỏ biểu tượng
    ICON_DIR = ''
_cache = {}


def icon(name, cls='ic'):
    if name not in _cache:
        p = os.path.join(ICON_DIR, name + '.svg')
        _cache[name] = open(p, encoding='utf-8').read().strip() if ICON_DIR and os.path.exists(p) else ''
    s = _cache[name]
    return s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" ', 1) if s else ''


PROC_ICON = {'P01': 'sitemap', 'P02': 'tag-multiple', 'P03': 'cash-register', 'P04': 'swap-horizontal',
             'P05': 'account-cash', 'P06': 'bank-transfer', 'P07': 'truck-delivery', 'P08': 'warehouse',
             'P09': 'truck-fast-outline', 'P10': 'handshake', 'P11': 'truck', 'P12': 'calculator-variant',
             'P13': 'chart-line'}
STEP_ICON = [
    (r'đăng nhập|tài khoản đăng', 'login'),
    (r'chấm công|\bca\b|ca làm|ca trực', 'clock-outline'),
    (r'nộp tiền|chuyển tiền|lệnh nộp|dòng tiền', 'bank-transfer'),
    (r'đối soát|tra soát|chênh lệch|quyết toán', 'scale-balance'),
    (r'hoá đơn|hóa đơn', 'receipt-text-outline'),
    (r'đồng bộ', 'database-sync'),
    (r'kế toán|bút toán|hạch toán', 'calculator-variant'),
    (r'báo cáo', 'chart-line'),
    (r'chỉ tiêu', 'target'),
    (r'trả hàng|đổi trả|đổi hàng|hoàn', 'keyboard-return'),
    (r'công nợ|bán chịu|thu hồi|thanh toán nợ', 'cash-clock'),
    (r'thanh toán|thu tiền|tiền mặt', 'cash'),
    (r'đề xuất|đặt hàng|đơn đặt|mua hàng', 'cart'),
    (r'nhập kho|nhập hàng|nhận hàng|nhập theo', 'package-variant-closed-plus'),
    (r'vận chuyển|giao hàng|chuyển kho|điều chuyển|xuất kho|phiếu chuyển', 'truck-delivery'),
    (r'kiểm kho|kiểm kê|tồn kho|chốt tồn', 'clipboard-check-outline'),
    (r'hợp đồng|ký gửi', 'file-sign'),
    (r'nhà cung cấp', 'handshake'),
    (r'khuyến mại|khuyến mãi', 'sale'),
    (r'bảng giá|giá bán|\bgiá\b', 'tag-multiple'),
    (r'khách hàng|thân thiết|tích điểm', 'account-heart'),
    (r'nhân viên|vai trò|người dùng|phân quyền', 'account-tie'),
    (r'điểm bán|quầy', 'store'),
    (r'tổ chức|đơn vị', 'office-building'),
    (r'sản phẩm|hàng hoá|hàng hóa', 'package-variant-closed'),
    (r'duyệt|xác nhận', 'check-decagram'),
    (r'cấu hình', 'cog'),
    (r'biên lai|\bin\b', 'printer'),
    (r'đơn hàng|bán hàng', 'cart-arrow-down'),
]


def step_icon(name):
    n = name.lower()
    for pat, ic in STEP_ICON:
        if re.search(pat, n):
            return ic
    return 'checkbox-marked-circle-outline'


ROLE_ICON = {'POS': 'store', 'TINH': 'domain', 'TCT': 'office-building'}
SHORT = {'TCT': 'Tổng công ty', 'TINH': 'Bưu điện tỉnh/xã', 'POS': 'Điểm bán'}
LEVELS = [('tct', 'office-building', 'Tổng công ty', 'Dữ liệu gốc · cấu hình · giao chỉ tiêu · quyết toán nội bộ', 'TCT'),
          ('tinh', 'domain', 'Bưu điện tỉnh', 'Kho tỉnh · gộp đề xuất · xác nhận tiền · nộp tiền lên Tổng công ty', 'TINH'),
          ('tinh', 'home-city', 'Bưu điện xã', 'Duyệt phiếu cấp xã · bảng giá cấp xã · theo dõi điểm bán', 'TINH'),
          ('pos', 'store', 'Điểm bán', 'Mở ca · bán hàng · thu tiền · nhập/kiểm kho · chốt ca', 'POS')]
ROLE_JOBS = {
    'POS': [('cash-register', 'Bán hàng, thu tiền', 'Mở ca, bán, in biên lai, xuất hoá đơn'),
            ('keyboard-return', 'Đổi trả hàng', 'Đổi, trả hàng cho khách tại quầy'),
            ('bank-transfer', 'Chốt ca, nộp tiền', 'Chốt ca, nộp tiền về quỹ, chốt ngày'),
            ('warehouse', 'Kho tại điểm bán', 'Nhận hàng, kiểm kho, đề xuất đặt hàng')],
    'TINH': [('store', 'Mạng lưới điểm bán', 'Mở điểm bán, khai báo nhân viên trong tỉnh'),
             ('tag-multiple', 'Giá và khuyến mại', 'Bảng giá, khuyến mại, sản phẩm tự doanh'),
             ('truck-delivery', 'Mua hàng và kho', 'Gộp đề xuất, đặt hàng, nhập – chuyển hàng'),
             ('scale-balance', 'Tiền và đối soát', 'Xác nhận tiền, nộp lên Tổng công ty, kế toán')],
    'TCT': [('sitemap', 'Tổ chức, phân quyền', 'Cây tổ chức, vai trò, cấu hình hệ thống'),
            ('package-variant-closed', 'Dữ liệu gốc', 'Sản phẩm dùng chung, nhà cung cấp, hợp đồng'),
            ('target', 'Chỉ tiêu, quyết toán', 'Giao chỉ tiêu, duyệt quyết toán nội bộ'),
            ('chart-line', 'Kế toán, báo cáo', 'Kế toán tập trung, báo cáo toàn mạng lưới')],
}
RULES = [('database', 'Dữ liệu gốc tập trung', 'Sản phẩm dùng chung do Tổng công ty tạo'),
         ('account-switch', 'Người lập ≠ người duyệt', 'Giá, khuyến mại, đề xuất, hợp đồng phải có người duyệt'),
         ('delete-off', 'Không xoá cứng', 'Tạm ngừng, khoá tài khoản, lập chứng từ điều chỉnh'),
         ('history', 'Mọi thay đổi đều lưu vết', 'Ai sửa, lúc nào, giá trị cũ – mới'),
         ('warehouse', 'Mỗi điểm bán một kho', 'Hàng đi giữa các kho phải có phiếu'),
         ('lock-check', 'Đã chốt là khoá', 'Ca đã chốt, kỳ kho đã chốt không sửa')]
PAY_AUTO = [('clipboard-check-outline', 'Kiểm tra tồn kho'), ('package-variant-closed', 'Trừ tồn kho điểm bán'),
            ('cash', 'Sinh phiếu thu vào sổ quỹ'), ('receipt-text-outline', 'Phát hành hoá đơn điện tử'),
            ('account-heart', 'Tích điểm khách hàng'), ('chart-line', 'Cộng vào số liệu ca, báo cáo')]
# dòng chảy hàng – tiền – dữ liệu: (nhãn, biểu tượng, [(số quy trình, nhãn ngắn)])
FLOWS = [('Hàng hoá', 'package-variant-closed', [(2, 'Sản phẩm, giá'), (7, 'Đặt hàng NCC'), (8, 'Nhập, chuyển kho'),
                                                (3, 'Bán tại quầy'), (4, 'Đổi trả')]),
         ('Tiền', 'cash', [(3, 'Thu tiền tại quầy'), (6, 'Nộp tiền lên tỉnh'),
                           (6, 'Nộp lên Tổng công ty'), (12, 'Quyết toán, kế toán')]),
         ('Dữ liệu', 'chart-line', [(3, 'Hoá đơn, phiếu thu'), (8, 'Phiếu kho'), (12, 'Kế toán, đồng bộ'),
                                    (13, 'Báo cáo điều hành')])]


def clip(s, n):
    s = (s or '').strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def clean_md(s):
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?', '', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\{[^}]*\}', '', s)
    return re.sub(r'[*`]', '', s).strip()


def chunks(lst, size=3):
    """Chia đều: 4 → 2+2, 5 → 3+2, 7 → 3+2+2 (bố cục cân hơn 3+1)."""
    n = math.ceil(len(lst) / size) or 1
    base, extra = divmod(len(lst), n)
    out, i = [], 0
    for k in range(n):
        m = base + (1 if k < extra else 0)
        out.append(lst[i:i + m]); i += m
    return out


class Deck:
    def __init__(self, aud_name):
        self.s = []
        self.aud_name = aud_name

    def add(self, cls, title, body, notes='', head=None, tag=''):
        h = '' if head is False else f'<header><div class="tag">{tag}</div><h2>{head or e(title)}</h2></header>'
        n = f'<aside class="notes">{notes}</aside>' if notes else ''
        self.s.append(f'<section class="slide {cls}" data-title="{e(title)}">{h}<div class="body">{body}</div>{n}</section>')

    def html(self, title):
        return ('<!doctype html>\n<html lang="vi"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{e(title)}</title><link rel="stylesheet" href="../assets/slides.css"></head>'
                f'<body><div class="deck" id="deck" data-foot="Hệ thống POS · Đào tạo {e(self.aud_name)}">\n'
                + '\n'.join(self.s) + '\n</div><script src="../assets/slides.js"></script></body></html>\n')


def workflow(steps, lanes, mine, LANES, fix, H=440):
    """Sơ đồ ô zig-zag: hàng 1 trái → phải, hàng 2 phải → trái…; mũi tên nối các ô liên tiếp."""
    n = len(steps)
    per = n if n <= 5 else math.ceil(n / 2) if n <= 12 else math.ceil(n / 3)
    rows = math.ceil(n / per)
    W, gap, vgap = 1180, 40, 46
    cw = min(210, (W - (per - 1) * gap) / per)
    ch = min(170, (H - (rows - 1) * vgap) / rows)
    left0 = (W - (per * cw + (per - 1) * gap)) / 2
    top0 = (H - (rows * ch + (rows - 1) * vgap)) / 2
    pos = []
    for k in range(n):
        r, j = divmod(k, per)
        if r % 2:
            j = per - 1 - j
        pos.append((left0 + j * (cw + gap), top0 + r * (ch + vgap)))
    out = [f'<div class="wf" style="height:{H}px">']
    for k, s in enumerate(steps):
        x, y = pos[k]
        ln = LANES[lanes[k]]
        me = k in mine
        out.append(f'<div class="wcard lane-{ln[1]}{" me" if me else ""}" style="left:{x:.0f}px;top:{y:.0f}px;width:{cw:.0f}px;height:{ch:.0f}px">'
                   f'<div class="wlane">{e(ln[0].split(":")[0])}</div>'
                   f'<div class="wico"><b>{k + 1}</b>{icon(step_icon(fix(s["ten"])))}</div>'
                   f'<div class="wname">{e(clip(fix(s["ten"]), 58))}</div>'
                   + ('<div class="wme">Bạn làm</div>' if me else '') + '</div>')
    arr = []
    for k in range(n - 1):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        if abs(y1 - y2) < 1:  # cùng hàng
            if x2 > x1:
                arr.append(f'<path d="M{x1 + cw + 4:.0f},{y1 + ch / 2:.0f} H{x2 - 6:.0f}"/>')
            else:
                arr.append(f'<path d="M{x1 - 4:.0f},{y1 + ch / 2:.0f} H{x2 + cw + 6:.0f}"/>')
        else:  # xuống hàng
            arr.append(f'<path d="M{x1 + cw / 2:.0f},{y1 + ch + 4:.0f} V{y2 - 6:.0f}"/>')
    out.append(f'<svg class="warr" width="{W}" height="{H}"><defs><marker id="wa" viewBox="0 0 10 10" refX="8" refY="5" '
               f'markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z"/></marker></defs>{"".join(arr)}</svg></div>')
    return ''.join(out)


# Nội dung không đưa vào slide đào tạo: bán chịu / bán nợ khách hàng, công nợ nhân viên
BC_RE = re.compile(r'bán chịu|bán nợ|ghi nợ toàn bộ|thanh toán sau|công nợ khách|công nợ nhân viên|nợ nhân viên|'
                   r'thu hồi công nợ', re.I)


def is_bc(*txt):
    return bool(BC_RE.search(' '.join(t or '' for t in txt)))


# công nợ nhân viên khi kiểm kho hao hụt (thao tác "Ghi nhận công nợ" theo nhân viên)
NV_DEBT_RE = re.compile(r'ghi nhận công nợ|số tiền ghi nợ|ghi nợ ai', re.I)


def scrub(t):
    """Bỏ nhắc tới công nợ khách (bán chịu) trong câu tổng kết ca."""
    return re.sub(r',\s*công nợ(?=,\s*hoàn trả)', '', t or '')


def slide_view(procs, lanes_all):
    """Bản quy trình dùng cho slide: bỏ quy trình bán chịu, bỏ bước/lưu ý bán chịu, công nợ nhân viên.
    Mỗi bước giữ chỉ số gốc ở '_k' (để tra liên kết hướng dẫn)."""
    vp, vl = [], []
    for p, ln in zip(procs, lanes_all):
        if is_bc(p['ten']):
            vp.append(None); vl.append(None); continue
        st, ls = [], []
        for k, (x, l) in enumerate(zip(p['buoc'], ln)):
            if is_bc(x['ten'], x['muc_dich']):
                continue
            x = dict(x, _k=k, luu_y=[y for y in x['luu_y'] if not is_bc(y)])
            st.append(x); ls.append(l)
        vp.append(dict(p, buoc=st)); vl.append(ls)
    return vp, vl


def slide_img(src_rel):
    """Ảnh cắt cho slide (docs/slides/img/...), tạo bởi crop_slide_images.py."""
    g, _, f = src_rel.split('/', 2)
    return f'slides/img/{g}__{os.path.splitext(f)[0]}.jpg'


def crop_images(DOCS, pairs):
    import json, subprocess, sys
    if not pairs:
        return
    here = os.path.dirname(os.path.abspath(__file__))
    lst = os.path.join(DOCS, 'slides', 'img', '_list.json')
    os.makedirs(os.path.dirname(lst), exist_ok=True)
    json.dump(sorted(set(pairs)), open(lst, 'w', encoding='utf-8'), ensure_ascii=False)
    try:
        import PIL, numpy  # noqa
        py = sys.executable
    except ImportError:
        py = '/usr/bin/python3'  # python hệ thống macOS có numpy + Pillow
    subprocess.run([py, os.path.join(here, 'crop_slide_images.py'), DOCS, lst], check=True)
    os.remove(lst)


def build_decks(code_list, procs, lanes_all, quiz, fix0, links_for, LANES, LANE_ORDER, DOCS, write, ORDER, qr_box, QB):
    fix = lambda t: scrub(fix0(t))  # noqa: E731
    procs, lanes_all = slide_view(procs, lanes_all)
    pairs = []
    IMG_RE = re.compile(r'!\[([^\]]*)\]\(\.\./screenshots/([^)\s]+)\)')
    stats = []
    for code, slug, aname, who in code_list:
        d = Deck(aname)
        order = [i for i in ORDER[code] if procs[i - 1] and any(code in s['aud'] for s in procs[i - 1]['buoc'])]
        mine_all = {i: [k for k, s in enumerate(procs[i - 1]['buoc']) if code in s['aud']] for i in order}

        # ---- bìa
        d.add('cover', 'Bìa', (
            f'<div class="cv-ico">{icon(ROLE_ICON[code])}</div>'
            '<div class="kicker">Tổng công ty Bưu điện Việt Nam · Hệ thống POS</div>'
            '<h1>Đào tạo sử dụng<br>hệ thống POS</h1>'
            f'<div class="aud">Dành cho: {e(aname)}</div><p class="who">{e(who)}</p>'
            f'<div class="cv-stats"><span><b>{len(order)}</b> quy trình</span><span><b>{sum(map(len, mine_all.values()))}</b> bước thao tác</span>'
            '<span><b>Quiz</b> sau mỗi quy trình</span></div>'), head=False,
              notes='<p>Giới thiệu mục tiêu: hiểu bức tranh chung → nắm các quy trình cấp mình tham gia → thực hành → làm quiz.</p>')

        # ---- bản đồ buổi học
        span = 4 - len(order) % 4  # ô Tổng quan trải ngang để các hàng 4 ô đều nhau
        tiles = [f'<div class="mtile intro{" wide" if span > 1 else ""}" style="grid-column:span {span}">' + icon('map-marker-path') + '<b>Tổng quan</b><span>POS là gì · 4 cấp · quy tắc</span></div>']
        for i in order:
            p = procs[i - 1]
            star = len(mine_all[i]) * 2 >= len(p['buoc'])
            tiles.append(f'<div class="mtile{" core" if star else ""}">{icon(PROC_ICON.get(p["code"], "sitemap"))}'
                         f'<b><em>{i:02d}</em> {e(clip(p["ten"], 46))}</b><span>{len(mine_all[i])}/{len(p["buoc"])} bước của bạn</span></div>')
        d.add('map', 'Bản đồ buổi học', f'<div class="mgrid">{"".join(tiles)}</div>'
              '<p class="mlegend"><span class="core-dot"></span> Quy trình bạn làm nhiều bước nhất – học kỹ và thực hành</p>',
              tag='Chương trình')

        # ---- POS là gì
        d.add('content', 'Hệ thống POS là gì?', (
            '<div class="stats"><div><b>~11.000</b><span>điểm bán</span></div><div><b>34</b><span>tỉnh, thành</span></div>'
            '<div><b>1</b><span>hệ thống chung – dữ liệu tự chuyển giữa các bước</span></div></div>'
            '<div class="two">'
            f'<div class="panel pos">{icon("cash-register", "pic")}<div><h3>Màn hình bán hàng</h3><p class="sm">Thu ngân, giao dịch viên tại quầy</p>'
            '<p>Mở ca · bán hàng · thu tiền · in biên lai · xuất hoá đơn · đổi trả · chốt ca</p></div></div>'
            f'<div class="panel tinh">{icon("monitor-dashboard", "pic")}<div><h3>Trang quản trị</h3><p class="sm">Quản lý các cấp, trên trình duyệt web</p>'
            '<p>Tổ chức · sản phẩm · giá · khuyến mại · mua hàng · kho · tiền · kế toán · báo cáo</p></div></div></div>'),
              tag='Tổng quan')

        # ---- 4 cấp + việc của bạn
        lv = ''.join(f'<div class="lvl {c}{" me" if r == code else ""}">{icon(ic)}<div><b>{e(t)}</b><span>{e(x)}</span></div></div>'
                     + ('<div class="lvl-arr">▼</div>' if n < 3 else '') for n, (c, ic, t, x, r) in enumerate(LEVELS))
        jobs = ''.join(f'<div class="job">{icon(ic)}<div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for ic, a, b in ROLE_JOBS[code])
        d.add('content', 'Bốn cấp tổ chức và việc của bạn', (
            f'<div class="lv-wrap"><div class="levels">{lv}</div><div class="jobs"><h3>{icon(ROLE_ICON[code])} Việc của {e(aname)}</h3>{jobs}'
            '<p class="sm">Cấp trên xem được dữ liệu cấp dưới; tỉnh này không xem được tỉnh khác. Vai trò được gán quyết định menu và nút bấm bạn thấy.</p></div></div>'),
              tag='Tổng quan')

        # ---- hàng – tiền – dữ liệu
        rows = []
        for lab, ic, items in FLOWS:
            chips = ''.join(f'<div class="chev{" on" if i in order else ""}"><em>{i:02d}</em>{e(t)}</div>' for i, t in items)
            rows.append(f'<div class="frow"><div class="flab">{icon(ic)}<b>{lab}</b></div><div class="chevs">{chips}</div></div>')
        d.add('content', 'Hàng – tiền – dữ liệu chạy thế nào', ''.join(rows) +
              '<p class="mlegend"><span class="on-dot"></span> Quy trình có bước bạn tham gia · số = mã quy trình trong khoá học</p>',
              tag='Tổng quan')

        # ---- xác nhận thanh toán (điểm bán)
        if code == 'POS':
            fan = ''.join(f'<div class="ptile">{icon(ic)}<span>{e(t)}</span></div>' for ic, t in PAY_AUTO)
            d.add('content', 'Một lần bấm "Xác nhận thanh toán"', (
                f'<div class="hub"><div class="hub-btn">{icon("gesture-tap-button")}<b>Xác nhận<br>thanh toán</b><span>Thu ngân bấm 1 lần</span></div>'
                '<svg class="hub-arr" viewBox="0 0 120 300" preserveAspectRatio="none"><path d="M0,150 C60,150 60,30 118,30"/><path d="M0,150 H118"/>'
                '<path d="M0,150 C60,150 60,270 118,270"/></svg>'
                f'<div class="hub-grid">{fan}</div></div>'
                '<p class="note">Thiếu hàng → hệ thống chặn thanh toán · phiếu thu tự sinh không sửa, không xoá · '
                'số liệu ca, ngày, tháng đều lấy từ các đơn đã thanh toán.</p>'), tag='Tổng quan')

        # ---- 6 quy tắc
        d.add('content', 'Sáu quy tắc chung cần nhớ', '<div class="rgrid">' + ''.join(
            f'<div class="rule">{icon(ic)}<div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for ic, a, b in RULES) + '</div>',
              tag='Tổng quan')

        # ---- từng quy trình
        nstep = 0
        for i in order:
            p, steps, lanes = procs[i - 1], procs[i - 1]['buoc'], lanes_all[i - 1]
            mine = mine_all[i]
            tag = f'{icon(PROC_ICON.get(p["code"], "sitemap"), "tic")} Quy trình {i:02d}'
            legend = ''.join(f'<span class="chip lane-{LANES[l][1]}">{e(LANES[l][0].split(":")[0])}</span>'
                             for l in LANE_ORDER if l in lanes)
            d.add('flow', f'Quy trình {i:02d}. {p["ten"]}', (
                f'<p class="goal">{e(clip(fix(p["muc_tieu"]), 230))}</p>'
                f'<div class="wf-legend">{legend}<span class="chip mine">Bạn làm {len(mine)}/{len(steps)} bước</span></div>'
                + workflow(steps, lanes, set(mine), LANES, fix)),
                  head=e(p['ten']), tag=tag,
                  notes='<p><b>Mục tiêu:</b> ' + e(fix(p['muc_tieu'])) + '</p><ol>' +
                        ''.join(f'<li>{e(fix(s["ten"]))} – <i>{e(fix(s["ai_lam"]))}</i></li>' for s in steps) + '</ol>')
            groups = chunks(mine, 3)
            for gi, grp in enumerate(groups, 1):
                cards, notes = [], []
                for k in grp:
                    s = steps[k]
                    ts, g = links_for(s, (p['code'], s['_k'] + 1))
                    img = None
                    for t in ts:
                        ims = [(a, f) for a, f in IMG_RE.findall(t['body'])
                               if os.path.exists(os.path.join(DOCS, t['group']['slug'], 'img', f))]
                        if ims:
                            a, f = ims[len(ims) // 2]
                            src = f'{t["group"]["slug"]}/img/{f}'
                            pairs.append((src, slide_img(src)))
                            img = ('../../' + slide_img(src), a)
                            break
                    href = (f'../../{ts[0]["group"]["slug"]}/{ts[0]["slug"]}/' if ts else f'../../{g["slug"]}/' if g else '')
                    vid = bool(ts and any(t['videos'] for t in ts))
                    pic = (f'<img src="{e(img[0])}" alt="{e(img[1])}" loading="lazy">' if img
                           else f'<div class="noimg">{icon(step_icon(fix(s["ten"])))}</div>')
                    ln = LANES[lanes[k]]
                    warn = ''.join(f'<p class="cw{" x2" if j else ""}">{icon("alert-outline")}<span>{e(clip(fix(x), 95))}</span></p>'
                                   for j, x in enumerate(s['luu_y'][:2]))
                    purpose = (f'<p class="sp">{icon("target")}<span>{e(clip(fix(s["muc_dich"]), 150))}</span></p>' if s['muc_dich'] else '')
                    cards.append(
                        f'<div class="scard"><div class="sh"><b>{k + 1}</b>{icon(step_icon(fix(s["ten"])))}<h3>{e(clip(fix(s["ten"]), 60))}</h3></div>'
                        f'<div class="spic">{pic}</div>'
                        f'<p class="sw"><span class="chip lane-{ln[1]}">{e(ln[0].split(":")[0])}</span> {e(clip(fix(s["ai_lam"]), 60))}</p>{purpose}'
                        f'<p class="sr">{icon("check-circle-outline")}<span>{e(clip(fix(s["ket_qua"]), 110))}</span></p>{warn}'
                        + (f'<a class="sl" href="{href}" target="_blank">{icon("play-circle-outline") if vid else ""}Xem hướng dẫn chi tiết</a>' if href else '')
                        + '</div>')
                    nt = [f'<h4>Bước {k + 1}. {e(fix(s["ten"]))}</h4>']
                    for lab, key in (('Mục đích', 'muc_dich'), ('Cần có trước', 'dieu_kien'), ('Kết quả', 'ket_qua')):
                        if s[key]:
                            nt.append(f'<p><b>{lab}:</b> {e(fix(s[key]))}</p>')
                    if s['luu_y']:
                        nt.append('<p><b>Lưu ý:</b></p><ul>' + ''.join(f'<li>{e(fix(x))}</li>' for x in s['luu_y']) + '</ul>')
                    for t in ts[:1]:
                        st = [clean_md(m) for m in re.findall(r'(?m)^\s{0,4}\d+\.\s+(.+)$', t['body'])]
                        st = [x for x in st if not (is_bc(x) or NV_DEBT_RE.search(x))][:10]
                        if st:
                            nt.append(f'<p><b>Thao tác ({e(t["fm"]["tieu_de"])}):</b></p><ol>' + ''.join(f'<li>{e(x)}</li>' for x in st) + '</ol>')
                    notes.append(''.join(nt))
                    nstep += 1
                part = f' ({gi}/{len(groups)})' if len(groups) > 1 else ''
                d.add(f'cards n{len(grp)}', f'Quy trình {i:02d} – các bước của bạn{part}',
                      f'<div class="sgrid">{"".join(cards)}</div>', head=f'Các bước của bạn{part}', tag=tag + ' · ' + e(p['ten']),
                      notes=''.join(notes))
            # câu hỏi + QR
            qs = quiz[i - 1]['qs']
            rnd = random.Random(f'deck-{code}-{i}')
            mine_k = {steps[k]['_k'] for k in mine}
            qs = [dict(q, q=scrub(q['q']), o=[scrub(o) for o in q['o']], why=scrub(q['why'])) for q in qs if not q.get('x')]
            cand = [q for q in qs if q['k'] and q['k'] - 1 in mine_k and len(' '.join(q['o'])) < 330] or \
                   [q for q in qs if code in q['aud'] and len(' '.join(q['o'])) < 330] or qs
            q = rnd.choice(cand)
            opts = ''.join(f'<li data-ok="{1 if j == q["a"] else 0}"><b>{"ABCD"[j]}</b><span>{e(clip(o, 120))}</span></li>' for j, o in enumerate(q['o']))
            qt, qi = qr_box(QB, f'#qt-{i:02d}')
            d.add('quiz', f'Câu hỏi quy trình {i:02d}', (
                f'<div class="qz-wrap"><div class="qz-main"><p class="q">{e(q["q"])}</p><ol class="opts">{opts}</ol>'
                f'<div class="why"><b>Giải thích:</b> {e(q["why"])}</div></div>'
                f'<div class="qz-side">{qi}<b>Làm thêm 10 câu</b><span>quiz quy trình {i:02d}</span></div></div>'),
                  head='Câu hỏi nhanh', tag=tag + ' · ' + e(p['ten']),
                  notes='<p>Cho lớp chọn đáp án, rồi bấm vào một phương án để hiện đáp án đúng. Học viên quét mã QR để tự làm quiz 10 câu.</p>')

        # ---- kết thúc
        qt, qi = qr_box(QB, f'#dt-{slug}')
        d.add('qlink end', 'Bài kiểm tra cuối', (
            '<div class="qwrap"><div class="qtext"><h1>Bài kiểm tra cuối buổi</h1>'
            f'<p>20 câu ngẫu nhiên từ các quy trình dành cho <b>{e(aname)}</b>. Đạt từ 80%.</p>'
            '<ol class="howto"><li>Quét mã QR (hoặc mở địa chỉ bên dưới)</li><li>Nhập họ tên, đơn vị → làm bài → Chấm điểm</li>'
            f'<li>Bấm <b>Tải kết quả</b> và gửi giảng viên</li></ol>{qt}</div>{qi}</div>'), head=False)
        d.add('cover end', 'Kết thúc', f'<div class="cv-ico">{icon("handshake")}</div><h1>Cảm ơn và hỏi – đáp</h1>'
              '<p class="who">Tra cứu cách làm từng thao tác (có ảnh, video) trên trang Hướng dẫn sử dụng hệ thống POS.</p>', head=False)
        write(f'slides/{slug}/index.html', d.html(f'Đào tạo POS – {aname}'))
        stats.append((code, slug, aname, who, len(d.s), len(order), nstep))
    crop_images(DOCS, pairs)
    return stats
