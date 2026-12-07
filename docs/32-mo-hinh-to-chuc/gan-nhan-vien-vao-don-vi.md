---
title: "Gắn nhân viên vào đơn vị"
description: "Mô hình tổ chức – Gắn nhân viên vào đơn vị"
---

# Gắn nhân viên vào đơn vị

<span class="doc-code">Hướng dẫn 32.6 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có nhân viên mới về đơn vị, khi cần đổi vai trò của nhân viên tại đơn vị, hoặc khi nhân viên nghỉ và bạn cần cập nhật trạng thái làm việc. |
| **Trước khi bắt đầu** | Bạn cần quyền gán nhân viên theo lô. Hồ sơ nhân viên và danh mục vai trò phải đã được khai trước ở phân hệ nhân sự và phân hệ quản lý vai trò. Đơn vị đang chọn không được là **kho hub**. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><p class="video-cap">Video dùng chung cho: Nhập cây tổ chức từ tệp Excel; Tạo điểm bán hoặc kho hub từ cây tổ chức; Gắn nhân viên vào đơn vị</p><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1kBapfiQ5NboNr_B5-Phf9y8COXlQaawI/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1kBapfiQ5NboNr_B5-Phf9y8COXlQaawI/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Mô hình tổ chức**, chọn đơn vị trên cây rồi bấm **Gán nhân viên** ở khung chi tiết.

    ![Nút Gán nhân viên ở khung chi tiết đơn vị được khoanh](img/hd_26_nut_gan_nhan_vien.png){ loading=lazy }

2. Màn hình **Gắn nhân viên** mở ra, liệt kê các phân công hiện có của đơn vị.

    ![Màn hình Gắn nhân viên với ba dòng phân công hiện có](img/hd_27_man_gan_nhan_vien.png){ loading=lazy }

Mỗi dòng phân công gồm bốn ô chọn:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đơn vị / cửa hàng** | Có | Chọn từ cây, chỉ trong nhánh của đơn vị bạn đang mở. Không có kho hub trong danh sách. Bị khoá khi đơn vị đang mở là Điểm bán. Đổi đơn vị sẽ xoá nhân viên và vai trò đang chọn của dòng đó. |
| **Nhân viên** | Có | Chọn từ danh sách, tìm được theo từ khoá, cuộn để tải thêm. Chỉ bật sau khi đã chọn đơn vị. Hiển thị theo dạng tên và số điện thoại. |
| **Vai trò** | Có | Chọn từ danh sách đã lọc theo cấp tổ chức của đơn vị. Chỉ bật sau khi đã chọn nhân viên. |
| **Trạng thái** | Có | Chọn **Đang làm** hoặc **Đã nghỉ**. Dòng mới mặc định **Đang làm**. Chỉ bật sau khi đã chọn đơn vị. |

*Bảng: Các trường của một dòng phân công trên màn hình Gắn nhân viên*{ .tbl-cap }

3. Bấm **+ Thêm nhân viên & vai trò** ở dưới danh sách để thêm một dòng trống.

    ![Nút Thêm nhân viên và vai trò dưới danh sách được khoanh](img/hd_28_nut_them_nhan_vien.png){ loading=lazy }

4. Chọn lần lượt đơn vị, nhân viên, vai trò và trạng thái cho dòng mới.

5. Cần gỡ một dòng thì bấm dấu nhân màu đỏ ở cuối dòng đó.

6. Bấm **Xác nhận** ở chân màn hình để lưu toàn bộ danh sách.

    ![Nút Xác nhận ở chân màn hình Gắn nhân viên được khoanh](img/hd_29_nut_xac_nhan_gan.png){ loading=lazy }

## Kết quả

Hệ thống báo **Gán nhân viên thành công**, đóng màn hình và làm mới quyền của các nhân viên liên quan.

!!! warning "Lưu ý"

    Bốn ô chọn **bật lần lượt**: chưa chọn đơn vị thì không chọn được nhân viên, chưa chọn nhân viên thì không chọn được vai trò. Làm đúng thứ tự từ trái sang phải.


!!! warning "Lưu ý"

    Danh sách **Vai trò** lọc theo cấp tổ chức của đơn vị đã chọn. Vai trò dành cho cấp tỉnh không xuất hiện khi bạn gán ở cấp xã — không phải danh mục bị thiếu.


!!! warning "Lưu ý"

    Một nhân viên chỉ có **một phân công đang hiệu lực tại một đơn vị**. Khai cùng một nhân viên hai dòng trong cùng đơn vị với vai trò hoặc trạng thái khác nhau thì hệ thống chặn cả lượt lưu.


!!! warning "Lưu ý"

    Nhân viên đã có trong danh sách **không xuất hiện lại** ở ô chọn của các dòng khác, nên không lo chọn trùng.


!!! warning "Lưu ý"

    Gỡ một dòng **đã lưu** là xoá phân công thật khỏi đơn vị và làm mới quyền của nhân viên đó ngay — không phải chờ bấm **Xác nhận**. Gỡ dòng **vừa thêm, chưa lưu** thì chỉ bỏ dòng khỏi danh sách.


!!! warning "Lưu ý"

    Chuyển trạng thái sang **Đã nghỉ** làm nhân viên mất quyền tác nghiệp tại đơn vị đó. Chỉ đổi khi nhân viên thực sự thôi việc tại đơn vị.


!!! tip "Mẹo"

    Nút **Gán nhân viên** không hiện khi nút đang chọn là **kho hub** — kho hub không có nhân sự tác nghiệp riêng.


!!! tip "Mẹo"

    Đơn vị có nhiều phân công thì danh sách chia trang; dùng thanh phân trang ở dưới để xem tiếp.



---

<p class="kw">Từ khóa tìm kiếm: gán nhân viên, phân công nhân viên, gắn vai trò, đang làm, đã nghỉ</p>
