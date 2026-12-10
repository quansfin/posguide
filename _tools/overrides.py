# -*- coding: utf-8 -*-
"""Ghi đè nội dung hướng dẫn khi dựng site, không sửa tệp gốc trên Drive (hdsh_tasks).

Góp ý VNP 10/12/2026: nghiệp vụ là phát hành hoá đơn theo từng đơn hàng,
không có hoá đơn tổng cho nhiều đơn → bỏ trang hoá đơn tổng cuối ngày và
các đoạn nhắc tới hoá đơn tổng trong phần Tra cứu thao tác.
"""

# (thư mục nhóm nguồn, tên tệp task) bị bỏ hẳn khỏi site
SKIP = {
    ('hdsd06_hoa_don_dien_tu', '070_hoa_don_tong_cuoi_ngay.md'),
}


# (thư mục nhóm, tên tệp) -> danh sách (chuỗi cũ, chuỗi mới); chuỗi cũ phải có trong nguồn
REPLACE = {
    ('hdsd06_hoa_don_dien_tu', '020_chinh_sach_phat_hanh.md'): [
        ('tu_khoa: [chính sách phát hành, hóa đơn tổng, mốc chốt, phạm vi gom, xuất theo từng giao dịch, khách không lấy hóa đơn]',
         'tu_khoa: [chính sách phát hành, xuất theo từng giao dịch, khách không lấy hóa đơn, mã số thuế tỉnh]'),
        ('xuất riêng từng giao dịch, hay gom thành hóa đơn tổng cuối ngày.',
         'mỗi đơn hàng được xuất một hóa đơn riêng (**Xuất theo từng giao dịch**).'),
        ('kèm **Phương án phát hành**, **Gom hóa đơn tổng**, **MST tỉnh** và **Trạng thái**.',
         'kèm **Phương án phát hành**, **MST tỉnh** và **Trạng thái**.'),
        ('| **Phương án phát hành** | Có | **Xuất theo từng giao dịch** (mỗi giao dịch một hóa đơn ngay sau thanh toán) hoặc **Xuất hóa đơn tổng cuối ngày**. Mặc định **Xuất hóa đơn tổng cuối ngày**. |',
         '| **Phương án phát hành** | Có | Chọn **Xuất theo từng giao dịch** (mỗi đơn hàng một hóa đơn ngay sau thanh toán). |'),
        ('| **Phạm vi gom hóa đơn tổng** | Có | Chỉ hiện khi chọn **Xuất hóa đơn tổng cuối ngày**. **Theo điểm bán**, **Theo Bưu điện Xã** hoặc **Theo Bưu điện Tỉnh** (mặc định). |\n', ''),
        ('| **Mốc chốt cuối ngày** | Có | Chỉ hiện với hóa đơn tổng. Giờ:phút theo giờ Việt Nam, bước 5 phút, mặc định 22:00. Sau mốc này hệ thống tự gom và phát hành. |\n', ''),
        ('| **Số dòng tối đa mỗi hóa đơn** | Có | Chỉ hiện với hóa đơn tổng. Từ 50 đến 5.000, bước 50, mặc định 500. Vượt ngưỡng thì hóa đơn tổng được cắt thành nhiều phần. |\n', ''),
        ('3. Chọn **Đơn vị áp dụng** và **Phương án phát hành**; với hóa đơn tổng, chọn thêm phạm vi gom, mốc chốt và số dòng tối đa.',
         '3. Chọn **Đơn vị áp dụng** và **Phương án phát hành** là **Xuất theo từng giao dịch**.'),
        ('   ![Màn hình Thêm chính sách phát hành với các trường của hóa đơn tổng](../screenshots/hd_22_form_chinh_sach.png)\n', ''),
        ('Bấm **Sửa** và chọn lại một trong hai phương án.', 'Bấm **Sửa** và chọn lại **Xuất theo từng giao dịch**.'),
    ],
    ('hdsd06_hoa_don_dien_tu', '090_hoa_don_dieu_chinh_tra_doi.md'): [
        ('lập chứng từ điều chỉnh, trừ khi gom hóa đơn tổng hay không cần chứng từ —',
         'sửa hóa đơn nháp hay lập chứng từ điều chỉnh —'),
        ('hóa đơn nháp chưa gửi thì sửa thẳng vào nháp; đơn chưa vào hóa đơn tổng thì trừ, cộng khi gom (**Không cần chứng từ**); hóa đơn riêng đã phát hành',
         'hóa đơn nháp chưa gửi thì sửa thẳng vào nháp; hóa đơn đã phát hành'),
        ('> ⚠️ **Lưu ý:** Đơn nằm trong **hóa đơn tổng đã ký** thì luôn lập chứng từ điều chỉnh, **không hủy hóa đơn tổng** (dòng có thẻ **HĐ tổng**). Hàng đổi, bổ sung',
         '> ⚠️ **Lưu ý:** Hóa đơn đã ký thì luôn lập chứng từ điều chỉnh, **không hủy hóa đơn gốc**. Hàng đổi, bổ sung'),
    ],
    ('hdsd06_hoa_don_dien_tu', '050_xem_chi_tiet_hoa_don.md'): [
        (' Hóa đơn tổng không gắn một đơn hàng cụ thể nên ô **Đơn hàng** hiện dấu gạch.', ''),
    ],
    ('hdsd06_hoa_don_dien_tu', '080_yeu_cau_cua_khach.md'): [
        ('| **Quá hạn đăng ký** | Đơn đã nằm trong hóa đơn tổng đã ký nên không tách ra xuất riêng được; phải xử lý bằng hóa đơn điều chỉnh. |\n', ''),
    ],
    ('hdsd18_4_quan_ly_don_hang', '070_phat_hanh_hoa_don.md'): [
        ('hoặc cuối ngày bạn phát hành gộp cho các đơn đã tích chọn xuất hoá đơn.',
         'hoặc cuối ngày bạn phát hành hàng loạt cho các đơn đã tích chọn xuất hoá đơn (mỗi đơn một hoá đơn).'),
    ],
    # Góp ý 10/12/2026: luồng nhân viên trả nợ cửa hàng
    ('hdsd24_cong_no_nhan_vien', '070_ghi_nhan_nhan_vien_tra_no.md'): [
        ('tieu_de: Ghi nhận nhân viên nộp tiền trả nợ cửa hàng', 'tieu_de: Gạch nợ khi nhân viên nộp tiền trả nợ cửa hàng'),
        ('vai_tro: [TONG_CONG_TY, BUU_DIEN_TINH, BUU_DIEN_XA, DIEM_BAN]', 'vai_tro: [BUU_DIEN_XA]'),
        ('tu_khoa: [nhân viên trả nợ, thanh toán công nợ nhân viên, nộp tiền trả nợ, phân bổ tự động]',
         'tu_khoa: [nhân viên trả nợ, gạch nợ nhân viên, nộp tiền trả nợ, tài khoản điểm bán, nhân viên thu gom, hậu kiểm]'),
        ('**Khi nào dùng:** Khi nhân viên nộp tiền trả cho khoản nợ với cửa hàng, dù trả đủ hay trả một phần.',
         '**Khi nào dùng:** Khi nhân viên đã nộp tiền trả khoản nợ với cửa hàng (trả đủ hoặc một phần) mà khoản nợ chưa được hệ thống tự gạch. '
         'Nhân viên trả nợ theo một trong hai cách: **chuyển khoản vào tài khoản của điểm bán**, hoặc **nộp tiền mặt cho nhân viên thu gom** — '
         'hai bên ký chứng từ và chứng từ được đưa lên POS.'),
        ('**Trước khi bắt đầu:** Chỉ người dùng vai trò **cấp điểm bán**, tại đúng điểm bán của mình, mới thấy nút **Thanh toán**; cấp trên điểm bán chỉ xem. Bạn',
         '**Trước khi bắt đầu:** Việc gạch nợ bằng tay do **kế toán Bưu điện xã** thực hiện. Bạn'),
        ('Đếm sẵn số tiền nhân viên nộp và biết họ nộp bằng hình thức nào.',
         'Có sẵn chứng từ nộp tiền: giao dịch chuyển khoản vào tài khoản điểm bán, hoặc chứng từ nộp tiền mặt có chữ ký của nhân viên thu gom đã đưa lên POS.'),
        ('| **Phương thức thanh toán** | Có | Chọn **Tiền mặt** hoặc **Chuyển khoản**. Mặc định là **Tiền mặt**. |',
         '| **Phương thức thanh toán** | Có | Chọn **Chuyển khoản** nếu nhân viên chuyển vào tài khoản điểm bán, **Tiền mặt** nếu nhân viên nộp cho nhân viên thu gom. Mặc định là **Tiền mặt**. |'),
        ('| **Ghi chú** | Không | Ghi lý do hoặc cách thức nhân viên nộp tiền. |',
         '| **Ghi chú** | Không | Ghi số, ngày của chứng từ nộp tiền (giao dịch chuyển khoản hoặc chứng từ thu gom) để hậu kiểm. |'),
        ('> ⚠️ **Lưu ý:** Đây là thao tác **ghi nhận tiền đã thu thật**',
         '> ⚠️ **Lưu ý:** Khoản nhân viên nộp có thể được **hệ thống tự gạch nợ**, sau đó kế toán hậu kiểm. '
         'Trước khi gạch tay, xem cột **Còn lại** để chắc khoản nợ chưa được tự gạch, tránh gạch hai lần.\n\n'
         '> ⚠️ **Lưu ý:** Đây là thao tác **ghi nhận tiền đã thu thật**'),
    ],
}


# Đoạn giới thiệu chèn đầu trang nhóm (mã nhóm -> markdown)
GROUP_INTRO = {
    '24': '!!! info "Nhân viên trả nợ cửa hàng như thế nào?"\n\n'
          '    1. **Chuyển khoản**: nhân viên chuyển tiền vào **tài khoản của điểm bán**.\n'
          '    2. **Tiền mặt**: nhân viên nộp cho **nhân viên thu gom**; hai bên ký chứng từ, chứng từ được đưa lên POS.\n'
          '    3. **Gạch nợ**: hệ thống tự gạch nợ (kế toán hậu kiểm sau), hoặc **kế toán Bưu điện xã** gạch nợ bằng tay — '
          'xem [Gạch nợ khi nhân viên nộp tiền trả nợ cửa hàng](ghi-nhan-nhan-vien-tra-no.md).\n',
}

# Hỏi đáp bổ sung (tên phân hệ trong digest -> [(hỏi, đáp)]), chèn đầu mục
EXTRA_FAQ = {
    'Công nợ nhân viên': [
        ('Nhân viên trả nợ cửa hàng bằng cách nào?',
         'Có hai cách: chuyển khoản vào tài khoản của điểm bán, hoặc nộp tiền mặt cho nhân viên thu gom (hai bên ký chứng từ, chứng từ được đưa lên POS).'),
        ('Ai gạch nợ khi nhân viên đã nộp tiền?',
         'Hệ thống tự gạch nợ và kế toán hậu kiểm sau. Trường hợp chưa được tự gạch thì kế toán Bưu điện xã gạch nợ bằng tay trên màn hình Chi tiết công nợ nhân viên.'),
    ],
}

# Bỏ câu hỏi đáp/kiểm tra mâu thuẫn nghiệp vụ trên (chỉ cấp điểm bán mới thanh toán)
DROP_QA = r'[Cc]hỉ người dùng cấp điểm bán[^.]{0,40}mới (?:thấy nút Thanh toán|thanh toán)|có thanh toán được công nợ cho nhân viên|không thấy nút Thanh toán trên chi tiết công nợ'


def apply(folder, fname, text):
    """Trả về văn bản đã ghi đè; báo lỗi nếu chuỗi cũ không còn trong nguồn (nguồn đã đổi)."""
    for old, new in REPLACE.get((folder, fname), []):
        if old not in text:
            raise SystemExit(f'overrides: không thấy chuỗi cần thay trong {folder}/{fname}: {old[:70]}…')
        text = text.replace(old, new)
    return text
