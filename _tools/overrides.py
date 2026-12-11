# -*- coding: utf-8 -*-
"""Ghi đè nội dung hướng dẫn khi dựng site, không sửa tệp gốc trên Drive (hdsh_tasks).

Góp ý VNP 10/12/2026: nghiệp vụ là phát hành hoá đơn theo từng đơn hàng,
không có hoá đơn tổng cho nhiều đơn → bỏ trang hoá đơn tổng cuối ngày và
các đoạn nhắc tới hoá đơn tổng trong phần Tra cứu thao tác.
"""

# (thư mục nhóm nguồn, tên tệp task) bị bỏ hẳn khỏi site
SKIP = {
    ('hdsd06_hoa_don_dien_tu', '070_hoa_don_tong_cuoi_ngay.md'),
    # 11/12/2026: bỏ bán chịu (thanh toán sau / ghi nợ khách / công nợ khách hàng) khỏi toàn bộ tài liệu
    ('hdsd18_3_thanh_toan_va_bien_lai', '070_thu_mot_phan_ghi_no.md'),
    ('hdsd18_3_thanh_toan_va_bien_lai', '090_thanh_toan_sau.md'),
    ('hdsd18_4_quan_ly_don_hang', '040_ghi_nhan_them_tien.md'),
    ('hdsd19_quan_ly_khach_hang', '090_theo_doi_cong_no.md'),
    ('hdsd24_cong_no_nhan_vien', '010_tra_cuu_cong_no_theo_don_hang.md'),
    ('hdsd24_cong_no_nhan_vien', '020_xuat_danh_sach_ra_excel.md'),
    ('hdsd24_cong_no_nhan_vien', '030_xem_chi_tiet_cong_no_theo_don_hang.md'),
    ('hdsd24_cong_no_nhan_vien', '040_ghi_nhan_tien_khach_tra.md'),
}
# nhóm bị bỏ hẳn (mã nhóm)
SKIP_GROUPS = {'34'}
# câu/dòng nhắc tới bán chịu bị gỡ khỏi mọi trang còn lại (scrub_bc)
NO_BC = r"bán chịu|bán nợ|thanh toán sau|ghi nợ toàn bộ|công nợ khách|khách (?:hàng )?(?:còn )?nợ|nợ khách|" \
        r"công nợ theo đơn hàng|thu hồi (?:công )?nợ|thu một phần[^.|]{0,30}ghi nợ|tiền khách trả|khách trả nợ|trả góp"
# sửa cụm chữ trước khi gỡ câu (giữ phần còn đúng)
INLINE_BC = [
    (r",\s*\*\*Tiền khách nợ\*\*", ""),
    (r"hai nút \*\*Thanh toán sau\*\* và \*\*Thanh toán\*\* đã sáng lên", "nút **Thanh toán** đã sáng lên"),
    (r"\s*Loại chương trình này cũng không dùng được với thanh toán sau hay thanh toán một phần\.", ""),
    (r"— thu hồi công nợ khách hàng, thu tiền thanh lý", "— thu tiền thanh lý"),
    (r"ô này bỏ qua dấu tiếng Việt, gõ \*thu no\* vẫn ra \*Thu hồi công nợ khách hàng\*\.", "ô này bỏ qua dấu tiếng Việt."),
]


# (thư mục nhóm, tên tệp) -> danh sách (chuỗi cũ, chuỗi mới); chuỗi cũ phải có trong nguồn
REPLACE = {
    # 11/12/2026: trang chuyến bàn giao tiền qua đơn vị vận chuyển đã bỏ (thu nộp theo nhân viên); nợ cũ vẫn xem được
    ('hdsd23_cong_no_diem_ban_tinh', '090_no_don_vi_van_chuyen.md'): [
        ('**Trước khi bắt đầu:** Đã có chuyến bàn giao được kiểm đếm với túi lệch (xem [[hdsd.cong_no_tinh.tinh_nhan_tien]]).',
         '**Trước khi bắt đầu:** Đã có chuyến bàn giao tiền qua đơn vị vận chuyển được kiểm đếm với túi lệch. '
         'Phiếu nộp tiền mới của nhân viên không dùng hình thức giao đơn vị vận chuyển — xem [[hdsd.cong_no_tinh.tn_lap_phieu_nop]].'),
    ],
    # liên kết gãy trong nguồn: trang "hạch toán công nợ" không tồn tại; chọn dấu điều chỉnh nằm ở bước 7 trang đối soát chi tiết
    ('hdsd27_doi_soat_hoa_don', '030_xem_nhanh_hoa_don.md'): [
        ('khi hạch toán sẽ phải chọn dấu điều chỉnh bằng tay, xem [[hdsd.doi_soat_hd.hach_toan_cong_no]].',
         'khi đối soát phải chọn dấu điều chỉnh bằng tay (bước 7), xem [[hdsd.doi_soat_hd.doi_soat_chi_tiet]].'),
    ],
    # 11/12/2026: bỏ bán chịu – gỡ liên kết sang trang theo dõi công nợ khách hàng đã bỏ
    ('hdsd19_quan_ly_khach_hang', '040_xem_ho_so_khach_hang.md'): [
        ('Bốn tab còn lại đi sâu vào từng mặt: [[hdsd.khach_hang.xem_don_hang]], [[hdsd.khach_hang.xem_vi_diem]], '
         '[[hdsd.khach_hang.xem_san_pham_da_mua]] và [[hdsd.khach_hang.theo_doi_cong_no]].',
         'Các tab còn lại đi sâu vào từng mặt: [[hdsd.khach_hang.xem_don_hang]], [[hdsd.khach_hang.xem_vi_diem]] và '
         '[[hdsd.khach_hang.xem_san_pham_da_mua]].'),
    ],
    ('hdsd19_quan_ly_khach_hang', '050_ngung_kich_hoat_xoa.md'): [
        ('> ⚠️ **Lưu ý:** Khách còn công nợ thì hệ thống từ chối xoá và báo "Vui lòng cập nhật công nợ khách hàng trước khi xóa!". '
         'Phải thu hết nợ — xem [[hdsd.khach_hang.theo_doi_cong_no]] — rồi mới xoá được.\n', ''),
    ],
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


# Đoạn giới thiệu chèn đầu trang nhóm (mã nhóm -> markdown)
GROUP_INTRO = {
    '24': '!!! info "Nhóm này là nợ hao hụt, hàng hỏng"\n\n'
          '    Các trang dưới đây theo dõi khoản **nhân viên nợ cửa hàng do thiếu hụt khi kiểm kho hoặc hàng hỏng**. '
          '**Tiền mặt bán hàng** nhân viên đang giữ được theo dõi riêng ở '
          '[Theo dõi công nợ tiền mặt của nhân viên](../23-cong-no-diem-ban-tinh/theo-doi.md).\n',
    '23': '!!! info "Tiền mặt bán hàng là công nợ của nhân viên"\n\n'
          '    1. Tiền mặt bán trong ca là **công nợ của nhân viên trực ca**.\n'
          '    2. Kết ca bàn giao cho ca sau: công nợ chuyển sang người nhận **theo số người nhận đếm được**.\n'
          '    3. Nhân viên **lập phiếu nộp tiền** (nộp Thủ quỹ Bưu điện xã, chuyển khoản, hoặc nộp cho nhân viên thu tiền) – '
          'Bưu điện xã/tỉnh **xác nhận** thì công nợ mới giảm.\n'
          '    4. Tổng công ty, tỉnh, xã đặt **chính sách thu nộp** (xác nhận hay hậu kiểm, số ngày quá hạn, hạn mức nợ).\n',
}

# Hỏi đáp / câu kiểm tra bổ sung (tên phân hệ trong digest -> danh sách), chèn đầu mục
EXTRA_FAQ, EXTRA_QUIZ = {}, {}
# câu hỏi đáp / kiểm tra cũ mâu thuẫn nghiệp vụ hiện hành (regex trên toàn câu, theo tên phân hệ)
DROP_BY_PH = {}
DROP_QA = r'(?!x)x'   # 11/12/2026: bỏ quy tắc 10/12 (giữ nguyên nội dung nợ hao hụt)

# ---------------------------------------------------------------- 11/12/2026: thu nộp tiền theo nhân viên
# Nguồn: 01. Requirements/2026-12-11_kich-ban-test-thu-nop-theo-nhan-vien.md; dữ liệu chung với bộ Drive ở ~/daotao2/doituong/thunop.py
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.expanduser('~/daotao2/doituong'))
import thunop as _tn

_G23 = 'hdsd23_cong_no_diem_ban_tinh'
SKIP |= {(_G23, '020_duyet_chenh_lech_ket.md'), (_G23, '040_phieu_nop_tien_mat.md'),
         (_G23, '050_tinh_nhan_tien.md'), (_G23, '060_xac_nhan_phieu_tu_ghi.md')}
_ROLE = {'POS': 'DIEM_BAN', 'TINH': 'BUU_DIEN_TINH', 'TCT': 'TONG_CONG_TY'}
_PH23 = 'Quản lý công nợ nộp tiền Điểm bán – Bưu điện tỉnh – Tổng công ty'


def _task(i, f, order, aud, slug, kw):
    roles = [_ROLE[a] for a in ('TCT', 'TINH', 'POS') if a in aud]
    if 'TINH' in aud and ('xã' in f['ai_lam'].lower()):
        roles.insert(roles.index('BUU_DIEN_TINH') + 1, 'BUU_DIEN_XA')
    steps = '\n\n'.join(f'{k}. {x}.' if not x.endswith('.') else f'{k}. {x}' for k, x in enumerate(f['buoc'], 1))
    notes = '\n\n'.join(f'> ⚠️ **Lưu ý:** {x}.' for x in f.get('luu_y', []))
    menu = f['menu'].replace(' > ', ' › ')
    return (f"---\nid: hdsd.cong_no_tinh.tn_{slug}\ntieu_de: {f['ten']}\nvai_tro: [{', '.join(roles)}]\n"
            f"tu_khoa: [{', '.join(kw)}]\nsrs_nguon: srs23_cong_no_diem_ban_tinh#{f['ma']}\nthu_tu: {order}\n---\n\n"
            f"**Khi nào dùng:** {f['muc_dich']}.\n\n"
            f"**Trước khi bắt đầu:** {f['dieu_kien']}. Mở **{menu}**. Người thực hiện: {f['ai_lam']}.\n\n"
            f"**Các bước thực hiện:**\n\n{steps}\n\n**Kết quả:** {f['ket_qua']}.\n\n{notes}\n")


_P = [  # (luồng, thứ tự hiển thị, slug, từ khoá)
    (dict(_tn.NEW[0]), 12, 'theo_doi', ['công nợ nhân viên', 'sổ nợ nhân viên', 'tiền mặt đang giữ', 'nợ quá hạn']),
    (dict(_tn.NEW[1]), 14, 'ket_ca', ['kết ca', 'bàn giao ca', 'số tiền bàn giao', 'nhân viên giữ lại', 'thừa két']),
    (dict(_tn.NEW[2]), 15, 'nhan_ca', ['mở ca', 'nhận ca', 'đếm nhận', 'bàn giao ca']),
    (dict(_tn.NEW[3]), 16, 'phan_bo', ['chênh lệch bàn giao ca', 'phân bổ', 'cửa hàng trưởng']),
    (dict(_tn.REWRITE[1], ma='UC-01', aud=['POS']), 20, 'chenh_lech_ket', ['chênh lệch két', 'thừa két', 'nhân viên giữ lại', 'đếm lại']),
    (dict(_tn.REWRITE[2], ma='UC-02', aud=['POS']), 40, 'lap_phieu_nop', ['phiếu nộp tiền', 'nộp tiền của tôi', 'nộp hộ', 'ảnh bằng chứng', 'nhân viên thu tiền']),
    (dict(_tn.REWRITE[3], ma='UC-03', aud=['TINH']), 60, 'xac_nhan_phieu_nop', ['xác nhận phiếu nộp', 'từ chối phiếu nộp', 'huỷ gạch nợ', 'phiếu tự ghi']),
    (dict(_tn.NEW[4]), 65, 'chinh_sach', ['chính sách thu nộp', 'hậu kiểm', 'số ngày quá hạn', 'hạn mức nợ']),
    (dict(_tn.NEW[5]), 115, 'bao_cao_thu_nop', ['báo cáo thu nộp', 'còn phải nộp', 'cảnh báo nợ quá hạn', 'vượt hạn mức']),
    (dict(_tn.NEW[6]), 116, 'doi_chieu_tien_mat', ['đối chiếu tiền mặt', 'nợ NV phát sinh', 'chênh tiền mặt']),
]
# (thư mục nhóm) -> {tên tệp ảo: nội dung}; số bước 9xx để không trùng video theo khoảng bước
EXTRA_TASKS = {_G23: {f'{901 + i}_{slug}.md': _task(i, f, order, f.pop('aud', ['POS', 'TINH', 'TCT']), slug, kw)
                      for i, (f, order, slug, kw) in enumerate(_P)}}

# chèn thêm đoạn cuối trang (thư mục nhóm, tệp) -> markdown
APPEND = {
    ('hdsd03b_ca_lam_viec_nhan_vien', '040_chot_ca.md'):
        '> 💡 **Mẹo:** Tiền thực tế bạn khai **thấp hơn** tiền dự kiến thì phần chênh là tiền bạn giữ lại và **vẫn là công nợ của bạn**, '
        'không bị coi là thiếu két; khai **cao hơn** thì sinh phiếu thừa két chờ cửa hàng trưởng. Xem '
        '[[hdsd.cong_no_tinh.tn_ket_ca]] và [[hdsd.cong_no_tinh.tn_lap_phieu_nop]].',
}

EXTRA_FAQ[_PH23] = [(x['hoi'], x['dap']) for x in _tn.FAQ]
EXTRA_QUIZ[_PH23] = _tn.CAU_HOI
DROP_BY_PH[_PH23] = _tn.OLD


def scrub_bc(text):
    """Gỡ nội dung bán chịu: dòng bảng / gạch đầu dòng / dòng khung chú ý → bỏ cả dòng; đoạn văn, bước đánh số → bỏ câu."""
    import re
    R = re.compile(NO_BC, re.I)
    for a, b in INLINE_BC:
        text = re.sub(a, b, text)
    out, fm = [], 0
    for ln in text.split('\n'):
        if ln.strip() == '---' and fm < 2:
            fm += 1
        if not R.search(ln):
            out.append(ln); continue
        if fm == 1 and not ln.startswith('tu_khoa:'):
            print('scrub_bc: giữ dòng front matter:', ln[:100]); out.append(ln); continue
        st = ln.lstrip(' >')
        if ln.lstrip().startswith('>'):   # khung lưu ý / mẹo: bỏ cả khung để không sót câu cụt
            continue
        if st.startswith(('|', '- ', '* ', 'tu_khoa:')):
            if st.startswith('tu_khoa:'):
                ln = re.sub(r'(?:,\s*)?[^,\[\]]*(?:' + NO_BC + r')[^,\[\]]*', '', ln, flags=re.I).replace('[, ', '[')
                out.append(ln)
            continue
        m = re.match(r'^(\s*(?:>\s*)*(?:\d+\.\s+|#+\s+)?)(.*)$', ln)
        pre, body = m.group(1), m.group(2)
        sents = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ỹ*\[])', body)
        keep = [x for x in sents if not R.search(x)]
        if keep and not re.match(r'^\s*\d+\.', pre):
            out.append(pre + ' '.join(keep))
        elif keep and pre.strip():
            out.append(pre + ' '.join(keep))
    return '\n'.join(out)


def apply(folder, fname, text):
    """Trả về văn bản đã ghi đè; báo lỗi nếu chuỗi cũ không còn trong nguồn (nguồn đã đổi)."""
    for old, new in REPLACE.get((folder, fname), []):
        if old not in text:
            raise SystemExit(f'overrides: không thấy chuỗi cần thay trong {folder}/{fname}: {old[:70]}…')
        text = text.replace(old, new)
    if (folder, fname) in APPEND:
        text = text.rstrip() + '\n\n' + APPEND[(folder, fname)] + '\n'
    return scrub_bc(text)
