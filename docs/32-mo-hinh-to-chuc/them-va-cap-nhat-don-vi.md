---
title: "Thêm và cập nhật đơn vị tổ chức"
description: "Mô hình tổ chức – Thêm và cập nhật đơn vị tổ chức"
---

# Thêm và cập nhật đơn vị tổ chức

<span class="doc-code">Hướng dẫn 32.2 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có đơn vị mới cần đưa vào cây tổ chức, hoặc khi thông tin của một đơn vị đã có thay đổi — đổi địa chỉ, đổi người liên hệ, chuyển sang ngừng hoạt động. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo hoặc cập nhật đơn vị tổ chức. Đơn vị cha phải đã tồn tại trên cây, vì loại đơn vị được suy ra từ đơn vị cha. Chuẩn bị trước mã đơn vị do đơn vị cấp. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1aO2Py8xAT65n_STjgcF__Wu65bTSEtRT/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1aO2Py8xAT65n_STjgcF__Wu65bTSEtRT/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Mô hình tổ chức**, bấm **Thêm đơn vị** ở góc trên bên phải.

    ![Nút Thêm đơn vị ở góc trên bên phải được khoanh](img/hd_09_nut_them_don_vi.png){ loading=lazy }

2. Màn hình **Thêm đơn vị tổ chức** mở ra bên phải.

    ![Màn hình Thêm đơn vị tổ chức với đầy đủ các trường](img/hd_10_form_them_don_vi.png){ loading=lazy }

Biểu mẫu gồm các trường sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Mã đơn vị** | Có | Gõ tay. Chỉ gồm chữ cái, số, dấu gạch dưới và dấu gạch ngang; không trùng với đơn vị nào khác. Ở chế độ cập nhật, trường này bị khoá không sửa được. |
| **Tên đơn vị** | Có | Gõ tay, tên hiển thị của đơn vị trên cây. |
| **Loại đơn vị / Cấp tổ chức** | Không | Không chọn tay được. Hệ thống tự điền cấp kế tiếp của đơn vị cha ngay sau khi bạn chọn đơn vị cha. |
| **Đơn vị cha** | Có | Chọn từ cây tổ chức, tìm được theo tên. Ẩn khi đơn vị đang sửa là Tổng công ty. |
| **Vùng** | Không | Chọn một hoặc nhiều vùng. Chỉ hiện khi loại đơn vị là Bưu điện tỉnh hoặc Bưu điện xã, nên phải chọn đơn vị cha trước mới thấy trường này. |
| **Mã số thuế** | Có với Tổng công ty và Bưu điện tỉnh | Gõ tay. Bưu điện tỉnh khai mã số thuế riêng, không lấy theo Tổng công ty. **Không hiện** với loại đơn vị Bưu điện xã — cấp xã thừa hưởng mã số thuế của Bưu điện tỉnh. |
| **Địa chỉ** | Không | Gõ tay, ô nhập tự giãn theo nội dung. |
| **Ngày hiệu lực hoạt động** | Không | Chọn từ lịch, xoá được. |
| **Người liên hệ** | Không | Gõ tay, tên người phụ trách đơn vị. |
| **Số điện thoại liên hệ** | Không | Gõ tay, mặc định đầu số Việt Nam. Sai định dạng thì hệ thống báo ngay tại trường. |
| **Trạng thái hoạt động** | Không | Chọn **Đang hoạt động** hoặc **Ngừng hoạt động**. Mặc định là Đang hoạt động. |

*Bảng: Các trường của màn hình Thêm và Cập nhật đơn vị tổ chức*{ .tbl-cap }

3. Chọn **Đơn vị cha** trước tiên — hệ thống điền luôn **Loại đơn vị / Cấp tổ chức** và mở khoá trường **Vùng**.

    ![Ô Đơn vị cha trên biểu mẫu thêm đơn vị được khoanh](img/hd_46_o_don_vi_cha.png){ loading=lazy }

4. Nhập các trường còn lại, rồi bấm **Xác nhận**.

    ![Nút Xác nhận ở chân màn hình Thêm đơn vị tổ chức được khoanh](img/hd_11_nut_xac_nhan_don_vi.png){ loading=lazy }

5. Cần thêm đơn vị cấp dưới của một nút cụ thể thì đưa chuột lên nút đó trên cây và bấm dấu cộng màu xanh hiện ra ở cuối dòng — hệ thống điền sẵn đơn vị cha và loại đơn vị.

    ![Dấu cộng màu xanh ở cuối nút Bưu điện tỉnh Nghệ An được khoanh](img/hd_12_nut_them_nhanh.png){ loading=lazy }

6. Muốn sửa một đơn vị đã có thì chọn đơn vị trên cây rồi bấm **Cập nhật** ở khung chi tiết.

    ![Nút Cập nhật ở khung chi tiết đơn vị được khoanh](img/hd_13_nut_cap_nhat.png){ loading=lazy }

7. Màn hình **Cập nhật đơn vị tổ chức** mở ra với dữ liệu của đơn vị đã nạp sẵn.

    ![Màn hình Cập nhật đơn vị tổ chức với dữ liệu đã nạp sẵn](img/hd_14_form_cap_nhat.png){ loading=lazy }

8. Sửa các trường cần đổi rồi bấm **Xác nhận**.

    ![Nút Xác nhận ở chân màn hình Cập nhật đơn vị tổ chức được khoanh](img/hd_47_nut_xac_nhan_sua.png){ loading=lazy }

## Kết quả

Hệ thống báo thêm hoặc cập nhật thành công, đóng biểu mẫu và làm mới cây tổ chức; đơn vị vừa lưu được chọn sẵn để bạn đối chiếu.

!!! warning "Lưu ý"

    Ở chế độ cập nhật, **Mã đơn vị** và **Loại đơn vị / Cấp tổ chức** bị khoá. Cần đổi mã thì phải khai đơn vị mới, không sửa được đơn vị cũ.


!!! warning "Lưu ý"

    **Không đổi được đơn vị cha** của một đơn vị đang có cấp dưới. Muốn chuyển cả nhánh thì dùng quyết định tách / gộp — xem công việc [Lập quyết định tách hoặc gộp đơn vị](../32-mo-hinh-to-chuc/lap-quyet-dinh-tach-gop.md).


!!! warning "Lưu ý"

    Đơn vị cha phải có cấp **cao hơn** đơn vị đang khai, và **không chọn được Điểm bán làm đơn vị cha** — Điểm bán là cấp thấp nhất. Một đơn vị cũng không thể là đơn vị cha của chính nó.


!!! warning "Lưu ý"

    Đổi **Trạng thái hoạt động** sang **Ngừng hoạt động** không xoá đơn vị: đơn vị vẫn nằm trên cây, hiện mờ kèm chữ **(Ngưng hoạt động)** và vẫn tra cứu được.


!!! tip "Mẹo"

    Dùng dấu cộng trên cây thay cho nút **Thêm đơn vị** khi bạn đã biết rõ đơn vị cha — đỡ một bước chọn và tránh chọn nhầm nhánh. Riêng ở nút **Bưu điện xã**, dấu cộng mở biểu mẫu **tạo điểm bán** chứ không phải thêm đơn vị, vì cấp dưới của xã chỉ có điểm bán.


!!! tip "Mẹo"

    Một đơn vị thuộc được **nhiều vùng**. Vùng chỉ dùng để lọc cây cho dễ tìm, không ảnh hưởng phân quyền hay số liệu.



---

<p class="kw">Từ khóa tìm kiếm: thêm đơn vị, tạo đơn vị tổ chức, sửa đơn vị, cập nhật đơn vị, khai đơn vị mới</p>
