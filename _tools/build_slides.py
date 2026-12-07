"""Sinh SLIDE TRÌNH CHIẾU (HTML) theo đối tượng + dữ liệu QUIZ theo quy trình.

Được build_daotao.build() gọi: build(ctx, api).
- docs/slides/<đối tượng>/index.html  (khung trình chiếu: docs/slides/assets/slides.css, slides.js – viết tay)
- docs/javascripts/quiz-e2e-data.js   (câu hỏi theo quy trình; ứng dụng chấm: docs/javascripts/quiz-e2e.js – viết tay)
- docs/dao-tao/slide.md, docs/dao-tao/quiz.md
Câu hỏi gồm: câu sinh từ dữ liệu quy trình (mục đích / kết quả / bước tiếp theo)
và câu trong ngân hàng hỏi đáp (docs/javascripts/quiz-data.js) gán theo phân hệ của các bước.
"""
import json, os, re, html, random
try:
    import segno  # mã QR (pip install segno)
except ImportError:
    segno = None

e = html.escape

AUDS = [  # mã, thư mục, tên, đối tượng học
    ('POS', 'diem-ban', 'Điểm bán', 'Quản lý điểm bán, thu ngân, giao dịch viên, nhân viên kho tại điểm bán'),
    ('TINH', 'tinh', 'Bưu điện tỉnh/xã', 'Quản lý kinh doanh, mua hàng, kho, đối soát, kế toán, thủ quỹ, lãnh đạo Bưu điện tỉnh và Bưu điện xã'),
    ('TCT', 'tct', 'Tổng công ty', 'Lãnh đạo, các ban nghiệp vụ, kế toán, quản trị hệ thống Tổng công ty'),
]
ORDER = {'POS': [1, 3, 4, 5, 6, 2, 8, 7, 9, 10, 11, 12, 13],
         'TINH': [1, 2, 7, 9, 8, 10, 11, 3, 4, 5, 6, 12, 13],
         'TCT': [1, 2, 7, 9, 8, 10, 11, 3, 4, 5, 6, 12, 13]}
ROLE_JOBS = {
    'POS': ['Mở ca, bán hàng, thu tiền, in biên lai, xuất hoá đơn', 'Đổi trả hàng, bán chịu cho khách',
            'Chốt ca, nộp tiền, chốt ngày', 'Nhận hàng, kiểm kho, đề xuất đặt hàng, trả hàng nhà cung cấp'],
    'TINH': ['Mở điểm bán, khai báo nhân viên trong phạm vi tỉnh', 'Bảng giá, khuyến mại, sản phẩm tự doanh của tỉnh',
             'Duyệt và gộp đề xuất, đặt hàng, nhập – chuyển hàng, kho tỉnh',
             'Xác nhận tiền thực thu, nộp tiền lên Tổng công ty, đối soát, kế toán, báo cáo tỉnh'],
    'TCT': ['Dựng cây tổ chức, phân quyền, cấu hình hệ thống', 'Sản phẩm dùng chung, nhà cung cấp, hợp đồng',
            'Giao chỉ tiêu, phê duyệt quyết toán công nợ nội bộ', 'Kế toán, theo dõi báo cáo toàn mạng lưới'],
}
LEVELS = [('tct', 'Cấp 1 · Tổng công ty', 'Dữ liệu gốc · cấu hình · hạn mức duyệt · giao chỉ tiêu · quyết toán nội bộ', 'TCT'),
          ('tinh', 'Cấp 2 · Bưu điện tỉnh', 'Kho tỉnh · gộp đề xuất · sản phẩm tự doanh · xác nhận tiền · nộp tiền lên Tổng công ty', 'TINH'),
          ('tinh', 'Cấp 3 · Bưu điện xã', 'Duyệt phiếu cấp xã · bảng giá cấp xã · theo dõi điểm bán thuộc xã', 'TINH'),
          ('pos', 'Cấp 4 · Điểm bán', 'Mở ca · bán hàng · thu tiền · nhập/kiểm kho · đề xuất đặt hàng · chốt ca', 'POS')]
RULES = [('Dữ liệu gốc tập trung', 'Sản phẩm dùng chung do Tổng công ty tạo; tỉnh chỉ tạo sản phẩm tự doanh của tỉnh'),
         ('Người lập khác người duyệt', 'Bảng giá, khuyến mại, đề xuất mua hàng, điều chỉnh công nợ, hợp đồng phải có người khác duyệt'),
         ('Không xoá cứng', 'Điểm bán thì tạm ngừng, nhân viên thì khoá tài khoản, chứng từ sai thì lập chứng từ điều chỉnh'),
         ('Mọi thay đổi đều được lưu vết', 'Ai sửa, lúc nào, giá trị cũ – mới đều xem lại được'),
         ('Mỗi điểm bán một kho', 'Chuyển hàng giữa các kho phải có phiếu chuyển và xác nhận nhận hàng'),
         ('Đã chốt là khoá', 'Ca đã chốt không sửa; kỳ kho đã chốt không ghi thêm phiếu')]
PAY_AUTO = ['Kiểm tra tồn kho lần cuối', 'Trừ tồn kho của điểm bán', 'Sinh phiếu thu vào sổ quỹ quầy',
            'Phát hành hoá đơn điện tử (nếu chọn)', 'Tích điểm khách hàng thân thiết', 'Ghi công nợ khách nếu trả chưa đủ']
IMG_RE = re.compile(r'!\[([^\]]*)\]\(\.\./screenshots/([^)\s]+)\)')


def clip(s, n):
    s = (s or '').strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def clean_md(s):
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?', '', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\{[^}]*\}', '', s)
    return re.sub(r'[*`]', '', s).strip()


# ================================================================== quiz
def make_quiz(procs, lanes_all, fix, bank):
    """Trả về [{i, code, ten, qs:[{q,o,a,why,aud,k}]}]; k = số bước (0 = câu ngân hàng)."""
    bank_by_ph = {b['ph']: b['qs'] for b in bank}
    out = []
    for i, p in enumerate(procs, 1):
        steps = p['buoc']
        names = [fix(s['ten']) for s in steps]
        rnd = random.Random('quiz-' + p['code'])
        qs = []

        def add(q, right, wrong, why, aud, k):
            wrong = [w for w in dict.fromkeys(wrong) if w and w != right]
            if len(wrong) < 3:
                return
            o = rnd.sample(wrong, 3) + [right]
            rnd.shuffle(o)
            qs.append({'q': q, 'o': o, 'a': o.index(right), 'why': why, 'aud': aud, 'k': k})

        other_res = [clip(fix(x['ket_qua']), 140) for pp in procs for x in pp['buoc'] if x['ket_qua']]
        for k, s in enumerate(steps):
            nm, aud = names[k], s['aud']
            if s['muc_dich']:
                add(f'Trong quy trình "{p["ten"]}", bước nào dùng để: {fix(s["muc_dich"]).rstrip(".")}?',
                    nm, [x for x in names if x != nm], f'Đây là bước {k + 1}: {nm}.', aud, k + 1)
            if s['ket_qua']:
                res = clip(fix(s['ket_qua']), 140)
                pool = [clip(fix(x['ket_qua']), 140) for x in steps if x is not s and x['ket_qua']]
                if len(pool) < 3:
                    pool += rnd.sample(other_res, 6)
                add(f'Sau khi hoàn thành bước "{nm}", kết quả là gì?', res, pool,
                    f'Kết quả của bước {k + 1}: {fix(s["ket_qua"])}', aud, k + 1)
            if k + 1 < len(steps):
                add(f'Trong quy trình "{p["ten"]}", ngay sau bước "{nm}" là bước nào?', names[k + 1],
                    [x for j, x in enumerate(names) if j not in (k, k + 1)],
                    f'Thứ tự: bước {k + 1} "{nm}" → bước {k + 2} "{names[k + 1]}".',
                    sorted(set(aud) | set(steps[k + 1]['aud'])), k + 1)
        # câu trong ngân hàng hỏi đáp, theo phân hệ của các bước
        ph_aud = {}
        for s in steps:
            ph_aud.setdefault(s['phan_he'], set()).update(s['aud'])
        for ph, aud in ph_aud.items():
            for b in bank_by_ph.get(ph, []):
                o = [x for x in b['o'] if x]
                if b['a'] >= len(b['o']) or not b['o'][b['a']] or len(o) < 2:
                    continue
                qs.append({'q': b['q'], 'o': o, 'a': o.index(b['o'][b['a']]), 'why': b.get('why', ''),
                           'aud': sorted(aud), 'k': 0})
        out.append({'i': i, 'code': p['code'], 'ten': p['ten'], 'qs': qs})
    return out


# ================================================================== slide
class Deck:
    def __init__(self, aud_name):
        self.s = []
        self.aud_name = aud_name

    def add(self, cls, title, body, notes='', head=None, tag=''):
        h = ''
        if head is not False:
            h = (f'<header><div class="tag">{e(tag)}</div><h2>{head or e(title)}</h2></header>')
        n = f'<aside class="notes">{notes}</aside>' if notes else ''
        self.s.append(f'<section class="slide {cls}" data-title="{e(title)}">{h}<div class="body">{body}</div>{n}</section>')

    def html(self, title):
        return ('<!doctype html>\n<html lang="vi"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{e(title)}</title><link rel="stylesheet" href="../assets/slides.css"></head>'
                f'<body><div class="deck" id="deck" data-foot="Hệ thống POS · Đào tạo {e(self.aud_name)}">\n'
                + '\n'.join(self.s) +
                '\n</div><script src="../assets/slides.js"></script></body></html>\n')


def flow_html(steps, lanes, mine, LANES, LANE_ORDER, fix):
    """Sơ đồ làn (swimlane) dựng sẵn toạ độ: mỗi cột một cấp, mỗi hàng một bước."""
    cols = [l for l in LANE_ORDER if l in lanes]
    W, TOP, H = 1180, 40, 480
    n = len(steps)
    cw = W / len(cols)
    rh = min(64, H / n)
    ch = rh - 12
    bw = min(cw - 24, 330)
    fs = 15 if rh >= 52 else 13
    out = ['<div class="flow" style="height:%dpx">' % (TOP + n * rh + 6)]
    for c, l in enumerate(cols):
        out.append(f'<div class="lane lane-{LANES[l][1]}" style="left:{c * cw:.0f}px;width:{cw - 6:.0f}px">'
                   f'<b>{e(LANES[l][0].split(":")[0])}</b></div>')
    svg, cen = [], []
    for k, s in enumerate(steps):
        c = cols.index(lanes[k])
        x, y = c * cw + (cw - bw) / 2, TOP + k * rh
        cen.append((x + bw / 2, y))
        cls = 'me' if k in mine else 'other'
        nm = clip(fix(s['ten']), int(bw / (fs * 0.5)) * 2 - 6)
        out.append(f'<div class="node {cls} lane-{LANES[lanes[k]][1]}" style="left:{x:.0f}px;top:{y:.0f}px;'
                   f'width:{bw:.0f}px;height:{ch:.0f}px;font-size:{fs}px"><i>{k + 1}</i><span>{e(nm)}</span></div>')
    for k in range(n - 1):
        (x1, y1), (x2, y2) = cen[k], cen[k + 1]
        y1b, mid = y1 + ch, y1 + ch + (rh - ch) / 2
        svg.append(f'<path d="M{x1:.0f},{y1b:.0f} V{mid:.0f} H{x2:.0f} V{y2 - 1:.0f}"/>')
    out.append('<svg class="arrows" width="%d" height="%d"><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" '
               'markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z"/></marker></defs>%s</svg>'
               % (W, TOP + n * rh + 6, ''.join(svg)))
    out.append('</div>')
    return ''.join(out)


def qr_base(OUT):
    """Địa chỉ gốc của site cho mã QR: biến môi trường QR_BASE, nếu không có thì site_url trong mkdocs.base.yml."""
    u = os.environ.get('QR_BASE', '').strip()
    if not u:
        y = open(os.path.join(OUT, 'mkdocs.base.yml'), encoding='utf-8').read()
        m = re.search(r"site_url:\s*!ENV\s*\[\s*\w+\s*,\s*'([^']+)'", y) or re.search(r'site_url:\s*(\S+)', y)
        u = m.group(1) if m else ''
    return u.rstrip('/') + '/'


def qr_box(base, frag):
    """Ô địa chỉ + mã QR (SVG nhúng) trỏ tới trang quiz."""
    url = base + 'dao-tao/quiz/' + frag
    txt = f'<div class="qurl"><a href="{e(url)}" target="_blank">{e(re.sub(r"^https?://", "", url))}</a></div>'
    if not segno:
        return txt, ''
    svg = segno.make(url, error='m').svg_inline(dark='#002F5E', light='#ffffff', border=2, omitsize=True)
    return txt, f'<div class="qr">{svg}<span>Quét mã bằng camera điện thoại</span></div>'


def build(ctx, api):
    DOCS, OUT, write = ctx['DOCS'], ctx['OUT'], ctx['write']
    procs, fix, links_for = api['procs'], api['fix'], api['links_for']
    LANES, LANE_ORDER, lane_of = api['LANES'], api['LANE_ORDER'], api['lane_of']
    proc_pages = api['proc_pages']
    QB = qr_base(OUT)
    if 'TEN-TAI-KHOAN' in QB:
        print('CẢNH BÁO: mã QR đang trỏ tới địa chỉ mẫu', QB, '- sửa site_url trong mkdocs.base.yml (hoặc đặt QR_BASE) rồi chạy lại')

    # ---------------- quiz
    bank = []
    qpath = os.path.join(DOCS, 'javascripts', 'quiz-data.js')
    if os.path.exists(qpath):
        t = open(qpath, encoding='utf-8').read()
        bank = json.loads(t[t.index('['):t.rindex(']') + 1])
    lanes_all = [[lane_of(p['code'], s) for s in p['buoc']] for p in procs]
    quiz = make_quiz(procs, lanes_all, fix, bank)
    meta = {'auds': [{'code': c, 'slug': sl, 'ten': nm} for c, sl, nm, _ in AUDS], 'procs': quiz}
    write('javascripts/quiz-e2e-data.js', 'window.QUIZ_E2E=' + json.dumps(meta, ensure_ascii=False, separators=(',', ':')) + ';')
    nq = sum(len(p['qs']) for p in quiz)

    # ---------------- slide theo đối tượng
    stats = []
    for code, slug, aname, who in AUDS:
        d = Deck(aname)
        order = [i for i in ORDER[code] if any(code in s['aud'] for s in procs[i - 1]['buoc'])]
        d.add('cover', 'Bìa', (
            '<div class="kicker">Tổng công ty Bưu điện Việt Nam · Hệ thống POS</div>'
            '<h1>Đào tạo sử dụng hệ thống POS</h1>'
            f'<div class="aud">Dành cho: {e(aname)}</div><p class="who">{e(who)}</p>'
            f'<p class="meta">{len(order)} quy trình nghiệp vụ · học theo sơ đồ, thực hành trên hệ thống, ôn tập bằng quiz</p>'),
              head=False, notes='<p>Giới thiệu giảng viên, mục tiêu buổi học, cách học: nghe giảng theo sơ đồ → xem thao tác → thực hành → làm quiz.</p>')
        # mục lục
        items = []
        for i in order:
            p = procs[i - 1]
            mine = sum(code in s['aud'] for s in p['buoc'])
            star = ' <span class="star">★</span>' if mine * 2 >= len(p['buoc']) else ''
            items.append(f'<li><b>{i:02d}</b> {e(p["ten"])}{star} <small>{mine}/{len(p["buoc"])} bước</small></li>')
        d.add('agenda', 'Nội dung', '<p class="lead">Phần 1 – Tổng quan hệ thống · Phần 2 – Các quy trình nghiệp vụ '
              '(★ = quy trình cấp mình làm nhiều bước nhất)</p>'
              f'<ol class="cols">{"".join(items)}</ol>', tag='Chương trình')
        # tổng quan
        d.add('divider', 'Phần 1 – Tổng quan', '<div class="num">1</div><h1>Tổng quan hệ thống</h1>'
              '<p>POS là gì · bốn cấp tổ chức · việc của bạn · quy tắc chung</p>', head=False)
        d.add('content', 'Hệ thống POS là gì?', (
            '<p class="lead">Hệ thống quản lý <b>bán hàng và vận hành chuỗi điểm bán</b> của Bưu điện Việt Nam – '
            'khoảng 11.000 điểm bán tại 34 tỉnh. Mọi việc từ khai báo sản phẩm, mua hàng, nhập kho, bán tại quầy, '
            'thu tiền đến nộp tiền và báo cáo đều làm trên <b>một hệ thống chung</b>.</p>'
            '<div class="two"><div class="card pos"><h3>Màn hình bán hàng</h3><p class="sm">Thu ngân, giao dịch viên, nhân viên điểm bán</p>'
            '<p>Mở ca, bán hàng, thu tiền, in biên lai, xuất hoá đơn, đổi trả, chốt ca</p></div>'
            '<div class="card tinh"><h3>Trang quản trị (trình duyệt web)</h3><p class="sm">Tổng công ty, Bưu điện tỉnh, Bưu điện xã, quản lý điểm bán</p>'
            '<p>Tổ chức, sản phẩm, giá, khuyến mại, mua hàng, kho, tiền – công nợ, kế toán, báo cáo</p></div></div>'),
              tag='Tổng quan')
        lv = ''.join(f'<div class="level {c}{" me" if r == code else ""}"><b>{e(t)}</b><span>{e(x)}</span></div>'
                     for c, t, x, r in LEVELS)
        d.add('content', 'Bốn cấp tổ chức', f'<div class="levels">{lv}</div>'
              '<ul class="sm"><li>Cấp trên xem được dữ liệu cấp dưới; tỉnh này không xem được tỉnh khác.</li>'
              '<li>Mỗi người dùng được gán vai trò tại một đơn vị – vai trò quyết định menu và nút bấm nhìn thấy.</li></ul>',
              tag='Tổng quan', notes='<p>Nhấn mạnh cấp đang được tô đậm là cấp của học viên.</p>')
        d.add('content', f'Việc của {aname}', '<ul class="big">' + ''.join(f'<li>{e(x)}</li>' for x in ROLE_JOBS[code]) + '</ul>',
              tag='Tổng quan')
        if code == 'POS':
            d.add('content', 'Một lần bấm "Xác nhận thanh toán"', (
                '<p class="lead">Khi thu ngân bấm <b>Xác nhận thanh toán</b>, hệ thống tự làm cùng lúc:</p>'
                '<div class="grid3">' + ''.join(f'<div class="card sys">{e(x)}</div>' for x in PAY_AUTO) + '</div>'
                '<p class="note">Không đủ hàng → hệ thống chặn thanh toán · phiếu thu tự sinh không sửa, không xoá được · '
                'mọi số liệu ca, ngày, tháng đều lấy từ các đơn đã thanh toán.</p>'), tag='Tổng quan')
        d.add('content', 'Sáu quy tắc chung cần nhớ', '<div class="grid3">' + ''.join(
            f'<div class="card rule"><i>{n}</i><h3>{e(a)}</h3><p>{e(b)}</p></div>' for n, (a, b) in enumerate(RULES, 1)) + '</div>',
              tag='Tổng quan')
        # quy trình
        nstep = 0
        for part, i in enumerate(order, 1):
            p, steps = procs[i - 1], procs[i - 1]['buoc']
            lanes = lanes_all[i - 1]
            mine = [k for k, s in enumerate(steps) if code in s['aud']]
            roles = sorted({a for s in steps for a in s['aud']}, key=['TCT', 'TINH', 'POS'].index)
            tag = f'Quy trình {i:02d} · {p["ten"]}'
            d.add('divider', f'Quy trình {i:02d}', (
                f'<div class="num">{i:02d}</div><h1>{e(p["ten"])}</h1><p>{e(fix(p["muc_tieu"]))}</p>'
                '<p class="chips">' + ''.join(f'<span class="chip{" on" if r == code else ""}">{e({"TCT": "Tổng công ty", "TINH": "Bưu điện tỉnh/xã", "POS": "Điểm bán"}[r])}</span>' for r in roles)
                + f'<span class="chip ghost">{len(steps)} bước · cấp mình làm {len(mine)}</span></p>'), head=False)
            d.add('flowslide', f'Sơ đồ quy trình {i:02d}',
                  flow_html(steps, lanes, set(mine), LANES, LANE_ORDER, fix) +
                  '<p class="legend"><span class="node me">Bước cấp mình làm</span><span class="node other">Bước của cấp khác / hệ thống</span></p>',
                  head=f'Sơ đồ quy trình: {e(p["ten"])}', tag=tag,
                  notes='<ol>' + ''.join(f'<li>{e(fix(s["ten"]))} – {e(fix(s["ai_lam"]))}</li>' for s in steps) + '</ol>')
            for k in mine:
                s = steps[k]
                ts, g = links_for(s, (p['code'], k + 1))
                img = None
                for t in ts:
                    ims = [(a, f) for a, f in IMG_RE.findall(t['body'])
                           if os.path.exists(os.path.join(DOCS, t['group']['slug'], 'img', f))]
                    if ims:
                        a, f = ims[len(ims) // 2]
                        img = (f'../../{t["group"]["slug"]}/img/{f}', a)
                        break
                blocks = []
                for lab, key in (('Mục đích', 'muc_dich'), ('Cần có trước', 'dieu_kien'), ('Kết quả', 'ket_qua')):
                    if s[key]:
                        blocks.append(f'<div class="blk"><b>{lab}</b><p>{e(clip(fix(s[key]), 260))}</p></div>')
                warn = ''
                if s['luu_y']:
                    warn = '<div class="warn"><b>Lưu ý</b><ul>' + ''.join(
                        f'<li>{e(clip(fix(x), 150))}</li>' for x in s['luu_y'][:3]) + '</ul></div>'
                links = ''.join(f'<a href="../../{t["group"]["slug"]}/{t["slug"]}/" target="_blank">'
                                f'{"▶ " if t["videos"] else ""}{e(t["fm"]["tieu_de"])}</a>' for t in ts[:3])
                if not links and g:
                    links = f'<a href="../../{g["slug"]}/" target="_blank">{e(g["title"])}</a>'
                ln = LANES[lanes[k]]
                left = (f'<p class="wholine"><span class="chip lane-{ln[1]}">{e(ln[0].split(":")[0])}</span> {e(fix(s["ai_lam"]))}</p>'
                        + ''.join(blocks) + warn)
                dense = sum(len(s[x] or '') for x in ('muc_dich', 'dieu_kien', 'ket_qua')) + sum(len(x) for x in s['luu_y'][:3]) > 520
                if img:
                    body = (f'<div class="split"><div class="txt">{left}</div><figure><img src="{e(img[0])}" alt="{e(img[1])}" loading="lazy">'
                            f'<figcaption>{e(clip(img[1], 110))}</figcaption></figure></div>')
                else:
                    body = f'<div class="txt full">{left}</div>'
                if links:
                    body += f'<p class="links">Xem cách làm chi tiết (có ảnh, video): {links}</p>'
                notes = []
                for t in ts[:2]:
                    st = [clean_md(m) for m in re.findall(r'(?m)^\s{0,4}\d+\.\s+(.+)$', t['body'])][:12]
                    if st:
                        notes.append(f'<h4>{e(t["fm"]["tieu_de"])}</h4><ol>' + ''.join(f'<li>{e(x)}</li>' for x in st) + '</ol>')
                if s['luu_y']:
                    notes.append('<h4>Lưu ý đầy đủ</h4><ul>' + ''.join(f'<li>{e(fix(x))}</li>' for x in s['luu_y']) + '</ul>')
                d.add('step' + (' dense' if dense else ''), f'Bước {k + 1}. {fix(s["ten"])}', body, tag=tag,
                      head=f'<span class="stepno">Bước {k + 1}/{len(steps)}</span> {e(fix(s["ten"]))}', notes=''.join(notes))
                nstep += 1
            others = [k for k in range(len(steps)) if k not in mine]
            if others:
                rows = ''.join(f'<tr><td>{k + 1}</td><td><span class="chip lane-{LANES[lanes[k]][1]}">{e(LANES[lanes[k]][0].split(":")[0])}</span></td>'
                               f'<td>{e(fix(steps[k]["ten"]))}</td><td>{e(clip(fix(steps[k]["ket_qua"]), 110))}</td></tr>' for k in others)
                d.add('content tablesl', 'Các cấp khác làm gì', f'<p class="lead">Những bước này không do cấp mình làm, nhưng cần biết để phối hợp:</p>'
                      f'<table><tr><th>Bước</th><th>Ai làm</th><th>Việc</th><th>Kết quả</th></tr>{rows}</table>', tag=tag)
            # câu hỏi ôn tập giữa bài: ưu tiên câu về bước cấp mình, khác dạng nhau
            qs = quiz[i - 1]['qs']
            rnd = random.Random(f'deck-{code}-{i}')
            gen = [q for q in qs if q['k'] and q['k'] - 1 in mine]
            rnd.shuffle(gen)
            pick, seen = [], set()
            for q in gen:
                kind = q['q'].split(' ')[0]
                if kind not in seen and q['k'] not in {x['k'] for x in pick}:
                    pick.append(q); seen.add(kind)
                if len(pick) == 2:
                    break
            bk = [q for q in qs if not q['k'] and code in q['aud']]
            if bk:
                pick.append(rnd.choice(bk))
            for n, q in enumerate(pick, 1):
                opts = ''.join(f'<li data-ok="{1 if j == q["a"] else 0}"><b>{"ABCD"[j]}</b> {e(o)}</li>' for j, o in enumerate(q['o']))
                d.add('quiz', f'Câu hỏi ôn tập {n}', f'<p class="q">{e(q["q"])}</p><ol class="opts">{opts}</ol>'
                      f'<div class="why"><b>Giải thích:</b> {e(q["why"])}</div>',
                      head=f'Câu hỏi ôn tập {n}/{len(pick)}', tag=tag,
                      notes='<p>Cho lớp chọn đáp án trước, sau đó bấm vào phương án để hiện đáp án đúng.</p>')
            qt, qi = qr_box(QB, f'#qt-{i:02d}')
            d.add('qlink', f'Quiz quy trình {i:02d}', (
                '<div class="qwrap"><div class="qtext"><h1>Tự kiểm tra trên điện thoại</h1>'
                f'<p>Làm quiz quy trình <b>{e(p["ten"])}</b> (10 câu, đạt từ 80%):</p>{qt}'
                '<p class="sm">Hoặc: mở trang hướng dẫn → tab Đào tạo → Quiz theo quy trình → chọn quy trình.</p></div>'
                f'{qi}</div>'), head=False)
        qt, qi = qr_box(QB, f'#dt-{slug}')
        d.add('qlink end', 'Bài kiểm tra cuối', (
            '<div class="qwrap"><div class="qtext"><h1>Bài kiểm tra cuối buổi</h1>'
            f'<p>20 câu ngẫu nhiên từ các quy trình dành cho <b>{e(aname)}</b>. Đạt từ 80%. '
            f'Làm xong bấm <b>Tải kết quả</b> và gửi cho giảng viên.</p>{qt}</div>{qi}</div>'), head=False)
        d.add('cover end', 'Kết thúc', '<h1>Cảm ơn và hỏi – đáp</h1>'
              '<p class="who">Tra cứu cách làm từng thao tác (có ảnh, video) trên trang Hướng dẫn sử dụng hệ thống POS.</p>',
              head=False)
        write(f'slides/{slug}/index.html', d.html(f'Đào tạo POS – {aname}'))
        stats.append((code, slug, aname, who, len(d.s), len(order), nstep))

    # ---------------- trang danh sách slide
    pg = ['---', 'title: Slide trình chiếu', 'hide:', '  - toc', '---', '', '# Slide trình chiếu theo đối tượng', '',
          'Mỗi bộ slide gồm phần tổng quan, sơ đồ từng quy trình (bước của cấp mình được tô đậm), '
          'một slide cho mỗi bước cấp mình làm (kèm ảnh màn hình) và câu hỏi ôn tập sau mỗi quy trình.', '',
          '<div class="grid cards" markdown>', '']
    for code, slug, aname, who, ns, npr, nst in stats:
        pg += [f'-   :material-presentation-play:{{ .lg }} **{aname}**', '', '    ---', '', f'    {who}', '',
               f'    <span class="meta">{ns} slide · {npr} quy trình · {nst} bước chi tiết</span>', '',
               f'    <a class="md-button md-button--primary" href="../../slides/{slug}/" target="_blank">Trình chiếu</a> '
               f'<a class="md-button" href="../quiz/#dt-{slug}">Bài kiểm tra cuối</a>', '']
    pg += ['</div>', '', '## Cách trình chiếu', '',
           '| Phím | Tác dụng |', '|---|---|',
           '| ++right++ ++space++ ++page-down++ | Slide tiếp theo |', '| ++left++ ++page-up++ | Slide trước |',
           '| ++f++ | Toàn màn hình |', '| ++s++ | Mở cửa sổ ghi chú cho giảng viên (thao tác chi tiết, lưu ý đầy đủ, đồng hồ) |',
           '| ++o++ | Danh sách slide để nhảy nhanh |', '| ++p++ | In / lưu PDF (chọn khổ ngang, bỏ lề) |', '',
           'Trên slide câu hỏi: bấm vào một phương án để hiện đáp án đúng và giải thích. '
           'Trên điện thoại/máy tính bảng: vuốt trái/phải để chuyển slide.', '',
           '!!! tip "Gửi tài liệu trước buổi học"', '',
           '    Mở bộ slide, bấm ++p++ → **Lưu dưới dạng PDF** để có bản PDF gửi học viên.']
    write('dao-tao/slide.md', '\n'.join(pg))

    # ---------------- trang quiz
    qz = ['---', 'title: Quiz theo quy trình', 'hide:', '  - toc', '---', '', '# Quiz theo quy trình và theo đối tượng', '',
          f'Ngân hàng **{nq} câu hỏi** gắn với 13 quy trình nghiệp vụ. Chọn **bài kiểm tra cuối** của đối tượng mình (20 câu) '
          'hoặc quiz của **một quy trình** (10 câu). Đạt khi đúng từ **80%**. Làm xong có thể **tải kết quả** để gửi giảng viên.', '',
          '<div id="qe-app"><p><em>Đang tải quiz…</em></p></div>', '',
          '<script src="../../javascripts/quiz-e2e-data.js"></script>',
          '<script src="../../javascripts/quiz-e2e.js"></script>']
    write('dao-tao/quiz.md', '\n'.join(qz))
    return {'quiz': quiz, 'nq': nq, 'stats': stats}
