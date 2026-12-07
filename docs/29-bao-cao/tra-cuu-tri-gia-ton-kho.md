---
title: "Tra cứu trị giá tồn kho và đối soát với sổ cái"
description: "Báo cáo – Tra cứu trị giá tồn kho và đối soát với sổ cái"
---

# Tra cứu trị giá tồn kho và đối soát với sổ cái

<span class="doc-code">Hướng dẫn 29.5 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết tổng giá trị hàng đang nằm trong kho của một đơn vị tại cuối tháng, và số đó lệch bao nhiêu so với số dư tài khoản hàng hoá trên sổ cái. |
| **Trước khi bắt đầu** | Kỳ tháng cần xem nên đã được chốt. Kỳ chưa chốt vẫn xem được nhưng hệ thống đánh dấu là số tạm thời. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1BrupSWptlBAoiM-Za5HUdYbF_4s52zuJ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1BrupSWptlBAoiM-Za5HUdYbF_4s52zuJ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Báo cáo kho**, chọn tháng ở ô **Tháng chốt**.

2. Bấm **Chọn phạm vi**, chọn đơn vị cần xem rồi bấm nút **Xem báo cáo** kèm tên đơn vị ở đáy màn hình. Người dùng cấp điểm bán bỏ qua bước này — hệ thống lấy sẵn điểm bán của bạn.

3. Đọc dải thẻ chỉ tiêu: **TỔNG TRỊ GIÁ TỒN KHO (HỆ THỐNG KHO)**, **SỐ DƯ TK 156**, **CHÊNH LỆCH ĐỐI SOÁT**, **TỔNG SKU ĐANG QUẢN LÝ** và **SKU LỆCH GIÁ VỐN BQGQ**.

    ![Dải thẻ chỉ tiêu trị giá tồn kho và đối soát sổ cái](img/hd_13_kho_kpi.png){ loading=lazy }

4. Xem bảng **Chi tiết Giá trị Tồn kho theo từng SKU** bên dưới. Mỗi dòng có **SKU**, **TÊN SẢN PHẨM**, **ĐVT**, **SL ON-HAND (THỰC TẾ)**, **ĐƠN GIÁ VỐN BQGQ (VNĐ)**, **TỔNG GIÁ TRỊ KHO (VNĐ)**, **DƯ TK 156 TƯƠNG ỨNG (VNĐ)** và **TRẠNG THÁI KẾ TOÁN** là **Khớp** hoặc **Lệch**.

    ![Bảng chi tiết giá trị tồn kho theo từng SKU](img/hd_14_kho_chi_tiet_sku.png){ loading=lazy }

5. Tìm nhanh một mặt hàng bằng ô **Tìm theo tên hoặc mã SKU**.

6. Muốn quay lại cấp trên trong đường dẫn **Phạm vi** thì bấm tên cấp đó, hoặc bấm **← Quay lại**.

## Kết quả

Bạn có tổng trị giá tồn kho của đơn vị tại cuối tháng đã chọn, biết chênh lệch với sổ cái là bao nhiêu, và tra được từng mặt hàng góp vào con số đó. Mỗi dòng tự kiểm chứng được: số lượng nhân đơn giá vốn bình quân bằng tổng giá trị kho.

!!! warning "Lưu ý"

    Phạm vi chưa chốt đủ thì đầu trang hiện **Báo cáo tạm thời (chưa chốt đủ)** kèm thời gian tổng hợp lần cuối, và ô cảnh báo **Cảnh báo phạm vi chưa chốt** liệt kê đơn vị còn thiếu. Số trong trạng thái này **chưa dùng cho sổ sách** — nó còn đổi khi các đơn vị chốt xong.


!!! warning "Lưu ý"

    Thẻ **SKU LỆCH GIÁ VỐN BQGQ** đếm số mặt hàng có phát sinh làm đổi số lượng nhưng giá vốn nhỏ hơn hoặc bằng 0. Những mặt hàng này làm trị giá tồn thấp hơn thực tế, cần kiểm lại chứng từ nhập của chúng thay vì tin ngay con số tổng.


!!! tip "Mẹo"

    Kỳ chưa nạp số dư sổ cái thì cột **DƯ TK 156** hiển thị bằng chính trị giá kho và mọi dòng đều **Khớp**. Đó là trạng thái chưa có dữ liệu đối chiếu, không phải bằng chứng là số đã khớp.



---

<p class="kw">Từ khóa tìm kiếm: trị giá tồn kho, đối soát TK 156, số dư sổ cái, giá vốn bqgq, chênh lệch đối soát, báo cáo kho</p>
