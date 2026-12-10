---
title: "Quy trình 10. Hàng ký gửi"
---

# Hàng ký gửi

<span class="doc-code">Quy trình E2E 10 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Nhập và phê duyệt hợp đồng ký gửi, khai báo sản phẩm ký gửi, đặt và nhập hàng, bán tại quầy, định kỳ đối soát với nhà cung cấp và ghi nợ. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 8 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S5["<b>5</b> · Bán hàng ký gửi và<br/>treo nghĩa vụ"]:::pos
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S1["<b>1</b> · Khai báo hợp đồng ký<br/>gửi"]:::ct
    S2["<b>2</b> · Gán sản phẩm ký gửi<br/>cho nhà cung cấp"]:::ct
    S3["<b>3</b> · Đặt hàng ký gửi"]:::ct
    S4["<b>4</b> · Nhập kho hàng ký gửi"]:::ct
    S6["<b>6</b> · Tạo kỳ đối soát"]:::ct
    S7["<b>7</b> · Rà soát và chốt kỳ đối<br/>soát"]:::ct
    S8["<b>8</b> · Ghi nhận hoá đơn và<br/>ghi nợ chính thức"]:::ct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8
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
| [1](#buoc-1) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Khai báo hợp đồng ký gửi | Hợp đồng ký gửi được lưu; là căn cứ để đặt hàng ký gửi |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Gán sản phẩm ký gửi cho nhà cung cấp | Mặt hàng ký gửi gán cho đúng một NCC; hệ thống xác định được đơn vị phải trả tiền khi bán |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đặt hàng ký gửi | Phiếu đặt hàng lưu với đơn giá ký gửi theo bảng giá; dòng đóng dấu loại sở hữu |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Nhập kho hàng ký gửi | Tồn kho tăng; không phát sinh công nợ NCC; dòng phiếu mang đơn giá ký gửi đã đóng dấu |
| [5](#buoc-5) | Điểm bán | Bán hàng ký gửi và treo nghĩa vụ | Đơn hàng hoàn tất; mỗi dòng hàng ký gửi sinh đúng một khoản nghĩa vụ tạm tính |
| [6](#buoc-6) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Tạo kỳ đối soát | Kỳ mới sẵn sàng để tổng hợp số liệu và chốt |
| [7](#buoc-7) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Rà soát và chốt kỳ đối soát | Biên bản đối soát đóng băng; nghĩa vụ chuyển Đã đối soát; kỳ sẵn sàng ghi nợ |
| [8](#buoc-8) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Ghi nhận hoá đơn và ghi nợ chính thức | Nợ chính thức ghi sổ; kỳ Đã ghi nợ; hoá đơn không xoá được; mở khoá chi tiền cho NCC |

## Chi tiết từng bước

### Bước 1. Khai báo hợp đồng ký gửi { #buoc-1 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý nhà cung cấp</span>

**Mục đích:** Khai hợp đồng với NCC theo hình thức hàng ký gửi, gồm thời hạn trả hàng tồn

**Cần có trước:** Đã đăng nhập, có quyền quản lý hợp đồng; NCC đã tồn tại trong hệ thống

**Kết quả:** Hợp đồng ký gửi được lưu; là căn cứ để đặt hàng ký gửi

!!! warning "Lưu ý"

    - Từ 11/2026: hợp đồng không còn chu kỳ đối soát và ngày neo kỳ; kỳ đối soát tạo tay
    - Thiếu thời hạn trả hàng tồn khi bật cờ ký gửi → báo lỗi

**Xem cách làm chi tiết:** [Khai báo hợp đồng nhà cung cấp mới](../12-4-hop-dong-va-khuyen-mai-ncc/khai-bao-hop-dong.md) :material-play-circle:{ .vid-ico title="Có video" } · [Phê duyệt, ngừng kích hoạt và kích hoạt lại hợp đồng](../12-4-hop-dong-va-khuyen-mai-ncc/phe-duyet-va-kich-hoat-hop-dong.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Gán sản phẩm ký gửi cho nhà cung cấp { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý nhà cung cấp</span>

**Mục đích:** Gán mặt hàng ký gửi cho đúng một NCC sở hữu, bằng chọn tay hoặc nhập Excel

**Cần có trước:** Mặt hàng đã có trong danh mục và khai hình thức phân phối là hàng ký gửi

**Kết quả:** Mặt hàng ký gửi gán cho đúng một NCC; hệ thống xác định được đơn vị phải trả tiền khi bán

!!! warning "Lưu ý"

    - Không gỡ được NCC khỏi mặt hàng ký gửi — nút bị khoá với giải thích
    - Nhập từ Excel: kiểm tra xung đột ở bước xem trước, vô hiệu hoá nút xác nhận nếu có xung đột

**Xem cách làm chi tiết:** [Gán thêm mặt hàng cho nhà cung cấp](../12-2-san-pham-va-bang-gia-ncc/gan-san-pham-cho-ncc.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Đặt hàng ký gửi { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý kho</span>

**Mục đích:** Lập phiếu đặt hàng NCC có mặt hàng ký gửi, kiểm tra 3 điều kiện bắt buộc

**Cần có trước:** NCC có hợp đồng ký gửi hiệu lực; mặt hàng đã gán NCC và có giá trong bảng giá đã công bố

**Kết quả:** Phiếu đặt hàng lưu với đơn giá ký gửi theo bảng giá; dòng đóng dấu loại sở hữu

!!! warning "Lưu ý"

    - Phiếu có hàng ký gửi không được áp khuyến mại NCC — phải bỏ hoặc tách phiếu riêng
    - Thiếu 1 trong 3 điều kiện → hộp thoại lỗi nêu rõ mặt hàng và nơi bổ sung

**Xem cách làm chi tiết:** [Tạo và gửi đơn đặt hàng nhà cung cấp](../13-3-dat-hang-va-nhap-hang/tao-don-dat-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Nhập kho hàng ký gửi { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý kho</span>

**Mục đích:** Nhận hàng ký gửi vào kho theo phiếu đặt hàng; không phát sinh công nợ

**Cần có trước:** Đã có phiếu đặt hàng NCC tương ứng

**Kết quả:** Tồn kho tăng; không phát sinh công nợ NCC; dòng phiếu mang đơn giá ký gửi đã đóng dấu

!!! warning "Lưu ý"

    - Phiếu toàn hàng ký gửi: ẩn toàn bộ khối thanh toán, thay bằng dòng giải thích
    - Vượt dung sai → chặn, nêu đủ số liệu (đặt, đã nhập, lần này, tối đa, dung sai %)

**Xem cách làm chi tiết:** [Nhập hàng theo đơn đặt hàng, nhiều đợt](../13-3-dat-hang-va-nhap-hang/nhap-hang-theo-don.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Bán hàng ký gửi và treo nghĩa vụ { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Bán mặt hàng ký gửi tại quầy; treo nghĩa vụ phải trả NCC khi hoàn tất thanh toán

**Cần có trước:** Mặt hàng ký gửi đã gán NCC và có đơn giá ký gửi

**Kết quả:** Đơn hàng hoàn tất; mỗi dòng hàng ký gửi sinh đúng một khoản nghĩa vụ tạm tính

!!! warning "Lưu ý"

    - Mặt hàng chưa khai giá hoặc chưa gán NCC → chặn chốt hoá đơn toàn bộ
    - Bán dưới giá ký gửi hoặc có khuyến mãi: nghĩa vụ vẫn tính đủ theo đơn giá ký gửi
    - Mặt hàng chưa có bảng giá: thêm vào giỏ được nhưng các nút thanh toán bị khoá

**Xem cách làm chi tiết:** nhóm [Bán hàng tại quầy](../18-1-ban-hang-tai-quay/index.md)

### Bước 6. Tạo kỳ đối soát { #buoc-6 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên đối soát</span>

**Mục đích:** Tạo kỳ đối soát cho một NCC (từ 11/2026 không còn tự sinh từ hợp đồng)

**Cần có trước:** Có hợp đồng ký gửi hiệu lực

**Kết quả:** Kỳ mới sẵn sàng để tổng hợp số liệu và chốt

!!! warning "Lưu ý"

    - Kỳ không liền kề kỳ trước hoặc vắt tháng → bị từ chối
    - Kỳ chưa xác nhận số lượng có thể xoá nếu tạo nhầm
    - Trước kỳ đầu tiên: khai báo tồn đầu kỳ bằng tệp Excel

**Xem cách làm chi tiết:** [Tạo kỳ đối soát và theo dõi kỳ theo nhà cung cấp](../16-hang-ky-gui/sinh-ky-doi-soat.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Rà soát và chốt kỳ đối soát { #buoc-7 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên đối soát</span>

**Mục đích:** Xem số liệu tổng hợp của kỳ, xử lý cảnh báo, chốt kỳ để đóng băng biên bản

**Cần có trước:** Kỳ đang ở trạng thái Đang gom số

**Kết quả:** Biên bản đối soát đóng băng; nghĩa vụ chuyển Đã đối soát; kỳ sẵn sàng ghi nợ

!!! warning "Lưu ý"

    - Còn mặt hàng chưa đóng dấu đơn giá → chặn chốt kỳ
    - Chốt kỳ là thao tác một chiều, không mở lại được
    - Biên bản lấy toàn bộ phát sinh, không phụ thuộc bộ lọc đơn vị đang chọn

**Xem cách làm chi tiết:** [Đối soát với nhà cung cấp theo file và xác nhận số lượng](../16-hang-ky-gui/ra-soat-va-chot-ky.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Ghi nhận hoá đơn và ghi nợ chính thức { #buoc-8 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán công nợ</span>

**Mục đích:** Ghi nhận hoá đơn NCC, đối chiếu với biên bản, ghi nợ chính thức để mở đường chi tiền

**Cần có trước:** Kỳ đã ở trạng thái Đã chốt

**Kết quả:** Nợ chính thức ghi sổ; kỳ Đã ghi nợ; hoá đơn không xoá được; mở khoá chi tiền cho NCC

!!! warning "Lưu ý"

    - Kỳ chưa chốt / chưa có hoá đơn / hoá đơn lệch biên bản → chặn ghi nợ
    - Quyền ghi nợ tách riêng quyền ghi nhận hoá đơn
    - Sau ghi nợ: khoá xoá hoá đơn; bút toán chỉ điều chỉnh bằng chứng từ điều chỉnh

**Xem cách làm chi tiết:** [Ghi nhận hoá đơn nhà cung cấp cho kỳ](../16-hang-ky-gui/ghi-nhan-hoa-don-ncc.md) :material-play-circle:{ .vid-ico title="Có video" } · [Ghi nợ chính thức cho kỳ](../16-hang-ky-gui/ghi-no-chinh-thuc.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-10">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
