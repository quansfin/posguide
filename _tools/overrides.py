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
}


def apply(folder, fname, text):
    """Trả về văn bản đã ghi đè; báo lỗi nếu chuỗi cũ không còn trong nguồn (nguồn đã đổi)."""
    for old, new in REPLACE.get((folder, fname), []):
        if old not in text:
            raise SystemExit(f'overrides: không thấy chuỗi cần thay trong {folder}/{fname}: {old[:70]}…')
        text = text.replace(old, new)
    return text
