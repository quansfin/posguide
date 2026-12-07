---
title: "Khai báo hạn mức duyệt và các bước duyệt theo khoảng tiền"
description: "Cấu hình vận hành – Khai báo hạn mức duyệt và các bước duyệt theo khoảng tiền"
---

# Khai báo hạn mức duyệt và các bước duyệt theo khoảng tiền

<span class="doc-code">Hướng dẫn 07.4.2 · Cấu hình vận hành</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định chứng từ ở mức tiền nào thì qua mấy bước duyệt và ai duyệt — chẳng hạn phiếu đề xuất dưới 50 triệu chỉ cần kế toán xã duyệt, từ 50 triệu trở lên phải qua kế toán tỉnh rồi giám đốc tỉnh. |
| **Trước khi bắt đầu** | Danh mục vai trò và mô hình tổ chức phải được khai báo trước. Nên vẽ sẵn ra giấy các khoảng tiền và thứ tự người duyệt của từng khoảng — khai trực tiếp trên màn hình dễ sót bước. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1KMDoRJCIsDHR6dE_G-XW03Iq4c2kTVgU/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1KMDoRJCIsDHR6dE_G-XW03Iq4c2kTVgU/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Hạn mức duyệt** trong danh sách bên trái.

2. Xem bảng **Cấu hình hạn mức duyệt**. Bảng có các cột sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **STT** | Số thứ tự dòng theo trang đang xem |
    | **Tên cấu hình** | Tên nghiệp vụ áp dụng hạn mức duyệt |
    | **Số khoảng tiền** | Số khoảng giá trị tiền đã khai báo |
    | **Tổng số bước duyệt** | Tổng số bước duyệt của tất cả các khoảng |
    | **Trạng thái** | Công tắc bật tắt hiệu lực của cấu hình, lưu ngay khi bấm |
    | **Hành động** | Chứa nút mở màn hình cập nhật |

    *Bảng: Các cột của bảng Cấu hình hạn mức duyệt*{ .tbl-cap }

3. Bật hoặc tắt nhanh một cấu hình bằng **công tắc** ở cột **Trạng thái**. Hệ thống lưu ngay và báo *"Cập nhật trạng thái thành công"*.

4. Bấm nút ở cột **Hành động** của cấu hình cần sửa.

    ![Công tắc cột Trạng thái và nút ở cột Hành động được khoanh](img/hd_20_danh_sach_han_muc_duyet.png){ loading=lazy }

    Màn hình **Cập nhật cấu hình hạn mức** mở ra. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã cấu hình** | Có | Mã nghiệp vụ, ví dụ *STOCK_REQUESTS_APPROVE*. Không sửa được khi đang cập nhật cấu hình đã có. Bỏ trống thì báo *"Bắt buộc"*. |
    | **Tên action** | Không | Tên nghiệp vụ hiển thị trên bảng danh sách, ví dụ *Duyệt phiếu đề xuất đặt hàng*. |
    | **Hiệu lực** | Không | Công tắc quyết định cấu hình có được áp dụng hay không. |
    | **Min (>=)** | Có | Giá trị nhỏ nhất của khoảng tiền; khoảng **bao gồm** giá trị này. Phải nhỏ hơn **Max (&lt;)**. Hiển thị có phân tách hàng nghìn. |
    | **Max (&lt;)** | Có | Giá trị lớn nhất của khoảng tiền; khoảng **không bao gồm** giá trị này. Phải lớn hơn **Min (>=)**. |
    | **Ưu tiên** | Có | Số nguyên từ 1 trở lên, quyết định thứ tự thực hiện các bước duyệt. Không được trùng trong cùng một khoảng tiền. |
    | **Tên bước** | Không | Mô tả ngắn nội dung bước duyệt, ví dụ *Kế toán cấp tỉnh duyệt lần 1*. |
    | **Cấp tổ chức** | Có | Chọn **Điểm bán**, **Bưu điện xã**, **Bưu điện tỉnh** hoặc **Tổng công ty**. Đổi giá trị sẽ xoá vai trò đã chọn của bước đó. |
    | **Vai trò** | Có | Chỉ chọn được vai trò thuộc cấp tổ chức đã chọn. Chưa chọn cấp tổ chức thì ô này bị khoá và hiển thị gợi ý *"Chọn cấp tổ chức trước"*. |

    *Bảng: Các trường của màn hình Cập nhật cấu hình hạn mức*{ .tbl-cap }

5. Kiểm tra ô **Mã cấu hình** và sửa nội dung ô **Tên action** ở phần thông tin chung.

    ![Ô Mã cấu hình và ô Tên action được khoanh](img/hd_21_han_muc_duyet_thong_tin_chung.png){ loading=lazy }

6. Với mỗi khối **Khoảng tiền**, nhập giá trị vào ô **Min (>=)** và ô **Max (&lt;)**, rồi khai các dòng trong bảng **Các bước duyệt**: nhập **Ưu tiên**, **Tên bước**, chọn **Cấp tổ chức** rồi chọn **Vai trò**.

7. Bấm **Thêm bước duyệt** để thêm một bước vào khoảng đang mở; bấm **Thêm khoảng tiền** để thêm một khoảng mới.

    ![Khối Khoảng tiền và nút Thêm khoảng tiền được khoanh](img/hd_22_han_muc_duyet_khoang_tien.png){ loading=lazy }

8. Bỏ một khoảng thì bấm **Xoá khoảng** ở góc phải tiêu đề khối và xác nhận *"Xoá khoảng tiền này?"*. Bỏ một bước thì bấm biểu tượng thùng rác ở cuối dòng bước đó.

9. Bấm **Cập nhật** ở góc dưới bên phải.

## Kết quả

Hệ thống báo *"Cập nhật thành công"*, đóng màn hình cập nhật và làm mới bảng danh sách. Cột **Số khoảng tiền** và **Tổng số bước duyệt** cập nhật theo nội dung vừa khai. Chứng từ phát sinh sau đó được định tuyến qua đúng số bước duyệt và đúng vai trò theo giá trị tiền của chứng từ.

!!! warning "Lưu ý"

    Khoảng tiền **bao gồm Min và không bao gồm Max**. Khai hai khoảng *0 → 50.000.000* và *50.000.000 → 500.000.000* là liền mạch, không chồng lấn. Khai *0 → 50.000.000* rồi *50.000.001 → …* là bỏ sót các giá trị lẻ giữa hai mốc — chứng từ rơi vào khe đó sẽ không tìm được luồng duyệt nào.


!!! warning "Lưu ý"

    **Mỗi khoảng tiền phải có ít nhất một bước duyệt.** Xoá hết bước của một khoảng rồi bấm **Cập nhật** thì hệ thống từ chối với thông báo *"Mỗi khoảng tiền phải có ít nhất một bước duyệt"*.


!!! warning "Lưu ý"

    Đổi ô **Cấp tổ chức** của một bước sẽ **xoá vai trò đã chọn** của bước đó, vì danh sách vai trò lọc theo cấp. Chọn cấp tổ chức trước, chọn vai trò sau.


!!! warning "Lưu ý"

    Thứ tự ở ô **Ưu tiên** không được trùng trong cùng một khoảng tiền, nếu không hệ thống báo *"Thứ tự bước duyệt bị trùng trong cùng một khoảng tiền"*.


!!! tip "Mẹo"

    Cần tạm ngừng một luồng duyệt mà không muốn xoá cấu hình thì tắt **công tắc** ở cột **Trạng thái** trên bảng danh sách. Bật lại là toàn bộ khoảng tiền và bước duyệt trở lại nguyên như cũ.



---

<p class="kw">Từ khóa tìm kiếm: hạn mức duyệt, khoảng tiền, bước duyệt, luồng phê duyệt, ai duyệt chứng từ</p>
