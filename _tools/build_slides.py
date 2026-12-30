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
ORDER = {'POS': [1, 3, 4, 5, 2, 7, 6, 8, 9, 10, 11, 12],  # 11/12/2026: bỏ quy trình bán chịu, còn 12
         'TINH': [1, 2, 6, 8, 7, 9, 10, 3, 4, 5, 11, 12],
         'TCT': [1, 2, 6, 8, 7, 9, 10, 3, 4, 5, 11, 12]}
ROLE_JOBS = {
    'POS': ['Mở ca, bán hàng, thu tiền, in biên lai, xuất hoá đơn', 'Đổi trả hàng cho khách',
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
            'Phát hành hoá đơn điện tử (nếu chọn)', 'Tích điểm khách hàng thân thiết']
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
# câu hỏi trong ngân hàng không đưa vào quiz đào tạo: hoá đơn tổng (VNP phát hành hoá đơn theo từng đơn hàng),
# câu hỏi về lịch sử thay đổi / phương án đã bỏ
BANK_SKIP = re.compile(r'(?:hoá|hóa|hoa) đơn tổng|gom (?:hoá|hóa) đơn|ngày gom|bị loại bỏ|đã bỏ|\bt[ừu] \d{1,2}/\d{1,2}/20\d\d|phiên bản', re.I)
CODE_RE = r'(?:CT|FR|BR|UC|NFR|SRS)\s?-\s?\d+(?:\.\d+)*[a-z]?'


def clean_why(t):
    """Bỏ mã quy tắc (FR-/CT-/BR-…) trong phần giải thích đáp án."""
    t = re.sub(rf'^Theo\s+{CODE_RE}(?:\s*(?:,|và)\s*{CODE_RE})*\s*,\s*', '', t or '')
    t = re.sub(rf'\s*\(?\b(?:theo\s+)?{CODE_RE}(?:\s*(?:,|và)\s*{CODE_RE})*\)?', '', t)
    t = re.sub(r'\s{2,}', ' ', t).strip()
    return t[:1].upper() + t[1:]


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
                if BANK_SKIP.search(' '.join([b['q']] + o)):
                    continue
                qs.append({'q': b['q'], 'o': o, 'a': o.index(b['o'][b['a']]), 'why': clean_why(b.get('why', '')),
                           'aud': sorted(aud), 'k': 0})
        out.append({'i': i, 'code': p['code'], 'ten': p['ten'], 'qs': qs})
    return out


# ================================================================== slide (bố cục: slide_design.py)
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
    import quiz_lop
    quiz_lop.sua_ngan_hang(quiz)
    import slide_design
    # đánh dấu nội dung bán chịu / công nợ nhân viên: không lấy vào slide và bài kiểm tra cuối
    for p, qz in zip(procs, quiz):
        if slide_design.is_bc(p['ten']):
            qz['x'] = 1
        for q in qz['qs']:
            if slide_design.is_bc(q['q'], *q['o']):
                q['x'] = 1
    meta = {'auds': [{'code': c, 'slug': sl, 'ten': nm} for c, sl, nm, _ in AUDS], 'procs': quiz}
    write('javascripts/quiz-e2e-data.js', 'window.QUIZ_E2E=' + json.dumps(meta, ensure_ascii=False, separators=(',', ':')) + ';')
    write('javascripts/quiz-lop-data.js', quiz_lop._js('QUIZ_LOP', quiz_lop.du_lieu_lop()))
    nq = sum(len(p['qs']) for p in quiz)

    # ---------------- slide theo đối tượng (bố cục trực quan: _tools/slide_design.py)
    import slide_design
    stats = slide_design.build_decks(AUDS, procs, lanes_all, quiz, fix, links_for, LANES, LANE_ORDER,
                                     DOCS, write, ORDER, qr_box, QB)

    # ---------------- trang danh sách slide
    pg = ['---', 'title: Slide trình chiếu', 'hide:', '  - toc', '---', '', '# Slide trình chiếu theo đối tượng', '',
          'Mỗi bộ slide gồm phần tổng quan dạng mô hình (4 cấp, dòng hàng – tiền – dữ liệu, quy tắc chung), '
          'rồi với mỗi quy trình: sơ đồ workflow (bước của cấp mình nổi bật), thẻ các bước của bạn kèm ảnh màn hình, '
          'và một câu hỏi nhanh có mã QR để học viên làm quiz.', '',
          '<div class="grid cards" markdown>', '']
    for code, slug, aname, who, ns, npr, nst in stats:
        pg += [f'-   :material-presentation-play:{{ .lg }} **{aname}**', '', '    ---', '', f'    {who}', '',
               f'    <span class="meta">{ns} slide · {npr} quy trình · {nst} bước thao tác</span>', '',
               f'    <a class="md-button md-button--primary" href="../../slides/{slug}/" target="_blank">Trình chiếu</a> '
               f'<a class="md-button" href="../quiz/#dt-{slug}">Bài kiểm tra cuối</a>', '']
    pg += ['</div>', '', '## Cách trình chiếu', '',
           'Mở bộ slide bằng nút **Trình chiếu** ở trên. Có thể dùng bàn phím hoặc bấm các nút ở cuối màn hình slide:', '',
           '| Muốn làm gì | Bấm phím trên bàn phím | Hoặc bấm nút trên màn hình |', '|---|---|---|',
           '| Sang slide tiếp theo | <kbd>→</kbd> (mũi tên phải), <kbd>Space</kbd> (phím cách) hoặc <kbd>Page Down</kbd> | **▶** |',
           '| Quay lại slide trước | <kbd>←</kbd> (mũi tên trái) hoặc <kbd>Page Up</kbd> | **◀** |',
           '| Phóng to toàn màn hình | <kbd>F</kbd> — bấm <kbd>F</kbd> lần nữa hoặc <kbd>Esc</kbd> để thoát | **Toàn màn hình (F)** |',
           '| Mở cửa sổ ghi chú cho giảng viên (thao tác chi tiết, lưu ý đầy đủ, đồng hồ) | <kbd>S</kbd> | **Ghi chú (S)** |',
           '| Xem danh sách slide để nhảy nhanh tới slide cần trình bày | <kbd>O</kbd> | **☰ Mục lục** |',
           '| In hoặc lưu thành tệp PDF (chọn khổ ngang, bỏ lề) | <kbd>P</kbd> | **PDF (P)** |', '',
           'Trên slide câu hỏi: bấm vào một phương án để hiện đáp án đúng và giải thích. '
           'Trên điện thoại/máy tính bảng: vuốt trái/phải để chuyển slide.', '',
           '!!! tip "Gửi tài liệu trước buổi học"', '',
           '    Mở bộ slide, bấm phím <kbd>P</kbd> (hoặc nút **PDF (P)**), ở hộp thoại in chọn **Lưu dưới dạng PDF** để có tệp PDF gửi học viên.']
    write('dao-tao/slide.md', '\n'.join(pg))

    # ---------------- trang quiz
    qz = ['---', 'title: Quiz theo quy trình', 'hide:', '  - toc', '---', '', '# Quiz theo quy trình và theo đối tượng', '',
          '**Lớp ngày 08/01/2027:** chọn quiz của từng phần học (8–10 câu) hoặc bài cuối lớp (20 câu).', '',
          f'Ngân hàng **{nq} câu hỏi** gắn với 12 quy trình nghiệp vụ. Chọn **bài kiểm tra cuối** của đối tượng mình (20 câu) '
          'hoặc quiz của **một quy trình** (10 câu). Đạt khi đúng từ **80%**. Làm xong có thể **tải kết quả** để gửi giảng viên.', '',
          '<div id="qe-app"><p><em>Đang tải quiz…</em></p></div>', '',
          '<script src="../../javascripts/quiz-e2e-data.js"></script>',
          '<script src="../../javascripts/quiz-lop-data.js"></script>',
          '<script src="../../javascripts/quiz-e2e.js"></script>']
    write('dao-tao/quiz.md', '\n'.join(qz))
    return {'quiz': quiz, 'nq': nq, 'stats': stats}
