---
title: "Xử lý khi đối soát lệch hoặc chưa xác định được tính chất điều chỉnh"
description: "Hóa đơn hàng trả lại – Xử lý khi đối soát lệch hoặc chưa xác định được tính chất điều chỉnh"
---

# Xử lý khi đối soát lệch hoặc chưa xác định được tính chất điều chỉnh

<span class="doc-code">Hướng dẫn 14.3.4 · Hóa đơn hàng trả lại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi màn hình đối soát báo lệch nên nút chốt bị khoá, hoặc khi hệ thống không đọc được hoá đơn là điều chỉnh tăng hay giảm nên chưa đối soát được, hoặc khi bạn tải nhầm tệp và cần nạp lại. |
| **Trước khi bắt đầu** | Hoá đơn phải **chưa chốt chứng từ**. Hoá đơn đã chốt thì không gỡ và không sửa được nữa. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/17PwqdNJIiN5OycHxqtUJaykF-iCBvKdn/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/17PwqdNJIiN5OycHxqtUJaykF-iCBvKdn/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, mở màn hình chi tiết của phiếu, rồi bấm **Xem đối soát** trên đợt cần xử lý.

2. Kết quả lệch thì đọc dải đỏ **Hoá đơn lệch so với phiếu xuất kho trả NCC — không thể chốt chứng từ**; phần mô tả bên dưới nêu dòng nào lệch và lệch bao nhiêu. Trong bảng, dòng lệch được tô nền đỏ nhạt.

    ![Màn hình đối soát với kết quả lệch](img/hd_11_doi_soat_lech.png){ loading=lazy }

3. Sửa xong phiếu trả, hoặc đề nghị nhà cung cấp phát hành lại hoá đơn, rồi bấm **Đối soát lại** để hệ thống so lại hai vế.

    ![Nút Đối soát lại được khoanh](img/hd_12_nut_doi_soat_lai.png){ loading=lazy }

4. Hệ thống chưa đọc được tính chất điều chỉnh thì màn hình hiện dải vàng **Chưa xác định được hoá đơn điều chỉnh tăng hay giảm** và dừng đối soát.

    ![Màn hình đối soát với dải cảnh báo chưa xác định tính chất điều chỉnh](img/hd_13_chua_xac_dinh_dau.png){ loading=lazy }

5. Chọn **Điều chỉnh giảm**, **Điều chỉnh tăng** hoặc **Không đổi giá trị** trong dải vàng, rồi bấm **Ghi nhận**.

    ![Ba lựa chọn tính chất điều chỉnh và nút Ghi nhận được khoanh](img/hd_14_chon_tinh_chat.png){ loading=lazy }

6. Tải nhầm tệp thì bấm biểu tượng thùng rác màu đỏ cạnh chữ **Hoá đơn điều chỉnh giảm** trong khối hoá đơn của đợt trả.

    ![Biểu tượng gỡ hoá đơn trong khối Hoá đơn điều chỉnh giảm được khoanh](img/hd_15_nut_go_hoa_don.png){ loading=lazy }

7. Bấm **Gỡ hoá đơn** trong hộp xác nhận, rồi tiếp nhận lại tệp đúng theo công việc [Tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp](../14-3-hoa-don-hang-tra-lai/tiep-nhan-hoa-don-ncc.md).

    ![Hộp xác nhận gỡ hoá đơn điều chỉnh khỏi đợt trả](img/hd_16_xac_nhan_go.png){ loading=lazy }

## Kết quả

Bấm **Đối soát lại** thì hệ thống báo **Đã đối soát lại** và cập nhật kết luận cùng bảng so sánh. Ghi nhận tính chất điều chỉnh thì hệ thống báo **Đã ghi nhận tính chất điều chỉnh** rồi đối soát lại ngay. Gỡ hoá đơn thì hệ thống báo **Đã gỡ hoá đơn khỏi đợt trả** và khối hoá đơn quay về trạng thái **Chưa tiếp nhận**.

!!! warning "Lưu ý"

    Lệch ngoài dung sai thì **không có cách ghi đè**. Nút **Chốt chứng từ & ghi giảm công nợ** bị khoá cứng cho tới khi hai vế khớp. Chỉ có hai đường: sửa phiếu trả cho đúng thực tế, hoặc đề nghị nhà cung cấp phát hành lại hoá đơn.


!!! warning "Lưu ý"

    Chưa chọn tính chất điều chỉnh mà bấm **Ghi nhận** sẽ bị chặn với thông báo "Chọn tính chất điều chỉnh trước". Hệ thống **không tự mặc định** là điều chỉnh giảm, vì đoán sai dấu là ghi sai chiều công nợ.


!!! warning "Lưu ý"

    Gỡ hoá đơn là **xoá hẳn khỏi đợt trả**, không phải ẩn đi. Chỉ gỡ khi chắc chắn tệp sai; gỡ xong phải tiếp nhận lại thì đợt mới có chứng từ.


!!! warning "Lưu ý"

    Biểu tượng gỡ hoá đơn **không hiện** với hoá đơn đã chốt chứng từ. Đây là quy định, không phải lỗi giao diện.


!!! tip "Mẹo"

    Trước khi kết luận hoá đơn sai, hãy xem cột **Kết quả** của từng dòng. Dòng **Chưa ghép được** thường là do đơn vị tính trên hoá đơn không quy đổi được về đơn vị gốc — sửa quy đổi đơn vị của mặt hàng rồi bấm **Đối soát lại** là khớp, không cần phiền nhà cung cấp.



---

<p class="kw">Từ khóa tìm kiếm: đối soát lệch, đối soát lại, tính chất điều chỉnh, gỡ hoá đơn, điều chỉnh tăng giảm</p>
