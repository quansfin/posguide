"""Phần Tổng quan của slide đào tạo: hệ thống & kết nối, bản đồ phân hệ, cây tổ chức, việc của bạn,
POS làm được gì, một ngày làm việc với POS. Nội dung lấy theo bộ hướng dẫn (docs/<nhóm>/), không thêm tính năng ngoài tài liệu.
Không đưa bán chịu / công nợ khách hàng / công nợ nhân viên (theo yêu cầu đào tạo)."""
import html

e = html.escape

# ---- phân hệ: (khoá, biểu tượng, tên nhóm, [(tên phân hệ, thư mục hướng dẫn)])
MODULES = [
    ('org', 'sitemap', 'Tổ chức & người dùng', [
        ('Mô hình tổ chức', '32-mo-hinh-to-chuc'), ('Điểm bán', '01-quan-ly-diem-ban'), ('Nhân viên', '02-quan-ly-nhan-vien'),
        ('Phân quyền', '31-quan-ly-phan-quyen'), ('Ca, lịch làm việc', '03a-quan-ly-ca-lich-lam-viec'),
        ('Tách gộp đơn vị', '35-tach-gop-don-vi'), ('Lịch sử thao tác', '33-lich-su-thao-tac-nguoi-dung')]),
    ('prod', 'tag-multiple', 'Sản phẩm & giá', [
        ('Sản phẩm', '08-quan-ly-san-pham'), ('Sản phẩm sản xuất', '09-san-pham-san-xuat'),
        ('Bảng giá bán', '10-bang-gia-ban-san-pham'), ('Khuyến mại', '11-khuyen-mai')]),
    ('sell', 'cash-register', 'Bán hàng tại quầy', [
        ('Quầy thu ngân', '17-quan-ly-quay-thu-ngan'), ('Ca làm việc', '03b-ca-lam-viec-nhan-vien'),
        ('Bán hàng', '18-1-ban-hang-tai-quay'), ('Thanh toán, biên lai', '18-3-thanh-toan-va-bien-lai'),
        ('Đơn hàng', '18-4-quan-ly-don-hang'), ('Đổi trả', '18-5-doi-tra-hang')]),
    ('cust', 'account-heart', 'Khách hàng', [
        ('Hồ sơ khách hàng', '19-quan-ly-khach-hang'), ('Ưu đãi tại quầy', '18-2-khach-hang-va-uu-dai'),
        ('Khách hàng thân thiết', '20-khach-hang-than-thiet')]),
    ('buy', 'truck-delivery', 'Mua hàng & nhà cung cấp', [
        ('Hồ sơ NCC', '12-1-ho-so-nha-cung-cap'), ('Giá, hợp đồng NCC', '12-4-hop-dong-va-khuyen-mai-ncc'),
        ('Đề xuất, duyệt', '13-1-phieu-de-xuat-va-phe-duyet'), ('Đặt hàng, nhập hàng', '13-3-dat-hang-va-nhap-hang'),
        ('Trả hàng NCC', '14-1-lap-va-duyet-phieu-xuat-tra'), ('Hàng ký gửi', '16-hang-ky-gui'),
        ('Vận chuyển', '15-quan-ly-van-chuyen')]),
    ('stock', 'warehouse', 'Kho', [
        ('Tồn đầu kỳ', '04-2-ton-kho-dau-ky'), ('Nhập, xuất, chuyển', '04-3-nhap-xuat-chuyen-kho'),
        ('Kiểm kho', '04-4-kiem-kho'), ('Cảnh báo tồn', '04-1-canh-bao-ton-kho'), ('Quản lý tồn', '04-5-quan-ly-ton-kho')]),
    ('money', 'bank-transfer', 'Tiền & kế toán', [
        ('Phiếu thu', '26-phieu-thu'), ('Tiền điểm bán → tỉnh', '23-cong-no-diem-ban-tinh'),
        ('Tỉnh → Tổng công ty', '25-cong-no-tinh-va-tct'), ('Công nợ NCC', '12-3-cong-no-nha-cung-cap'),
        ('Hoá đơn điện tử', '06-hoa-don-dien-tu'), ('Đối soát hoá đơn', '27-doi-soat-hoa-don'),
        ('Kế toán', '28-ke-toan'), ('Đồng bộ CAS', '37-dong-bo-cas')]),
    ('rpt', 'chart-line', 'Báo cáo', [
        ('Báo cáo theo cấp', '29-bao-cao'), ('Kinh doanh ngày', '36-bao-cao-kinh-doanh-ngay'),
        ('Báo cáo khuyến mại', '30-bao-cao-ctkm')]),
    ('cfg', 'cog', 'Cấu hình', [
        ('Cấu hình chung', '07-1-cau-hinh-chung'), ('Cấu hình kho', '07-2-cau-hinh-kho'),
        ('Đơn hàng, thanh toán', '07-3-don-hang-va-thanh-toan'), ('Vận hành', '07-4-van-hanh')]),
]
HOT = {'POS': {'sell', 'stock', 'cust'}, 'TINH': {'buy', 'stock', 'money', 'prod'}, 'TCT': {'org', 'prod', 'money', 'rpt'}}

# ---- POS làm được gì: (nhóm màu, biểu tượng, tiêu đề, mô tả)
CAN = [
    ('pos', 'barcode-scan', 'Bán hàng nhanh', 'Quét mã vạch, tự áp giá và khuyến mại'),
    ('pos', 'credit-card-multiple', 'Nhiều cách thanh toán', 'Tiền mặt, chuyển khoản, quét mã QR, voucher'),
    ('pos', 'receipt-text-check', 'Biên lai, hoá đơn tự động', 'In biên lai; hoá đơn điện tử phát hành ngay'),
    ('pos', 'keyboard-return', 'Đổi trả tại quầy', 'Theo đơn gốc, có duyệt khi cần'),
    ('stock', 'clipboard-clock-outline', 'Ca và tiền trong quầy', 'Mở ca, chốt ca, đối chiếu tiền'),
    ('stock', 'package-variant-closed-check', 'Tồn kho cập nhật ngay', 'Bán là trừ tồn; cảnh báo sắp hết, sắp hết hạn'),
    ('stock', 'cart-plus', 'Đặt hàng từ đề xuất', 'Điểm bán đề xuất → duyệt → đặt NCC → nhập kho'),
    ('money', 'bank-transfer', 'Tiền chạy lên tự động', 'Điểm bán → tỉnh → Tổng công ty, có đối soát'),
    ('money', 'calculator-variant', 'Kế toán tự sinh', 'Bút toán sinh từ chứng từ, đồng bộ sang CAS'),
    ('mgmt', 'chart-box-outline', 'Báo cáo theo cấp', 'Kinh doanh ngày, tồn kho, khuyến mại'),
    ('mgmt', 'shield-account', 'Phân quyền theo vai trò', 'Ai thấy menu nào, nút nào do vai trò quyết định'),
    ('mgmt', 'history', 'Lưu vết mọi thao tác', 'Ai làm, lúc nào, giá trị cũ – mới'),
]
CAN_GROUP = {'pos': 'Tại quầy', 'stock': 'Hàng hoá', 'money': 'Tiền', 'mgmt': 'Quản trị'}

# ---- một ngày làm việc: (thời điểm, biểu tượng, việc, ai làm (lane), quy trình)
DAY = [
    ('Đầu ca', 'clock-start', 'Mở ca, khai tiền đầu ca', 'pos', 3),
    ('Trong ca', 'cash-register', 'Bán hàng, thu tiền, in biên lai', 'pos', 3),
    ('Mỗi đơn', 'flash', 'Hệ thống: trừ tồn, phiếu thu, hoá đơn điện tử', 'sys', 3),
    ('Cuối ca', 'clock-end', 'Chốt ca, đối chiếu tiền', 'pos', 3),
    ('Cuối ngày', 'bank-transfer', 'Nộp tiền, chốt ngày', 'pos', 6),
    ('Bưu điện tỉnh', 'scale-balance', 'Xác nhận tiền, đối soát, nộp lên Tổng công ty', 'tinh', 6),
    ('Tổng công ty', 'chart-line', 'Kế toán, đồng bộ CAS, báo cáo điều hành', 'tct', 12),
]
DAY_LANE = {'pos': 'Điểm bán', 'sys': 'Hệ thống tự làm', 'tinh': 'Bưu điện tỉnh/xã', 'tct': 'Tổng công ty'}
AUD_LANE = {'POS': 'pos', 'TINH': 'tinh', 'TCT': 'tct'}


def _svg_icon(icon, name, x, y, size, fill):
    s = icon(name, 'nic')
    return s.replace('<svg ', f'<svg x="{x}" y="{y}" width="{size}" height="{size}" fill="{fill}" ', 1) if s else ''


def org_tree(icon, code):
    """Cây tổ chức dạng SVG (rộng 780 × cao 540); tô sáng cấp của đối tượng."""
    W, nh = 780, 62
    me = {'TCT': {'tct'}, 'TINH': {'tinh', 'xa'}, 'POS': {'pos', 'quay'}}[code]
    # nút: (id, lớp, x tâm, y, rộng, biểu tượng, nhãn, phụ)
    N = [('tct', 'tct', 390, 8, 230, 'office-building', 'Tổng công ty', 'Toàn mạng lưới'),
         ('t1', 'tinh', 180, 118, 210, 'domain', 'Bưu điện tỉnh A', '34 tỉnh, thành'),
         ('t2', 'tinh', 440, 118, 196, 'domain', 'Bưu điện tỉnh B', ''),
         ('t3', 'more', 640, 118, 130, 'dots-horizontal', '…', ''),
         ('x1', 'xa', 110, 228, 200, 'home-city', 'Bưu điện xã 1', 'Thuộc tỉnh'),
         ('x2', 'xa', 345, 228, 186, 'home-city', 'Bưu điện xã 2', ''),
         ('x3', 'more', 500, 228, 100, 'dots-horizontal', '…', ''),
         ('p1', 'pos', 110, 338, 190, 'store', 'Điểm bán', '~11.000 điểm'),
         ('h1', 'hub', 330, 338, 170, 'warehouse', 'Kho hub', 'Kho của đơn vị'),
         ('q1', 'quay', 110, 448, 190, 'cash-register', 'Quầy thu ngân', 'Ca · nhân viên')]
    pos = {n[0]: n for n in N}
    edges = [('tct', 't1'), ('tct', 't2'), ('tct', 't3'), ('t1', 'x1'), ('t1', 'x2'), ('t1', 'x3'),
             ('x1', 'p1'), ('x1', 'h1'), ('p1', 'q1')]
    out = [f'<svg class="otree" viewBox="0 0 {W} 520" width="{W}" height="520">']
    for a, b in edges:
        A, B = pos[a], pos[b]
        y1, y2 = A[3] + nh, B[3]
        ym = (y1 + y2) / 2
        out.append(f'<path class="oe" d="M{A[2]},{y1} V{ym} H{B[2]} V{y2}"/>')
    for nid, cls, cx, y, w, ic, lab, sub in N:
        x = cx - w / 2
        lvl = {'t1': 'tinh', 't2': 'tinh', 'x1': 'xa', 'x2': 'xa'}.get(nid, cls)
        on = ' me' if lvl in me else ''
        out.append(f'<g class="on {cls}{on}"><rect x="{x}" y="{y}" width="{w}" height="{nh}" rx="12"/>')
        if cls == 'more':
            out.append(f'<text x="{cx}" y="{y + 40}" text-anchor="middle" class="ot">…</text></g>')
            continue
        out.append(_svg_icon(icon, ic, x + 12, y + 13, 36, 'currentColor'))
        ty = y + (27 if sub else 38)
        out.append(f'<text x="{x + 56}" y="{ty}" class="ot">{e(lab)}</text>')
        if sub:
            out.append(f'<text x="{x + 56}" y="{y + 48}" class="os">{e(sub)}</text>')
        out.append('</g>')
    out.append('</svg>')
    return ''.join(out)


def build_overview(d, code, aname, icon, ROLE_JOBS, LEVELS, ROLE_ICON, order):
    """Thêm các slide Tổng quan vào deck d."""
    T = 'Tổng quan'

    # 1. Hệ thống POS là gì? – trục, hai cửa vào, kết nối
    links = [('receipt-text-outline', 'Hoá đơn điện tử', 'Phát hành theo từng đơn hàng'),
             ('calculator-variant', 'Phần mềm kế toán CAS', 'Đồng bộ chứng từ, bút toán'),
             ('qrcode-scan', 'Ngân hàng/Thanh toán', 'Chuyển khoản, quét mã QR'),
             ('login-variant', 'Cổng đăng nhập tập trung', 'Một tài khoản đăng nhập'),
             ('account-group', 'HRM', 'Hồ sơ nhân sự, đơn vị'),
             ('map-marker-radius', 'iPostMap', 'Vị trí điểm bán'),
             ('factory', 'Nhà cung cấp', 'Đặt hàng, đối soát'),
             ('truck-outline', 'Hệ thống vận chuyển', 'Sắp tích hợp')]
    lk = ''.join(f'<div class="lk{" soon" if "Sắp" in b else ""}">{icon(ic)}<div><b>{e(a)}</b><span>{e(b)}</span></div></div>'
                 for ic, a, b in links)
    lk = f'<div class="lks">{lk}</div>'
    d.add('content sysov', 'Hệ thống POS là gì?', (
        '<div class="sysg">'
        '<div class="sys-in">'
        f'<div class="door pos">{icon("cash-register")}<div><b>Màn hình bán hàng</b><span>Thu ngân, giao dịch viên tại quầy</span>'
        '<em>Mở ca · bán · thu tiền · biên lai · đổi trả · chốt ca</em></div></div>'
        f'<div class="door tinh">{icon("monitor-dashboard")}<div><b>Trang quản trị web</b><span>Quản lý các cấp, trên trình duyệt</span>'
        '<em>Tổ chức · hàng hoá · giá · mua hàng · kho · tiền · báo cáo</em></div></div></div>'
        '<div class="sys-arr l"></div>'
        f'<div class="hubc"><div class="ring">{icon("database")}<b>Hệ thống POS</b><span>Một dữ liệu chung<br>cho cả mạng lưới</span></div>'
        '<div class="hstats"><div><b>~11.000</b><span>điểm bán</span></div><div><b>34</b><span>tỉnh, thành</span></div>'
        '<div><b>4</b><span>cấp quản lý</span></div></div></div>'
        '<div class="sys-arr r"></div>'
        f'<div class="sys-out"><h4>Kết nối với</h4>{lk}</div>'
        '</div>'
        '<p class="note">Dữ liệu nhập một lần, tự chuyển giữa các bước và các cấp: bán ở quầy → tồn kho, tiền, hoá đơn, kế toán, báo cáo.</p>'),
        tag=T, notes='<p>Nhấn mạnh: chỉ có một hệ thống, hai cách vào. Thu ngân dùng màn hình bán hàng; các cấp quản lý dùng trang quản trị. '
                     'Hệ thống tự trao đổi dữ liệu với hoá đơn điện tử, CAS, ngân hàng/thanh toán, cổng đăng nhập tập trung, HRM, iPostMap, nhà cung cấp; '
                     'hệ thống vận chuyển sắp tích hợp.</p>')

    # 2. Bản đồ phân hệ
    hot = HOT[code]
    tiles = []
    for key, ic, name, subs in MODULES:
        chips = ''.join(f'<a href="../../{g}/" target="_blank">{e(s)}</a>' for s, g in subs)
        tiles.append(f'<div class="mod{" hot" if key in hot else ""}"><div class="mh">{icon(ic)}<b>{e(name)}</b></div>'
                     f'<div class="mc">{chips}</div></div>')
    d.add('content modmap', 'Bản đồ phân hệ của hệ thống', f'<div class="mods">{"".join(tiles)}</div>'
          f'<p class="mlegend"><span class="core-dot"></span> Nhóm {e(aname)} dùng nhiều nhất · bấm vào tên phân hệ để mở hướng dẫn chi tiết</p>',
          tag=T, notes='<p>Giới thiệu 9 nhóm phân hệ, đi từ trên xuống: tổ chức → hàng hoá → bán hàng → khách hàng → mua hàng → kho → tiền → báo cáo → cấu hình. '
                       'Dừng lâu ở các ô tô màu – đó là phần học viên dùng hằng ngày.</p>')

    # 3. Cây tổ chức
    rules = [('eye-check-outline', 'Cấp trên xem được dữ liệu cấp dưới'),
             ('eye-off', 'Tỉnh này không xem được tỉnh khác'),
             ('store-plus', 'Điểm bán, kho hub tạo từ cây, gắn đúng đơn vị quản lý'),
             ('call-split', 'Tách, gộp đơn vị bằng quyết định có duyệt'),
             ('account-key', 'Vai trò quyết định menu và nút bấm bạn thấy')]
    rl = ''.join(f'<li>{icon(ic)}<span>{e(t)}</span></li>' for ic, t in rules)
    you = {'TCT': 'Tổng công ty', 'TINH': 'Bưu điện tỉnh / xã', 'POS': 'Điểm bán, quầy thu ngân'}[code]
    d.add('content orgov', 'Cây tổ chức trên hệ thống', (
        f'<div class="org"><div class="otw">{org_tree(icon, code)}</div>'
        f'<div class="orule"><div class="you">{icon(ROLE_ICON[code])}<div><span>Bạn ở đây</span><b>{e(you)}</b></div></div>'
        f'<ul>{rl}</ul></div></div>'), tag=T,
        notes='<p>Cây tổ chức: Tổng công ty → Bưu điện tỉnh → Bưu điện xã → Điểm bán / kho hub → quầy thu ngân. '
              'Phạm vi dữ liệu mỗi người thấy giới hạn trong nhánh cây của đơn vị mình.</p>')

    # 4. Việc của bạn
    jobs = ''.join(f'<div class="jt">{icon(ic)}<b>{e(a)}</b><span>{e(b)}</span></div>' for ic, a, b in ROLE_JOBS[code])
    strip = ''.join(f'<div class="ls {c}{" me" if r == code else ""}">{icon(ic)}<div><b>{e(t)}</b><span>{e(x)}</span></div></div>'
                    for c, ic, t, x, r in LEVELS)
    d.add('content jobov', f'Việc của {aname} trên POS', (
        f'<div class="jtiles">{jobs}</div><h4 class="lsh">Mỗi cấp làm gì</h4><div class="lstrip">{strip}</div>'), tag=T)

    # 5. POS làm được gì
    cards = []
    for g, ic, a, b in CAN:
        cards.append(f'<div class="can {g}">{icon(ic)}<div><b>{e(a)}</b><span>{e(b)}</span></div></div>')
    leg = ''.join(f'<span class="cg {k}">{e(v)}</span>' for k, v in CAN_GROUP.items())
    d.add('content canov', 'POS làm được gì?', f'<div class="cans">{"".join(cards)}</div><p class="mlegend">{leg}</p>', tag=T)

    # 6. Một ngày làm việc với POS
    mine = AUD_LANE[code]
    st = []
    for k, (when, ic, what, lane, p) in enumerate(DAY):
        on = ' me' if lane == mine else ''
        qt = f'<em>Quy trình {p:02d}</em>' if p in order else ''
        st.append(f'<div class="dstep {lane}{on}"><div class="dw">{e(when)}</div><div class="dc">{icon(ic)}</div>'
                  f'<b>{e(what)}</b><span class="chip lane-{lane}">{e(DAY_LANE[lane])}</span>{qt}</div>')
    d.add('content dayov', 'Một ngày làm việc với POS', (
        f'<div class="day"><div class="dline"></div>{"".join(st)}</div>'
        '<p class="note">Tiền và số liệu đi theo đơn hàng: bán xong là có phiếu thu, hoá đơn, tồn kho mới; '
        'chốt ca, chốt ngày xong là tỉnh và Tổng công ty thấy ngay để đối soát, báo cáo.</p>'), tag=T,
        notes='<p>Kể theo dòng thời gian một ngày. Các ô viền vàng là việc của nhóm đang học.</p>')
