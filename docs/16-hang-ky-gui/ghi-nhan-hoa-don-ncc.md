---
title: "Ghi nhận hoá đơn nhà cung cấp cho kỳ"
description: "Hàng ký gửi – Ghi nhận hoá đơn nhà cung cấp cho kỳ"
---

# Ghi nhận hoá đơn nhà cung cấp cho kỳ

<span class="doc-code">Hướng dẫn 16.4 · Hàng ký gửi</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau khi kỳ đã chốt và nhà cung cấp đã phát hành hoá đơn cho kỳ đó, bạn cần đưa hoá đơn vào hệ thống và xem tổng tiền có khớp biên bản hay không. |
| **Trước khi bắt đầu** | Kỳ phải ở trạng thái **Đã chốt**. Kỳ chưa chốt thì thẻ hoá đơn chỉ hiện ô nhắc và không cho tải gì lên — nhà cung cấp chỉ xuất hoá đơn sau khi ba bên đối soát xong. Bạn cần có tệp XML hoá đơn do nhà cung cấp phát hành. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/17ucFl4qCP1ovHc6I6-oUv_K_bCVwUIoW/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/17ucFl4qCP1ovHc6I6-oUv_K_bCVwUIoW/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Từ màn hình **Đối soát hàng ký gửi**, bấm **Hoá đơn NCC** trên dòng kỳ đã chốt. Nút này mở thẳng vào thẻ hoá đơn của kỳ.

    ![Nút Hoá đơn NCC trên dòng kỳ đã chốt được khoanh](img/hd_25_nut_hoa_don_ncc.png){ loading=lazy }

2. Kéo tệp XML hoá đơn vào vùng **Kéo thả hoặc bấm để tải hoá đơn XML vào kỳ này**, hoặc bấm vào vùng đó để chọn tệp.

    ![Vùng kéo thả tệp hoá đơn XML được khoanh](img/hd_26_vung_tai_hoa_don.png){ loading=lazy }

3. Đọc thông báo hệ thống trả về sau khi tải: **Đã ghi nhận hoá đơn**, hoặc cảnh báo hoá đơn đã tồn tại.

4. Đọc ô thông báo kết quả đối chiếu ở đầu thẻ: **Khớp biên bản** màu xanh, **Lệch biên bản** màu đỏ kèm nội dung lệch, hoặc **Chưa kiểm**.

    ![Ô thông báo kết quả đối chiếu Khớp biên bản ở đầu thẻ](img/hd_27_ket_qua_doi_chieu.png){ loading=lazy }

5. Đọc bảng hoá đơn của kỳ: mỗi dòng một hoá đơn kèm loại, ký hiệu và số, ngày hoá đơn, hạn thanh toán, số tiền trước thuế, thuế, tổng tiền và nguồn.

    ![Bảng hoá đơn nhà cung cấp của kỳ](img/hd_28_bang_hoa_don.png){ loading=lazy }

6. Vừa sửa hoá đơn ở phía nhà cung cấp thì bấm **Kiểm tổng lại** để hệ thống chạy lại đối chiếu.

    ![Nút Kiểm tổng lại được khoanh](img/hd_29_nut_kiem_tong.png){ loading=lazy }

7. Cần bỏ một hoá đơn nhập sai thì bấm **Xoá** ở cuối dòng hoá đơn đó, rồi xác nhận.

    ![Nút Xoá ở cuối dòng hoá đơn được khoanh](img/hd_30_nut_xoa_hoa_don.png){ loading=lazy }

## Kết quả

Hoá đơn của kỳ nằm trong bảng và ô thông báo cho biết tổng tiền hoá đơn có khớp biên bản đã chốt hay không. Khi kết quả là **Khớp biên bản**, nút **Ghi nợ chính thức** mới bấm được.

!!! warning "Lưu ý"

    Kết quả **Lệch biên bản** chặn hẳn việc ghi nợ chính thức. Đọc nội dung lệch trong ô thông báo, liên hệ nhà cung cấp xuất lại hoặc xuất hoá đơn điều chỉnh, rồi bấm **Kiểm tổng lại**. Đừng tự sửa số ở đâu cho khớp — biên bản đã đóng băng, không sửa được.


!!! warning "Lưu ý"

    Một kỳ có thể có nhiều hoá đơn: một hoá đơn gốc và các hoá đơn điều chỉnh tăng hoặc giảm. Hệ thống đối chiếu **tổng** của cả cụm với biên bản, không đối chiếu từng dòng hàng.


!!! warning "Lưu ý"

    Sau khi đã ghi nợ chính thức, hoá đơn của kỳ **không xoá được** nữa — nút **Xoá** chuyển sang trạng thái không cho bấm. Rà kỹ hoá đơn trước khi ghi nợ.


!!! warning "Lưu ý"

    Cột **Hạn thanh toán** để trống kèm nhãn **Chưa xác định hạn** khi hợp đồng chưa khai số ngày trả chậm. Hệ thống không chặn, nhưng nên khai vào hợp đồng để theo dõi hạn trả về sau.


!!! tip "Mẹo"

    Cột **Nguồn** cho biết hoá đơn vào hệ thống bằng đường nào: **Email** là hệ thống tự đọc từ thư nhà cung cấp gửi, **Tải lên** là bạn tự tải tệp XML, **Nhập tay** là gõ trực tiếp.


!!! tip "Mẹo"

    Nút **Tải XML mẫu để test** chỉ dùng khi kiểm thử hệ thống, sinh ra tệp mẫu ngay tại máy bạn. Nghiệp vụ thật luôn dùng tệp XML do nhà cung cấp phát hành.



---

<p class="kw">Từ khóa tìm kiếm: hoá đơn ncc ký gửi, tải hoá đơn xml, kiểm tổng lại, lệch biên bản</p>
