---
title: "Quy trình 5. Bán chịu và thu hồi công nợ khách hàng"
---

# Bán chịu và thu hồi công nợ khách hàng

<span class="doc-code">Quy trình E2E 05 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Đơn được thanh toán sau (ghi nợ), điểm bán theo dõi khách còn nợ và lập phiếu thu hồi nợ khi khách trả. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 5 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Lưu nháp và thanh toán<br/>sau"]:::pos
    S2["<b>2</b> · Theo dõi công nợ khách<br/>hàng"]:::pos
    S3["<b>3</b> · Xem tổng hợp và danh<br/>sách khách hàng còn nợ"]:::pos
    S4["<b>4</b> · Xem danh sách đơn hàng<br/>còn nợ của một khách<br/>hàng"]:::pos
    S5["<b>5</b> · Lập phiếu thanh toán<br/>thu hồi nợ khách hàng"]:::pos
  end
  S1 --> S2 --> S3 --> S4 --> S5
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Điểm bán | Lưu nháp và thanh toán sau | Đơn ở trạng thái nháp hoặc đơn hoàn tất với công nợ ghi nhận |
| [2](#buoc-2) | Điểm bán | Theo dõi công nợ khách hàng | Công nợ khách hàng được cập nhật, lịch sử công nợ được ghi nhận |
| [3](#buoc-3) | Điểm bán | Xem tổng hợp và danh sách khách hàng còn nợ | Người dùng thấy đúng số liệu công nợ trong phạm vi và kỳ đã chọn; không phát sinh thay đổi dữ liệu |
| [4](#buoc-4) | Điểm bán | Xem danh sách đơn hàng còn nợ của một khách hàng | Người dùng thấy đầy đủ các đơn còn nợ của khách trong kỳ; không phát sinh thay đổi dữ liệu |
| [5](#buoc-5) | Điểm bán | Lập phiếu thanh toán thu hồi nợ khách hàng | Phiếu thanh toán nợ được ghi, nợ giảm đúng số tiền đã thu, phiếu thu hồi nợ được sinh, số liệu công nợ cập nhật |

## Chi tiết từng bước

### Bước 1. Lưu nháp và thanh toán sau { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Tạm lưu đơn để xử lý sau (đơn nháp) hoặc hoàn tất đơn ghi nợ toàn bộ

**Cần có trước:** Đơn đang mở có ít nhất một sản phẩm; điểm bán bật chức năng tương ứng

**Kết quả:** Đơn ở trạng thái nháp hoặc đơn hoàn tất với công nợ ghi nhận

!!! warning "Lưu ý"

    - Đơn online không cho lưu nháp/thanh toán sau
    - Đơn có khuyến mãi nâng hạng realtime không cho lưu nháp

**Xem cách làm chi tiết:** [Thu một phần và ghi nợ phần còn lại](../18-3-thanh-toan-va-bien-lai/thu-mot-phan-ghi-no.md) :material-play-circle:{ .vid-ico title="Có video" } · [Giữ đơn lại để xử lý sau bằng Đặt hàng trước](../18-3-thanh-toan-va-bien-lai/luu-don-nhap.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tạo đơn theo hình thức thanh toán sau](../18-3-thanh-toan-va-bien-lai/thanh-toan-sau.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Theo dõi công nợ khách hàng { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên điểm bán</span>

**Mục đích:** Xem danh sách đơn nợ của khách và lập phiếu gạch nợ để thu hồi nợ

**Cần có trước:** Có quyền xem/thao tác công nợ tại điểm bán

**Kết quả:** Công nợ khách hàng được cập nhật, lịch sử công nợ được ghi nhận

!!! warning "Lưu ý"

    - Khách không còn nợ → nút Thanh toán bị khóa
    - Phiếu gạch nợ gắn với ca làm việc đang mở của nhân viên

**Xem cách làm chi tiết:** [Theo dõi và thu hồi công nợ khách hàng](../19-quan-ly-khach-hang/theo-doi-cong-no.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Xem tổng hợp và danh sách khách hàng còn nợ { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý công nợ, Nhân viên thu ngân</span>

**Mục đích:** Tra cứu quy mô công nợ khách hàng của đơn vị trong một kỳ: xem chỉ tiêu tổng hợp và danh sách từng khách còn nợ

**Cần có trước:** Đã đăng nhập và có quyền xem thông tin công nợ khách hàng

**Kết quả:** Người dùng thấy đúng số liệu công nợ trong phạm vi và kỳ đã chọn; không phát sinh thay đổi dữ liệu

!!! warning "Lưu ý"

    - Khách vãng lai hiển thị 'Khách vãng lai', không mở được chi tiết
    - Người dùng cấp điểm bán yêu cầu xem điểm bán khác bị từ chối
    - Không có đơn nào thoả bộ lọc: chỉ tiêu về không, bảng rỗng

**Xem cách làm chi tiết:** [Tra cứu công nợ khách hàng của đơn vị](../34-cong-no-khach-hang/tra-cuu-cong-no-khach-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Xem danh sách đơn hàng còn nợ của một khách hàng { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý công nợ, Nhân viên thu ngân</span>

**Mục đích:** Xem chi tiết công nợ của một khách: chỉ tiêu tổng hợp riêng và danh sách từng đơn hàng còn nợ

**Cần có trước:** Đã chọn một khách hàng có hồ sơ từ danh sách công nợ

**Kết quả:** Người dùng thấy đầy đủ các đơn còn nợ của khách trong kỳ; không phát sinh thay đổi dữ liệu

!!! warning "Lưu ý"

    - Đơn đã thu đủ: số tiền đã thanh toán hiển thị màu xanh, còn nợ bằng không
    - Tổng tiền đơn là giá trị sau khi trừ hàng hoàn
    - Cấp Tổng công ty xem công nợ trên toàn chuỗi, không giới hạn điểm bán

**Xem cách làm chi tiết:** [Xem công nợ chi tiết của một khách hàng](../34-cong-no-khach-hang/cong-no-chi-tiet-khach-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xem lại chi tiết một phiếu công nợ](../34-cong-no-khach-hang/xem-chi-tiet-phieu-cong-no.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Lập phiếu thanh toán thu hồi nợ khách hàng { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên thu ngân</span>

**Mục đích:** Nhận tiền khách trả nợ, chọn phiếu cần thu, phân bổ số tiền, trừ nợ và sinh phiếu thu hồi nợ

**Cần có trước:** Đang ở thẻ Công nợ của khách có đơn còn nợ; điểm bán đang có ca làm việc mở

**Kết quả:** Phiếu thanh toán nợ được ghi, nợ giảm đúng số tiền đã thu, phiếu thu hồi nợ được sinh, số liệu công nợ cập nhật

!!! warning "Lưu ý"

    - Chưa mở ca làm việc: hệ thống chặn ngay, yêu cầu mở ca
    - Số tiền = 0: báo 'Số tiền phải lớn hơn 0', không gửi
    - Tổng phân bổ vượt tổng nợ: báo 'Số tiền trả lớn hơn số tiền nợ', không ghi nhận

**Xem cách làm chi tiết:** [Lập phiếu thanh toán thu hồi nợ khách hàng](../34-cong-no-khach-hang/thu-hoi-no-khach-hang.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-05">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
