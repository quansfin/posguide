---
title: "Lọc báo cáo theo tiêu chí"
description: "Báo cáo chương trình khuyến mại – Lọc báo cáo theo tiêu chí"
---

# Lọc báo cáo theo tiêu chí

<span class="doc-code">Hướng dẫn 30.2 · Báo cáo chương trình khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi danh sách có quá nhiều chương trình và bạn chỉ cần xem một nhóm nhất định — ví dụ các chương trình đang diễn ra của một ngành hàng, hoặc các chương trình đã kết thúc trong quý trước. |
| **Trước khi bắt đầu** | Bạn đang ở màn hình **Báo cáo hiệu quả chương trình khuyến mại**. Tiêu chí để trống nghĩa là không giới hạn theo tiêu chí đó. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><p class="video-cap">Video dùng chung cho: Tra cứu hiệu quả các chương trình khuyến mại trong kỳ; Lọc báo cáo theo tiêu chí; Xem chi tiết hiệu quả một chương trình; Xuất báo cáo hiệu quả ra tệp Excel</p><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1iFgaHeWI_g1JBG2t2kdJUQzh9289Z-hq/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1iFgaHeWI_g1JBG2t2kdJUQzh9289Z-hq/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Khai các tiêu chí cần dùng trên hàng bộ lọc.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Mã / Tên chương trình** | Không | Gõ mã hoặc tên chương trình; tìm gần đúng, không phân biệt chữ hoa chữ thường và không phụ thuộc dấu tiếng Việt. |
| **Trạng thái** | Không | Chọn **Đang diễn ra**, **Đã kết thúc** hoặc **Sắp diễn ra**. Để trống là **Tất cả trạng thái**. |
| **Thời gian hiệu lực** | Không | Chọn khoảng ngày, có các lựa chọn nhanh theo kỳ. Mặc định từ đầu tháng hiện tại đến hôm nay; ngày kết thúc phải bằng hoặc sau ngày bắt đầu. |
| **Phạm vi khuyến mại** | Không | Chọn **Theo đơn hàng**, **Theo sản phẩm** hoặc **Theo ngành hàng**. Để trống là **Tất cả phạm vi**. |
| **Ngành hàng** | Không | Chọn một ngành hàng trên cây danh mục, có ô tìm kiếm. Lọc theo ngành hàng **cấu hình trong chương trình**, không theo hàng thực bán trên hoá đơn. Để trống là **Tất cả ngành hàng**. |
| **Nhóm khách hàng** | Không | Chọn nhóm khách hàng mục tiêu của chương trình, có ô tìm kiếm. Để trống là **Tất cả nhóm**. |

*Bảng: Các tiêu chí lọc của màn hình Báo cáo hiệu quả chương trình khuyến mại*{ .tbl-cap }

   ![Hàng bộ lọc sáu tiêu chí và nút Lọc](img/hd_05_bo_loc.png){ loading=lazy }

2. Bấm **Lọc** ở cuối hàng bộ lọc, cạnh ô **Nhóm khách hàng**.

3. Đọc lại danh sách và khối thẻ tổng hợp — cả hai đều tính lại theo tập kết quả mới, và danh sách quay về trang đầu.

    ![Danh sách và thẻ tổng hợp sau khi lọc](img/hd_06_ket_qua_loc.png){ loading=lazy }

4. Cần bỏ một tiêu chí thì xoá nội dung ô đó rồi bấm **Lọc** lại.

## Kết quả

Bảng chỉ còn các chương trình thoả mọi tiêu chí đã khai, tiêu đề bảng hiển thị số chương trình tìm được, và các thẻ tổng hợp phản ánh đúng tập kết quả này.

!!! warning "Lưu ý"

    Các tiêu chí kết hợp theo quan hệ **và** — chương trình phải thoả **đồng thời** mọi ô bạn đã khai. Khai nhiều ô mà ra bảng rỗng kèm thông báo *Không có dữ liệu phù hợp với tiêu chí đã chọn.* thì hãy bỏ dần từng tiêu chí, đây không phải lỗi hệ thống.


!!! warning "Lưu ý"

    Ô **Thời gian hiệu lực** lọc theo thời gian hiệu lực của chương trình, đồng thời là **kỳ tính số liệu**: đổi khoảng thời gian là toàn bộ doanh thu, tiền giảm và doanh số tăng thêm được tính lại theo kỳ mới.


!!! tip "Mẹo"

    Ô **Ngành hàng** lọc theo ngành hàng *khai trong cấu hình chương trình*. Chương trình mức đơn hàng thường không giới hạn ngành hàng nên sẽ bị loại khỏi kết quả khi bạn chọn một ngành hàng cụ thể — muốn xem đủ thì để trống ô này.



---

<p class="kw">Từ khóa tìm kiếm: lọc báo cáo khuyến mại, tìm chương trình khuyến mại, trạng thái chương trình, phạm vi khuyến mại, nhóm khách hàng</p>
