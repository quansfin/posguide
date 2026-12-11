#!/usr/bin/env python3
"""Sinh site MkDocs Material từ thư mục hdsh_tasks (các file .md hướng dẫn theo thao tác).

Dùng: python3 build_site.py <thư_mục_hdsh_tasks> <thư_mục_repo_đầu_ra> [videos.json] [digest_dir]
- Chỉ ghi lại docs/ (trừ docs/**/img/ — ảnh người dùng chép vào được giữ nguyên).
"""
import json, os, re, shutil, sys, html, glob, csv
from collections import defaultdict, OrderedDict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import overrides  # ghi đè nội dung (góp ý VNP), không sửa nguồn Drive

SRC, OUT = sys.argv[1], sys.argv[2]
VIDEOS = sys.argv[3] if len(sys.argv) > 3 else None
DIGEST = sys.argv[4] if len(sys.argv) > 4 else None
DOCS = os.path.join(OUT, 'docs')

# ---------------------------------------------------------------- danh mục nhóm
TITLES = {
    '01': 'Quản lý điểm bán', '02': 'Quản lý nhân viên',
    '03a': 'Quản lý ca và lịch làm việc', '03b': 'Ca làm việc của nhân viên',
    '04_1': 'Cảnh báo tồn kho', '04_2': 'Tồn kho đầu kỳ', '04_3': 'Nhập, xuất và chuyển kho',
    '04_4': 'Kiểm kho', '04_5': 'Quản lý tồn kho', '06': 'Hóa đơn điện tử',
    '07_1': 'Cấu hình chung', '07_2': 'Cấu hình kho', '07_3': 'Cấu hình đơn hàng và thanh toán',
    '07_4': 'Cấu hình vận hành', '08': 'Quản lý sản phẩm', '09': 'Sản phẩm sản xuất',
    '10': 'Bảng giá bán sản phẩm', '11': 'Khuyến mại',
    '12_1': 'Hồ sơ nhà cung cấp', '12_2': 'Sản phẩm và bảng giá nhà cung cấp',
    '12_3': 'Công nợ nhà cung cấp', '12_4': 'Hợp đồng và khuyến mại nhà cung cấp',
    '13_1': 'Phiếu đề xuất và phê duyệt', '13_2': 'Gộp, tách và điều phối đề xuất',
    '13_3': 'Đặt hàng và nhập hàng', '14_1': 'Lập và duyệt phiếu xuất trả',
    '14_2': 'Gom, tách và xử lý hàng trả', '14_3': 'Hóa đơn hàng trả lại',
    '15': 'Quản lý vận chuyển', '16': 'Hàng ký gửi', '17': 'Quản lý quầy thu ngân',
    '18_1': 'Bán hàng tại quầy', '18_2': 'Khách hàng và ưu đãi trên đơn',
    '18_3': 'Thanh toán và biên lai', '18_4': 'Quản lý đơn hàng', '18_5': 'Đổi trả hàng',
    '19': 'Quản lý khách hàng', '20': 'Khách hàng thân thiết',
    '23': 'Công nợ điểm bán – tỉnh', '24': 'Công nợ nhân viên', '25': 'Công nợ tỉnh – Tổng công ty',
    '26': 'Phiếu thu', '27': 'Đối soát hóa đơn', '28': 'Kế toán', '29': 'Báo cáo',
    '30': 'Báo cáo chương trình khuyến mại', '31': 'Quản lý phân quyền', '32': 'Mô hình tổ chức',
    '33': 'Lịch sử thao tác người dùng', '34': 'Công nợ khách hàng', '35': 'Tách, gộp đơn vị',
    '36': 'Báo cáo kinh doanh ngày', '37': 'Đồng bộ chứng từ sang CAS',
}
CATEGORIES = [
    ('ban-hang', 'Bán hàng tại điểm bán', ':material-cash-register:',
     ['03b', '17', '18_1', '18_2', '18_3', '18_4', '18_5']),
    ('khach-hang', 'Khách hàng, giá và khuyến mại', ':material-account-heart:',
     ['19', '20', '11', '10']),
    ('san-pham-kho', 'Sản phẩm và kho hàng', ':material-warehouse:',
     ['08', '09', '04_1', '04_2', '04_3', '04_4', '04_5', '15']),
    ('mua-hang', 'Mua hàng và nhà cung cấp', ':material-truck-delivery:',
     ['12_1', '12_2', '12_3', '12_4', '13_1', '13_2', '13_3', '14_1', '14_2', '14_3', '16']),
    ('tien-ke-toan', 'Tiền, công nợ, hóa đơn và kế toán', ':material-calculator-variant:',
     ['23', '24', '25', '34', '26', '06', '27', '28', '37']),
    ('bao-cao', 'Báo cáo', ':material-chart-box:', ['36', '29', '30']),
    ('to-chuc', 'Tổ chức, nhân sự và phân quyền', ':material-sitemap:',
     ['32', '35', '01', '02', '03a', '31', '33']),
    ('cau-hinh', 'Cấu hình hệ thống', ':material-cog:', ['07_1', '07_2', '07_3', '07_4']),
]
ROLES = OrderedDict([
    ('TONG_CONG_TY', ('tong-cong-ty', 'Tổng công ty', ':material-office-building:')),
    ('BUU_DIEN_TINH', ('buu-dien-tinh', 'Bưu điện tỉnh', ':material-city:')),
    ('BUU_DIEN_XA', ('buu-dien-xa', 'Bưu điện xã', ':material-home-city:')),
    ('DIEM_BAN', ('diem-ban', 'Điểm bán', ':material-storefront:')),
])
ROLE_ALIAS = {'CUA_HANG': 'DIEM_BAN'}
EXTRA_ROLE = {'ke_toan': 'Kế toán', 'nhan_vien_mua_hang': 'Nhân viên mua hàng'}
GROUP_VIDEO_LABEL = {
    ('04_3', 'nhap_kho'): 'Nhập kho và xuất hủy', ('04_3', 'chuyen_kho'): 'Chuyển kho',
    ('19', 'tra_cuu_thong_tin_khach_hang'): 'Tra cứu thông tin khách hàng',
    ('19', 'quan_ly_thong_tin_khach_hang'): 'Quản lý thông tin khách hàng',
}


def code_disp(c):
    return c.replace('_', '.')


def slugify(s):
    return s.replace('_', '-').lower()


# ---------------------------------------------------------------- đọc nguồn
def parse_fm(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    fm = {}
    for line in m.group(1).splitlines():
        k, v = line.split(':', 1)
        v = v.strip()
        if v.startswith('['):
            v = [x.strip() for x in v[1:-1].split(',') if x.strip()]
        fm[k.strip()] = v
    return fm, text[m.end():]


groups = OrderedDict()   # code -> dict
tasks_by_id = {}
for d in sorted(os.listdir(SRC)):
    p = os.path.join(SRC, d)
    m = re.match(r'hdsd(\d+[ab]?(?:_\d+)?)_(.+)$', d)
    if not os.path.isdir(p) or not m:
        continue
    code = m.group(1)
    if code in overrides.SKIP_GROUPS:
        continue
    assert code in TITLES, code
    g = {'code': code, 'folder': d, 'slug': slugify(code + '-' + m.group(2)),
         'title': TITLES[code], 'tasks': [], 'videos': []}
    g['tdir'] = os.path.join(p, 'tasks') if os.path.isdir(os.path.join(p, 'tasks')) else p
    g['sdir'] = os.path.join(p, 'screenshots')
    virt = overrides.EXTRA_TASKS.get(d, {})
    for f in sorted(os.listdir(g['tdir'])) + sorted(virt):
        if not f.endswith('.md'):
            continue
        if (d, f) in overrides.SKIP:
            continue
        raw = virt[f] if f in virt else open(os.path.join(g['tdir'], f), encoding='utf-8').read()
        fm, body = parse_fm(overrides.apply(d, f, raw))
        mm = re.match(r'(\d+)_(.+)\.md$', f)
        t = {'fm': fm, 'body': body, 'file': f, 'step': int(mm.group(1)),
             'slug': slugify(mm.group(2)), 'group': g, 'videos': []}
        t['order'] = int(fm.get('thu_tu') or t['step'])
        g['tasks'].append(t)
        tasks_by_id[fm['id']] = t
    g['tasks'].sort(key=lambda t: (t['order'], t['step']))
    groups[code] = g

for _c in CATEGORIES:
    _c[3][:] = [x for x in _c[3] if x not in overrides.SKIP_GROUPS]
assert sorted(sum((c[3] for c in CATEGORIES), [])) == sorted(groups), 'thiếu/thừa nhóm trong CATEGORIES'

# ---------------------------------------------------------------- video
unmatched_videos = []
if VIDEOS:
    codes = sorted(groups, key=len, reverse=True)
    for v in json.load(open(VIDEOS, encoding='utf-8')):
        name = re.sub(r'^video_', '', v['title'])[:-4]
        gc = next((c for c in codes if name == c or name.startswith(c + '_')), None)
        if not gc:
            unmatched_videos.append(v); continue
        g = groups[gc]
        rest = name[len(gc) + 1:]
        tok = rest.split('_')
        vid = {'id': v['id'], 'file': v['title']}
        if tok[0].isdigit():
            a = int(tok[0])
            b = int(tok[1]) if len(tok) > 1 and tok[1].isdigit() else None
            if b is not None:
                cov = [t for t in g['tasks'] if a <= t['step'] <= b]
                vid['kind'] = 'range'; vid['covers'] = cov
                for t in cov:
                    t['videos'].append(vid)
                g['videos'].append(vid)
            else:
                hit = [t for t in g['tasks'] if t['step'] == a]
                if hit:
                    vid['kind'] = 'task'
                    hit[0]['videos'].append(vid)
                else:
                    vid['kind'] = 'orphan'
                    g['videos'].append(vid)
                    unmatched_videos.append(dict(v, note='không có hướng dẫn số %03d trong nhóm %s' % (a, gc)))
        else:
            vid['kind'] = 'group'
            key = rest.replace('full_', '')
            vid['label'] = GROUP_VIDEO_LABEL.get((gc, key), 'Video tổng hợp: ' + g['title'])
            g['videos'].append(vid)


def video_html(vids, heading):
    out = []
    for v in vids:
        cap = ''
        if v['kind'] == 'group':
            cap = v['label']
        elif v['kind'] == 'range':
            cap = 'Video dùng chung cho: ' + '; '.join(t['fm']['tieu_de'] for t in v['covers'])
        elif v['kind'] == 'orphan':
            cap = 'Video bổ sung của nhóm'
        out.append(
            '<div class="video-box">'
            + (f'<p class="video-cap">{html.escape(cap)}</p>' if cap else '')
            + f'<div class="video-wrap"><iframe src="https://drive.google.com/file/d/{v["id"]}/preview" '
              'allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div>'
            + f'<p class="video-link"><a href="https://drive.google.com/file/d/{v["id"]}/view" target="_blank" rel="noopener">'
              'Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div>')
    if not out:
        return ''
    return ('<div class="admonition video"><p class="admonition-title">' + heading + '</p>'
            + ''.join(out) + '</div>\n\n')


# ---------------------------------------------------------------- chuyển nội dung
def role_codes(fm):
    rs = []
    for r in fm.get('vai_tro', []):
        r = ROLE_ALIAS.get(r, r)
        if r not in rs:
            rs.append(r)
    return rs


def role_chips(fm, rel='../'):
    out = []
    for r in role_codes(fm):
        if r in ROLES:
            slug, name, icon = ROLES[r]
            out.append(f'[{icon} {name}]({rel}vai-tro/{slug}.md){{ .role-chip }}')
        else:
            out.append(f'<span class="role-chip">{EXTRA_ROLE.get(r, r)}</span>')
    return ' '.join(out)


def esc_lt(line):
    # tách code span để không escape trong `...`
    parts = re.split(r'(`[^`]*`)', line)
    return ''.join(p if p.startswith('`') else p.replace('<', '&lt;') for p in parts)


broken_links = []


def conv_links(text, cur):
    def rep(m):
        key = m.group(1)
        tid, _, anchor = key.partition('#')
        t = tasks_by_id.get(tid)
        if not t:
            broken_links.append((cur['fm']['id'], key))
            return '*(hướng dẫn liên quan)*'
        href = f"../{t['group']['slug']}/{t['slug']}.md" + ('#' + anchor if anchor else '')
        return f"[{t['fm']['tieu_de']}]({href})"
    return re.sub(r'\[\[([^\]]+)\]\]', rep, text)


def fix_indent(lines):
    """Python-Markdown cần 4 dấu cách cho nội dung con của mục danh sách."""
    out, w = [], None
    for ln in lines:
        if not ln.strip():
            out.append(ln); continue
        n = len(ln) - len(ln.lstrip(' '))
        m = re.match(r'(\d+\. |[-*] )', ln)
        if n == 0:
            w = len(m.group(1)) if m else None
            out.append(ln); continue
        if w is not None:
            new = 4 + (n - w) if n >= w else 4
            out.append(' ' * new + ln.lstrip(' '))
        else:
            out.append(ln)
    return out


ADM = [('⚠️', 'warning'), ('💡', 'tip'), ('🔴', 'danger'), ('ℹ️', 'info'), ('📌', 'note')]


def conv_quotes(lines):
    out, i = [], 0
    while i < len(lines):
        m = re.match(r'^( *)> ?(.*)$', lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        ind = m.group(1)
        block = []
        while i < len(lines):
            mm = re.match('^' + ind + r'> ?(.*)$', lines[i])
            if not mm:
                break
            block.append(mm.group(1)); i += 1
        first = block[0]
        kind, title = 'note', 'Ghi chú'
        for emo, k in ADM:
            if first.startswith(emo):
                kind = k; first = first[len(emo):].lstrip(); break
        lm = re.match(r'\*\*([^*]{1,40}):\*\*\s*', first)
        if lm:
            title = lm.group(1); first = first[lm.end():]
        elif kind != 'note':
            title = {'warning': 'Lưu ý', 'tip': 'Mẹo', 'danger': 'Quan trọng', 'info': 'Thông tin'}[kind]
        block[0] = first
        out.append(f'{ind}!!! {kind} "{title}"')
        out.append('')
        for b in block:
            out.append((ind + '    ' + b) if b.strip() else '')
        out.append('')
    return out


SEC = re.compile(r'^\*\*(Khi nào dùng|Trước khi bắt đầu|Các bước thực hiện|Kết quả):\*\*\s*(.*)$')


def convert_body(t):
    body = t['body']
    lines = [esc_lt(l) for l in body.split('\n')]
    text = conv_links('\n'.join(lines), t)
    text = re.sub(r'\]\(\.\./screenshots/([^)\s]+)\)', r'](img/\1){ loading=lazy }', text)
    lines = text.split('\n')
    # tách các mục chính
    secs, cur = OrderedDict(), '_pre'
    secs[cur] = []
    for ln in lines:
        m = SEC.match(ln)
        if m:
            cur = m.group(1); secs[cur] = [m.group(2)] if m.group(2) else []
        else:
            secs[cur].append(ln)
    info_rows, heads = [], []
    for k in ('Khi nào dùng', 'Trước khi bắt đầu'):
        if k in secs:
            s = '\n'.join(secs[k]).strip()
            if s and '\n\n' not in s and not re.search(r'^\s*([-*|>]|\d+\.)', s, re.M):
                info_rows.append((k, s.replace('\n', ' ').replace('|', '\\|')))
            else:
                heads.append((k, s))
    md = []
    # bảng thông tin
    md.append('| Thông tin | Nội dung |\n|---|---|')
    for k, s in info_rows:
        md.append(f'| **{k}** | {s} |')
    md.append(f"| **Ai thực hiện** | {role_chips(t['fm']).replace('|', '/')} |")
    md.append('')
    vids = [v for v in t['videos'] if v['kind'] == 'task'] or t['videos']
    if vids:
        md.append(video_html(vids, 'Video hướng dẫn'))
    for k, s in heads:
        md += [f'## {k}', '', s, '']
    for k in ('_pre', 'Các bước thực hiện', 'Kết quả'):
        if k not in secs:
            continue
        chunk = secs[k]
        if k == '_pre':
            if not '\n'.join(chunk).strip():
                continue
        else:
            md += [f'## {k}', '']
        chunk = fix_indent(chunk)
        chunk = conv_quotes(chunk)
        res = []
        for ln in chunk:
            m = re.match(r'^( *)Bảng: (.+)$', ln)
            if m:
                res.append(f'{m.group(1)}*Bảng: {m.group(2).strip()}*{{ .tbl-cap }}'); continue
            m = re.match(r'^\*\*([^*]{2,80}):\*\*\s*$', ln)
            if m:
                res.append(f'### {m.group(1)}'); continue
            res.append(ln)
        md += res
    return '\n'.join(md)


def write(path, content):
    path = os.path.join(DOCS, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content.rstrip() + '\n')


# ---------------------------------------------------------------- dọn docs (giữ img/)
if os.path.isdir(DOCS):
    for root, dirs, files in os.walk(DOCS, topdown=False):
        if '/img' in root.replace(DOCS, '') or root.endswith('/img'):
            continue
        for f in files:
            if not DIGEST and root == DOCS and f in ('hoi-dap.md', 'kiem-tra.md'):
                continue
            if f.endswith('.md'):
                os.remove(os.path.join(root, f))

# ---------------------------------------------------------------- trang hướng dẫn
img_refs = []
n_copied = 0
for code, g in groups.items():
    os.makedirs(os.path.join(DOCS, g['slug'], 'img'), exist_ok=True)
    # chép ảnh từ <nhóm>/screenshots sang docs/<nhóm>/img (chỉ chép tệp mới/thay đổi)
    if os.path.isdir(g['sdir']):
        for fn in os.listdir(g['sdir']):
            src = os.path.join(g['sdir'], fn)
            dst = os.path.join(DOCS, g['slug'], 'img', fn)
            if fn.startswith('.') or not os.path.isfile(src):
                continue
            if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src) \
                    or os.path.getmtime(dst) < os.path.getmtime(src):
                shutil.copy2(src, dst)
                n_copied += 1
    for i, t in enumerate(g['tasks'], 1):
        fm = t['fm']
        for alt, f in re.findall(r'!\[([^\]]*)\]\(\.\./screenshots/([^)\s]+)\)', t['body']):
            img_refs.append((g['slug'], f, alt, t['slug']))
        kw = ', '.join(fm.get('tu_khoa', []))
        page = [
            '---', f'title: "{fm["tieu_de"]}"', f'description: "{TITLES[code]} – {fm["tieu_de"]}"', '---', '',
            f'# {fm["tieu_de"]}', '',
            f'<span class="doc-code">Hướng dẫn {code_disp(code)}.{i} · {html.escape(g["title"])}</span>', '',
            convert_body(t), '',
        ]
        if kw:
            page += ['---', '', f'<p class="kw">Từ khóa tìm kiếm: {html.escape(kw)}</p>']
        write(f"{g['slug']}/{t['slug']}.md", '\n'.join(page))

    # trang nhóm
    rows = []
    for i, t in enumerate(g['tasks'], 1):
        nv = len(t['videos'])
        rows.append(f"| {i} | [{t['fm']['tieu_de']}]({t['slug']}.md) | "
                    + ' '.join(ROLES[r][1] if r in ROLES else EXTRA_ROLE.get(r, r) for r in role_codes(t['fm']))
                    + f" | {':material-play-circle:{ .vid-ico }' if nv else ''} |")
    gv = [v for v in g['videos'] if v['kind'] in ('group', 'orphan', 'range')]
    page = ['---', f'title: "{code_disp(code)}. {g["title"]}"', '---', '',
            f'# {g["title"]}', '',
            f'<span class="doc-code">Nhóm hướng dẫn {code_disp(code)} · {len(g["tasks"])} thao tác</span>', '',
            video_html(gv, 'Video của nhóm') if gv else '',
            overrides.GROUP_INTRO.get(code, ''),
            '## Danh sách thao tác', '',
            '| # | Hướng dẫn | Dành cho | Video |', '|---|---|---|:-:|', *rows, '']
    write(f"{g['slug']}/index.md", '\n'.join(page))

# ---------------------------------------------------------------- trang chủ
cat_of = {c: cat for cat in CATEGORIES for c in cat[3]}
home = ['---', 'title: Trang chủ', 'hide:', '  - navigation', '  - toc', '---', '',
        '<div class="hero" markdown>', '',
        '<p class="eyebrow">TỔNG CÔNG TY BƯU ĐIỆN VIỆT NAM · HỆ THỐNG POS</p>', '',
        '# Hướng dẫn sử dụng hệ thống POS', '',
        '<p class="lead">Tài liệu đào tạo và tra cứu cho Tổng công ty, Bưu điện tỉnh, Bưu điện xã và Điểm bán: '
        'học theo quy trình nghiệp vụ xuyên suốt, tra cứu từng thao tác với ảnh màn hình và video hướng dẫn.</p>', '',
        '[Bắt đầu học: Tổng quan hệ thống :material-arrow-right:](dao-tao/tong-quan.md){ .md-button .md-button--primary }',
        '[:material-magnify: Tra cứu: Bán hàng tại quầy](' + groups['18_1']['slug'] + '/index.md){ .md-button .md-button--ghost }',
        '[:material-check-circle-outline: Làm bài kiểm tra](kiem-tra.md){ .md-button .md-button--ghost }', '',
        '</div>', '']
n_task = sum(len(g['tasks']) for g in groups.values())
n_vid = len({v['id'] for g in groups.values() for t in g['tasks'] for v in t['videos']} |
            {v['id'] for g in groups.values() for v in g['videos']})
home += [f'<p class="stats"><b>{len(groups)}</b> nhóm chức năng · <b>{n_task}</b> hướng dẫn thao tác · <b>{n_vid}</b> video</p>', '']
home += ['## Đào tạo', '', 'Dành cho học viên mới: đọc theo thứ tự 1 → 2 → 3.', '', '<div class="grid cards" markdown>', '',
         '-   :material-numeric-1-circle:{ .lg } **Tổng quan hệ thống**', '', '    ---', '',
         '    Bốn cấp tổ chức, ai làm gì, bức tranh hàng – tiền – dữ liệu, quy tắc chung, thuật ngữ.', '',
         '    [:octicons-arrow-right-24: Đọc tổng quan](dao-tao/tong-quan.md)', '',
         '-   :material-numeric-2-circle:{ .lg } **Lộ trình học theo vai trò**', '', '    ---', '',
         '    Tổng công ty, Bưu điện tỉnh/xã, điểm bán cần học những quy trình nào.', '',
         '    [:octicons-arrow-right-24: Xem lộ trình](dao-tao/lo-trinh.md)', '',
         '-   :material-numeric-3-circle:{ .lg } **12 quy trình nghiệp vụ E2E**', '', '    ---', '',
         '    Mỗi quy trình có sơ đồ theo cấp thực hiện, bảng bước và liên kết sang hướng dẫn chi tiết.', '',
         '    [:octicons-arrow-right-24: Xem các quy trình](dao-tao/index.md#cac-quy-trinh-nghiep-vu-e2e)', '',
         '</div>', '', '## Tra cứu thao tác', '',
         'Hướng dẫn từng thao tác trên màn hình, xếp theo vai trò và theo mảng nghiệp vụ.', '']
home += ['### Theo vai trò', '', '<div class="grid cards" markdown>', '']
for r, (slug, name, icon) in ROLES.items():
    cnt = sum(1 for t in tasks_by_id.values() if r in role_codes(t['fm']))
    home += [f'-   {icon}{{ .lg }} **{name}**', '', '    ---', '',
             f'    {cnt} hướng dẫn dành cho {name.lower() if r != "TONG_CONG_TY" else "Tổng công ty"}.', '',
             f'    [:octicons-arrow-right-24: Xem danh sách](vai-tro/{slug}.md)', '']
home += ['</div>', '']
for cslug, cname, cicon, codes in CATEGORIES:
    home += [f'### {cname}', '', '<div class="grid cards" markdown>', '']
    for c in codes:
        g = groups[c]
        nv = sum(1 for t in g['tasks'] if t['videos'])
        sample = '; '.join(t['fm']['tieu_de'] for t in g['tasks'][:3])
        if len(sample) > 150:
            sample = sample[:147].rsplit(' ', 1)[0] + '…'
        home += [f'-   {cicon}{{ .lg }} <span class="code">{code_disp(c)}</span> **{g["title"]}**', '', '    ---', '',
                 f'    {sample}', '',
                 f'    <span class="meta">{len(g["tasks"])} hướng dẫn' + (f' · {nv} có video' if nv else '') + '</span>', '',
                 f'    [:octicons-arrow-right-24: Xem hướng dẫn]({g["slug"]}/index.md)', '']
    home += ['</div>', '']
write('index.md', '\n'.join(home))

# ---------------------------------------------------------------- theo vai trò
vt_index = ['# Hướng dẫn theo vai trò', '',
            'Chọn vai trò của bạn để xem các thao tác bạn được phép và thường phải làm trên hệ thống.', '',
            '<div class="grid cards" markdown>', '']
for r, (slug, name, icon) in ROLES.items():
    page = ['---', f'title: "Dành cho {name}"', '---', '', f'# Hướng dẫn dành cho {name}', '',
            f'Danh sách các thao tác người dùng **{name}** thực hiện, xếp theo nhóm nghiệp vụ.', '']
    cnt = 0
    for cslug, cname, cicon, codes in CATEGORIES:
        part = []
        for c in codes:
            g = groups[c]
            ts = [t for t in g['tasks'] if r in role_codes(t['fm'])]
            if not ts:
                continue
            part += [f'### {code_disp(c)}. {g["title"]}', '']
            for t in ts:
                part.append(f"- [{t['fm']['tieu_de']}](../{g['slug']}/{t['slug']}.md)"
                            + (' :material-play-circle:{ .vid-ico title="Có video" }' if t['videos'] else ''))
                cnt += 1
            part.append('')
        if part:
            page += [f'## {cname}', ''] + part
    write(f'vai-tro/{slug}.md', '\n'.join(page))
    vt_index += [f'-   {icon}{{ .lg }} **{name}**', '', '    ---', '', f'    {cnt} hướng dẫn', '',
                 f'    [:octicons-arrow-right-24: Xem]({slug}.md)', '']
vt_index += ['</div>']
write('vai-tro/index.md', '\n'.join(vt_index))

# ---------------------------------------------------------------- hỏi đáp + kiểm tra (từ digest)
TECH = re.compile(r'SRS|UC-\d|BR-\d|\bAPI\b|phiên bản v\d|\bv5\b', re.I)
# VNP phát hành hoá đơn theo từng đơn hàng, không có hoá đơn tổng (góp ý 10/12/2026)
NO_TONG = re.compile(r'(?:hoá|hóa|hoa) đơn tổng|gom (?:hoá|hóa) đơn|' + overrides.DROP_QA + '|' + overrides.NO_BC, re.I)
# Tài liệu người dùng cuối: không mã quy tắc (FR-/CT-/RB-/AS-…), không lịch sử thay đổi
_CODE = r'(?:N?FR|CT|RB|AS|BR|UC)-\d[\w.]*'
_CODES = _CODE + r'(?:\s*(?:,|/|và)\s*' + _CODE + r')*'
HIST = re.compile(r'phiên bản \d|\bv\d+\.\d|(?:đã|bị) (?:loại )?bỏ\b[^.]{0,60}\btừ \d|ngừng sử dụng từ|\b[Tt]ừ (?:ngày )?\d\d?/\d\d?/20\d\d|loại bỏ (?:khỏi [^?]{0,40})?từ \d')


def clean_codes(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r'(^\s*|[.!?;]\s+)(?:[Tt]heo\s+)?' + _CODES + r'\s*[:,]\s*(?P<n>\w?)',
               lambda m: m.group(1).lstrip() + m.group("n").upper(), s)
    s = re.sub(r'\s*\(\s*' + _CODES + r'\s*\)', '', s)
    s = re.sub(r'\b(?:theo|xem)\s+' + _CODES, '', s, flags=re.I)
    s = re.sub(r'\s{2,}', ' ', s).strip()
    return s[:1].upper() + s[1:] if s else s
if DIGEST and os.path.isdir(DIGEST):
    faq = ['---', 'title: Hỏi đáp thường gặp', '---', '', '# Hỏi đáp thường gặp', '',
           'Các câu hỏi người dùng hay gặp, xếp theo phân hệ. Bấm vào câu hỏi để xem câu trả lời.', '']
    quiz = []
    for f in sorted(glob.glob(os.path.join(DIGEST, '*.json'))):
        if os.path.basename(f)[:2] in overrides.SKIP_GROUPS:
            continue
        d = json.load(open(f, encoding='utf-8'))
        ph = d.get('phan_he', '').strip()
        items = [x for x in d.get('faq', []) if not TECH.search(json.dumps(x, ensure_ascii=False))
                 and not NO_TONG.search(json.dumps(x, ensure_ascii=False))
                 and not HIST.search(json.dumps(x, ensure_ascii=False))]
        _drop = overrides.DROP_BY_PH.get(ph)
        if _drop is not None:
            items = [x for x in items if not _drop.search(json.dumps(x, ensure_ascii=False))]
        items = [{'hoi': h, 'dap': a} for h, a in overrides.EXTRA_FAQ.get(ph, [])] + items
        if items:
            faq += [f'## {ph}', '']
            for x in items:
                faq += [f'??? question "{clean_codes(x["hoi"]).replace(chr(34), chr(39))}"', '',
                        '    ' + esc_lt(clean_codes(x['dap'])).replace('\n', '\n    '), '']
        qs = [x for x in d.get('cau_hoi', []) if not TECH.search(json.dumps(x, ensure_ascii=False))
                 and not NO_TONG.search(json.dumps(x, ensure_ascii=False))
                 and not HIST.search(json.dumps(x, ensure_ascii=False))]
        if _drop is not None:
            qs = [x for x in qs if not _drop.search(json.dumps(x, ensure_ascii=False))]
        qs = overrides.EXTRA_QUIZ.get(ph, []) + qs
        if qs:
            quiz.append({'ph': ph, 'qs': [{'q': clean_codes(x['hoi']), 'o': [clean_codes(x.get(k, '')) for k in 'ABCD'],
                                          'a': 'ABCD'.index(x['dap_an'].strip()[0]), 'why': clean_codes(x.get('giai_thich', ''))}
                                         for x in qs if x.get('dap_an', '').strip()[:1] in 'ABCD']})
    write('hoi-dap.md', '\n'.join(faq))
    os.makedirs(os.path.join(DOCS, 'javascripts'), exist_ok=True)
    with open(os.path.join(DOCS, 'javascripts', 'quiz-data.js'), 'w', encoding='utf-8') as fo:
        fo.write('window.QUIZ=' + json.dumps(quiz, ensure_ascii=False) + ';\n')
    nq = sum(len(x['qs']) for x in quiz)
    write('kiem-tra.md', '\n'.join([
        '---', 'title: Bài kiểm tra', 'hide:', '  - toc', '---', '', '# Bài kiểm tra kiến thức', '',
        f'Ngân hàng gồm **{nq} câu hỏi** trắc nghiệm theo {len(quiz)} phân hệ. Chọn phân hệ (hoặc "Ngẫu nhiên tổng hợp"), '
        'trả lời rồi bấm **Chấm điểm** để xem đáp án và giải thích.', '',
        '<div id="quiz-app"><p><em>Đang tải bài kiểm tra…</em></p></div>', '',
        '<script src="../javascripts/quiz-data.js"></script>',
    ]))

# ---------------------------------------------------------------- nav cho mkdocs.yml
def yq(s):
    return '"' + s.replace('"', '\\"') + '"'

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_daotao
dt_nav = build_daotao.build(globals())

nav = ['nav:', '  - Trang chủ: index.md']
if dt_nav:
    nav.append('  - Đào tạo:')
    for name, target in dt_nav:
        if isinstance(target, list):
            nav.append(f'    - {yq(name)}:')
            nav += [f'      - {yq(n)}: {t}' for n, t in target]
        else:
            nav.append(f'    - {yq(name)}: {target}')
    if os.path.exists(os.path.join(DOCS, 'hoi-dap.md')):
        nav += ['    - Hỏi đáp: hoi-dap.md']
    if os.path.exists(os.path.join(DOCS, 'kiem-tra.md')):
        nav += ['    - Kiểm tra: kiem-tra.md']
nav.append('  - Tra cứu thao tác:')
for cslug, cname, cicon, codes in CATEGORIES:
    nav.append(f'    - {yq(cname)}:')
    for c in codes:
        g = groups[c]
        nav.append(f'      - {yq(code_disp(c) + ". " + g["title"])}:')
        nav.append(f'        - {g["slug"]}/index.md')
        for t in g['tasks']:
            nav.append(f'        - {yq(t["fm"]["tieu_de"])}: {g["slug"]}/{t["slug"]}.md')
nav.append('  - Theo vai trò:')
nav.append('    - vai-tro/index.md')
for r, (slug, name, icon) in ROLES.items():
    nav.append(f'    - {yq(name)}: vai-tro/{slug}.md')
if not dt_nav:
    if os.path.exists(os.path.join(DOCS, 'hoi-dap.md')):
        nav += ['  - Hỏi đáp: hoi-dap.md']
    if os.path.exists(os.path.join(DOCS, 'kiem-tra.md')):
        nav += ['  - Kiểm tra: kiem-tra.md']
tpl = open(os.path.join(OUT, 'mkdocs.base.yml'), encoding='utf-8').read()
with open(os.path.join(OUT, 'mkdocs.yml'), 'w', encoding='utf-8') as f:
    f.write('# TỆP SINH TỰ ĐỘNG – sửa mkdocs.base.yml rồi chạy lại _tools/build_site.py\n' + tpl.rstrip() + '\n\n' + '\n'.join(nav) + '\n')

# ---------------------------------------------------------------- báo cáo ảnh/video
os.makedirs(os.path.join(OUT, '_tools'), exist_ok=True)
with open(os.path.join(OUT, '_tools', 'danh_sach_anh_can_bo_sung.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['thu_muc_dich (docs/<nhom>/img/)', 'ten_file', 'mo_ta_anh', 'dung_trong_trang', 'da_co'])
    for gs, fn, alt, ts in img_refs:
        w.writerow([f'docs/{gs}/img/', fn, alt, ts, 'x' if os.path.exists(os.path.join(DOCS, gs, 'img', fn)) else ''])
with open(os.path.join(OUT, '_tools', 'video_khong_khop.txt'), 'w', encoding='utf-8') as f:
    for v in unmatched_videos:
        f.write(f"{v['title']}\t{v['id']}\t{v.get('note', 'không xác định được nhóm')}\n")

n_task_vid = sum(1 for t in tasks_by_id.values() if t['videos'])
have_img = sum(1 for gs, fn, *_ in img_refs if os.path.exists(os.path.join(DOCS, gs, 'img', fn)))
print(f'nhóm={len(groups)} hướng dẫn={n_task} | trang có video={n_task_vid} | video không khớp={len(unmatched_videos)}')
print(f'ảnh tham chiếu={len(img_refs)} (đã có {have_img}, vừa chép {n_copied}) | link gãy={broken_links}')
