---
title: "Quy trình 3. Một ca bán hàng tại quầy"
---

# Một ca bán hàng tại quầy

<span class="doc-code">Quy trình E2E 03 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Nhân viên mở ca, mở quầy, bán hàng và thu tiền, phát hành hoá đơn điện tử cho khách, cuối ca chốt quầy và chốt ca. |
| **Các cấp tham gia** | <span class="role-chip">Điểm bán</span> |
| **Số bước** | 10 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Xem danh sách ca trong<br/>ngày"]:::pos
    S2["<b>2</b> · Mở ca"]:::pos
    S3["<b>3</b> · Mở ca tại quầy"]:::pos
    S4["<b>4</b> · Tạo đơn hàng và thanh<br/>toán"]:::pos
    S5["<b>5</b> · Thu tiền đơn hàng"]:::pos
    S6["<b>6</b> · Phát hành hóa đơn điện<br/>tử cho giao dịch bán<br/>hàng"]:::pos
    S7["<b>7</b> · Lưu nháp và thanh toán<br/>sau"]:::pos
    S8["<b>8</b> · Chốt ca"]:::pos
    S9["<b>9</b> · Chốt ca"]:::pos
    S10["<b>10</b> · Xem báo cáo ca vừa<br/>chốt"]:::pos
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10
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
| [1](#buoc-1) | Điểm bán | Xem danh sách ca trong ngày | Người dùng nắm được các ca trong ngày và trạng thái từng ca |
| [2](#buoc-2) | Điểm bán | Mở ca | Ca trực ở trạng thái Đang mở với số tiền mặt đầu ca đã ghi nhận |
| [3](#buoc-3) | Điểm bán | Mở ca tại quầy | Một ca Đang mở gắn với quầy được tạo |
| [4](#buoc-4) | Điểm bán | Tạo đơn hàng và thanh toán | Đơn hàng ở trạng thái đã thanh toán; tồn kho cập nhật; biên lai sẵn sàng in |
| [5](#buoc-5) | Điểm bán | Thu tiền đơn hàng | Số dư quỹ tiền mặt của quầy tăng theo số tiền thu |
| [6](#buoc-6) | Điểm bán | Phát hành hóa đơn điện tử cho giao dịch bán hàng | Hóa đơn được ký số, trạng thái hiển thị trên đơn hàng; biên lai in mã QR |
| [7](#buoc-7) | Điểm bán | Lưu nháp và thanh toán sau | Đơn ở trạng thái nháp hoặc đơn hoàn tất với công nợ ghi nhận |
| [8](#buoc-8) | Điểm bán | Chốt ca | Ca chuyển sang Đã chốt; báo cáo ca được tạo; phiếu chênh lệch (nếu có) |
| [9](#buoc-9) | Điểm bán | Chốt ca | Ca chuyển sang Đã chốt; số liệu và chênh lệch tiền mặt được khoá |
| [10](#buoc-10) | Điểm bán | Xem báo cáo ca vừa chốt | Người dùng nắm kết quả ca; có thể in phiếu chốt ca |

## Chi tiết từng bước

### Bước 1. Xem danh sách ca trong ngày { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên trực ca</span>

**Mục đích:** Xem các ca làm việc hôm nay kèm trạng thái, chọn ca để thao tác

**Cần có trước:** Đã đăng nhập, thuộc một điểm bán

**Kết quả:** Người dùng nắm được các ca trong ngày và trạng thái từng ca

!!! warning "Lưu ý"

    - Nút mở ca chỉ hiện khi đang trong khoảng cho phép chấm công và không có ca khác đang mở
    - Chế độ ngoại tuyến: tự chuyển sang màn hình Ca làm việc offline

**Xem cách làm chi tiết:** [Xem ca làm việc của mình trong ngày](../03b-ca-lam-viec-nhan-vien/xem-ca-trong-ngay.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Mở ca { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên trực ca</span>

**Mục đích:** Bắt đầu ca trực bán hàng, ghi nhận tiền mặt đầu ca

**Cần có trước:** Đã đăng nhập; không có ca đang mở của nhân viên/quầy/điểm bán

**Kết quả:** Ca trực ở trạng thái Đang mở với số tiền mặt đầu ca đã ghi nhận

!!! warning "Lưu ý"

    - Nếu nhân viên/quầy/điểm bán đang có ca chưa chốt → hệ thống chặn và mở thẳng màn hình chốt ca
    - Trên di động: thêm bước Lấy GPS (tuỳ chọn)

**Xem cách làm chi tiết:** [Mở ca bán hàng](../03b-ca-lam-viec-nhan-vien/mo-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Mở ca tại quầy { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên thu ngân</span>

**Mục đích:** Bắt đầu ca làm việc gắn với một quầy thu ngân

**Cần có trước:** Đã đăng nhập; quầy đang hoạt động; quầy và nhân viên chưa có ca đang mở

**Kết quả:** Một ca Đang mở gắn với quầy được tạo

!!! warning "Lưu ý"

    - Quầy đang có ca chưa chốt → 'Quầy đang có ca chưa chốt, vui lòng chốt ca trước'
    - Nhân viên đang có ca chưa chốt → 'Bạn đang có ca chưa chốt…'
    - Chưa chọn quầy → 'Vui lòng chọn quầy thu ngân'

**Xem cách làm chi tiết:** [Mở ca bán hàng](../03b-ca-lam-viec-nhan-vien/mo-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Tạo đơn hàng và thanh toán { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Nhân viên mở đơn tại quầy, thêm sản phẩm, chọn khách, áp ưu đãi, thu tiền và hoàn tất giao dịch

**Cần có trước:** Đã đăng nhập tại điểm bán; dữ liệu sản phẩm và cấu hình sẵn sàng

**Kết quả:** Đơn hàng ở trạng thái đã thanh toán; tồn kho cập nhật; biên lai sẵn sàng in

!!! warning "Lưu ý"

    - Đơn không có sản phẩm → báo lỗi dừng
    - Sản phẩm ngừng kinh doanh/ngoài bảng giá → chặn thêm
    - Không đủ tồn khi thanh toán → hiển thị bảng sản phẩm thiếu, chặn hoàn tất

**Xem cách làm chi tiết:** [Mở màn hình bán hàng và phục vụ nhiều khách cùng lúc](../18-1-ban-hang-tai-quay/mo-man-hinh-ban-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tìm và thêm sản phẩm vào đơn](../18-1-ban-hang-tai-quay/them-san-pham-vao-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Quét mã vạch để thêm hàng vào đơn](../18-1-ban-hang-tai-quay/quet-ma-vach.md) :material-play-circle:{ .vid-ico title="Có video" } · [Chọn lô và số sê-ri cho hàng bán](../18-1-ban-hang-tai-quay/chon-lo-serial.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Thu tiền đơn hàng { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên thu ngân</span>

**Mục đích:** Ghi nhận tiền mặt thu từ đơn hàng vào quỹ tiền mặt của quầy

**Cần có trước:** Đã đăng nhập; có đơn hàng cần thanh toán; nhân viên đang mở ca tại quầy

**Kết quả:** Số dư quỹ tiền mặt của quầy tăng theo số tiền thu

!!! warning "Lưu ý"

    - Chưa mở ca tại quầy → 'Chưa mở ca tại quầy nên không ghi nhận được tiền mặt…'
    - Khoản không phải tiền mặt không ghi vào quỹ nào
    - Quầy xác định theo ca gắn đơn lúc thanh toán, không tra lại ca đang mở

**Xem cách làm chi tiết:** [Mở màn hình thanh toán và chọn hình thức thu tiền](../18-3-thanh-toan-va-bien-lai/mo-man-hinh-thanh-toan.md) :material-play-circle:{ .vid-ico title="Có video" } · [Thu tiền mặt và trả lại tiền thừa](../18-3-thanh-toan-va-bien-lai/thu-tien-mat.md) :material-play-circle:{ .vid-ico title="Có video" } · [Thu bằng chuyển khoản](../18-3-thanh-toan-va-bien-lai/thu-chuyen-khoan.md) :material-play-circle:{ .vid-ico title="Có video" } · [Thu bằng quét mã QR](../18-3-thanh-toan-va-bien-lai/thu-quet-qr.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Phát hành hóa đơn điện tử cho giao dịch bán hàng { #buoc-6 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên giao dịch (tự động sau thanh toán)</span>

**Mục đích:** Lập, ký số và gửi hóa đơn ngay sau khi giao dịch bán hàng hoàn tất

**Cần có trước:** Tỉnh đã có MST và kết nối phần mềm hóa đơn; điểm bán có chính sách; giao dịch đã thanh toán

**Kết quả:** Hóa đơn được ký số, trạng thái hiển thị trên đơn hàng; biên lai in mã QR

!!! warning "Lưu ý"

    - Khách không lấy hóa đơn + chính sách hóa đơn tổng: giao dịch chờ gom
    - Lỗi phát hành không ảnh hưởng hoàn tất giao dịch; kế toán xử lý sau
    - Giao dịch ngoại tuyến: hóa đơn phát hành khi đồng bộ về hệ thống

**Xem cách làm chi tiết:** [Bật xuất hoá đơn điện tử và nhập thông tin xuất hoá đơn](../18-2-khach-hang-va-uu-dai/xuat-hoa-don-dien-tu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Lưu nháp và thanh toán sau { #buoc-7 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Tạm lưu đơn để xử lý sau (đơn nháp) hoặc hoàn tất đơn ghi nợ toàn bộ

**Cần có trước:** Đơn đang mở có ít nhất một sản phẩm; điểm bán bật chức năng tương ứng

**Kết quả:** Đơn ở trạng thái nháp hoặc đơn hoàn tất với công nợ ghi nhận

!!! warning "Lưu ý"

    - Đơn online không cho lưu nháp/thanh toán sau
    - Đơn có khuyến mãi nâng hạng realtime không cho lưu nháp

**Xem cách làm chi tiết:** [Thu một phần và ghi nợ phần còn lại](../18-3-thanh-toan-va-bien-lai/thu-mot-phan-ghi-no.md) :material-play-circle:{ .vid-ico title="Có video" } · [Giữ đơn lại để xử lý sau bằng Đặt hàng trước](../18-3-thanh-toan-va-bien-lai/luu-don-nhap.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tạo đơn theo hình thức thanh toán sau](../18-3-thanh-toan-va-bien-lai/thanh-toan-sau.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Chốt ca { #buoc-8 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên thu ngân</span>

**Mục đích:** Kết thúc ca làm việc đang mở, đối soát tiền mặt cuối ca và lập báo cáo

**Cần có trước:** Có ca đang mở của nhân viên tại quầy

**Kết quả:** Ca chuyển sang Đã chốt; báo cáo ca được tạo; phiếu chênh lệch (nếu có)

!!! warning "Lưu ý"

    - Kho có sản phẩm tồn âm → cảnh báo, cho phép tiếp tục
    - Ca lệch quỹ mà chưa nhập lý do → 'Vui lòng nhập lý do chênh lệch'
    - Phiếu chênh lệch không cản việc chốt ca

**Xem cách làm chi tiết:** [Chốt ca và xử lý lệch quỹ tiền mặt](../03b-ca-lam-viec-nhan-vien/chot-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 9. Chốt ca { #buoc-9 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên trực ca</span>

**Mục đích:** Kết thúc ca trực, đối soát tiền mặt cuối ca, khoá số liệu bán hàng

**Cần có trước:** Ca đang ở trạng thái Đang mở

**Kết quả:** Ca chuyển sang Đã chốt; số liệu và chênh lệch tiền mặt được khoá

!!! warning "Lưu ý"

    - Chốt ca hai bước: Tạm chốt (xem đối soát) → Xác nhận chốt ca
    - Ca tạm chốt có thể đóng màn hình và quay lại sau bằng nút 'Tiếp tục chốt'
    - Lệch quỹ mà bỏ trống giải trình → chặn chốt

**Xem cách làm chi tiết:** [Chốt ca và xử lý lệch quỹ tiền mặt](../03b-ca-lam-viec-nhan-vien/chot-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 10. Xem báo cáo ca vừa chốt { #buoc-10 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên trực ca</span>

**Mục đích:** Xem kết quả ca vừa chốt: tổng đơn, doanh thu, công nợ, hoàn trả, doanh thu theo hình thức thanh toán

**Cần có trước:** Đã đăng nhập; ca trong ngày đã chốt

**Kết quả:** Người dùng nắm kết quả ca; có thể in phiếu chốt ca

!!! warning "Lưu ý"

    - Ca chưa chốt: chỉ số tính theo thời gian thực, không hiện doanh thu theo hình thức thanh toán
    - Nhiều ca: chọn ca trên danh sách để đổi báo cáo

**Xem cách làm chi tiết:** [Xem báo cáo ca vừa chốt](../03b-ca-lam-viec-nhan-vien/xem-bao-cao-ca.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-03">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
