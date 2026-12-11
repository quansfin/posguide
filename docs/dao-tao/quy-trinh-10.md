---
title: "Quy trình 10. Giao hàng – vận chuyển"
---

# Giao hàng – vận chuyển

<span class="doc-code">Quy trình E2E 10 / 12</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Tạo đơn vận chuyển, cập nhật trạng thái giao, thanh toán cho đơn vị vận chuyển và xử lý bồi thường khi có sự cố. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> |
| **Số bước** | 4 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S1["<b>1</b> · Tạo đơn vận chuyển"]:::ct
    S2["<b>2</b> · Cập nhật trạng thái<br/>giao hàng"]:::ct
    S3["<b>3</b> · Thanh toán công nợ đơn<br/>vị vận chuyển"]:::ct
    S4["<b>4</b> · Quản lý bồi thường và<br/>thu hồi"]:::ct
  end
  S1 --> S2 --> S3 --> S4
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Tạo đơn vận chuyển | Đơn vận chuyển được tạo; công nợ và tổng cước đơn vị được cộng dồn |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Cập nhật trạng thái giao hàng | Trạng thái giao hàng được cập nhật |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Thanh toán công nợ đơn vị vận chuyển | Công nợ giảm; phiếu thanh toán lưu vào lịch sử |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Quản lý bồi thường và thu hồi | Phiếu bồi thường/thu hồi được tạo; công nợ và các chỉ số đơn vị cập nhật |

## Chi tiết từng bước

### Bước 1. Tạo đơn vận chuyển { #buoc-1 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý vận chuyển</span>

**Mục đích:** Lập đơn vận chuyển từ phiếu chuyển kho, chỉ định đơn vị/nhân viên giao, nhập cước

**Cần có trước:** Phiếu chuyển kho chưa có đơn vận chuyển, đang ở trạng thái chờ xác nhận hoặc đang vận chuyển

**Kết quả:** Đơn vận chuyển được tạo; công nợ và tổng cước đơn vị được cộng dồn

!!! warning "Lưu ý"

    - Không có nút thêm đơn vận chuyển ở danh sách đơn — chỉ tạo từ phiếu chuyển kho
    - Có nút 'Thêm nhanh' nhân viên ngay trên form tạo đơn (khi đã chọn đơn vị)

**Xem cách làm chi tiết:** [Tạo đơn vận chuyển cho phiếu chuyển kho](../15-quan-ly-van-chuyen/tao-don-van-chuyen.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Cập nhật trạng thái giao hàng { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý vận chuyển</span>

**Mục đích:** Thay đổi trạng thái giao hàng của đơn vận chuyển

**Cần có trước:** Đơn vận chuyển đã tồn tại

**Kết quả:** Trạng thái giao hàng được cập nhật

!!! warning "Lưu ý"

    - Không ràng buộc thứ tự — có thể chọn bất kỳ trạng thái nào, kể cả quay lại trạng thái trước

**Xem cách làm chi tiết:** [Theo dõi đơn vận chuyển và cập nhật trạng thái giao hàng](../15-quan-ly-van-chuyen/theo-doi-don.md)

### Bước 3. Thanh toán công nợ đơn vị vận chuyển { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý vận chuyển</span>

**Mục đích:** Thanh toán cước vận chuyển còn nợ cho đơn vị bằng cách phân bổ tiền cho các đơn

**Cần có trước:** Đơn vị có đơn còn nợ; người dùng có quyền thanh toán

**Kết quả:** Công nợ giảm; phiếu thanh toán lưu vào lịch sử

!!! warning "Lưu ý"

    - Phân bổ không được vượt số nợ còn lại của từng đơn hoặc tổng tiền thanh toán
    - Thanh toán nhanh 1 đơn: bấm 'Thanh toán' trên dòng danh sách đơn vận chuyển
    - Nợ hiện tại = Tổng tiền giao hàng − Đã thanh toán giao hàng (không trừ bồi thường, có thể khác Tổng nợ)

**Xem cách làm chi tiết:** [Thanh toán cước một đơn vận chuyển](../15-quan-ly-van-chuyen/thanh-toan-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xem công nợ và thanh toán nợ đơn vị vận chuyển](../15-quan-ly-van-chuyen/cong-no-thanh-toan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Quản lý bồi thường và thu hồi { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý vận chuyển</span>

**Mục đích:** Lập phiếu bồi thường khi hàng hư hỏng/thất lạc, hủy phiếu, và thu hồi khoản bồi thường từ đơn vị vận chuyển

**Cần có trước:** Đơn vị vận chuyển tồn tại; người dùng có quyền

**Kết quả:** Phiếu bồi thường/thu hồi được tạo; công nợ và các chỉ số đơn vị cập nhật

!!! warning "Lưu ý"

    - Số tiền bồi thường phải > 0
    - Không hủy được phiếu đã hủy
    - Tổng phân bổ thu hồi phải đúng bằng số tiền thu hồi; không chọn phiếu thì phân bổ phiếu cũ trước

**Xem cách làm chi tiết:** [Ghi nhận bồi thường khi nhận hàng chuyển kho bị thiếu](../15-quan-ly-van-chuyen/ghi-nhan-boi-thuong.md) :material-play-circle:{ .vid-ico title="Có video" } · [Thu hồi hoặc hủy phiếu bồi thường](../15-quan-ly-van-chuyen/thu-hoi-boi-thuong.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-10">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
