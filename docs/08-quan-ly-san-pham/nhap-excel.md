---
title: "Nhập sản phẩm từ tệp Excel"
description: "Quản lý sản phẩm – Nhập sản phẩm từ tệp Excel"
---

# Nhập sản phẩm từ tệp Excel

<span class="doc-code">Hướng dẫn 08.7 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần khai báo hàng chục đến hàng nghìn sản phẩm một lượt — gõ tay từng sản phẩm sẽ quá lâu. |
| **Trước khi bắt đầu** | Bạn cần quyền nhập sản phẩm từ Excel. **Cây danh mục phải khai báo xong trước** — tệp nhập tham chiếu tới mã danh mục, danh mục chưa có thì dòng đó lỗi. Xem [Quản lý danh mục sản phẩm](../08-quan-ly-san-pham/quan-ly-danh-muc.md). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1vaKCJdhDeTkk9Hr2JMk1rMvED4TdBu7G/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1vaKCJdhDeTkk9Hr2JMk1rMvED4TdBu7G/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách sản phẩm, bấm **Xem thêm** ở thanh tiêu đề rồi chọn **Nhập từ Excel**.

2. Màn hình **Nhập sản phẩm từ file excel** mở ra với hai thẻ: **Nhập file** và **Lịch sử nhập**.

3. Chọn **Loại thao tác**: **Thêm mới** (mặc định) để tạo sản phẩm chưa có trong chuỗi, hoặc **Cập nhật** để sửa hàng loạt sản phẩm đã có.

    Với **Cập nhật**, hệ thống tìm sản phẩm theo cột **SKU** (kể cả dòng biến thể và đơn vị quy đổi). Cột để trống thì giữ nguyên giá trị hiện tại; SKU chưa có trong chuỗi sẽ báo lỗi.

4. Bấm **Tải về file mẫu** ở góc trên bên phải để lấy tệp mẫu.

    ![Màn hình Nhập sản phẩm từ file excel, thẻ Nhập file](img/hd_21_nhap_excel.png){ loading=lazy }

5. Điền dữ liệu vào tệp mẫu trên máy của bạn, giữ nguyên thứ tự và tên các cột.

6. Bấm vào vùng **Kéo thả hoặc bấm để chọn file** rồi chọn tệp đã điền. Hoặc kéo tệp thả thẳng vào vùng đó.

    Hệ thống chỉ nhận **.xls** và **.xlsx**, mỗi lần một tệp, dung lượng tối đa **30MB**.

7. Quyết định có tích **Dừng lại khi có lỗi** hay không.

    Tích: hệ thống dừng ngay tại dòng lỗi đầu tiên, các dòng sau không được nhập. Không tích (mặc định): hệ thống nhập hết các dòng hợp lệ và chỉ ghi nhận riêng các dòng lỗi.

8. Bấm **Xác nhận nhập** ở góc dưới bên phải màn hình.

9. Chờ hệ thống xử lý — màn hình hiển thị tiến trình. Xong thì hiện kết quả tổng hợp gồm **Tổng**, **Thành công** và **Thất bại**.

## Kết quả

Hệ thống báo *Import thành công* kèm số dòng tổng, số dòng thành công và số dòng thất bại. Các sản phẩm hợp lệ xuất hiện ngay trong danh sách sản phẩm.

**Xem lại các lần nhập trước:** Chuyển sang thẻ **Lịch sử nhập**. Lọc theo khoảng thời gian và **Trạng thái** (Chờ xử lý, Khởi tạo, Đang xử lý, Thành công, Thất bại). Bảng ghi thời gian tạo, thời gian hoàn thành, tổng số dòng, số thành công, số thất bại và trạng thái từng phiên.

![Thẻ Lịch sử nhập với danh sách các phiên nhập trước](img/hd_22_lich_su_nhap.png){ loading=lazy }

**Sửa các dòng lỗi:** Trên dòng phiên nhập có dòng lỗi, bấm **Tải file lỗi** ở cột **Thao tác**. Hệ thống tải về một tệp Excel liệt kê các dòng không nhập được kèm lý do. Sửa trong tệp đó rồi nhập lại chỉ phần đã sửa.

!!! warning "Lưu ý"

    Nút **Tải file lỗi** chỉ dùng được với phiên **Thất bại**, hoặc phiên **Thành công** nhưng còn dòng lỗi. Phiên nhập trọn vẹn không có tệp lỗi nên nút bị làm mờ.


!!! warning "Lưu ý"

    Ô **Dừng lại khi có lỗi** được tích sẵn. Nhập xong mà còn dòng lỗi thì màn hình không tự đóng để bạn bấm **Tải file lỗi** ngay.


!!! warning "Lưu ý"

    Không tích **Dừng lại khi có lỗi** thì hệ thống vẫn tạo các sản phẩm hợp lệ. Nghĩa là một tệp sai một nửa vẫn tạo ra nửa số sản phẩm trong danh mục — nhập lại cả tệp sau khi sửa sẽ tạo trùng. Chỉ nhập lại **các dòng đã sửa**, lấy từ tệp lỗi.


!!! tip "Mẹo"

    Lần đầu dùng tính năng này, hãy thử với một tệp 5–10 dòng và bật **Dừng lại khi có lỗi** để kiểm cấu trúc tệp trước, rồi mới nhập tệp đầy đủ.


### Các thông báo thường gặp

| Thông báo | Nghĩa là | Cách xử lý |
|---|---|---|
| Vui lòng chọn file excel | Bấm xác nhận mà chưa chọn tệp | Chọn tệp rồi bấm lại |
| *(tên tệp)* không đúng định dạng file | Tệp không phải .xls hoặc .xlsx | Lưu lại tệp đúng định dạng Excel |
| *(tên tệp)* có kích thước quá lớn (tối đa 30MB) | Tệp vượt dung lượng cho phép | Chia tệp thành nhiều phần nhỏ hơn |
| Import thất bại | Phiên nhập không hoàn tất | Đọc lý do kèm theo, tải tệp lỗi để xem chi tiết |
| Không thể tải file | Hệ thống không lấy được tệp lỗi | Bấm **Làm mới** rồi thử lại |

*Bảng: Thông báo khi nhập sản phẩm từ Excel*{ .tbl-cap }


---

<p class="kw">Từ khóa tìm kiếm: nhập excel, import sản phẩm, nhập hàng loạt, file mẫu, tải file lỗi, lịch sử nhập</p>
