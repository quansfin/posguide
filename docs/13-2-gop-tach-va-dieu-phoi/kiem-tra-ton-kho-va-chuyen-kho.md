---
title: "Kiểm tra tồn kho nội bộ và tạo phiếu chuyển kho"
description: "Gộp, tách và điều phối đề xuất – Kiểm tra tồn kho nội bộ và tạo phiếu chuyển kho"
---

# Kiểm tra tồn kho nội bộ và tạo phiếu chuyển kho

<span class="doc-code">Hướng dẫn 13.2.4 · Gộp, tách và điều phối đề xuất</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi phiếu đề xuất đã duyệt và bạn cần quyết định lấy hàng ở đâu — điều chuyển từ kho nội bộ đang thừa, hay phải mua ngoài. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm thông tin chuyển kho và phải ở cấp **Bưu điện tỉnh** hoặc **Tổng công ty**. Phiếu phải ở trạng thái **Đã duyệt** và chưa gắn phiếu chuyển kho hay phiếu đặt hàng nào. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1u649Su_TCqKiUXOkmZ1AiIx39poRcju_/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1u649Su_TCqKiUXOkmZ1AiIx39poRcju_/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở chi tiết phiếu đề xuất đã duyệt, rồi bấm **Kiểm tra tồn kho** ở cuối màn hình.

    ![Nút Kiểm tra tồn kho ở cuối màn hình chi tiết phiếu được khoanh](img/hd_24_nut_kiem_tra_ton_kho.png){ loading=lazy }

2. Màn hình kiểm tra tồn kho mở ra. Đọc khối **Kho đủ số lượng hàng** ở đầu màn hình — đây là các kho đáp ứng được **toàn bộ** mặt hàng của phiếu.

    ![Màn hình kiểm tra tồn kho với khối Kho đủ số lượng hàng](img/hd_25_man_hinh_kiem_ton.png){ loading=lazy }

3. Soát bảng chi tiết tồn kho bên dưới. Mỗi kho trong phạm vi là một cột; ô hiển thị số khả dụng, kèm dòng phụ khi có hàng đang giữ chỗ.

    ![Bảng chi tiết tồn kho với mỗi kho là một cột](img/hd_26_bang_ton_kho.png){ loading=lazy }

4. Bấm **Tạo phiếu chuyển kho** bên cạnh kho bạn chọn làm nguồn.

    ![Nút Tạo phiếu chuyển kho bên cạnh kho đủ hàng được khoanh](img/hd_27_nut_tao_chuyen_kho.png){ loading=lazy }

5. Màn hình lập phiếu chuyển kho mở ra với kho xuất là kho vừa chọn và danh sách mặt hàng lấy theo phiếu đề xuất. Kiểm lại rồi lưu phiếu.

    ![Màn hình tạo phiếu chuyển kho với kho xuất và danh sách sản phẩm điền sẵn](img/hd_28_man_hinh_chuyen_kho.png){ loading=lazy }

6. Không có kho nào đủ hàng thì đóng màn hình và chuyển hướng: bấm **Tạo phiếu đặt hàng NCC** để mua ngoài, hoặc **Gửi lên Tổng công ty** để nhờ cấp trên điều phối.

    ![Nút Tạo phiếu đặt hàng NCC ở cuối màn hình chi tiết phiếu được khoanh](img/hd_29_nut_tao_don_dat_hang.png){ loading=lazy }

## Kết quả

Bạn biết kho nội bộ có đáp ứng được phiếu hay không. Chọn được kho nguồn thì phiếu chuyển kho được lập với hàng và số lượng lấy sẵn theo phiếu đề xuất.

!!! warning "Lưu ý"

    Số trong mỗi ô là **tồn khả dụng — đã trừ phần đang giữ chỗ** cho chứng từ khác. Kho có 100 nhưng giữ chỗ 80 thì chỉ dùng được 20. Đừng đọc nhầm sang tổng tồn.


!!! warning "Lưu ý"

    Khối **Kho đủ số lượng hàng** chỉ liệt kê kho đáp ứng được **toàn bộ** mặt hàng của phiếu. Kho có nhiều hàng nhưng thiếu một mặt hàng vẫn không xuất hiện ở đây, dù nhìn bảng chi tiết thấy tồn khá dư dả.


!!! warning "Lưu ý"

    Thấy thông báo **Không có kho nào đủ số lượng hàng** thì đó không phải lỗi — nghĩa là phải mua ngoài hoặc nhờ Tổng công ty điều phối. Cân nhắc **Tách phiếu** nếu chỉ vài mặt hàng thiếu, để phần còn lại vẫn chuyển kho được.


!!! warning "Lưu ý"

    Các nút điều phối chỉ hiện với phiếu **Đã duyệt** và **chưa gắn** phiếu chuyển kho hay phiếu đặt hàng. Phiếu đã đi một hướng rồi thì không đổi sang hướng khác được.


!!! tip "Mẹo"

    Kho hiện dấu gạch ngang ở một dòng nghĩa là kho đó không có dữ liệu tồn cho mặt hàng đó, khác với tồn bằng 0. Cả hai đều không dùng được, nhưng dấu gạch thường là mặt hàng chưa từng nhập về kho đó.


!!! tip "Mẹo"

    Phiếu do Tổng công ty giao xuống thì màn hình chuyển kho tự chọn sẵn kho xuất là kho trung chuyển đã nhận hàng — bạn không phải nhớ hàng đang nằm ở đâu.



---

<p class="kw">Từ khóa tìm kiếm: kiểm tra tồn kho, kho đủ số lượng hàng, tạo phiếu chuyển kho, tồn khả dụng, điều phối nguồn hàng</p>
