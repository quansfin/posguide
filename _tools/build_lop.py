"""Trang lớp đào tạo theo ngày (agenda + slide PDF). Được build_daotao.py gọi khi sinh lại site.
Chạy riêng: python _tools/build_lop.py <thư mục site>

Tệp PDF đặt sẵn ở docs/dao-tao/tai-lieu/ (đủ 72 slide và 10 tệp theo phần, không có lời giảng)."""
import pathlib
import sys

SLUG = 'lop-08-01-2027'
NAV = ('Lớp ngày 08/01/2027', f'dao-tao/{SLUG}.md')
PDF = 'tai-lieu/slide-dao-tao-pos-08-01-2027.pdf'
# Slide tách theo phần: giờ bắt đầu trong chương trình -> (tệp, nhãn, slide đầu, slide cuối)
PDIR = 'tai-lieu/lop-08-01-2027/'
PHAN = {
    '08:00': ('phan-0-mo-dau', 'Mở đầu', 1, 4),
    '08:20': ('phan-1-gioi-thieu-quan-tri', 'Phần 1', 5, 12),
    '09:15': ('phan-2-ban-hang-thanh-toan-hoa-don', 'Phần 2', 13, 28),
    '11:15': ('phan-3-hang-hoa-gia-khuyen-mai', 'Phần 3', 29, 34),
    '13:15': ('phan-4-mua-hang-kho', 'Phần 4', 35, 43),
    '14:15': ('phan-5-doi-soat-cong-no', 'Phần 5', 44, 52),
    '15:00': ('phan-6-bao-cao', 'Phần 6', 53, 57),
    '15:30': ('phan-7-bao-loi-chuyen-prs', 'Phần 7', 58, 63),
    '16:00': ('phan-8-thuc-hanh-kiem-tra', 'Phần 8', 64, 67),
    '16:45': ('phan-9-tong-ket-tai-lieu', 'Phần 9', 68, 72),
}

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
     [('Tất cả bài quiz', 'quiz.md')]),
    ('16:45–17:15', 'Tổng kết lớp học, hướng dẫn truy cập tài liệu điện tử và video hướng dẫn', 'TT QT&PTSP', []),
]

CARD = ['-   :material-calendar-check:{ .lg } **Lớp đào tạo ngày 08/01/2027**', '', '    ---', '',
        '    Chương trình trong ngày, slide bài giảng (PDF) và bài đọc theo từng phần.', '',
        f'    [:octicons-arrow-right-24: Xem chương trình]({SLUG}.md)', '']


# Quiz từng phần: giờ bắt đầu -> (mã bài, nhãn)
QUIZ = {h: (f'lop-{i}', f'Quiz&nbsp;phần&nbsp;{i}') for i, h in enumerate(('08:20', '09:15', '11:15', '13:15', '14:15', '15:00', '15:30'), 1)}
QUIZ['16:00'] = ('lop-cuoi', 'Bài cuối lớp (20 câu)')


def o_quiz(gio):
    x = QUIZ.get(gio[:5])
    return f'[:material-checkbox-marked-circle-outline: {x[1]}](quiz.md#{x[0]})' if x else ''


def o_slide(gio):
    x = PHAN.get(gio[:5])
    if not x:
        return ''
    f, ten, a, b = x
    return f'[:material-file-pdf-box: {ten}]({PDIR}{f}.pdf){{ target="_blank" }}<br>slide {a}–{b}'


def page():
    p = ['---', 'title: Lớp đào tạo ngày 08/01/2027', 'hide:', '  - toc', '---', '',
         '# Lớp đào tạo POS ngày 08/01/2027', '',
         '**Thời gian:** 07:30 – 17:15, ngày 08/01/2027<br>',
         '**Địa điểm:** Tổng công ty Bưu điện Việt Nam', '',
         f'[:material-file-pdf-box: Mở toàn bộ slide (PDF, 72 trang)]({PDF}){{ .md-button .md-button--primary target="_blank" }}', '',
         '## Chương trình trong ngày', '',
         'Bấm vào từng mục ở cột **Slide** để mở riêng slide của phần đó. Học xong phần nào, làm quiz của phần đó ở cột **Quiz**.', '',
         '| Thời gian | Nội dung | Đơn vị thực hiện | Slide | Quiz | Xem trước, ôn lại |', '|---|---|---|---|---|---|']
    for gio, nd, dv, links in AGENDA:
        p.append(f'| {gio.replace("–", "&#8288;–&#8288;")} | {nd} | {dv} | {o_slide(gio)} | {o_quiz(gio)} | ' + '<br>'.join(f'[{t}]({u})' for t, u in links) + ' |')
    p += ['', '!!! note "Kế hoạch thí điểm, báo lỗi và chuyển sang PRS"', '',
          f'    Xem [Mở đầu]({PDIR}phan-0-mo-dau.pdf){{ target="_blank" }} (nguyên tắc thí điểm) và '
          f'[Phần 7]({PDIR}phan-7-bao-loi-chuyen-prs.pdf){{ target="_blank" }} (xử lý sự cố, báo lỗi, ba cấp hỗ trợ, chuyển sang PRS).', '']
    return '\n'.join(p)


if __name__ == '__main__':
    pathlib.Path(sys.argv[1], 'docs/dao-tao', SLUG + '.md').write_text(page(), encoding='utf-8')
