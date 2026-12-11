---
title: "Quy trình 7. Kho: nhập, chuyển, kiểm kho và chốt tồn"
---

# Kho: nhập, chuyển, kiểm kho và chốt tồn

<span class="doc-code">Quy trình E2E 07 / 12</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Quản lý hàng trong kho hằng ngày: nhập kho, chuyển kho giữa các điểm, kiểm kho và xử lý chênh lệch, theo dõi cảnh báo hết hàng/sắp hết hạn, chốt tồn cuối tháng. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 9 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Nhập kho"]:::pos
    S2["<b>2</b> · Chuyển kho"]:::pos
    S3["<b>3</b> · Xác nhận nhận hàng<br/>chuyển kho"]:::pos
    S4["<b>4</b> · Kiểm kho theo phiên"]:::pos
    S6["<b>6</b> · Theo dõi cảnh báo tồn<br/>kho"]:::pos
    S7["<b>7</b> · Chuyển lô sắp hết hạn<br/>sang hàng xả kho"]:::pos
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S5["<b>5</b> · Xử lý chênh lệch kiểm<br/>kê"]:::ct
    S8["<b>8</b> · Chốt tồn kho theo<br/>tháng"]:::ct
    S9["<b>9</b> · Chốt và xem báo cáo<br/>trị giá tồn kho"]:::ct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Điểm bán | Nhập kho | Tồn kho tăng; giá vốn được cập nhật; phiếu nhập ghi sổ |
| [2](#buoc-2) | Điểm bán | Chuyển kho | Hàng được điều chuyển; tồn hai kho cập nhật đúng; phiếu ở trạng thái Đã nhận |
| [3](#buoc-3) | Điểm bán | Xác nhận nhận hàng chuyển kho | Tồn hai kho cập nhật; phiếu chuyển ở trạng thái Đã nhận |
| [4](#buoc-4) | Điểm bán | Kiểm kho theo phiên | Tồn kho khớp số kiểm đếm thực tế; phiếu tổng lưu kèm lý do và người thực hiện |
| [5](#buoc-5) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xử lý chênh lệch kiểm kê | Tài khoản chờ xử lý tất toán; giá trị chênh lệch ghi nhận vào tài khoản xử lý cuối cùng; phiếu đánh dấu đã kết chuyển |
| [6](#buoc-6) | Điểm bán | Theo dõi cảnh báo tồn kho | Danh sách cảnh báo hiển thị; hành động xử lý được thực hiện |
| [7](#buoc-7) | Điểm bán | Chuyển lô sắp hết hạn sang hàng xả kho | Thông báo 'Đã chuyển N lô sang Hàng xả kho (cập nhật M lô đã có)'; lô được đánh dấu đã chuyển xả trên danh sách cảnh báo |
| [8](#buoc-8) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Chốt tồn kho theo tháng | Kỳ kho tháng đã chọn bị khoá; mọi phiếu thuộc tháng đó bị chặn |
| [9](#buoc-9) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Chốt và xem báo cáo trị giá tồn kho | Snapshot trị giá tồn kho được lưu; có thể xuất file |

## Chi tiết từng bước

### Bước 1. Nhập kho { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên kho điểm bán</span>

**Mục đích:** Lập phiếu nhập kho và hoàn tất để tăng tồn, cập nhật giá vốn

**Cần có trước:** Có quyền nhập kho; sản phẩm không bị khoá kho

**Kết quả:** Tồn kho tăng; giá vốn được cập nhật; phiếu nhập ghi sổ

!!! warning "Lưu ý"

    - Sản phẩm giá tiêu chuẩn: giá nhập ép theo giá đã khai báo; chưa khai báo thì chặn
    - Sản phẩm đích danh: bắt buộc đủ serial
    - Sản phẩm bị khoá kho: chặn nhập

**Xem cách làm chi tiết:** [Lập phiếu nhập kho](../04-3-nhap-xuat-chuyen-kho/lap-phieu-nhap-kho.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Chuyển kho { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên kho, cán bộ quản lý</span>

**Mục đích:** Điều chuyển hàng giữa hai kho theo chế độ hàng đi đường hoặc không đi đường

**Cần có trước:** Có quyền chuyển kho; hàng còn tồn khả dụng

**Kết quả:** Hàng được điều chuyển; tồn hai kho cập nhật đúng; phiếu ở trạng thái Đã nhận

!!! warning "Lưu ý"

    - Chuyển kho luôn chặn khi vượt tồn khả dụng, kể cả khi cho bán âm
    - Chuyển kho tỉnh–tỉnh sinh công nợ nội bộ
    - Có thể nhập nhiều phiếu chuyển kho cùng lúc bằng Excel

**Xem cách làm chi tiết:** [Lập phiếu chuyển kho](../04-3-nhap-xuat-chuyen-kho/lap-phieu-chuyen-kho.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Xác nhận nhận hàng chuyển kho { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên kho tại điểm nhận</span>

**Mục đích:** Điểm nhận đối chiếu và xác nhận số lượng thực nhận, cập nhật tồn hai điểm

**Cần có trước:** Phiếu chuyển kho ở trạng thái chờ xác nhận hoặc đang đi đường

**Kết quả:** Tồn hai kho cập nhật; phiếu chuyển ở trạng thái Đã nhận

!!! warning "Lưu ý"

    - Số serial thực nhận phải bằng số lượng nhận
    - Mã lô nhận trùng lô có sẵn: chọn gộp hoặc sửa mã lô; chặn gộp nếu khác ngày SX/HSD

**Xem cách làm chi tiết:** [Xác nhận nhận hàng chuyển kho](../04-3-nhap-xuat-chuyen-kho/xac-nhan-nhan-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Kiểm kho theo phiên { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên kiểm kho, cán bộ quản lý kho</span>

**Mục đích:** Kiểm kê tồn thực tế tại kho: nhiều nhân viên đếm song song, chốt phiên gộp và cập nhật tồn

**Cần có trước:** Có quyền kiểm kho; kho chưa có phiên đang mở

**Kết quả:** Tồn kho khớp số kiểm đếm thực tế; phiếu tổng lưu kèm lý do và người thực hiện

!!! warning "Lưu ý"

    - Mỗi kho chỉ có một phiên đang mở; mỗi nhân viên chỉ có một phiếu chưa chốt
    - Lô hoặc serial kiểm trùng giữa hai phiếu: hệ thống chặn chốt phiên
    - Dòng chênh lệch chưa có ghi chú: hệ thống chặn chốt

**Xem cách làm chi tiết:** [Mở phiên kiểm kho và lập phiếu kiểm](../04-4-kiem-kho/mo-phien-kiem-kho.md) :material-play-circle:{ .vid-ico title="Có video" } · [Nhập số đếm theo sản phẩm, lô và serial](../04-4-kiem-kho/nhap-so-dem.md) :material-play-circle:{ .vid-ico title="Có video" } · [Nhập số đếm hàng loạt từ tệp Excel](../04-4-kiem-kho/nhap-so-dem-excel.md) :material-play-circle:{ .vid-ico title="Có video" } · [Điều hành phiên và chốt phiên kiểm kho](../04-4-kiem-kho/dieu-hanh-va-chot-phien.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Xử lý chênh lệch kiểm kê { #buoc-5 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán, Nhân viên quản lý cấp trên</span>

**Mục đích:** Gán lý do xử lý cho từng dòng chênh lệch kiểm kê và kết chuyển sang tài khoản cuối cùng

**Cần có trước:** Phiếu kiểm kê đã duyệt, chênh lệch đã treo vào tài khoản chờ xử lý; danh mục lý do xử lý đã thiết lập

**Kết quả:** Tài khoản chờ xử lý tất toán; giá trị chênh lệch ghi nhận vào tài khoản xử lý cuối cùng; phiếu đánh dấu đã kết chuyển

!!! warning "Lưu ý"

    - Dòng chưa gán lý do → hệ thống chặn kết chuyển
    - Phiếu đã kết chuyển không cho thực hiện lần hai
    - Dòng hàng ký gửi bỏ qua vì hàng thuộc nhà cung cấp

**Xem cách làm chi tiết:** [Điều hành phiên và chốt phiên kiểm kho](../04-4-kiem-kho/dieu-hanh-va-chot-phien.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Theo dõi cảnh báo tồn kho { #buoc-6 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Cán bộ quản lý, nhân viên kho</span>

**Mục đích:** Theo dõi các nhóm cảnh báo tồn kho và thực hiện hành động khắc phục

**Cần có trước:** Đã có cấu hình định mức tồn hoặc ngưỡng cảnh báo hạn sử dụng

**Kết quả:** Danh sách cảnh báo hiển thị; hành động xử lý được thực hiện

!!! warning "Lưu ý"

    - Nhóm Đã hết hạn: cho lập phiếu xuất huỷ
    - Nhóm Sắp hết hạn: cho chuyển lô sang hàng xả kho

**Xem cách làm chi tiết:** [Theo dõi cảnh báo tồn kho](../04-1-canh-bao-ton-kho/theo-doi-canh-bao.md) :material-play-circle:{ .vid-ico title="Có video" } · [Cài đặt ngưỡng cảnh báo hạn sử dụng](../04-1-canh-bao-ton-kho/canh-bao-han-su-dung.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Chuyển lô sắp hết hạn sang hàng xả kho { #buoc-7 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Cán bộ quản lý, nhân viên kho</span>

**Mục đích:** Chuyển các lô sắp hết hạn sang danh sách hàng xả kho để đẩy nhanh tiêu thụ

**Cần có trước:** Có sản phẩm ở nhóm cảnh báo Sắp hết hạn; có quyền thao tác trong phạm vi điểm bán tương ứng

**Kết quả:** Thông báo 'Đã chuyển N lô sang Hàng xả kho (cập nhật M lô đã có)'; lô được đánh dấu đã chuyển xả trên danh sách cảnh báo

!!! warning "Lưu ý"

    - Lô đã chuyển trước đó bị vô hiệu hoá trên danh sách chọn
    - Chuyển được một phần lô: trạng thái 'Đã chuyển một phần'
    - Không còn lô để chuyển: 'Không có lô hàng nào để chuyển'

**Xem cách làm chi tiết:** [Chuyển lô sắp hết hạn sang hàng xả kho](../04-5-quan-ly-ton-kho/chuyen-lo-sang-hang-xa-kho.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Chốt tồn kho theo tháng { #buoc-8 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cán bộ quản lý</span>

**Mục đích:** Khoá kỳ kho theo tháng để chặn ghi lùi và tính báo cáo tồn

**Cần có trước:** Có quyền chốt tồn kho; tháng cần chốt trong giới hạn cho phép

**Kết quả:** Kỳ kho tháng đã chọn bị khoá; mọi phiếu thuộc tháng đó bị chặn

!!! warning "Lưu ý"

    - Không chốt được tháng hiện tại hoặc tháng tương lai
    - Sau khi chốt, không thể mở lại

**Xem cách làm chi tiết:** [Chốt tồn kho theo tháng](../04-5-quan-ly-ton-kho/chot-ton-kho.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 9. Chốt và xem báo cáo trị giá tồn kho { #buoc-9 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán, Nhân viên quản lý cấp trên</span>

**Mục đích:** Chốt trị giá tồn kho theo tháng và xem tổng hợp cùng chi tiết theo sản phẩm

**Cần có trước:** Đã đăng nhập và có quyền chốt hoặc xem báo cáo tồn kho

**Kết quả:** Snapshot trị giá tồn kho được lưu; có thể xuất file

!!! warning "Lưu ý"

    - Điểm bán đang chốt sẽ bị chặn chốt trùng
    - Chốt thất bại ghi trạng thái Lỗi, cho chốt lại
    - Chưa nạp số dư sổ cái thì cột số dư hiển thị 0

**Xem cách làm chi tiết:** [Chốt trị giá tồn kho theo tháng](../29-bao-cao/chot-tri-gia-ton-kho.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tra cứu trị giá tồn kho và đối soát với sổ cái](../29-bao-cao/tra-cuu-tri-gia-ton-kho.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-07">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
