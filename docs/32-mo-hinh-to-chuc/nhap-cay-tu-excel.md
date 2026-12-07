---
title: "Nhập cây tổ chức từ tệp Excel"
description: "Mô hình tổ chức – Nhập cây tổ chức từ tệp Excel"
---

# Nhập cây tổ chức từ tệp Excel

<span class="doc-code">Hướng dẫn 32.4 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần khai hàng loạt đơn vị — dựng cây tổ chức lần đầu, hoặc cập nhật nhiều đơn vị một lượt sau khi có quyết định thay đổi mô hình tổ chức. |
| **Trước khi bắt đầu** | Bạn cần quyền nhập dữ liệu tổ chức từ Excel. Tệp phải theo đúng mẫu của hệ thống — tải mẫu ngay trên màn hình nhập. Tệp có định dạng `.xls` hoặc `.xlsx`, dung lượng dưới 30MB, mỗi lần chỉ nhập một tệp. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1NTXX3Kqg-mFWhRXWoTDOOzPvt-y-oAtV/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1NTXX3Kqg-mFWhRXWoTDOOzPvt-y-oAtV/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Mô hình tổ chức**, bấm **Nhập từ excel** ở góc trên bên phải.

    ![Nút Nhập từ excel ở góc trên bên phải được khoanh](img/hd_17_nut_nhap_excel.png){ loading=lazy }

2. Màn hình **Nhập mô hình tổ chức từ file excel** mở ra, đang ở thẻ **Nhập file**.

    ![Màn hình Nhập mô hình tổ chức từ file excel ở thẻ Nhập file](img/hd_18_man_nhap_excel.png){ loading=lazy }

3. Bấm nút tải mẫu ở góc trên bên phải màn hình để lấy tệp mẫu về máy.

    ![Nút tải tệp mẫu ở góc trên bên phải màn hình nhập được khoanh](img/hd_19_nut_tai_file_mau.png){ loading=lazy }

4. Điền dữ liệu vào tệp mẫu, rồi kéo thả tệp vào vùng **Kéo thả hoặc bấm để chọn file**, hoặc bấm vào vùng đó để chọn tệp.

    ![Vùng kéo thả tệp Excel được khoanh](img/hd_20_vung_chon_tep.png){ loading=lazy }

5. Tích ô **Dừng lại khi có lỗi** nếu bạn muốn hệ thống dừng ngay tại dòng lỗi đầu tiên thay vì nhập tiếp các dòng hợp lệ.

    ![Ô Dừng lại khi có lỗi được khoanh](img/hd_21_o_dung_khi_loi.png){ loading=lazy }

6. Bấm **Xác nhận nhập** ở chân màn hình.

    ![Nút Xác nhận nhập ở chân màn hình được khoanh](img/hd_22_nut_xac_nhan_nhap.png){ loading=lazy }

7. Chờ hệ thống xử lý — màn hình hiện trạng thái tiến trình, xong thì hiện kết quả gồm tổng số dòng, số dòng thành công và số dòng thất bại.

8. Chuyển sang thẻ **Lịch sử nhập** để tra lại các lần nhập trước và tải tệp liệt kê dòng lỗi.

    ![Thẻ Lịch sử nhập với danh sách các lần nhập trước](img/hd_23_the_lich_su.png){ loading=lazy }

## Kết quả

Các đơn vị hợp lệ trong tệp được thêm mới hoặc cập nhật vào cây tổ chức; hệ thống báo rõ bao nhiêu dòng thành công, bao nhiêu dòng thất bại.

!!! warning "Lưu ý"

    Hệ thống **so theo mã đơn vị**: mã chưa có thì tạo mới, mã đã có thì cập nhật đơn vị đó. Gõ sai một mã là thành hai đơn vị khác nhau chứ không phải báo lỗi.


!!! warning "Lưu ý"

    **Không đổi tên hay đổi thứ tự cột** trong tệp mẫu. Hệ thống kiểm từng cột tiêu đề và báo rõ cột thứ mấy sai; tệp thiếu hẳn dòng tiêu đề cũng bị từ chối.


!!! warning "Lưu ý"

    Tắt ô **Dừng lại khi có lỗi** thì các dòng hợp lệ **vẫn được nhập**, chỉ dòng sai bị bỏ. Kết quả báo "thành công" mà vẫn có số dòng thất bại là bình thường — phải mở tệp lỗi ra xem.


!!! tip "Mẹo"

    Với lần nhập đầu tiên hoặc tệp lớn, nên bật **Dừng lại khi có lỗi** để phát hiện sai mẫu ngay từ dòng đầu, đỡ phải dọn dữ liệu đã nhập nửa vời.


!!! tip "Mẹo"

    Ở thẻ **Lịch sử nhập**, dòng nào ở trạng thái **Thất bại** hoặc **Thành công nhưng còn dòng lỗi** đều có nút tải tệp lỗi — tệp này liệt kê từng dòng sai kèm lý do, sửa trực tiếp trên đó rồi nhập lại.


!!! tip "Mẹo"

    Xong một lần nhập, bấm **Import lại** để làm sạch kết quả cũ và chọn tệp mới, không cần đóng rồi mở lại màn hình.



---

<p class="kw">Từ khóa tìm kiếm: nhập excel, import cây tổ chức, tải file mẫu, lịch sử nhập, file lỗi</p>
