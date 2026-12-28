"""Sinh phần ĐÀO TẠO cho site: tổng quan, lộ trình học, 12 quy trình E2E (đã bỏ bán chịu 11/12/2026) có sơ đồ.

Được build_site.py gọi: build(ctx) với ctx = globals() của build_site.
Dữ liệu quy trình: _tools/daotao_data.json (trích từ bộ Đào tạo 2 bằng make_snapshot.py).
"""
import json, os, re, html

LANES = {
    'POS': ('Điểm bán', 'pos'),
    'TINH': ('Bưu điện tỉnh', 'tinh'),
    'TCT': ('Tổng công ty', 'tct'),
    'CT': ('Cấp trên: Bưu điện tỉnh/xã, Tổng công ty', 'ct'),
    'ALL': ('Mọi cấp', 'all'),
    'SYS': ('Hệ thống tự động', 'sys'),
}
LANE_ORDER = ['POS', 'TINH', 'CT', 'TCT', 'ALL', 'SYS']
# (mã quy trình, nhóm chức năng, mã luồng) -> làn; còn lại dùng quy tắc mặc định
LANE_OVR = {
    ('P01', '02', 'UC-09'): 'ALL', ('P01', '17', 'UC-01'): 'POS',
    ('P02', '30', 'UC-03'): 'CT',
    ('P04', '06', 'UC-05'): 'POS',
    ('P05', '34', 'UC-01'): 'POS', ('P05', '34', 'UC-02'): 'POS',
    ('P06', '23', 'UC-07'): 'POS', ('P06', '23', 'UC-10'): 'TINH', ('P06', '23', 'UC-14/15'): 'TINH',
    ('P06', '23', 'UC-05'): 'TINH', ('P06', '23', 'UC-11'): 'TINH', ('P06', '23', 'UC-12'): 'TCT',
    ('P06', '23', 'TN-02'): 'POS', ('P06', '23', 'TN-03'): 'POS', ('P06', '23', 'TN-04'): 'POS', ('P06', '23', 'UC-03'): 'CT',
    ('P06', '25', 'UC-05'): 'TINH', ('P06', '25', 'UC-06'): 'TCT',
    ('P07', '13', 'UC-06'): 'TINH', ('P07', '13', 'UC-07'): 'CT', ('P07', '04', 'UC-19'): 'POS',
    ('P08', '04', 'UC-08'): 'POS', ('P08', '04', 'UC-09'): 'POS', ('P08', '04', 'UC-16'): 'POS',
    ('P08', '04', 'UC-17'): 'POS', ('P08', '04', 'UC-19'): 'POS',
    ('P12', '06', 'UC-04'): 'SYS',
    ('P13', '36', 'UC-13'): 'TCT', ('P13', '36', 'UC-12'): 'CT',
    ('P13', '36', 'UC-01'): 'ALL', ('P13', '36', 'UC-04'): 'ALL', ('P13', '36', 'UC-07'): 'ALL',
    ('P13', '29', 'UC-01'): 'ALL',
}
# chỉnh tay liên kết bước -> hướng dẫn chi tiết: (mã quy trình, số bước) -> [tiêu đề hướng dẫn | 'g:<mã nhóm>']
STEP_LINKS = {
    ('P01', 6): ['Theo dõi trạng thái đăng nhập của nhân viên'],
    ('P03', 3): ['Mở ca bán hàng'],
    ('P03', 5): ['Mở màn hình thanh toán và chọn hình thức thu tiền', 'Thu tiền mặt và trả lại tiền thừa',
                 'Thu bằng chuyển khoản', 'Thu bằng quét mã QR'],
    ('P03', 6): ['Bật xuất hoá đơn điện tử và nhập thông tin xuất hoá đơn'],
    ('P03', 8): ['Chốt ca và xử lý lệch quỹ tiền mặt'],
    ('P06', 2): ['Kết ca và bàn giao tiền cho ca sau', 'Chốt ca và xử lý lệch quỹ tiền mặt'],
    ('P06', 16): ['g:25'], ('P06', 17): ['g:25'],
    ('P08', 5): ['Điều hành phiên và chốt phiên kiểm kho'],
    ('P07', 1): ['Khai báo hợp đồng nhà cung cấp mới', 'Phê duyệt, ngừng kích hoạt và kích hoạt lại hợp đồng'],
    ('P10', 1): ['Khai báo hợp đồng nhà cung cấp mới', 'Phê duyệt, ngừng kích hoạt và kích hoạt lại hợp đồng'],
    ('P10', 2): ['Gán thêm mặt hàng cho nhà cung cấp'],
    ('P10', 3): ['Tạo và gửi đơn đặt hàng nhà cung cấp'],
    ('P10', 4): ['Nhập hàng theo đơn đặt hàng, nhiều đợt'],
    ('P10', 5): ['g:18_1'],
}
POS_WORDS = re.compile(r'điểm bán|thu ngân|giao dịch viên|bán hàng|trực ca|kho tại điểm', re.I)
FIX = [(r'Đăng nhập SSO', 'Đăng nhập lần đầu'), (r'cổng SSO', 'cổng đăng nhập tập trung'),
       (r'\bSSO\b', 'cổng đăng nhập tập trung'), (r'hoá đơn XML', 'hoá đơn điện tử (tệp XML)'),
       (r'nhân viên được cấp một vai trò', 'nhân viên để cấp vai trò')]
ICON = {'P01': ':material-sitemap:', 'P02': ':material-tag-multiple:', 'P03': ':material-cash-register:',
        'P04': ':material-swap-horizontal:', 'P05': ':material-account-cash:', 'P06': ':material-bank-transfer:',
        'P07': ':material-truck-delivery:', 'P08': ':material-warehouse:', 'P09': ':material-truck-fast-outline:',
        'P10': ':material-handshake:', 'P11': ':material-truck:', 'P12': ':material-calculator-variant:',
        'P13': ':material-chart-line:'}
SHORT = {'TCT': 'Tổng công ty', 'TINH': 'Bưu điện tỉnh/xã', 'POS': 'Điểm bán'}


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    return s


def lane_of(pcode, st):
    k = (pcode, st['nn'], st['uc'])
    if k in LANE_OVR:
        return LANE_OVR[k]
    aud, who = st['aud'], st['ai_lam']
    if who.lower().startswith('hệ thống'):
        return 'SYS'
    if 'mọi cấp' in who.lower():
        return 'ALL'
    if aud == ['POS']:
        return 'POS'
    if aud == ['TCT']:
        return 'TCT'
    if 'POS' in aud and POS_WORDS.search(who.split(',')[0]):
        return 'POS'
    return 'CT'


STOP = {'và', 'của', 'cho', 'các', 'một', 'theo', 'trong', 'với', 'khi', 'đã', 'được', 'hoặc', 'từ', 'lên', 'về', 'sang'}


def words(s):
    return {w for w in re.findall(r'\w+', s.lower().replace('hoá', 'hóa').replace('huỷ', 'hủy')) if w not in STOP and len(w) > 1}


def wrap(s, n=24):
    out, line = [], ''
    for w in s.split():
        if line and len(line) + 1 + len(w) > n:
            out.append(line); line = w
        else:
            line = (line + ' ' + w).strip()
    out.append(line)
    return '<br/>'.join(out)


def mq(s):
    return s.replace('"', '#quot;')


def build(ctx):
    OUT, DOCS, write = ctx['OUT'], ctx['DOCS'], ctx['write']
    groups, tasks_by_id = ctx['groups'], ctx['tasks_by_id']
    path = os.path.join(OUT, '_tools', 'daotao_data.json')
    if not os.path.exists(path):
        return []
    data = json.load(open(path, encoding='utf-8'))
    procs = data['procs']

    # --- ghép bước quy trình -> trang hướng dẫn chi tiết (theo nguồn của từng hướng dẫn)
    by_src, by_nn = {}, {}
    for t in tasks_by_id.values():
        src = t['fm'].get('srs_nguon', '')
        m = re.match(r'srs(\d+)_[^#]*(?:#(.+))?$', src)
        if not m:
            continue
        nn, uc = m.group(1), m.group(2)
        by_nn.setdefault(nn, {}).setdefault(t['group']['code'], 0)
        by_nn[nn][t['group']['code']] += 1
        if uc:
            by_src.setdefault((nn, uc), []).append(t)

    by_title = {}
    for t in tasks_by_id.values():
        by_title.setdefault(t['fm']['tieu_de'], t)

    def links_for(st, key=None):
        if key in STEP_LINKS:
            ov = STEP_LINKS[key]
            if ov[0].startswith('g:'):
                return [], groups[ov[0][2:]]
            miss = [x for x in ov if x not in by_title]
            assert not miss, ('STEP_LINKS không tìm thấy', key, miss)
            return [by_title[x] for x in ov], None
        ucs = [st['uc']]
        m = re.match(r'UC-(\d+)/(\d+)$', st['uc'])
        if m:
            ucs = ['UC-%02d' % int(m.group(1)), 'UC-%02d' % int(m.group(2))]
        ts = [t for u in ucs for t in by_src.get((st['nn'], u), [])]
        ts.sort(key=lambda t: (t['group']['code'], t['order']))
        if ts:
            return ts[:4], None
        # không khớp theo nguồn: so khớp tên bước với tên hướng dẫn trong các nhóm cùng nguồn
        want = words(fix(st['ten']) + ' ' + st['muc_dich'][:80])
        name = words(fix(st['ten']))
        cands = [t for c in by_nn.get(st['nn'], {}) for t in groups[c]['tasks']]
        scored = sorted(((len(name & words(t['fm']['tieu_de'])) / max(1, len(name)),
                          len(want & words(t['fm']['tieu_de'] + ' ' + ' '.join(t['fm'].get('tu_khoa', [])))), t)
                         for t in cands), key=lambda x: (x[0], x[1]), reverse=True)
        if scored and scored[0][0] >= 0.5:
            return [scored[0][2]], None
        g = max(by_nn.get(st['nn'], {'': 0}).items(), key=lambda x: x[1])[0]
        return [], groups.get(g)

    rel = '../'  # trang quy trình nằm ở docs/dao-tao/

    def task_link(t):
        return f"[{t['fm']['tieu_de']}]({rel}{t['group']['slug']}/{t['slug']}.md)" + \
               (' :material-play-circle:{ .vid-ico title="Có video" }' if t['videos'] else '')

    nav = []
    proc_pages = []
    for i, p in enumerate(procs, 1):
        slug = f"quy-trinh-{i:02d}"
        steps = p['buoc']
        lanes = [lane_of(p['code'], s) for s in steps]
        roles = sorted({a for s in steps for a in s['aud']}, key=['TCT', 'TINH', 'POS'].index)
        # ---- sơ đồ
        mer = ['```mermaid', 'flowchart TB']
        for ln in LANE_ORDER:
            ids = [k for k, l in enumerate(lanes) if l == ln]
            if not ids:
                continue
            name, cls = LANES[ln]
            mer.append(f'  subgraph L_{ln}["{name}"]')
            for k in ids:
                mer.append(f'    S{k + 1}["<b>{k + 1}</b> · {mq(wrap(fix(steps[k]["ten"]), 22))}"]:::{cls}')
            mer.append('  end')
        mer.append('  ' + ' --> '.join(f'S{k + 1}' for k in range(len(steps))))
        mer += ['  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060',
                '  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060',
                '  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060',
                '  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060',
                '  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F',
                '  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3', '```']
        # ---- bảng tóm tắt
        tbl = ['| Bước | Ai làm | Việc cần làm | Kết quả |', '|:-:|---|---|---|']
        for k, s in enumerate(steps):
            tbl.append(f"| [{k + 1}](#buoc-{k + 1}) | {LANES[lanes[k]][0]} | {fix(s['ten'])} | "
                       f"{fix(s['ket_qua']).replace('|', '/')} |")
        # ---- chi tiết từng bước
        det = []
        for k, s in enumerate(steps):
            ts, g = links_for(s, (p['code'], k + 1))
            det += [f'### Bước {k + 1}. {fix(s["ten"])} {{ #buoc-{k + 1} }}', '',
                    f'<span class="lane-chip lane-{LANES[lanes[k]][1]}">{LANES[lanes[k]][0]}</span> '
                    f'<span class="who">{html.escape(fix(s["ai_lam"]))}</span>', '']
            if s['muc_dich']:
                det += [f'**Mục đích:** {fix(s["muc_dich"])}', '']
            if s['dieu_kien']:
                det += [f'**Cần có trước:** {fix(s["dieu_kien"])}', '']
            if s['ket_qua']:
                det += [f'**Kết quả:** {fix(s["ket_qua"])}', '']
            if s['luu_y']:
                det += ['!!! warning "Lưu ý"', '']
                det += [f'    - {fix(x)}' for x in s['luu_y']] + ['']
            if ts:
                det += ['**Xem cách làm chi tiết:** ' + ' · '.join(task_link(t) for t in ts), '']
            elif g:
                det += [f"**Xem cách làm chi tiết:** nhóm [{g['title']}]({rel}{g['slug']}/index.md)", '']
        role_txt = ' '.join(f'<span class="role-chip">{SHORT[r]}</span>' for r in roles)
        page = ['---', f'title: "Quy trình {i}. {p["ten"]}"', '---', '',
                f'# {p["ten"]}', '',
                f'<span class="doc-code">Quy trình E2E {i:02d} / {len(procs):02d}</span>', '',
                '| Thông tin | Nội dung |', '|---|---|',
                f'| **Mục tiêu** | {fix(p["muc_tieu"])} |',
                f'| **Các cấp tham gia** | {role_txt} |',
                f'| **Số bước** | {len(steps)} bước |', '',
                '## Sơ đồ quy trình', '',
                'Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. '
                'Đi theo mũi tên từ bước 1 đến bước cuối.', '',
                *mer, '',
                '<div class="lane-legend">' + ''.join(
                    f'<span class="lane-chip lane-{LANES[l][1]}">{LANES[l][0]}</span>'
                    for l in LANE_ORDER if l in lanes) + '</div>', '',
                '## Tóm tắt các bước', '', *tbl, '',
                '## Chi tiết từng bước', '', *det, '',
                '## Tự kiểm tra', '',
                f'<a class="md-button md-button--primary" href="../quiz/#qt-{i:02d}">Làm quiz quy trình này (10 câu)</a> '
                '<a class="md-button" href="../slide/">Slide trình chiếu</a>']
        write(f'dao-tao/{slug}.md', '\n'.join(page))
        proc_pages.append((i, p, slug, roles, len(steps)))
        nav.append((f'{i}. {p["ten"]}', f'dao-tao/{slug}.md'))

    # ---------------------------------------------------------------- trang chủ đào tạo
    def proc_card(i, p, slug, roles, n, prefix=''):
        return [f'-   {ICON.get(p["code"], ":material-sitemap:")}{{ .lg }} <span class="code">{i:02d}</span> **{p["ten"]}**', '',
                '    ---', '', f'    {fix(p["muc_tieu"])}', '',
                f'    <span class="meta">{n} bước · ' + ', '.join(SHORT[r] for r in roles) + '</span>', '',
                f'    [:octicons-arrow-right-24: Xem quy trình]({prefix}{slug}.md)', '']

    import build_lop
    idx = ['---', 'title: Đào tạo', '---', '', '# Tài liệu đào tạo hệ thống POS', '',
           'Phần này dành cho **học viên**: đọc theo thứ tự để hiểu hệ thống trước, rồi đi qua từng quy trình nghiệp vụ '
           'từ đầu đến cuối (E2E). Khi cần cách bấm cụ thể, mỗi bước đều có liên kết sang **hướng dẫn chi tiết** (có ảnh và video).', '',
           '<div class="grid cards" markdown>', '',
           '-   :material-numeric-1-circle:{ .lg } **Tổng quan hệ thống**', '', '    ---', '',
           '    POS gồm những gì, bốn cấp tổ chức, ai làm gì, dữ liệu hàng – tiền đi như thế nào.', '',
           '    [:octicons-arrow-right-24: Bắt đầu đọc](tong-quan.md)', '',
           '-   :material-numeric-2-circle:{ .lg } **Lộ trình học theo vai trò**', '', '    ---', '',
           '    Học viên Tổng công ty, Bưu điện tỉnh/xã, điểm bán cần học những quy trình nào, theo thứ tự nào.', '',
           '    [:octicons-arrow-right-24: Xem lộ trình](lo-trinh.md)', '',
           '-   :material-numeric-3-circle:{ .lg } **Quy trình nghiệp vụ E2E**', '', '    ---', '',
           f'    {len(procs)} quy trình xuyên suốt, mỗi quy trình có sơ đồ theo cấp và bảng bước.', '',
           '    [:octicons-arrow-right-24: Xem danh sách](#cac-quy-trinh-nghiep-vu-e2e)', '',
           '-   :material-numeric-4-circle:{ .lg } **Ôn tập và kiểm tra**', '', '    ---', '',
           '    Quiz theo từng quy trình và bài kiểm tra cuối theo đối tượng, chấm điểm, tải kết quả.', '',
           '    [:octicons-arrow-right-24: Làm quiz](quiz.md) · [Ngân hàng câu hỏi theo phân hệ](../kiem-tra.md)', '',
           '-   :material-presentation-play:{ .lg } **Slide trình chiếu**', '', '    ---', '',
           '    Bộ slide cho giảng viên theo từng đối tượng: Điểm bán, Bưu điện tỉnh/xã, Tổng công ty.', '',
           '    [:octicons-arrow-right-24: Mở slide](slide.md)', '',
           *build_lop.CARD,
           '</div>', '', '## Các quy trình nghiệp vụ E2E', '', '<div class="grid cards" markdown>', '']
    for pp in proc_pages:
        idx += proc_card(*pp)
    idx += ['</div>']
    write('dao-tao/index.md', '\n'.join(idx))

    # ---------------------------------------------------------------- lộ trình
    sess = data.get('sess', [])
    lt = ['---', 'title: Lộ trình học', '---', '', '# Lộ trình học theo vai trò', '',
          'Mỗi học viên học **Tổng quan hệ thống** trước, sau đó học các quy trình có cấp của mình tham gia. '
          'Quy trình đánh dấu :material-star:{ .star } là quy trình cấp đó làm nhiều bước nhất – nên học kỹ và thực hành.', '']
    tabs = []
    for r in ('TCT', 'TINH', 'POS'):
        rows = []
        for i, p, slug, roles, n in proc_pages:
            mine = [s for s in p['buoc'] if r in s['aud']]
            if not mine:
                continue
            star = ' :material-star:{ .star }' if len(mine) * 2 >= len(p['buoc']) else ''
            rows.append(f'| {i:02d} | [{p["ten"]}]({slug}.md){star} | {len(mine)}/{len(p["buoc"])} |')
        tabs += [f'=== "{SHORT[r]}"', '',
                 f'    1. [Tổng quan hệ thống](tong-quan.md) – bắt buộc.',
                 f'    2. Các quy trình sau (theo thứ tự):', '',
                 '    | # | Quy trình | Số bước cấp này làm |', '    |:-:|---|:-:|',
                 *['    ' + x for x in rows], '',
                 f'    3. Tra cứu thêm các thao tác riêng của cấp mình tại [Hướng dẫn theo vai trò](../vai-tro/index.md).',
                 '    4. Làm [bài kiểm tra](../kiem-tra.md) theo phân hệ đã học.', '']
    lt += tabs
    if sess:
        lt += ['## Chương trình đào tạo tập trung (2 ngày)', '',
               '| Ngày | Thời gian | Nội dung | Quy trình học |', '|---|---|---|---|']
        for day, tm, name, ps, _lab in sess:
            lt.append(f'| {day.title()} | {tm} | {name.split("– ", 1)[-1]} | ' +
                      '<br>'.join(f'[{proc_pages[k - 1][1]["ten"]}]({proc_pages[k - 1][2]}.md)' for k in ps) + ' |')
        lt += ['', 'Mỗi phần gồm: giảng giải theo sơ đồ quy trình → trình chiếu thao tác (xem video ở trang hướng dẫn chi tiết) '
               '→ học viên thực hành trên hệ thống đào tạo → ôn tập bằng bài kiểm tra.']
    write('dao-tao/lo-trinh.md', '\n'.join(lt))

    # ---------------------------------------------------------------- tổng quan
    g = {c: groups[c] for c in groups}

    def gl(c, txt=None):
        return f"[{txt or g[c]['title']}]({rel}{g[c]['slug']}/index.md)"

    fm = ['| Mảng | Gồm các nhóm chức năng |', '|---|---|']
    for _slug, _title, _icon, _codes in ctx['CATEGORIES']:
        _ls = [gl(c, g[c]['title'].split('. ', 1)[-1]) for c in _codes if c in g]
        if _ls:
            fm.append(f'| {_icon} **{_title}** | ' + ' · '.join(_ls) + ' |')
    fmap = '\n'.join(fm)

    def pl(k, txt=None):
        i, p, slug, roles, n = proc_pages[k - 1]
        return f'[{txt or p["ten"]}]({slug}.md)'

    tq = f'''---
title: Tổng quan hệ thống
---

# Tổng quan hệ thống POS

<span class="doc-code">Bài 1 · Đọc trước khi học các quy trình</span>

## 1. Hệ thống POS là gì?

POS là hệ thống quản lý **bán hàng và vận hành chuỗi điểm bán** của Bưu điện Việt Nam (quy mô khoảng 11.000 điểm bán tại 34 tỉnh).
Mọi việc – từ khai báo sản phẩm, mua hàng, nhập kho, bán tại quầy, thu tiền, đến nộp tiền về tỉnh, về Tổng công ty và báo cáo –
đều làm trên **một hệ thống chung**, dữ liệu tự chuyển giữa các bước.

Người dùng làm việc trên hai phần:

| Phần | Ai dùng | Dùng để làm gì |
|---|---|---|
| **Màn hình bán hàng** | Thu ngân, giao dịch viên, nhân viên điểm bán | Mở ca, bán hàng, thu tiền, in biên lai, xuất hoá đơn, đổi trả, chốt ca |
| **Trang quản trị** (trên trình duyệt web) | Tổng công ty, Bưu điện tỉnh, Bưu điện xã, quản lý điểm bán | Thiết lập tổ chức, sản phẩm, giá, khuyến mại, mua hàng, kho, tiền – công nợ, kế toán, báo cáo |

## 2. Bốn cấp tổ chức

```mermaid
flowchart TD
  TCT["<b>Cấp 1 · Tổng công ty</b><br/>Dữ liệu gốc · cấu hình · hạn mức duyệt<br/>giao chỉ tiêu · quyết toán nội bộ"]:::tct
  T["<b>Cấp 2 · Bưu điện tỉnh</b><br/>Kho tỉnh · gộp đề xuất · sản phẩm tự doanh<br/>xác nhận tiền · nộp tiền lên Tổng công ty"]:::tinh
  X["<b>Cấp 3 · Bưu điện xã</b><br/>Duyệt phiếu cấp xã · bảng giá cấp xã<br/>theo dõi điểm bán thuộc xã"]:::tinh
  D["<b>Cấp 4 · Điểm bán</b><br/>Mở ca · bán hàng · thu tiền<br/>nhập/kiểm kho · đề xuất đặt hàng · chốt ca"]:::pos
  TCT --> T --> X --> D
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
```

- Cấp trên **xem được** dữ liệu của các cấp dưới mình; tỉnh này **không xem được** tỉnh khác.
- Mỗi điểm bán là **một kho riêng**; hàng đi giữa các kho phải có phiếu.
- Mỗi người dùng được gán **vai trò** tại một đơn vị; vai trò quyết định menu và nút bấm người đó nhìn thấy.

## 3. Ai làm gì trên hệ thống

| Cấp | Người dùng tiêu biểu | Việc chính |
|---|---|---|
| **Tổng công ty** | Lãnh đạo, các ban nghiệp vụ, kế toán, quản trị hệ thống | Dựng cây tổ chức, phân quyền; sản phẩm dùng chung, nhà cung cấp, hợp đồng; cấu hình hệ thống; giao chỉ tiêu; phê duyệt quyết toán công nợ nội bộ; theo dõi báo cáo toàn mạng |
| **Bưu điện tỉnh / xã** | Quản lý kinh doanh, mua hàng, kho, đối soát, kế toán, thủ quỹ, lãnh đạo đơn vị | Mở điểm bán, khai báo nhân viên; bảng giá, khuyến mại trong phạm vi; duyệt và gộp đề xuất, đặt hàng, nhập – chuyển hàng; xác nhận tiền thực thu, nộp tiền lên Tổng công ty; kế toán, báo cáo tỉnh |
| **Điểm bán** | Quản lý điểm bán, thu ngân / giao dịch viên, nhân viên kho | Mở ca, bán hàng, thu tiền, đổi trả; nộp tiền, chốt ngày; nhận hàng, kiểm kho; đề xuất đặt hàng, trả hàng nhà cung cấp |

## 4. Bức tranh toàn cảnh: hàng – tiền – dữ liệu

Toàn bộ nghiệp vụ được gói trong **12 quy trình xuyên suốt (E2E)**. Sơ đồ dưới cho thấy quy trình nào đi trước, quy trình nào nhận kết quả của quy trình nào.

```mermaid
flowchart TB
  P1["01 · Thiết lập mạng lưới,<br/>nhân sự, quầy bán"]:::tct
  P2["02 · Sản phẩm, giá,<br/>khuyến mại xuống quầy"]:::tct
  P7["06 · Đặt hàng NCC →<br/>nhập kho → thanh toán"]:::tinh
  P8["07 · Kho: nhập, chuyển,<br/>kiểm kho, chốt tồn"]:::tinh
  P9["08 · Trả hàng<br/>nhà cung cấp"]:::tinh
  P10["09 · Hàng ký gửi"]:::tinh
  P11["10 · Giao hàng –<br/>vận chuyển"]:::tinh
  P3["03 · Một ca bán hàng<br/>tại quầy"]:::pos
  P4["04 · Đổi trả hàng"]:::pos
  P6["05 · Tiền bán hàng:<br/>điểm bán → tỉnh → TCT"]:::pos
  P12["11 · Hoá đơn điện tử,<br/>kế toán, đồng bộ CAS"]:::tct
  P13["12 · Chỉ tiêu và<br/>báo cáo điều hành"]:::tct
  P1 --> P2 --> P3
  P1 --> P7 --> P8 --> P3
  P8 --> P9
  P10 --> P8
  P7 --> P11
  P3 --> P4
  P3 -- "tiền" --> P6
  P3 -- "hoá đơn, chứng từ" --> P12
  P6 --> P12
  P12 --> P13
  P3 -- "doanh thu" --> P13
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
```

<div class="lane-legend"><span class="lane-chip lane-tct">Chủ yếu Tổng công ty / kế toán</span><span class="lane-chip lane-ct">Chủ yếu cấp trên (tỉnh/xã)</span><span class="lane-chip lane-pos">Chủ yếu điểm bán</span></div>

| Dòng chảy | Đi qua các quy trình |
|---|---|
| **Hàng hoá** | {pl(2, "Sản phẩm – giá – khuyến mại")} → {pl(6, "Đặt hàng nhà cung cấp")} → {pl(7, "Nhập, chuyển kho")} → {pl(3, "Bán tại quầy")} → {pl(4, "Đổi trả")} / {pl(8, "Trả hàng NCC")} |
| **Tiền** | {pl(3, "Thu tiền tại quầy")} → {pl(5, "Nộp tiền điểm bán → tỉnh → Tổng công ty")} ; {pl(6, "Thanh toán nhà cung cấp")} |
| **Chứng từ, số liệu** | Hoá đơn, phiếu thu, phiếu kho → {pl(11, "Kế toán, đồng bộ CAS")} → {pl(12, "Báo cáo điều hành")} |

## 5. Một lần bấm "Xác nhận thanh toán" ở quầy

Đây là thao tác quan trọng nhất của hệ thống. Khi thu ngân bấm **Xác nhận thanh toán**, hệ thống tự làm cùng lúc:

```mermaid
flowchart LR
  A["Thu ngân bấm<br/><b>Xác nhận thanh toán</b>"]:::pos --> B["Kiểm tra tồn kho<br/>lần cuối"]:::sys
  B --> C["Trừ tồn kho<br/>của điểm bán"]:::sys
  B --> D["Sinh phiếu thu<br/>vào sổ quỹ quầy"]:::sys
  B --> E["Phát hành hoá đơn<br/>điện tử (nếu chọn)"]:::sys
  B --> F["Tích điểm khách hàng<br/>thân thiết"]:::sys
  C & D & E & F --> H["Cộng vào số liệu ca<br/>→ báo cáo"]:::all
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef sys fill:#F1F1F1,stroke:#888,color:#333
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
```

Vì vậy: không đủ hàng thì hệ thống **chặn** thanh toán; phiếu thu sinh tự động **không sửa, không xoá** được; mọi số liệu ca, ngày, tháng đều lấy từ các đơn đã thanh toán.

## 6. Sáu quy tắc chung cần nhớ

| # | Quy tắc | Nghĩa là |
|:-:|---|---|
| 1 | Dữ liệu gốc tập trung | Sản phẩm dùng chung do Tổng công ty tạo; tỉnh chỉ tạo **sản phẩm tự doanh** của tỉnh |
| 2 | Người lập khác người duyệt | Bảng giá, khuyến mại, đề xuất mua hàng, điều chỉnh công nợ, hợp đồng phải có người khác duyệt |
| 3 | Không xoá cứng | Điểm bán thì **tạm ngừng**, nhân viên thì **khoá tài khoản**, chứng từ sai thì lập chứng từ điều chỉnh |
| 4 | Mọi thay đổi đều được lưu vết | Ai sửa, lúc nào, giá trị cũ – mới: xem ở {gl("33", "Lịch sử thao tác người dùng")} |
| 5 | Mỗi điểm bán một kho | Chuyển hàng giữa các kho phải có phiếu chuyển và xác nhận nhận hàng |
| 6 | Đã chốt là khoá | Ca đã chốt không sửa; kỳ kho đã chốt không ghi thêm phiếu |

## 7. Bản đồ chức năng

Các chức năng của hệ thống xếp theo 8 mảng; bấm vào tên nhóm để xem các thao tác chi tiết:

{fmap}

## 8. Thuật ngữ

| Từ | Nghĩa đơn giản |
|---|---|
| Trang quản trị | Phần làm việc trên trình duyệt web dành cho quản lý các cấp |
| Màn hình bán hàng | Phần dùng tại quầy để bán và thu tiền |
| Hub | Đơn vị kho trung chuyển (cấp Tổng công ty hoặc tỉnh), không bán lẻ tại quầy |
| Sản phẩm tự doanh | Mặt hàng do tỉnh tự khai báo, chỉ bán trong tỉnh |
| Vai trò | Gói chức năng gán cho một người tại một đơn vị |
| Ca / Quầy | Ca là khoảng thời gian làm việc; quầy là nơi thu tiền, mỗi quầy có quỹ tiền mặt riêng |
| Tạm chốt / Chốt ca | Hai bước cuối ca: đếm tiền, xem chênh lệch → khoá số liệu ca |
| Phiếu đề xuất | Yêu cầu mua hàng của điểm bán, phải được cấp trên duyệt theo hạn mức |
| Đơn đặt hàng | Đơn gửi nhà cung cấp sau khi đề xuất được duyệt |
| Đối soát hoá đơn | So hoá đơn của nhà cung cấp với đơn đặt hàng và phiếu nhập kho |
| Định mức tồn tối thiểu / tối đa | Mức tồn để hệ thống cảnh báo sắp hết hoặc tồn quá nhiều |
| CAS | Phần mềm kế toán; chứng từ bán hàng được tự động gửi sang |

[Tiếp theo: Lộ trình học theo vai trò :material-arrow-right:](lo-trinh.md){{ .md-button .md-button--primary }}
'''
    write('dao-tao/tong-quan.md', tq)
    write(f'dao-tao/{build_lop.SLUG}.md', build_lop.page())
    import build_slides
    build_slides.build(ctx, {'procs': procs, 'fix': fix, 'links_for': links_for, 'LANES': LANES,
                             'LANE_ORDER': LANE_ORDER, 'lane_of': lane_of, 'proc_pages': proc_pages})
    return [('Giới thiệu', 'dao-tao/index.md'), build_lop.NAV, ('Tổng quan hệ thống', 'dao-tao/tong-quan.md'),
            ('Lộ trình học', 'dao-tao/lo-trinh.md'), ('Quy trình E2E', nav),
            ('Slide trình chiếu', 'dao-tao/slide.md'), ('Quiz theo quy trình', 'dao-tao/quiz.md')]
