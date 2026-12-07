---
title: "Quy trình 9. Trả hàng nhà cung cấp"
---

# Trả hàng nhà cung cấp

<span class="doc-code">Quy trình E2E 09 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Điểm bán lập phiếu trả hàng, cấp trên duyệt và xác nhận đợt trả, kế toán xuất hoá đơn hàng trả và đối soát. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 7 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Tạo phiếu xuất trả"]:::pos
    S2["<b>2</b> · Cập nhật yêu cầu trả<br/>hàng"]:::pos
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S3["<b>3</b> · Duyệt phiếu xuất trả"]:::ct
    S4["<b>4</b> · Xác nhận đợt trả nhà<br/>cung cấp"]:::ct
    S5["<b>5</b> · Xuất hoá đơn cho hàng<br/>trả lại NCC"]:::ct
    S6["<b>6</b> · Đối soát hoá đơn trả<br/>hàng và gửi kế toán"]:::ct
    S7["<b>7</b> · Kế toán duyệt bảng kê<br/>hoá đơn trả hàng"]:::ct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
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
| [1](#buoc-1) | Điểm bán | Tạo phiếu xuất trả | Phiếu ở trạng thái Chờ duyệt hoặc Nháp; tồn kho chưa thay đổi |
| [2](#buoc-2) | Điểm bán | Cập nhật yêu cầu trả hàng | Phiếu cập nhật danh sách hàng và tổng tiền; Nháp hoặc Chờ duyệt tuỳ chọn |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Duyệt phiếu xuất trả | Phiếu chuyển Xã đã duyệt / Đã duyệt hoặc Từ chối; tỉnh duyệt thì hàng đã rời kho điểm bán |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xác nhận đợt trả nhà cung cấp | Đợt chuyển Chờ đối soát hoá đơn hoặc NCC từ chối — chờ xử lý |
| [5](#buoc-5) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xuất hoá đơn cho hàng trả lại NCC | Đợt trả có HĐ đã chốt; công nợ NCC giảm; bút toán được sinh |
| [6](#buoc-6) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đối soát hoá đơn trả hàng và gửi kế toán | Hoá đơn Đã gửi kế toán, nằm trong bảng kê chờ kế toán duyệt |
| [7](#buoc-7) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Kế toán duyệt bảng kê hoá đơn trả hàng | Duyệt: HĐ Kế toán đã duyệt, bút toán được ghi; phiếu quy trình mới không trừ nợ NCC lần hai |

## Chi tiết từng bước

### Bước 1. Tạo phiếu xuất trả { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên điểm bán</span>

**Mục đích:** Điểm bán lập phiếu xuất trả, chọn hàng cần trả theo phiếu nhập, mã SP, mã lô hoặc serial

**Cần có trước:** Đã đăng nhập cấp điểm bán; hàng cần trả có trong kho

**Kết quả:** Phiếu ở trạng thái Chờ duyệt hoặc Nháp; tồn kho chưa thay đổi

!!! warning "Lưu ý"

    - SL trả vượt SL khả dụng → chặn lưu
    - Hàng serial: số serial khác SL → chặn
    - Hàng quá hạn trả theo hợp đồng NCC → chặn

**Xem cách làm chi tiết:** [Lập phiếu xuất trả nhà cung cấp](../14-1-lap-va-duyet-phieu-xuat-tra/tao-phieu-xuat-tra.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Cập nhật yêu cầu trả hàng { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên điểm bán</span>

**Mục đích:** Sửa lại phiếu Nháp hoặc Chờ duyệt: đổi hàng, lô, serial, SL, ghi chú; lưu nháp hoặc nộp phiếu

**Cần có trước:** Phiếu do chính điểm bán lập, đang ở trạng thái Nháp hoặc Chờ duyệt

**Kết quả:** Phiếu cập nhật danh sách hàng và tổng tiền; Nháp hoặc Chờ duyệt tuỳ chọn

!!! warning "Lưu ý"

    - Chặn sửa phiếu ngoài trạng thái Nháp/Chờ duyệt
    - Chặn sửa phiếu của điểm bán khác
    - Nộp phiếu khi chưa có SP → chặn

**Xem cách làm chi tiết:** [Sửa và nộp phiếu xuất trả](../14-1-lap-va-duyet-phieu-xuat-tra/sua-va-nop-phieu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Duyệt phiếu xuất trả { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cán bộ bưu điện xã / Cán bộ bưu điện tỉnh / Cán bộ tổng công ty</span>

**Mục đích:** Cấp trên duyệt hoặc từ chối phiếu, có thể giảm SL hoặc bỏ serial

**Cần có trước:** Phiếu ở đúng trạng thái chờ duyệt tương ứng cấp; người dùng đúng phạm vi

**Kết quả:** Phiếu chuyển Xã đã duyệt / Đã duyệt hoặc Từ chối; tỉnh duyệt thì hàng đã rời kho điểm bán

!!! warning "Lưu ý"

    - Từ chối phải nhập lý do
    - Chặn duyệt chéo phạm vi
    - Phiếu điểm bán POS PLUS do Tổng công ty duyệt

**Xem cách làm chi tiết:** [Duyệt phiếu xuất trả](../14-1-lap-va-duyet-phieu-xuat-tra/duyet-phieu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Xác nhận đợt trả nhà cung cấp { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cán bộ bưu điện tỉnh / Cán bộ tổng công ty</span>

**Mục đích:** Ghi nhận NCC đã nhận hàng (nhập SL NCC nhận) hoặc NCC từ chối, xử lý phần bị từ chối

**Cần có trước:** Phiếu đã phát sinh đợt trả ở trạng thái Chờ NCC xác nhận

**Kết quả:** Đợt chuyển Chờ đối soát hoá đơn hoặc NCC từ chối — chờ xử lý

!!! warning "Lưu ý"

    - NCC không nhận: bấm 'NCC từ chối', nhập lý do
    - Phần bị từ chối: chọn Huỷ hàng hoặc Giữ lại trong kho; công nợ được đảo lại

**Xem cách làm chi tiết:** [Theo dõi đợt trả và xử lý khi nhà cung cấp từ chối](../14-2-gom-tach-va-xu-ly-hang-tra/theo-doi-dot-tra.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Xuất hoá đơn cho hàng trả lại NCC { #buoc-5 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán bưu điện tỉnh / Kế toán tổng công ty</span>

**Mục đích:** Kế toán ghi nhận chứng từ thuế: tiếp nhận HĐ điều chỉnh giảm của NCC hoặc tự phát hành HĐ xuất trả; đối soát chéo; chốt chứng từ ghi giảm công nợ

**Cần có trước:** Đợt trả đã phát sinh; người dùng là kế toán cấp tỉnh/TCT

**Kết quả:** Đợt trả có HĐ đã chốt; công nợ NCC giảm; bút toán được sinh

!!! warning "Lưu ý"

    - HĐ trùng (MST + ký hiệu + số) → chặn tiếp nhận
    - Chỉ nhận HĐ điều chỉnh giảm; tăng hoặc không đổi → chặn
    - Lệch → khoá nút chốt; sửa phiếu trả hoặc NCC phát hành lại HĐ

**Xem cách làm chi tiết:** [Tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp](../14-3-hoa-don-hang-tra-lai/tiep-nhan-hoa-don-ncc.md) :material-play-circle:{ .vid-ico title="Có video" } · [Đối soát hoá đơn trả hàng, duyệt và gửi kế toán](../14-3-hoa-don-hang-tra-lai/doi-soat-va-chot-chung-tu.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xử lý khi đối soát lệch hoặc chưa xác định được tính chất điều chỉnh](../14-3-hoa-don-hang-tra-lai/xu-ly-khi-lech-hoac-chua-ro.md) :material-play-circle:{ .vid-ico title="Có video" } · [Phát hành hoá đơn xuất trả hàng](../14-3-hoa-don-hang-tra-lai/phat-hanh-hoa-don-xuat-tra.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Đối soát hoá đơn trả hàng và gửi kế toán { #buoc-6 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cán bộ đối soát (Bưu điện tỉnh / TCT)</span>

**Mục đích:** Kiểm HĐ điều chỉnh giảm khớp với phiếu xuất trả, duyệt rồi gửi kế toán thành bảng kê

**Cần có trước:** Đợt trả đã có hoá đơn; người dùng có quyền đối soát

**Kết quả:** Hoá đơn Đã gửi kế toán, nằm trong bảng kê chờ kế toán duyệt

!!! warning "Lưu ý"

    - HĐ lệch: không duyệt được
    - HĐ của nhiều đơn vị lưu trữ: gửi từng nhóm
    - Duyệt nhầm: Huỷ duyệt

**Xem cách làm chi tiết:** [Đối soát hoá đơn trả hàng, duyệt và gửi kế toán](../14-3-hoa-don-hang-tra-lai/doi-soat-va-chot-chung-tu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Kế toán duyệt bảng kê hoá đơn trả hàng { #buoc-7 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán</span>

**Mục đích:** Kế toán duyệt hoặc trả lại bảng kê; duyệt thì ghi bút toán hạch toán

**Cần có trước:** Có bảng kê Chờ kế toán; người dùng có quyền duyệt trả hàng NCC

**Kết quả:** Duyệt: HĐ Kế toán đã duyệt, bút toán được ghi; phiếu quy trình mới không trừ nợ NCC lần hai

!!! warning "Lưu ý"

    - Trả lại: HĐ về Kiểm tra lại

**Xem cách làm chi tiết:** [Kế toán duyệt bảng kê hoá đơn trả hàng](../14-3-hoa-don-hang-tra-lai/ke-toan-duyet.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-09">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
