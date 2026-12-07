---
title: "Quy trình 12. Hoá đơn tổng, kế toán và đồng bộ sang CAS"
---

# Hoá đơn tổng, kế toán và đồng bộ sang CAS

<span class="doc-code">Quy trình E2E 12 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Cuối ngày gom hoá đơn tổng, theo dõi hoá đơn phát hành lỗi; chứng từ bán hàng tự sinh bút toán và gửi sang hệ thống kế toán CAS; kế toán theo dõi và xử lý chứng từ lỗi. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> |
| **Số bước** | 7 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S2["<b>2</b> · Theo dõi, phát hành<br/>lại và gửi lại hóa đơn<br/>qua email"]:::ct
    S3["<b>3</b> · Đồng bộ bút toán sang<br/>phần mềm kế toán"]:::ct
    S4["<b>4</b> · Xử lý hàng đợi bút<br/>toán lỗi"]:::ct
    S5["<b>5</b> · Đối soát ghi nhận giá<br/>vốn, doanh thu và công<br/>nợ"]:::ct
    S6["<b>6</b> · Tra cứu nhật ký chứng<br/>từ"]:::ct
    S7["<b>7</b> · Xử lý chứng từ lỗi /<br/>hỏng"]:::ct
  end
  subgraph L_SYS["Hệ thống tự động"]
    S1["<b>1</b> · Gom và phát hành hóa<br/>đơn tổng cuối ngày"]:::sys
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span><span class="lane-chip lane-sys">Hệ thống tự động</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Hệ thống tự động | Gom và phát hành hóa đơn tổng cuối ngày | Hóa đơn tổng được ký số; mỗi giao dịch đánh dấu không vào hóa đơn tổng khác |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Theo dõi, phát hành lại và gửi lại hóa đơn qua email | Hóa đơn được phát hành lại thành công hoặc giữ trạng thái lỗi kèm lý do; email gửi lại thành công |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đồng bộ bút toán sang phần mềm kế toán | Bút toán được tiếp nhận mang trạng thái Đã đồng bộ; nội dung và số tiền bút toán không thay đổi |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xử lý hàng đợi bút toán lỗi | Chứng từ đã khắc phục được ghi sổ; dòng lỗi đánh dấu Đã xử lý |
| [5](#buoc-5) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đối soát ghi nhận giá vốn, doanh thu và công nợ | Trường hợp thiếu vế giá vốn hoặc doanh thu được phát hiện và ghi vào hàng đợi lỗi |
| [6](#buoc-6) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Tra cứu nhật ký chứng từ | Danh sách chứng từ hiển thị theo bộ lọc, không thay đổi dữ liệu |
| [7](#buoc-7) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xử lý chứng từ lỗi / hỏng | Chứng từ Gửi hỏng về Chờ gửi, đếm lại số lần thử từ đầu |

## Chi tiết từng bước

### Bước 1. Gom và phát hành hóa đơn tổng cuối ngày { #buoc-1 }

<span class="lane-chip lane-sys">Hệ thống tự động</span> <span class="who">Hệ thống (tự gom theo mốc chốt), Nhân viên kế toán (gom sớm, đối soát)</span>

**Mục đích:** Gom giao dịch khách không lấy hóa đơn trong ngày thành hóa đơn tổng, gộp dòng hàng, đối soát và phát hành

**Cần có trước:** Đơn vị có chính sách hóa đơn tổng; tỉnh đã có MST và kết nối

**Kết quả:** Hóa đơn tổng được ký số; mỗi giao dịch đánh dấu không vào hóa đơn tổng khác

!!! warning "Lưu ý"

    - Gom sớm: hệ thống cảnh báo giao dịch phát sinh sau không nằm trong hóa đơn vừa phát hành
    - Cấp Tổng công ty gom sớm: áp cho toàn hệ thống, phải gõ lại ngày gom để xác nhận
    - Nhóm thiếu địa chỉ đơn vị đứng tên hoặc lệch vùng dữ liệu: chặn nhóm đó kèm lý do

**Xem cách làm chi tiết:** [Theo dõi và phát hành hóa đơn tổng cuối ngày](../06-hoa-don-dien-tu/hoa-don-tong-cuoi-ngay.md)

### Bước 2. Theo dõi, phát hành lại và gửi lại hóa đơn qua email { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán</span>

**Mục đích:** Tra soát vòng đời hóa đơn, xử lý hóa đơn lỗi, sửa thông tin và phát hành lại, gửi lại email

**Cần có trước:** Đã đăng nhập, có quyền theo dõi hóa đơn của đơn vị thuộc phạm vi quản lý

**Kết quả:** Hóa đơn được phát hành lại thành công hoặc giữ trạng thái lỗi kèm lý do; email gửi lại thành công

!!! warning "Lưu ý"

    - Hóa đơn bị từ chối: sửa thông tin người mua rồi phát hành lại trên chính hóa đơn đó
    - Chưa có email người nhận: nhắc mở chi tiết bổ sung trước khi gửi lại
    - Hệ thống tự phát hành lại theo lịch với số lần giới hạn

**Xem cách làm chi tiết:** [Theo dõi và tra cứu hóa đơn điện tử](../06-hoa-don-dien-tu/theo-doi-hoa-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Sửa thông tin và xuất lại hóa đơn lỗi phát hành](../06-hoa-don-dien-tu/xu-ly-hoa-don-loi.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xem chi tiết một hóa đơn điện tử](../06-hoa-don-dien-tu/xem-chi-tiet-hoa-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Điều chỉnh hoặc thay thế hóa đơn đã phát hành](../06-hoa-don-dien-tu/dieu-chinh-thay-the.md)

### Bước 3. Đồng bộ bút toán sang phần mềm kế toán { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán</span>

**Mục đích:** Cung cấp nhật ký chung, sổ cái và bút toán phát sinh cho phần mềm kế toán tập trung; tiếp nhận tệp xác nhận đồng bộ

**Cần có trước:** Có bút toán đã ghi sổ trong khoảng thời gian cần đồng bộ

**Kết quả:** Bút toán được tiếp nhận mang trạng thái Đã đồng bộ; nội dung và số tiền bút toán không thay đổi

!!! warning "Lưu ý"

    - Nạp lại cùng tệp không đổi kết quả đã cập nhật
    - Mã bút toán không tồn tại được liệt kê, không bỏ qua âm thầm
    - Sổ cái hiện chỉ có phát sinh trong kỳ, chưa có số dư đầu kỳ

**Xem cách làm chi tiết:** [Đồng bộ dữ liệu sang phần mềm kế toán](../28-ke-toan/dong-bo-ke-toan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Xử lý hàng đợi bút toán lỗi { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán, Nhân viên kế toán trưởng</span>

**Mục đích:** Theo dõi chứng từ bị chặn ghi sổ, khắc phục nguyên nhân và yêu cầu sinh lại bút toán

**Cần có trước:** Có chứng từ bị chặn ghi sổ trong hàng đợi

**Kết quả:** Chứng từ đã khắc phục được ghi sổ; dòng lỗi đánh dấu Đã xử lý

!!! warning "Lưu ý"

    - Sinh lại nhiều lần không tạo bút toán trùng
    - Lỗi đối soát (có doanh thu thiếu giá vốn / ngược lại) không có nút Chạy lại — phải sửa ở chứng từ nghiệp vụ
    - Loại lỗi gồm: Thiếu bản chất, Thiếu quy tắc định khoản, Bút toán không cân, Lệch tiền các lần thu, Có doanh thu thiếu giá vốn, Có giá vốn thiếu doanh thu

**Xem cách làm chi tiết:** [Xử lý hàng đợi lỗi định khoản](../28-ke-toan/hang-doi-loi.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Đối soát ghi nhận giá vốn, doanh thu và công nợ { #buoc-5 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán, Nhân viên kế toán trưởng</span>

**Mục đích:** Kiểm tra mỗi lần bán hàng đã phát sinh đủ cả giá vốn, doanh thu và dòng tiền/công nợ; phát hiện trường hợp thiếu vế

**Cần có trước:** Có bút toán bán hàng hoặc giá vốn trong khoảng thời gian đối soát

**Kết quả:** Trường hợp thiếu vế giá vốn hoặc doanh thu được phát hiện và ghi vào hàng đợi lỗi

!!! warning "Lưu ý"

    - Khắc phục lệch thực hiện ở chứng từ nghiệp vụ, không ở use case này
    - Lệch do giá vốn chưa tới lượt sinh → chạy lại đối soát sau chu kỳ kế tiếp

**Xem cách làm chi tiết:** nhóm [Kế toán](../28-ke-toan/index.md)

### Bước 6. Tra cứu nhật ký chứng từ { #buoc-6 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán / vận hành (xem đồng bộ CAS)</span>

**Mục đích:** Tra cứu chứng từ đã vào nhật ký đồng bộ và trạng thái gửi sang CAS

**Cần có trước:** Có quyền xem nhật ký đồng bộ CAS

**Kết quả:** Danh sách chứng từ hiển thị theo bộ lọc, không thay đổi dữ liệu

!!! warning "Lưu ý"

    - Khoảng ngày tối đa 93 ngày; đến ngày không được nhỏ hơn từ ngày
    - Lọc tỉnh chỉ có tác dụng với người dùng cấp TCT; cấp dưới luôn bị ép theo đơn vị mình

**Xem cách làm chi tiết:** [Tra cứu chứng từ đã đồng bộ sang CAS](../37-dong-bo-cas/tra-cuu-chung-tu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Xử lý chứng từ lỗi / hỏng { #buoc-7 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán / vận hành (quản lý đồng bộ CAS)</span>

**Mục đích:** Xem các chứng từ cần xử lý (Lỗi dữ liệu, Gửi hỏng, Gửi lỗi) và gửi lại toàn bộ thông điệp hỏng

**Cần có trước:** Có quyền xem; nút gửi cần quyền xử lý

**Kết quả:** Chứng từ Gửi hỏng về Chờ gửi, đếm lại số lần thử từ đầu

!!! warning "Lưu ý"

    - Chứng từ Gửi lỗi đang được tự thử lại, không cần thao tác
    - Có thể chọn từng dòng để Gửi lại / Huỷ như

**Xem cách làm chi tiết:** [Xử lý chứng từ lỗi / hỏng](../37-dong-bo-cas/xu-ly-loi-hong.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-12">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
