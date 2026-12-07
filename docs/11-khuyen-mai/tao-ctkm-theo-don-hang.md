---
title: "Lập chương trình khuyến mại theo đơn hàng"
description: "Khuyến mại – Lập chương trình khuyến mại theo đơn hàng"
---

# Lập chương trình khuyến mại theo đơn hàng

<span class="doc-code">Hướng dẫn 11.3 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi ưu đãi tính trên **cả đơn hàng** — ví dụ giảm 10% cho hoá đơn từ 500.000đ, hoặc giảm 50.000đ kèm một phần quà cho khách hàng thân thiết. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo chương trình. Nếu ưu đãi có ràng buộc thì khai **điều kiện đơn hàng** trước — xem công việc [Quản lý điều kiện đơn hàng](../11-khuyen-mai/quan-ly-dieu-kien.md). Nếu ưu đãi chỉ dành cho một tập khách hàng thì khai **nhóm đối tượng** trước — xem công việc [Quản lý nhóm đối tượng khách hàng áp dụng](../11-khuyen-mai/quan-ly-nhom-doi-tuong.md). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1rvBmiK8oAYAkzL7VMN7BVqH1qoq5V5rd/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1rvBmiK8oAYAkzL7VMN7BVqH1qoq5V5rd/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Quản lý chương trình khuyến mại**, bấm **Thêm mới chương trình** ở góc trên bên phải.

    ![Nút Thêm mới chương trình ở góc trên bên phải](img/hd_06_nut_them_moi.png){ loading=lazy }

2. Màn hình **Thêm mới chương trình khuyến mại** mở ra với hai thẻ: **Thông tin chung** và **Phạm vi áp dụng**.

    ![Thẻ Thông tin chung của màn hình Thêm mới chương trình khuyến mại](img/hd_07_thong_tin_chung.png){ loading=lazy }

Các trường của thẻ **Thông tin chung**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên chương trình** | Có | Gõ tên chương trình khuyến mại. |
| **Điều kiện áp dụng** | Không | Chọn một điều kiện đã khai báo. **Để trống nghĩa là không yêu cầu điều kiện gì của đơn hàng.** |
| **Đối tượng áp dụng** | Không | Chọn một nhóm khách hàng đã khai báo. **Để trống nghĩa là áp dụng cho tất cả khách hàng.** |
| **Thứ tự được trừ của chương trình** | Không | Số nguyên từ 1 trở lên. **Chỉ hiện khi bạn tích Cho phép áp dụng đồng thời với các chương trình khuyến mại khác.** |
| **Tổng ngân sách chương trình** | Có, khi tích **Phân bổ ngân sách theo từng phạm vi áp dụng** | Nhập số nguyên dương, đơn vị VND. |
| **Phân bổ ngân sách theo từng phạm vi áp dụng** | Không | Ô tích. Tích vào thì **Tổng ngân sách chương trình** trở thành bắt buộc, và ở thẻ **Phạm vi áp dụng** bạn chia ngân sách cho từng đơn vị. |
| **Cho phép áp dụng đồng thời với các chương trình khuyến mại khác** | Không | Ô tích. Tích vào mới hiện trường **Thứ tự được trừ của chương trình**. |
| **Đồng bộ khi bán hàng ở chế độ offline** | Không | Ô tích. **Bị vô hiệu khi Tổng ngân sách chương trình lớn hơn 0.** |
| **Áp dụng vào** … **sinh nhật khách hàng** | Không | Tích để chương trình chỉ áp cho khách đang trong **ngày**, **tuần** hoặc **tháng sinh nhật** (chọn ở ô bên cạnh). Khách phải có ngày sinh trong hồ sơ. |
| **Thông tin mô tả** | Không | Gõ ghi chú, tối đa 500 ký tự; ô đếm số ký tự ngay dưới khung. |
| **Không cài đặt ngày kết thúc** | Không | Ô tích. Tích vào thì hệ thống xoá trường **Ngày kết thúc** và chương trình chạy vô thời hạn. |
| **Ngày bắt đầu** | Có | Chọn ngày trên lịch. Không được sau **Ngày kết thúc**. |
| **Ngày kết thúc** | Có, khi bỏ tích **Không cài đặt ngày kết thúc** | Chọn ngày trên lịch. |
| **Không cài đặt khung giờ** | Không | Ô tích. Tích vào thì hệ thống xoá và khoá hai trường giờ; chương trình áp dụng cả ngày. |
| **Giờ bắt đầu** | Có, khi bỏ tích **Không cài đặt khung giờ** | Chọn giờ và phút. Phải sớm hơn **Giờ kết thúc**. |
| **Giờ kết thúc** | Có, khi bỏ tích **Không cài đặt khung giờ** | Chọn giờ và phút. |

*Bảng: Các trường của thẻ Thông tin chung*{ .tbl-cap }

3. Nhập **Tên chương trình**, chọn **Điều kiện áp dụng** và **Đối tượng áp dụng** nếu cần.

4. Ở khối **Thời gian áp dụng** bên phải, chọn **Ngày bắt đầu**. Cần giới hạn giờ trong ngày thì bỏ tích **Không cài đặt khung giờ** rồi nhập hai trường giờ.

    ![Trường Ngày bắt đầu trong khối Thời gian áp dụng được khoanh](img/hd_08_thoi_gian_ap_dung.png){ loading=lazy }

5. Xuống khối **Phân loại khuyến mại**, bấm thẻ **Theo đơn hàng**.

    ![Hai thẻ phân loại: Theo sản phẩm và Theo đơn hàng](img/hd_09_phan_loai_khuyen_mai.png){ loading=lazy }

6. Ở khối **Thiết lập giảm giá & Quà tặng**, chọn **Theo % hoá đơn** hoặc **Theo số tiền**, rồi nhập giá trị giảm.

    ![Hai lựa chọn Theo % hoá đơn và Theo số tiền được khoanh](img/hd_10_theo_don_hang.png){ loading=lazy }

Các trường riêng của khuyến mại **theo đơn hàng**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tích điểm đơn hàng** | Không | Ô tích trong khối **Tùy chọn nâng cao**. Quyết định đơn dùng ưu đãi có được tích điểm hay không. |
| **Hệ thống tự động xác định nhóm KH ngay trong đơn (cập nhật realtime)** | Không | Ô tích. **Bị vô hiệu khi bạn chưa chọn Đối tượng áp dụng.** |
| **Mức tính giảm giá** | Không | Chọn **Tính trên toàn bộ giá trị đơn hàng** hoặc **Chỉ tính trên phần giá trị vượt mốc điều kiện**. Chỉ hiện khi đã tích ô cập nhật realtime; mặc định tính trên toàn bộ đơn. |
| Cách giảm | Không | Chọn **Theo % hoá đơn** hoặc **Theo số tiền**; đã chọn sẵn một phương án. |
| Giá trị giảm | Có | Phải lớn hơn 0. Chọn theo phần trăm thì không vượt quá 100. |
| **Áp dụng quà tặng** | Không | Ô tích. Tích vào thì hiện bảng **Danh sách quà tặng** bên dưới. |
| **Danh sách quà tặng** | Có, khi tích **Áp dụng quà tặng** | Chọn loại đối tượng (**Sản phẩm** hoặc **Combo sản phẩm**) ở ô bên trái, tìm và chọn mặt hàng để thêm dòng, rồi nhập **Số lượng** cho từng dòng. |

*Bảng: Các trường riêng của khuyến mại theo đơn hàng*{ .tbl-cap }

7. Cần tặng quà kèm thì tích **Áp dụng quà tặng**, sau đó thêm từng mặt hàng vào bảng **Danh sách quà tặng**.

    ![Khối Tùy chọn nâng cao và khối Thiết lập giảm giá & Quà tặng kèm bảng quà tặng](img/hd_10b_tuy_chon_nang_cao.png){ loading=lazy }

8. Chuyển sang thẻ **Phạm vi áp dụng**, chọn cấp áp dụng ở mục **Áp dụng cho** rồi tích các đơn vị.

    ![Thẻ Phạm vi áp dụng với ba cột đơn vị](img/hd_12_pham_vi_ap_dung.png){ loading=lazy }

9. Kiểm lại hai thẻ, sau đó bấm **Lưu** ở góc trên bên phải. Chưa khai xong thì bấm **Lưu nháp** để soạn tiếp sau.

    ![Ba nút Hủy, Lưu nháp và Lưu ở góc trên bên phải](img/hd_14_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Thêm thành công"* và đưa bạn về màn hình danh sách. Chương trình mới nằm trong danh sách với trạng thái tính theo ngày bắt đầu: chưa tới ngày thì là **Chưa diễn ra**, tới ngày rồi thì là **Đang diễn ra**. Bấm **Lưu nháp** thì chương trình lưu ở dạng nháp và **không chạy ở quầy**.

!!! warning "Lưu ý"

    **Để trống Điều kiện áp dụng và Đối tượng áp dụng là hợp lệ**, không phải thiếu dữ liệu — hệ thống hiểu là áp dụng cho mọi đơn và mọi khách hàng. Đây là chỗ hay bị khai bừa một điều kiện không cần thiết rồi thắc mắc sao khách không được giảm.


!!! warning "Lưu ý"

    Ô **Đồng bộ khi bán hàng ở chế độ offline** bị vô hiệu ngay khi bạn nhập **Tổng ngân sách chương trình** lớn hơn 0. Lý do: quầy đang mất kết nối không kiểm được ngân sách còn lại nên không thể áp ưu đãi có giới hạn ngân sách.


!!! warning "Lưu ý"

    Trường **Thứ tự được trừ của chương trình** chỉ xuất hiện sau khi bạn tích **Cho phép áp dụng đồng thời với các chương trình khuyến mại khác**. Số nhỏ hơn được trừ trước; chương trình có thứ tự sau tính trên số tiền còn lại.


!!! warning "Lưu ý"

    Tích **Phân bổ ngân sách theo từng phạm vi áp dụng** thì **Tổng ngân sách chương trình** trở thành bắt buộc, và bạn phải chia ngân sách cho từng đơn vị ở thẻ **Phạm vi áp dụng**. Bỏ trống ngân sách sẽ bị hệ thống báo *"Vui lòng nhập tổng ngân sách chương trình"*.


!!! tip "Mẹo"

    Chương trình dài hạn không có ngày kết thúc thì tích **Không cài đặt ngày kết thúc** thay vì chọn một ngày rất xa — về sau cần dừng thì dùng thao tác **Dừng**, xem công việc [Bắt đầu sớm, dừng và tiếp tục chương trình](../11-khuyen-mai/doi-trang-thai-chuong-trinh.md).



---

<p class="kw">Từ khóa tìm kiếm: khuyến mại theo đơn hàng, giảm giá đơn, giảm phần trăm hoá đơn, tặng quà theo đơn, lập ctkm</p>
