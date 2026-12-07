---
title: "Duyệt phiếu xuất trả"
description: "Lập và duyệt phiếu xuất trả – Duyệt phiếu xuất trả"
---

# Duyệt phiếu xuất trả

<span class="doc-code">Hướng dẫn 14.1.4 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một phiếu xuất trả đang chờ cấp của bạn duyệt. |
| **Ai thực hiện** | [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/144ffkmozCtwPdw51i8FKfrWpHjI__cLC/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/144ffkmozCtwPdw51i8FKfrWpHjI__cLC/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

Bạn cần quyền duyệt phiếu trả nhà cung cấp. Phiếu đi qua các cấp khác nhau tuỳ **luồng**, hiển thị ở chi tiết phiếu:

| Luồng | Các bước |
|---|---|
| **Điểm bán – theo lô** | Lập phiếu → Giám đốc xã duyệt → cấp tỉnh duyệt → hệ thống xuất kho ngay → Hoàn tất |
| **Điểm bán – không theo lô** | Lập phiếu → Giám đốc xã duyệt → Kinh doanh Tỉnh **Chọn NCC + giá** → cấp tỉnh duyệt → (nếu cần) **TCT duyệt bổ sung** → điểm bán **Xác nhận xuất kho** → Hoàn tất |
| **Kho tỉnh – gắn PNK** | Lập phiếu → cấp tỉnh duyệt → (nếu cần) TCT duyệt bổ sung → kho tỉnh **Xác nhận xuất kho** → Hoàn tất |
| **Kho TCT – gắn PNK** | Lập phiếu → Tổng công ty duyệt → kho tổng **Xác nhận xuất kho** → Hoàn tất |

Bảng: Các bước duyệt theo luồng trả hàng

## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, tìm dòng phiếu cần duyệt rồi bấm **Xử lý** ở cột **Hành động** và chọn **Duyệt** (Tổng công ty duyệt phiếu chuyển lên thì chọn **Duyệt bổ sung**).

    ![Menu Xử lý với việc Duyệt được khoanh](img/hd_17_menu_duyet.png){ loading=lazy }

2. Màn hình **Duyệt phiếu xuất trả NCC** mở ra.

    ![Màn hình Duyệt phiếu xuất trả NCC](img/hd_18_man_hinh_duyet.png){ loading=lazy }

3. Sửa **SL duyệt** của từng dòng nếu bạn chỉ đồng ý cho trả một phần.

    ![Ô SL duyệt của dòng hàng đầu tiên được khoanh](img/hd_19_sl_duyet.png){ loading=lazy }

4. Với hàng quản lý serial, bấm dấu **×** ở ô **Bỏ serial không duyệt** để bỏ những serial không duyệt. **SL duyệt** tự giảm theo số serial còn lại.

    ![Ô Serial duyệt của dòng hàng có serial được khoanh](img/hd_20_serial_duyet.png){ loading=lazy }

5. Ghi chú nếu cần, rồi bấm **Duyệt**. Không đồng ý thì bấm **Từ chối** và bắt buộc ghi lý do.

    ![Hai nút Từ chối và Duyệt ở cuối màn hình được khoanh](img/hd_21_nut_duyet.png){ loading=lazy }

## Kết quả

Phiếu chuyển sang bước kế tiếp của luồng: **Xã đã duyệt**, **Đã duyệt — chờ xuất kho**, hoặc **Chờ TCT duyệt bổ sung**. Với luồng **Điểm bán – theo lô**, duyệt ở cấp tỉnh là hệ thống xuất kho luôn và tạo đợt trả gửi nhà cung cấp.

!!! warning "Lưu ý"

    Phiếu luồng **Điểm bán – không theo lô** chỉ duyệt cấp tỉnh được **sau khi** Kinh doanh Tỉnh đã **Chọn NCC + giá** (trạng thái **KD Tỉnh đã chọn NCC + giá**) — xem [Chọn nhà cung cấp và đơn giá trả cho phiếu không theo lô](../14-1-lap-va-duyet-phieu-xuat-tra/chon-ncc-va-gia.md).


!!! warning "Lưu ý"

    Phiếu từ chối trở về trạng thái **Từ chối**; đơn vị lập dùng **Sửa phiếu** rồi **Nộp lại**, không cần lập phiếu mới.


!!! tip "Mẹo"

    Dải vòng đời ở chi tiết phiếu hiện đúng các bước của luồng phiếu đó, kèm bước nào đã xong — xem để biết phiếu đang chờ ai.



---

<p class="kw">Từ khóa tìm kiếm: duyệt phiếu trả, phê duyệt xuất trả, giảm số lượng duyệt, serial duyệt, duyệt phân cấp</p>
