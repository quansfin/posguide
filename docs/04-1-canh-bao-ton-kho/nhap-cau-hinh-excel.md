---
title: "Nhập cấu hình định mức tồn từ tệp Excel"
description: "Cảnh báo tồn kho – Nhập cấu hình định mức tồn từ tệp Excel"
---

# Nhập cấu hình định mức tồn từ tệp Excel

<span class="doc-code">Hướng dẫn 04.1.3 · Cảnh báo tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần cài định mức cho hàng chục, hàng trăm mặt hàng cùng lúc, hoặc cài cho nhiều điểm bán trong một lần — nhập tay từng dòng sẽ quá lâu. |
| **Trước khi bắt đầu** | Bạn cần quyền cấu hình cảnh báo tồn kho và một máy tính có phần mềm mở được tệp Excel. Chuẩn bị sẵn danh sách mã sản phẩm (SKU) kèm mức tồn tối thiểu, tối đa muốn cài. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1OCTB506a93aEZYNoJBczZ0xiKF661qqf/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1OCTB506a93aEZYNoJBczZ0xiKF661qqf/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Cài đặt cảnh báo**, mở thẻ **Theo từng sản phẩm** rồi bấm **Import Excel**.

    ![Nút Import Excel ở thẻ Theo từng sản phẩm](img/hd_13_nut_import_excel.png){ loading=lazy }

2. Ở mục **1. Tải file mẫu**, bấm **Tải mẫu excel** rồi mở tệp vừa tải về.

    ![Màn hình Import cấu hình cảnh báo tồn](img/hd_14_man_hinh_import.png){ loading=lazy }

3. Điền dữ liệu vào tệp mẫu theo các cột sau.

| Cột trong tệp Excel | Bắt buộc | Cách nhập |
|---|---|---|
| **Mã điểm bán** | Không | Để trống thì cấu hình áp theo phạm vi bạn đang đăng nhập. Nhập mã điểm bán để cài cho đúng điểm bán đó — dùng khi một tệp cài cho nhiều điểm bán. |
| **SKU** | Có | Mã sản phẩm; hệ thống đối chiếu theo mã này. |
| **Tên sản phẩm** | Không | Chỉ để bạn dễ đọc, hệ thống không dùng để đối chiếu. |
| **Ngưỡng Min** | Có | Số không âm, phải nhỏ hơn ngưỡng Max. |
| **Ngưỡng Max** | Không | Số không âm, phải lớn hơn ngưỡng Min. Bỏ trống nếu không cần cài mức tối đa. |

*Bảng: Các cột của tệp Excel cấu hình định mức tồn*{ .tbl-cap }

4. Lưu tệp, rồi kéo tệp vào vùng **Kéo thả file Excel hoặc bấm để chọn** ở mục **2. Upload file đã điền**.

    ![Chọn tệp Excel đã điền để nạp lên](img/hd_15_chon_tep_excel.png){ loading=lazy }

5. Chờ hệ thống xử lý. Trong lúc chạy, màn hình hiện dòng *Đang xử lý file Excel…* — không đóng màn hình này.

6. Đọc kết quả ở ba số **Tổng dòng**, **Đã áp dụng**, **Dòng lỗi**. Có dòng lỗi thì mở bảng **Danh sách dòng lỗi** để xem số thứ tự dòng, mã sản phẩm và lý do.

    ![Kết quả nạp tệp và danh sách dòng lỗi](img/hd_16_ket_qua_import.png){ loading=lazy }

7. Sửa các dòng lỗi trong tệp Excel rồi nạp lại tệp; hoặc bấm **Đóng** nếu đã xong.

## Kết quả

Số ở **Đã áp dụng** cho biết bao nhiêu dòng đã được ghi nhận. Các sản phẩm này xuất hiện ở thẻ **Đã cài đặt** với ngưỡng Min, Max vừa nạp.

!!! warning "Lưu ý"

    Chỉ nộp tệp đúng mẫu vừa tải về, định dạng `.xlsx` hoặc `.xls`. Tự thêm cột, đổi tên cột hay đổi thứ tự cột sẽ làm dòng bị bỏ qua.


!!! warning "Lưu ý"

    Hệ thống nạp **từng dòng độc lập**: dòng đúng được áp ngay, dòng sai bị bỏ. Vì vậy nạp lại tệp đã sửa không tạo ra bản ghi trùng, nhưng cũng có nghĩa là không có bước hoàn tác — nạp sai ngưỡng thì phải sửa lại bằng tệp mới hoặc sửa tay từng dòng.


!!! tip "Mẹo"

    Nạp thử 5–10 dòng trước để chắc tệp đúng mẫu, rồi mới nạp toàn bộ danh sách.



---

<p class="kw">Từ khóa tìm kiếm: import excel cảnh báo, nhập định mức từ excel, file mẫu ngưỡng min max</p>
