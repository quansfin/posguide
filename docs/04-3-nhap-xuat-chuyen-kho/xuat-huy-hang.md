---
title: "Xuất huỷ hàng hết hạn, hư hỏng hoặc mất mát"
description: "Nhập, xuất và chuyển kho – Xuất huỷ hàng hết hạn, hư hỏng hoặc mất mát"
---

# Xuất huỷ hàng hết hạn, hư hỏng hoặc mất mát

<span class="doc-code">Hướng dẫn 04.3.3 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hàng phải bỏ ra khỏi kho mà không bán: hết hạn sử dụng, vỡ hoặc hư hỏng, hay bị mất. Đây là cách duy nhất để đưa hàng hỏng ra khỏi sổ kho — màn hình **Xuất nhập kho** không còn nút **Xuất kho** tự do. |
| **Trước khi bắt đầu** | Bạn cần quyền lập phiếu kho. Chuẩn bị **biên bản huỷ** (ảnh chụp hoặc tệp scan) vì phiếu chỉ được duyệt khi có biên bản. Người ở cấp trên điểm bán cần biết điểm bán và kho có hàng cần huỷ. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1GFShXsMN3bwOLs2XRq3XMwg_KZZeIfLr/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1GFShXsMN3bwOLs2XRq3XMwg_KZZeIfLr/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất nhập kho**, bấm **Xuất huỷ hàng** ở góc trên bên phải. Màn hình chuyển sang thẻ danh sách phiếu xuất huỷ và mở màn hình **Phiếu xuất huỷ**.

    ![Nút Xuất huỷ hàng trên màn hình Xuất nhập kho](img/hd_13_nut_xuat_kho.png){ loading=lazy }

2. Nhập thông tin phiếu theo bảng dưới.

    ![Màn hình Phiếu xuất huỷ](img/hd_14_thong_tin_phieu_xuat.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Điểm bán / kho** | Có | Kho có hàng cần huỷ. Người ở điểm bán được điền sẵn. |
| **Lý do huỷ** | Có | Chọn **Hết hạn sử dụng**, **Vỡ / hư hỏng** hoặc **Mất mát**. |
| **Thời gian tạo phiếu** | Có | Ngày lập phiếu. |
| **Người xuất** | Có | Người chịu trách nhiệm xuất huỷ. |
| **Ghi chú** | Không | Diễn giải thêm. |
| **Biên bản huỷ (bắt buộc khi duyệt)** | Không khi lưu nháp, có khi duyệt | Bấm **Chứng từ đính kèm** để chọn một hoặc nhiều tệp. |

*Bảng: Các trường của màn hình Phiếu xuất huỷ*{ .tbl-cap }

3. Ở khối sản phẩm, tìm và chọn hàng cần huỷ, nhập số lượng. Hàng quản lý theo lô hoặc serial thì chọn đúng lô và serial bị huỷ.

    ![Chọn sản phẩm và lô cần huỷ](img/hd_15_them_san_pham_xuat.png){ loading=lazy }

4. Đối chiếu khối **Bảng tính chi phí**: **Số sản phẩm**, **Tổng SL huỷ**. **Giá trị huỷ** hiện *Tính khi duyệt* — hệ thống chỉ chốt giá vốn của hàng huỷ lúc phiếu được duyệt.

5. Bấm **Lưu nháp**. Phiếu xuất hiện trong danh sách với trạng thái **Nháp**.

    ![Nút Lưu nháp của phiếu xuất huỷ](img/hd_17_nut_ghi_so_xuat.png){ loading=lazy }

6. Bấm **Chi tiết** trên dòng phiếu, rồi bấm **Nộp duyệt**. Phiếu chuyển sang **Chờ duyệt**.

7. Người duyệt mở **Chi tiết** phiếu **Chờ duyệt**, đính kèm biên bản nếu chưa có (**Chọn biên bản**) rồi bấm **Duyệt** và xác nhận ở hộp **Duyệt phiếu huỷ?**. Không đồng ý thì bấm **Từ chối**, nhập lý do rồi **Xác nhận từ chối** — phiếu về trạng thái **Từ chối** để người lập **Sửa** và nộp lại.

8. Phiếu **Đã duyệt (chờ kết chuyển)** thì kế toán chọn một trong hai cách hạch toán:

    - **Ghi nhận Giá vốn hàng bán (632)** — đưa toàn bộ giá trị huỷ vào giá vốn hàng bán.
    - **Kết chuyển 1381** — dùng khi có phần bắt nhân viên bồi thường; phải ghi nợ nhân viên **trước** khi kết chuyển.

## Kết quả

Hàng bị trừ khỏi tồn kho theo đúng lô, serial đã chọn, phiếu chuyển sang **Đã kết chuyển** và giá trị huỷ đi vào sổ kế toán theo cách bạn chọn ở bước 8.

| Trạng thái | Nghĩa là | Làm được gì |
|---|---|---|
| **Nháp** | Mới lưu, chưa nộp | Sửa, Nộp duyệt, Huỷ phiếu |
| **Chờ duyệt** | Đã nộp, chờ cấp trên | Duyệt, Từ chối, Huỷ phiếu |
| **Từ chối** | Bị trả lại kèm lý do | Sửa rồi nộp lại |
| **Đã duyệt (chờ kết chuyển)** | Đã duyệt, chưa hạch toán | Ghi nhận 632 hoặc Kết chuyển 1381 |
| **Đã kết chuyển** | Đã hạch toán xong | Chỉ xem |

*Bảng: Trạng thái của phiếu xuất huỷ*{ .tbl-cap }

!!! warning "Lưu ý"

    Phiếu **không duyệt được** nếu chưa đính kèm biên bản huỷ. Lưu nháp thì chưa cần, nhưng nên đính kèm ngay để người duyệt không phải trả lại.


!!! warning "Lưu ý"

    Chọn **Ghi nhận Giá vốn hàng bán (632)** thì toàn bộ giá trị phiếu tính vào chỉ tiêu giá vốn của báo cáo lãi lỗ. Phiếu đã ghi nợ nhân viên bồi thường thì phải dùng **Kết chuyển 1381**, không dùng cách này.


!!! tip "Mẹo"

    Hàng hết hạn nên huỷ thẳng từ màn hình **Cảnh báo tồn kho**, nhóm **Đã hết hạn**: bấm **Xuất huỷ hàng hết hạn**, phiếu được điền sẵn sản phẩm, lô và số lượng.



---

<p class="kw">Từ khóa tìm kiếm: xuất huỷ, huỷ hàng, hàng hết hạn, hàng vỡ, hàng hỏng, mất hàng, phiếu xuất huỷ, biên bản huỷ, xuất kho</p>
