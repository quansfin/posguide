---
title: "Quy trình 2. Đưa sản phẩm, giá bán và khuyến mại xuống quầy"
---

# Đưa sản phẩm, giá bán và khuyến mại xuống quầy

<span class="doc-code">Quy trình E2E 02 / 12</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Sản phẩm được khai báo, bảng giá được lập – duyệt – kích hoạt, chương trình khuyến mại được tạo và bật; khi bán tại quầy hệ thống tự lấy giá và áp khuyến mại; sau đó xem hiệu quả chương trình. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 8 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S7["<b>7</b> · Tạo đơn hàng và thanh<br/>toán"]:::pos
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S1["<b>1</b> · Thêm sản phẩm"]:::ct
    S2["<b>2</b> · Thêm bảng giá"]:::ct
    S3["<b>3</b> · Phê duyệt bảng giá"]:::ct
    S4["<b>4</b> · Kích hoạt hoặc ngừng<br/>kích hoạt bảng giá"]:::ct
    S5["<b>5</b> · Tạo và cập nhật chương<br/>trình khuyến mại"]:::ct
    S6["<b>6</b> · Đổi trạng thái chương<br/>trình khuyến mại"]:::ct
    S8["<b>8</b> · Xem chi tiết hiệu quả<br/>một chương trình"]:::ct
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
| [1](#buoc-1) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Thêm sản phẩm | Sản phẩm mới được lưu, thông báo 'Thêm thành công' |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Thêm bảng giá | Bảng giá lưu thành công ở trạng thái Chờ phê duyệt; thông báo gửi tới cấp phê duyệt |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Phê duyệt bảng giá | Bảng giá chuyển sang Đã phê duyệt; điểm bán trong phạm vi nhận dữ liệu giá mới |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Kích hoạt hoặc ngừng kích hoạt bảng giá | Trạng thái bảng giá cập nhật; dữ liệu giá tại điểm bán phản ánh đúng trạng thái mới |
| [5](#buoc-5) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Tạo và cập nhật chương trình khuyến mại | Chương trình khuyến mại được tạo mới hoặc cập nhật; trạng thái nháp hoặc đã phát hành |
| [6](#buoc-6) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đổi trạng thái chương trình khuyến mại | Trạng thái chương trình được cập nhật |
| [7](#buoc-7) | Điểm bán | Tạo đơn hàng và thanh toán | Đơn hàng ở trạng thái đã thanh toán; tồn kho cập nhật; biên lai sẵn sàng in |
| [8](#buoc-8) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xem chi tiết hiệu quả một chương trình | Người dùng nắm được cấu hình và hiệu quả chi tiết của chương trình cùng danh sách hoá đơn liên quan |

## Chi tiết từng bước

### Bước 1. Thêm sản phẩm { #buoc-1 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Người dùng có quyền thêm sản phẩm</span>

**Mục đích:** Khai báo mới sản phẩm thường hoặc sản phẩm sản xuất kèm biến thể, đơn vị quy đổi, phương pháp giá vốn

**Cần có trước:** Đã đăng nhập, có quyền thêm sản phẩm; danh mục sẵn sàng

**Kết quả:** Sản phẩm mới được lưu, thông báo 'Thêm thành công'

!!! warning "Lưu ý"

    - Thiếu thông tin bắt buộc: báo lỗi, cuộn tới trường lỗi
    - Trùng SKU hoặc mã vạch: chặn lưu
    - Chọn ký gửi: giá vốn tự đặt thực tế đích danh và bị khoá

**Xem cách làm chi tiết:** [Thêm sản phẩm mới](../08-quan-ly-san-pham/them-san-pham.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Thêm bảng giá { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý bảng giá</span>

**Mục đích:** Lập bảng giá mới kèm phạm vi áp dụng và danh sách sản phẩm, trình phê duyệt

**Cần có trước:** Đã đăng nhập, có quyền thêm bảng giá; danh mục sản phẩm và cây đơn vị đã khai báo

**Kết quả:** Bảng giá lưu thành công ở trạng thái Chờ phê duyệt; thông báo gửi tới cấp phê duyệt

!!! warning "Lưu ý"

    - Thiếu trường bắt buộc → hệ thống chuyển về tab tương ứng và báo lỗi
    - Tên bảng giá trùng → từ chối lưu
    - Chọn phương thức chưa bao gồm VAT khi có combo → yêu cầu xác nhận xóa combo

**Xem cách làm chi tiết:** [Lập bảng giá mới](../10-bang-gia-ban-san-pham/lap-bang-gia-moi.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Phê duyệt bảng giá { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên, Nhân viên quản lý bảng giá (có quyền phê duyệt)</span>

**Mục đích:** Duyệt bảng giá để hệ thống đẩy dữ liệu giá xuống các điểm bán

**Cần có trước:** Bảng giá đang Chờ phê duyệt; có quyền phê duyệt và xem bảng giá

**Kết quả:** Bảng giá chuyển sang Đã phê duyệt; điểm bán trong phạm vi nhận dữ liệu giá mới

!!! warning "Lưu ý"

    - Bảng giá ngừng kích hoạt: ghi nhận phê duyệt nhưng chưa áp dụng cho tới khi kích hoạt
    - Sửa sau phê duyệt → quay về Chờ phê duyệt, phải duyệt lại

**Xem cách làm chi tiết:** [Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt](../10-bang-gia-ban-san-pham/phe-duyet-va-doi-trang-thai.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Kích hoạt hoặc ngừng kích hoạt bảng giá { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý bảng giá</span>

**Mục đích:** Bật/tắt nhanh hiệu lực của bảng giá ngay trên danh sách

**Cần có trước:** Bảng giá chưa xóa; người dùng thuộc đơn vị lập, có quyền sửa

**Kết quả:** Trạng thái bảng giá cập nhật; dữ liệu giá tại điểm bán phản ánh đúng trạng thái mới

!!! warning "Lưu ý"

    - Ngừng kích hoạt bảng giá đã phê duyệt → loại khỏi dữ liệu giá điểm bán; kích hoạt lại → đưa trở lại

**Xem cách làm chi tiết:** [Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt](../10-bang-gia-ban-san-pham/phe-duyet-va-doi-trang-thai.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Tạo và cập nhật chương trình khuyến mại { #buoc-5 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Quản trị khuyến mại</span>

**Mục đích:** Thiết lập chương trình khuyến mại theo sản phẩm hoặc theo đơn hàng, gắn điều kiện, đối tượng, thời gian, phạm vi, ngân sách

**Cần có trước:** Đã đăng nhập, có quyền tạo chương trình khuyến mại

**Kết quả:** Chương trình khuyến mại được tạo mới hoặc cập nhật; trạng thái nháp hoặc đã phát hành

!!! warning "Lưu ý"

    - Lưu nháp vẫn kiểm tra đầy đủ biểu mẫu như khi lưu phát hành
    - Cấp Tỉnh sửa chương trình TCT cho phép phân bổ lại → phân bổ lại ngân sách
    - Chương trình có ngân sách không cho đồng bộ offline

**Xem cách làm chi tiết:** [Lập chương trình khuyến mại theo đơn hàng](../11-khuyen-mai/tao-ctkm-theo-don-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Lập chương trình khuyến mại theo sản phẩm](../11-khuyen-mai/tao-ctkm-theo-san-pham.md) :material-play-circle:{ .vid-ico title="Có video" } · [Cập nhật chương trình và tạo bản sao](../11-khuyen-mai/cap-nhat-va-tao-ban-sao.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Đổi trạng thái chương trình khuyến mại { #buoc-6 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Quản trị khuyến mại</span>

**Mục đích:** Bắt đầu sớm, dừng hoặc tiếp tục một chương trình đã phát hành

**Cần có trước:** Chương trình đã phát hành (không ở trạng thái nháp); người dùng có quyền; cấp Tỉnh chỉ với chương trình do đơn vị mình tạo

**Kết quả:** Trạng thái chương trình được cập nhật

!!! warning "Lưu ý"

    - Chưa diễn ra → Bắt đầu: đưa thời gian bắt đầu về hiện tại
    - Đang diễn ra → Dừng: kết thúc ngay lập tức
    - Tiếp tục: phải chọn ngày kết thúc mới (không trước hôm nay) hoặc vô thời hạn

**Xem cách làm chi tiết:** [Bắt đầu sớm, dừng và tiếp tục chương trình](../11-khuyen-mai/doi-trang-thai-chuong-trinh.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Tạo đơn hàng và thanh toán { #buoc-7 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Nhân viên mở đơn tại quầy, thêm sản phẩm, chọn khách, áp ưu đãi, thu tiền và hoàn tất giao dịch

**Cần có trước:** Đã đăng nhập tại điểm bán; dữ liệu sản phẩm và cấu hình sẵn sàng

**Kết quả:** Đơn hàng ở trạng thái đã thanh toán; tồn kho cập nhật; biên lai sẵn sàng in

!!! warning "Lưu ý"

    - Đơn không có sản phẩm → báo lỗi dừng
    - Sản phẩm ngừng kinh doanh/ngoài bảng giá → chặn thêm
    - Không đủ tồn khi thanh toán → hiển thị bảng sản phẩm thiếu, chặn hoàn tất

**Xem cách làm chi tiết:** [Mở màn hình bán hàng và phục vụ nhiều khách cùng lúc](../18-1-ban-hang-tai-quay/mo-man-hinh-ban-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tìm và thêm sản phẩm vào đơn](../18-1-ban-hang-tai-quay/them-san-pham-vao-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Quét mã vạch để thêm hàng vào đơn](../18-1-ban-hang-tai-quay/quet-ma-vach.md) :material-play-circle:{ .vid-ico title="Có video" } · [Chọn lô và số sê-ri cho hàng bán](../18-1-ban-hang-tai-quay/chon-lo-serial.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Xem chi tiết hiệu quả một chương trình { #buoc-8 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cán bộ quản lý kinh doanh, nhân viên kế toán, quản lý điểm bán</span>

**Mục đích:** Xem cấu hình, chỉ số hiệu quả và danh sách hoá đơn đã áp dụng của một chương trình cụ thể

**Cần có trước:** Đang ở danh sách báo cáo, có ít nhất một chương trình

**Kết quả:** Người dùng nắm được cấu hình và hiệu quả chi tiết của chương trình cùng danh sách hoá đơn liên quan

!!! warning "Lưu ý"

    - Chương trình chưa phát sinh hoá đơn → bảng hoá đơn rỗng, chỉ số bằng không
    - Không giới hạn ngành hàng → hiển thị 'Không giới hạn ngành hàng'; không giới hạn nhóm KH → 'Tất cả khách hàng'
    - Số liệu chi tiết lấy theo đúng khoảng ngày đang lọc ở danh sách

**Xem cách làm chi tiết:** [Xem chi tiết hiệu quả một chương trình](../30-bao-cao-ctkm/xem-chi-tiet-chuong-trinh.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-02">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
