---
title: "Lập quyết định tách hoặc gộp đơn vị"
description: "Mô hình tổ chức – Lập quyết định tách hoặc gộp đơn vị"
---

# Lập quyết định tách hoặc gộp đơn vị

<span class="doc-code">Hướng dẫn 32.7 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có quyết định gộp nhiều Bưu điện tỉnh / xã thành một, hoặc tách một Bưu điện tỉnh / xã thành nhiều đơn vị, cần khai lên hệ thống. |
| **Trước khi bắt đầu** | Bạn cần quyền lập quyết định. Chuẩn bị: số quyết định, ngày quyết định, ngày hiệu lực, mã và tên các đơn vị sau tách / gộp; với cấp tỉnh thêm mã số thuế và pod chỉ định. Các đơn vị nguồn phải đang hoạt động, trong phạm vi quản lý của bạn và không nằm trong quyết định khác đang chờ. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><p class="video-cap">Video dùng chung cho: Lập quyết định tách hoặc gộp đơn vị; Trình duyệt, duyệt và áp dụng quyết định tách gộp</p><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1py7X-dTq5zx13IhlnA1kTWf1ocZMXMTo/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1py7X-dTq5zx13IhlnA1kTWf1ocZMXMTo/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Vận hành** › **Tách / gộp đơn vị**.

    ![Menu Vận hành với mục Tách / gộp đơn vị](img/hd_30_menu_tachgop.png){ loading=lazy }

2. Bấm **Tạo quyết định** ở góc trên bên phải.

    ![Nút Tạo quyết định được khoanh](img/hd_32_nut_tao_quyet_dinh.png){ loading=lazy }

3. Màn hình **Tạo quyết định tách / gộp đơn vị** mở ra ở bước 1 **Đơn vị nguồn / đích** trong bốn bước.

Bước 1 gồm các trường sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Loại quyết định** | Có | Chọn **Gộp đơn vị** (mặc định) hoặc **Tách đơn vị**. Đổi loại xoá sạch đơn vị nguồn, đơn vị sau, phân bổ và mã đã nhập. Khi sửa thì không đổi được. |
| **Các đơn vị bị gộp** / **Đơn vị bị tách** | Có | Chọn từ cây tổ chức, tìm theo tên đơn vị. Gộp chọn từ hai đơn vị; tách chọn đúng một. Chỉ Bưu điện tỉnh hoặc Bưu điện xã, cùng cấp. |
| **Mã đơn vị** | Có | Gõ trùng mã một đơn vị nguồn để **giữ mã**, hoặc gõ mã mới. Chỉ chữ, số, gạch dưới, gạch ngang. Mã xã phải bắt đầu bằng mã tỉnh. |
| **Tên đơn vị** | Không | Bỏ trống khi giữ mã thì giữ tên cũ. Đơn vị mã mới thì bắt buộc có tên. |
| **Đơn vị cha** | Có | Tỉnh: cha là Tổng công ty. Xã: cha là Bưu điện tỉnh của đơn vị nguồn. |
| **Mã số thuế** | Không | Chỉ hiện khi nguồn là Bưu điện tỉnh. 10 hoặc 13 số. Bắt buộc lúc trình duyệt với đơn vị mã mới khi gộp và mọi đơn vị khi tách. |

*Bảng: Các trường của bước 1 — Đơn vị nguồn / đích*{ .tbl-cap }

4. Chọn **Loại quyết định**.

    ![Bước 1 trống, nhóm Loại quyết định được khoanh số 4 và ô đơn vị nguồn số 5](img/hd_49_qd_buoc1_trong.png){ loading=lazy }

5. Chọn đơn vị nguồn ở ô **Các đơn vị bị gộp** hoặc **Đơn vị bị tách** (ô số 5 trong hình ở bước 4).

6. Nhập **Mã đơn vị**, **Tên đơn vị**, **Đơn vị cha** cho đơn vị sau tách / gộp. Quyết định tách: bấm **Thêm đơn vị sau khi tách** để khai thêm dòng.

    ![Bước 1 đã khai đủ, ô Mã đơn vị và nút Tiếp tục được khoanh](img/hd_50_qd_buoc1_da_nhap.png){ loading=lazy }

7. Bấm **Tiếp tục**. Hệ thống kiểm tra và lập bản xem trước.

8. Ở bước 2 **Phân bổ & mã đơn vị**, nếu nguồn là Bưu điện tỉnh, chọn **Pod chỉ định cho tỉnh sau tách / gộp**. Dòng gợi ý bên dưới cho biết pod hiện tại của từng tỉnh nguồn.

    ![Bước 2, ô Pod chỉ định khoanh số 8, nút Áp dụng mã gợi ý cho tất cả khoanh số 9](img/hd_51_qd_buoc2.png){ loading=lazy }

9. Trong bảng **Đơn vị con đổi cha**, để trống ô **Mã sau áp dụng** để giữ mã, gõ mã mới, hoặc bấm **Áp dụng mã gợi ý cho tất cả** để điền mã gợi ý cho mọi dòng.

10. Quyết định tách: chọn **Phân bổ sang** cho từng dòng ở bảng **Kho cấp đơn vị** và **Nhân sự tại đơn vị bị tách**; nếu không đơn vị nào giữ mã, chọn **Đơn vị nhận công nợ / chứng từ không theo cửa hàng**. Rồi bấm **Tiếp tục**.

11. Bước 3 **Ảnh hưởng** chỉ để đọc: bốn chỉ số (điểm bán chuyển đơn vị, cửa hàng cập nhật mã, phân công nhân sự chuyển, đối tượng cấu hình), khối **Lưu ý**, bảng cửa hàng chuyển pod và bảng **Chứng từ dở dang**. Đọc xong bấm **Tiếp tục**.

    ![Bước 3 Ảnh hưởng với bốn chỉ số, cảnh báo và bảng chứng từ dở dang](img/hd_52_qd_buoc3.png){ loading=lazy }

12. Ở bước 4 **Kế thừa & hiệu lực**: quyết định gộp chọn đơn vị nguồn được giữ cấu hình cho từng mục; tỉnh có đơn vị mã mới chọn **Nhà cung cấp** hoá đơn điện tử.

13. Nhập **Số quyết định**, **Ngày quyết định**, **Ngày hiệu lực**, **Ghi chú**.

    ![Bước 4, ô Số quyết định khoanh số 13 và nút Lưu nháp khoanh số 14](img/hd_53_qd_buoc4.png){ loading=lazy }

14. Bấm **Lưu nháp**.

Bước 4 gồm các trường sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Cấu hình giữ lại** (từng mục) | Có | Chỉ hiện khi gộp. Mỗi mục (bảng giá bán, coupon, chính sách trả hàng, CTKM, nhà cung cấp…) chọn một đơn vị nguồn. Mặc định chọn đơn vị đầu tiên. |
| **Nhà cung cấp** (hoá đơn điện tử) | Có | Chỉ hiện với đơn vị mã mới cấp tỉnh. Mã số thuế phải được nhà cung cấp cấp quyền phát hành. |
| **Số quyết định** | Có | Ví dụ 1234/QĐ-BĐVN. |
| **Ngày quyết định** | Không | Ngày ký quyết định. |
| **Ngày hiệu lực** | Có | Chỉ chọn từ ngày mai. Tách / gộp tỉnh chỉ chọn được ngày 01 của tháng. |
| **Ghi chú** | Không | Gõ tự do. |

*Bảng: Các trường của bước 4 — Kế thừa & hiệu lực*{ .tbl-cap }

## Kết quả

Hệ thống báo "Đã tạo quyết định tách / gộp ở trạng thái nháp" (khi sửa: "Đã cập nhật quyết định nháp"); quyết định hiện trong danh sách với trạng thái **Nháp**. Cây tổ chức **chưa** thay đổi.

!!! warning "Lưu ý"

    Bước 2 còn khối đỏ **Cần sửa trước khi lưu / trình duyệt** thì không sang được bước 3 — hệ thống báo "Còn lỗi cần sửa trước khi tiếp tục". Sửa theo từng dòng lỗi rồi bấm **Kiểm tra lại**.


!!! warning "Lưu ý"

    Quyết định có điểm bán đổi tỉnh phải có ngày hiệu lực là **ngày 01 của tháng**, vì kỳ đối soát điểm bán – Tỉnh tròn tháng.


!!! warning "Lưu ý"

    Tách chỉ cho **một** đơn vị sau tách giữ mã gốc. Nếu không đơn vị nào giữ mã thì phải chỉ định đơn vị nhận công nợ và chứng từ không theo cửa hàng, và phải phân bổ hết nhân sự.


!!! warning "Lưu ý"

    Nhân sự gắn nhãn **HRM — không chuyển** được hệ thống nhân sự tự chuyển, tách / gộp không động tới.


!!! warning "Lưu ý"

    Chứng từ dở dang **không chặn** lập hay áp dụng quyết định; hệ thống tự huỷ, giao đơn vị mới hoặc để chạy nốt ở đơn vị cũ lúc áp dụng.


!!! warning "Lưu ý"

    Quyết định tách thì toàn bộ cấu hình được **nhân bản** cho mọi đơn vị sau tách. Quyết định gộp thì cấu hình của đơn vị **không được chọn** sẽ không chuyển sang đơn vị mới.


!!! tip "Mẹo"

    Mục gắn nhãn **Xung đột** ở bước 4 là mục các đơn vị nguồn đang cấu hình khác nhau — đúng chỗ bạn cần quyết.


!!! tip "Mẹo"

    Quyết định **Nháp** hoặc **Từ chối** sửa được bằng nút **Sửa**. Sau khi trình duyệt thì không sửa được — xem [Trình duyệt, duyệt và áp dụng quyết định tách gộp](../32-mo-hinh-to-chuc/duyet-quyet-dinh-tach-gop.md).



---

<p class="kw">Từ khóa tìm kiếm: tách đơn vị, gộp đơn vị, quyết định tách gộp, kế thừa cấu hình, giữ mã, pod chỉ định</p>
