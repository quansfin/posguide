---
title: "Làm việc với đơn vị đang đóng và tra cứu lịch sử tách / gộp"
description: "Tách, gộp đơn vị – Làm việc với đơn vị đang đóng và tra cứu lịch sử tách / gộp"
---

# Làm việc với đơn vị đang đóng và tra cứu lịch sử tách / gộp

<span class="doc-code">Hướng dẫn 35.7 · Tách, gộp đơn vị</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau khi quyết định áp dụng, khi cần hoàn tất chứng từ cũ của đơn vị đã bị tách / gộp, hoặc khi cần biết một mã cũ nay thuộc đơn vị nào. |
| **Trước khi bắt đầu** | Bạn cần quyền xem quyết định tách / gộp để thấy nhãn trên cây tổ chức. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Vận hành** › **Mô hình tổ chức**. Trên cây, đơn vị đang đóng có nhãn cam **Đang đóng → &lt;mã mới>**, đơn vị đã đóng hẳn có nhãn xám **Đã gộp → &lt;mã>** hoặc **Đã tách → &lt;mã>**.

2. Bấm vào một đơn vị trên cây. Khung chi tiết bên phải hiện dòng **Tách / gộp:** ngay sau mã đơn vị.

    ![Cây tổ chức với nhãn tách / gộp và dòng Tách / gộp trong chi tiết đơn vị](img/hd_20_cay_to_chuc.png){ loading=lazy }

3. Để hoàn tất chứng từ cũ của đơn vị đang đóng, chọn làm việc tại đơn vị có nhãn **Đang đóng → &lt;mã>** rồi vào màn hình của phân hệ tương ứng (đối soát điểm bán – Tỉnh, nộp tiền, quyết toán Tỉnh – TCT, công nợ nội bộ, công nợ nhà cung cấp) để hoàn tất.

4. Xem quyết định gốc bằng cách tra số quyết định trong **Tách / gộp đơn vị**.

    ![Chi tiết quyết định đã áp dụng, nơi xem kết chuyển của đơn vị nguồn](img/hd_18_chi_tiet_ap_dung.png){ loading=lazy }

## Kết quả

Bạn biết đơn vị nào đã thay thế mã cũ. Khi đơn vị đang đóng hết chứng từ mở, hệ thống tự kết chuyển số dư cuối, chuyển đơn vị sang ngừng hoạt động và nhãn đổi thành **Đã gộp → X** / **Đã tách → X**.

Ý nghĩa dòng **Tách / gộp:**

| Nhãn | Nghĩa là |
|---|---|
| **Đã gộp / tách → &lt;mã> (&lt;ngày>)** | Đơn vị này đã bị đóng, thay bằng đơn vị mã mới từ ngày đó. |
| **Tách một phần → &lt;mã> (&lt;ngày>)** | Đơn vị giữ mã nhưng có một phần tách ra thành đơn vị khác. |
| **Gộp / tách từ &lt;mã>** | Các mã cũ đã gộp hoặc tách vào đơn vị này. |

*Bảng: Ý nghĩa nhãn lịch sử tách / gộp*{ .tbl-cap }

!!! warning "Lưu ý"

    Tại đơn vị đang đóng **không tạo được chứng từ mới** (phiếu nộp tiền, chuyến bàn giao tiền, bản khai nợ đầu kỳ, lệnh nộp tiền); chỉ lập kỳ đối soát cho kỳ kết thúc **trước** ngày hiệu lực.


!!! warning "Lưu ý"

    Đơn vị đã đóng do tách / gộp không đổi cha, đổi trạng thái, xoá được, và không làm đơn vị nguồn của quyết định mới.


!!! tip "Mẹo"

    Mã cũ qua nhiều lần tách / gộp vẫn tra được — hệ thống đi hết chuỗi để ra mã đang hiệu lực.



---

<p class="kw">Từ khóa tìm kiếm: đang đóng, đã gộp, đã tách, lịch sử tách gộp, mã cũ, hoàn tất chứng từ cũ, đóng hẳn</p>
