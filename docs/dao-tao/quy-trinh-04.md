---
title: "Quy trình 4. Đổi trả hàng cho khách"
---

# Đổi trả hàng cho khách

<span class="doc-code">Quy trình E2E 04 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Khách mang hàng quay lại: lập đơn hoàn trả hoặc đổi hàng, quản lý duyệt nếu quá hạn, hoá đơn được điều chỉnh theo. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 5 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Tạo đơn hoàn trả"]:::pos
    S2["<b>2</b> · Duyệt hoặc từ chối đơn<br/>hoàn quá hạn"]:::pos
    S3["<b>3</b> · Tạo đơn đổi hàng"]:::pos
    S4["<b>4</b> · Điều chỉnh hóa đơn khi<br/>khách trả hàng"]:::pos
    S5["<b>5</b> · Xem chi tiết phiếu<br/>hoàn trả"]:::pos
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
| [1](#buoc-1) | Điểm bán | Tạo đơn hoàn trả | Phiếu hoàn trả trạng thái Hoàn thành (trong hạn) hoặc Chờ duyệt (quá hạn); kho và đơn gốc được cập nhật tương ứng |
| [2](#buoc-2) | Điểm bán | Duyệt hoặc từ chối đơn hoàn quá hạn | Phiếu chuyển sang Hoàn thành hoặc Từ chối; nếu phê duyệt thì kho và đơn gốc được cập nhật |
| [3](#buoc-3) | Điểm bán | Tạo đơn đổi hàng | Phiếu hoàn trả và đơn đổi mới được tạo, liên kết với đơn gốc |
| [4](#buoc-4) | Điểm bán | Điều chỉnh hóa đơn khi khách trả hàng | Phiếu trả có kết quả rõ ràng: đã phát hành chứng từ, không cần chứng từ, hoặc lỗi kèm diễn giải |
| [5](#buoc-5) | Điểm bán | Xem chi tiết phiếu hoàn trả | Hiển thị chi tiết phiếu, không thay đổi dữ liệu |

## Chi tiết từng bước

### Bước 1. Tạo đơn hoàn trả { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Lập phiếu hoàn trả từ đơn gốc, trả một phần hoặc toàn bộ sản phẩm và hoàn tiền cho khách

**Cần có trước:** Đơn gốc chưa bị hủy, đã giao thành công, còn sản phẩm chưa hoàn; đã mở ca tại quầy (nếu hoàn tiền mặt)

**Kết quả:** Phiếu hoàn trả trạng thái Hoàn thành (trong hạn) hoặc Chờ duyệt (quá hạn); kho và đơn gốc được cập nhật tương ứng

!!! warning "Lưu ý"

    - Nếu đơn quá hạn, hệ thống cảnh báo và phiếu ở trạng thái Chờ duyệt, chưa tác động đơn gốc
    - Sản phẩm cấm hoàn hoặc xả kho sẽ bị chặn
    - Đơn thanh toán bằng voucher không được hoàn trả

**Xem cách làm chi tiết:** [Bắt đầu một đơn đổi trả từ đơn gốc](../18-5-doi-tra-hang/bat-dau-don-doi-tra.md) :material-play-circle:{ .vid-ico title="Có video" } · [Chọn hàng khách trả lại và lý do trả](../18-5-doi-tra-hang/chon-hang-tra.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xử lý quà tặng khuyến mại khi khách trả hàng](../18-5-doi-tra-hang/xu-ly-qua-tang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Hoàn tiền cho khách và chốt đơn hoàn trả](../18-5-doi-tra-hang/hoan-tien-va-chot-don.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Duyệt hoặc từ chối đơn hoàn quá hạn { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Quản lý điểm bán / Quản trị</span>

**Mục đích:** Người có thẩm quyền xem xét phiếu hoàn quá hạn và quyết định phê duyệt hoặc từ chối

**Cần có trước:** Có quyền phê duyệt; phiếu ở trạng thái Chờ duyệt, thuộc điểm bán hiện tại

**Kết quả:** Phiếu chuyển sang Hoàn thành hoặc Từ chối; nếu phê duyệt thì kho và đơn gốc được cập nhật

!!! warning "Lưu ý"

    - Nút Phê duyệt / Từ chối chỉ hiện với người có quyền và phiếu Chờ duyệt
    - Duyệt chỉ cần ca tại quầy khi thực sự phải chi tiền mặt
    - Từ chối không tác động gì đến đơn gốc và kho

**Xem cách làm chi tiết:** [Duyệt hoặc từ chối đơn hoàn trả quá hạn](../18-5-doi-tra-hang/duyet-don-hoan-qua-han.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Tạo đơn đổi hàng { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Trả lại sản phẩm cũ đồng thời đổi sang sản phẩm mới, hệ thống tính chênh lệch tiền

**Cần có trước:** Như ; thêm: đơn chưa quá hạn, có sản phẩm mới để đổi

**Kết quả:** Phiếu hoàn trả và đơn đổi mới được tạo, liên kết với đơn gốc

!!! warning "Lưu ý"

    - Đơn quá hạn không đổi hàng được, chỉ hoàn trả
    - Hàng đổi xét khuyến mại như đơn mới, tách khỏi khuyến mại đơn gốc
    - Hàng đổi có lô thì chọn lô như khi bán hàng

**Xem cách làm chi tiết:** [Thêm hàng đổi mới và nhập phí trả hàng](../18-5-doi-tra-hang/them-hang-doi.md)

### Bước 4. Điều chỉnh hóa đơn khi khách trả hàng { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên giao dịch (lập phiếu trả), Nhân viên kế toán (theo dõi, xử lý lỗi)</span>

**Mục đích:** Xác định cách xử lý hóa đơn theo trạng thái hóa đơn gốc khi phiếu trả hoàn tất, lập chứng từ điều chỉnh

**Cần có trước:** Giao dịch gốc đã hoàn tất; phiếu trả đã lập và hoàn tất

**Kết quả:** Phiếu trả có kết quả rõ ràng: đã phát hành chứng từ, không cần chứng từ, hoặc lỗi kèm diễn giải

!!! warning "Lưu ý"

    - Hóa đơn đã ký: luôn điều chỉnh giảm, kể cả trả toàn bộ; không hủy hóa đơn
    - Dòng hàng trả không khớp dòng gốc: chặn, gắn cờ lỗi, kế toán xử lý
    - Mỗi phiếu trả sinh đúng một chứng từ; xử lý lại cho cùng kết quả

**Xem cách làm chi tiết:** [Theo dõi hóa đơn điều chỉnh khi trả, đổi, bổ sung hàng](../06-hoa-don-dien-tu/hoa-don-dieu-chinh-tra-doi.md)

### Bước 5. Xem chi tiết phiếu hoàn trả { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng, Quản lý điểm bán</span>

**Mục đích:** Xem đầy đủ thông tin một phiếu hoàn trả

**Cần có trước:** Đã đăng nhập, phiếu tồn tại

**Kết quả:** Hiển thị chi tiết phiếu, không thay đổi dữ liệu

!!! warning "Lưu ý"

    - Có thể liên kết từ phiếu sang đơn gốc để tra cứu
    - Trên di động thông tin tách thành 3 thẻ: thông tin, thanh toán, sản phẩm trả

**Xem cách làm chi tiết:** [Tra cứu danh sách đơn hàng hoàn trả](../18-5-doi-tra-hang/tra-cuu-don-hoan-tra.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xem chi tiết một đơn hoàn trả](../18-5-doi-tra-hang/xem-chi-tiet-don-hoan-tra.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-04">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
