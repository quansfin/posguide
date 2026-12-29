"""Trang lớp đào tạo theo ngày (agenda + slide PDF). Được build_daotao.py gọi khi sinh lại site.
Chạy riêng: python _tools/build_lop.py <thư mục site>

Tệp PDF đặt sẵn ở docs/dao-tao/tai-lieu/ (đủ 72 slide, không có lời giảng)."""
import pathlib
import sys

SLUG = 'lop-08-01-2027'
NAV = ('Lớp ngày 08/01/2027', f'dao-tao/{SLUG}.md')
PDF = 'tai-lieu/slide-dao-tao-pos-08-01-2027.pdf'

QT = 'quy-trinh-{:02d}.md'
AGENDA = [
    ('07:30–08:00', 'Đón tiếp, điểm danh, phát tài liệu học tập, cấp tài khoản và kiểm tra thiết bị', 'TT QT&PTSP; Ban TCNS; Văn phòng', []),
    ('08:00–08:20', 'Khai mạc, giới thiệu mục tiêu khóa học và kế hoạch thí điểm', 'Tổ trưởng/Tổ phó thường trực Tổ triển khai POS', []),
    ('08:20–09:15', 'Giới thiệu chung về phần mềm POS; phân hệ Quản trị hệ thống; các công việc cần chuẩn bị trước khi chuyển đổi phần mềm', 'Nhà thầu; TT CNTT; TT QT&PTSP',
     [('Tổng quan hệ thống', 'tong-quan.md'), ('Mạng lưới, nhân sự, quầy bán', QT.format(1))]),
    ('09:15–11:15', 'Phân hệ Bán hàng; phân hệ Thanh toán và hóa đơn điện tử. Học viên thực hành trên máy', 'Nhà thầu',
     [('Một ca bán hàng', QT.format(3)), ('Đổi trả hàng', QT.format(4)), ('Hóa đơn điện tử', QT.format(11))]),
    ('11:15–12:00', 'Phân hệ Hàng hóa, giá bán và khuyến mại', 'Nhà thầu; TT QT&PTSP',
     [('Sản phẩm, giá bán, khuyến mại', QT.format(2))]),
    ('12:00–13:15', 'Ăn trưa tại Tổng công ty, nghỉ trưa', 'Văn phòng', []),
    ('13:15–14:15', 'Phân hệ Mua hàng và quản lý kho', 'Nhà thầu; TT QT&PTSP',
     [('Đặt hàng, nhập kho', QT.format(6)), ('Quản lý kho', QT.format(7))]),
    ('14:15–15:00', 'Phân hệ Đối soát và công nợ', 'Nhà thầu; Ban TCKT', [('Tiền bán hàng', QT.format(5))]),
    ('15:00–15:30', 'Phân hệ Báo cáo quản trị', 'Nhà thầu; TT QT&PTSP', [('Chỉ tiêu và báo cáo', QT.format(12))]),
    ('15:30–16:00', 'Cách báo lỗi, chuyển sang phần mềm PRS khi có sự cố', 'TT QT&PTSP; TT CNTT; Nhà thầu', []),
    ('16:00–16:45', 'Thực hành tổng hợp theo các tình huống bán hàng thực tế, kiểm tra thao tác cơ bản, giải đáp vướng mắc', 'Nhà thầu; TT QT&PTSP',
     [('Quiz ôn tập', 'quiz.md')]),
    ('16:45–17:15', 'Tổng kết lớp học, hướng dẫn truy cập tài liệu điện tử và video hướng dẫn', 'TT QT&PTSP', []),
]

CARD = ['-   :material-calendar-check:{ .lg } **Lớp đào tạo ngày 08/01/2027**', '', '    ---', '',
        '    Chương trình trong ngày, slide bài giảng (PDF) và bài đọc theo từng phần.', '',
        f'    [:octicons-arrow-right-24: Xem chương trình]({SLUG}.md)', '']


def page():
    p = ['---', 'title: Lớp đào tạo ngày 08/01/2027', 'hide:', '  - toc', '---', '',
         '# Lớp đào tạo POS ngày 08/01/2027', '',
         '**Thời gian:** 07:30 – 17:15, ngày 08/01/2027<br>',
         '**Địa điểm:** Tổng công ty Bưu điện Việt Nam', '',
         f'[:material-file-pdf-box: Mở slide bài giảng (PDF)]({PDF}){{ .md-button .md-button--primary target="_blank" }}', '',
         '## Chương trình trong ngày', '',
         '| Thời gian | Nội dung | Đơn vị thực hiện | Xem trước, ôn lại |', '|---|---|---|---|']
    for gio, nd, dv, links in AGENDA:
        p.append(f'| {gio.replace("–", "&#8288;–&#8288;")} | {nd} | {dv} | ' + '<br>'.join(f'[{t}]({u})' for t, u in links) + ' |')
    p += ['', '!!! note "Kế hoạch thí điểm, báo lỗi và chuyển sang PRS"', '',
          '    Xem slide 4 (nguyên tắc thí điểm), slide 59–61 (xử lý sự cố, báo lỗi, ba cấp hỗ trợ) '
          'và slide 62–63 (chuyển sang PRS).', '']
    return '\n'.join(p)


if __name__ == '__main__':
    pathlib.Path(sys.argv[1], 'docs/dao-tao', SLUG + '.md').write_text(page(), encoding='utf-8')
