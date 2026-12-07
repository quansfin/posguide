---
title: "Theo dõi hóa đơn điều chỉnh khi trả, đổi, bổ sung hàng"
description: "Hóa đơn điện tử – Theo dõi hóa đơn điều chỉnh khi trả, đổi, bổ sung hàng"
---

# Theo dõi hóa đơn điều chỉnh khi trả, đổi, bổ sung hàng

<span class="doc-code">Hướng dẫn 06.9 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi khách trả, đổi hoặc bổ sung hàng và cần biết hệ thống đã xử lý hóa đơn thế nào — lập chứng từ điều chỉnh, trừ khi gom hóa đơn tổng hay không cần chứng từ — và xử lý các dòng lỗi. |
| **Trước khi bắt đầu** | Phiếu trả, đổi hàng đã hoàn tất tại điểm bán. Hệ thống tự xác định cách xử lý theo trạng thái hóa đơn gốc, bạn không phải lập chứng từ tay. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Hóa đơn điện tử** › **Hóa đơn điều chỉnh**. Bảng **Chứng từ điều chỉnh** liệt kê từng phiếu trả, đổi, bổ sung kèm **Đơn hàng**, **Trạng thái**, **Hóa đơn** (**HĐ gốc** và **HĐ điều chỉnh**) và **Số tiền**.

    ![Màn hình Hóa đơn điều chỉnh](img/hd_90_dieu_chinh_danh_sach.png){ loading=lazy }

2. Lọc theo **Trạng thái**, **Loại chứng từ** (Trả hàng, Đổi hàng, Bổ sung hàng), **Cách xử lý** hoặc khoảng ngày. Chọn **Cần xử lý (Lỗi + Cần xử lý tay)** ở ô **Trạng thái** để chỉ xem dòng cần làm.

3. Với dòng **Lỗi**, đọc lý do dưới cột **Trạng thái**, xử lý nguyên nhân rồi bấm **Thử lại** ở cột **Thao tác** và bấm **Thử lại** để xác nhận.

    ![Nút Thử lại và Đóng trên dòng chứng từ Lỗi](img/hd_91_thu_lai_dong.png){ loading=lazy }

4. Nếu đã xử lý tay ngoài hệ thống, bấm **Đóng** trên dòng đó, nhập **Lý do đóng (bắt buộc)** rồi bấm **Đóng dòng**.

## Kết quả

Dòng thử lại thành công chuyển sang **Đã phát hành** kèm số **HĐ điều chỉnh**; dòng đóng tay chuyển sang **Đóng thủ công**. Bấm số hóa đơn để mở chi tiết, hoặc biểu tượng tải để lấy PDF.

!!! warning "Lưu ý"

    Cách xử lý phụ thuộc **hóa đơn gốc**, không phụ thuộc trả toàn bộ hay một phần: hóa đơn nháp chưa gửi thì sửa thẳng vào nháp; đơn chưa vào hóa đơn tổng thì trừ, cộng khi gom (**Không cần chứng từ**); hóa đơn riêng đã phát hành thì tự lập **Hóa đơn điều chỉnh giảm** hoặc **tăng**.


!!! warning "Lưu ý"

    Đơn nằm trong **hóa đơn tổng đã ký** thì luôn lập chứng từ điều chỉnh, **không hủy hóa đơn tổng** (dòng có thẻ **HĐ tổng**). Hàng đổi, bổ sung là chứng từ tăng riêng, tách khỏi chứng từ giảm của hàng trả.


!!! warning "Lưu ý"

    Dòng hàng trả không khớp dòng đơn gốc (ví dụ trả sản phẩm con của combo) thì hệ thống **không tự đoán thuế suất** mà báo **Lỗi** — kế toán xử lý tay rồi **Thử lại** hoặc **Đóng**.


!!! tip "Mẹo"

    Trạng thái **Chờ hóa đơn gốc** nghĩa là hóa đơn gốc chưa phát hành xong; hệ thống tự xử lý lại ở lượt sau, bạn không cần thao tác.



---

<p class="kw">Từ khóa tìm kiếm: hóa đơn điều chỉnh, trả hàng hóa đơn, đổi hàng hóa đơn, điều chỉnh giảm, điều chỉnh tăng, đóng dòng điều chỉnh</p>
