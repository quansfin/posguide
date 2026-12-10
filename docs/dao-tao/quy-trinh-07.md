---
title: "Quy trình 7. Đặt hàng nhà cung cấp → nhập kho → thanh toán"
---

# Đặt hàng nhà cung cấp → nhập kho → thanh toán

<span class="doc-code">Quy trình E2E 07 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Hợp đồng nhà cung cấp được nhập và phê duyệt trước; điểm bán đề xuất hàng cần mua, cấp trên duyệt, gộp và đặt hàng nhà cung cấp, nhận hàng và chuyển về điểm bán; hoá đơn nhà cung cấp được đối soát, kế toán duyệt và thanh toán công nợ. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 13 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S2["<b>2</b> · Tạo phiếu đề xuất đặt<br/>hàng"]:::pos
    S9["<b>9</b> · Xác nhận nhận hàng<br/>chuyển kho"]:::pos
  end
  subgraph L_TINH["Bưu điện tỉnh"]
    S6["<b>6</b> · Gửi yêu cầu lên Tổng<br/>công ty"]:::tinh
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S1["<b>1</b> · Quản lý hợp đồng nhà<br/>cung cấp"]:::ct
    S3["<b>3</b> · Phê duyệt phiếu đề<br/>xuất"]:::ct
    S4["<b>4</b> · Gộp tách phiếu đề xuất"]:::ct
    S5["<b>5</b> · Kiểm tra tồn kho theo<br/>phạm vi"]:::ct
    S7["<b>7</b> · Đặt hàng nhà cung cấp"]:::ct
    S8["<b>8</b> · Nhập hàng và chuyển về<br/>kho yêu cầu"]:::ct
    S10["<b>10</b> · Tải lên và đối soát<br/>hoá đơn điện tử (tệp<br/>XML)"]:::ct
    S11["<b>11</b> · Duyệt hoá đơn và gửi<br/>kế toán"]:::ct
    S12["<b>12</b> · Kế toán duyệt bảng kê<br/>và xác nhận thanh toán"]:::ct
    S13["<b>13</b> · Thanh toán công nợ nhà<br/>cung cấp"]:::ct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10 --> S11 --> S12 --> S13
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span><span class="lane-chip lane-tinh">Bưu điện tỉnh</span><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Quản lý hợp đồng nhà cung cấp | Hợp đồng được lưu/phê duyệt; gắn vào đơn đặt hàng và bảng giá; tra cứu PO và công nợ theo hợp đồng |
| [2](#buoc-2) | Điểm bán | Tạo phiếu đề xuất đặt hàng | Phiếu đề xuất được tạo ở trạng thái nháp hoặc chờ duyệt; phiếu không gắn nhà cung cấp |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Phê duyệt phiếu đề xuất | Phiếu chuyển sang Đã duyệt hoặc Từ chối |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Gộp tách phiếu đề xuất | Phiếu kết quả được tạo với liên kết nguồn và lịch sử đầy đủ |
| [5](#buoc-5) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Kiểm tra tồn kho theo phạm vi | Người dùng nắm khả năng đáp ứng nội bộ và chọn hướng điều phối phù hợp |
| [6](#buoc-6) | Bưu điện tỉnh | Gửi yêu cầu lên Tổng công ty | Phiếu tỉnh phản ánh đúng kết quả xử lý của Tổng công ty |
| [7](#buoc-7) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đặt hàng nhà cung cấp | Phiếu đặt hàng ở trạng thái Đã gửi NCC hoặc NCC xác nhận; phiếu đề xuất được đánh dấu đã đặt hàng |
| [8](#buoc-8) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Nhập hàng và chuyển về kho yêu cầu | Hàng về đúng kho yêu cầu; tồn kho và phiếu được cập nhật; phiếu Đã giao khi nhận đủ |
| [9](#buoc-9) | Điểm bán | Xác nhận nhận hàng chuyển kho | Tồn hai kho cập nhật; phiếu chuyển ở trạng thái Đã nhận |
| [10](#buoc-10) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Tải lên và đối soát hoá đơn điện tử (tệp XML) | Hoá đơn được lưu kèm dòng hàng và tệp gốc; trạng thái đối soát (Khớp/Lệch/Chưa đối soát) được xác định |
| [11](#buoc-11) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Duyệt hoá đơn và gửi kế toán | Bảng kê ở trạng thái Chờ kế toán; công nợ chưa ghi cho tới khi kế toán duyệt |
| [12](#buoc-12) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Kế toán duyệt bảng kê và xác nhận thanh toán | Công nợ nhà cung cấp được ghi (Chốt) và thanh toán theo bảng kê |
| [13](#buoc-13) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Thanh toán công nợ nhà cung cấp | Sổ công nợ có chứng từ thanh toán, phiếu chi được lập, số dư còn nợ giảm đúng |

## Chi tiết từng bước

### Bước 1. Quản lý hợp đồng nhà cung cấp { #buoc-1 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Điều phối kinh doanh TCT / Chuyên quản dịch vụ tỉnh</span>

**Mục đích:** Khai báo, cập nhật, phê duyệt, ngừng/kích hoạt lại hợp đồng với NCC cấp chuỗi

**Cần có trước:** NCC cấp chuỗi tồn tại; có quyền quản lý hợp đồng

**Kết quả:** Hợp đồng được lưu/phê duyệt; gắn vào đơn đặt hàng và bảng giá; tra cứu PO và công nợ theo hợp đồng

!!! warning "Lưu ý"

    - Không cho hai hợp đồng hiệu lực cùng NCC giao thời gian
    - Không xoá được hợp đồng đã phát sinh bảng giá/kỳ đối soát/chứng từ
    - Hợp đồng TCT chỉ đọc với cấp dưới

**Xem cách làm chi tiết:** [Khai báo hợp đồng nhà cung cấp mới](../12-4-hop-dong-va-khuyen-mai-ncc/khai-bao-hop-dong.md) :material-play-circle:{ .vid-ico title="Có video" } · [Phê duyệt, ngừng kích hoạt và kích hoạt lại hợp đồng](../12-4-hop-dong-va-khuyen-mai-ncc/phe-duyet-va-kich-hoat-hop-dong.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Tạo phiếu đề xuất đặt hàng { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán</span>

**Mục đích:** Lập phiếu đề xuất bổ sung hàng cho kho, từ gợi ý tự động hoặc nhập tay, rồi gửi phê duyệt

**Cần có trước:** Đã đăng nhập và có quyền tạo phiếu cho kho của điểm bán

**Kết quả:** Phiếu đề xuất được tạo ở trạng thái nháp hoặc chờ duyệt; phiếu không gắn nhà cung cấp

!!! warning "Lưu ý"

    - Phiếu không có sản phẩm → báo lỗi, không cho gửi duyệt
    - Phiếu có cả hàng ký gửi lẫn mua bán → hệ thống tự tách thành nhiều phiếu
    - Hệ thống cũng có lịch tự động sinh phiếu hằng ngày cho mặt hàng dưới định mức, chạy rạng sáng

**Xem cách làm chi tiết:** [Tạo phiếu đề xuất từ gợi ý nhập hàng](../13-1-phieu-de-xuat-va-phe-duyet/goi-y-de-xuat-nhap-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Lập phiếu đề xuất đặt hàng và gửi phê duyệt](../13-1-phieu-de-xuat-va-phe-duyet/tao-phieu-de-xuat.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Phê duyệt phiếu đề xuất { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Người quản lý duyệt phiếu theo tuyến được xác định bởi giá trị phiếu

**Cần có trước:** Phiếu đang chờ duyệt; người dùng đúng cấp tổ chức, vai trò và phạm vi

**Kết quả:** Phiếu chuyển sang Đã duyệt hoặc Từ chối

!!! warning "Lưu ý"

    - Người đã duyệt một bước không duyệt được bước khác của cùng phiếu
    - Hai người cùng vai trò duyệt đồng thời: chỉ ghi nhận một, người còn lại bị từ chối
    - Phiếu do cấp tỉnh lập được bỏ qua tuyến duyệt hạn mức

**Xem cách làm chi tiết:** [Tra cứu, xem chi tiết và huỷ phiếu đề xuất](../13-1-phieu-de-xuat-va-phe-duyet/tra-cuu-phieu-de-xuat.md) :material-play-circle:{ .vid-ico title="Có video" } · [Duyệt hoặc từ chối phiếu đề xuất](../13-1-phieu-de-xuat-va-phe-duyet/phe-duyet-phieu-de-xuat.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Gộp tách phiếu đề xuất { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Gộp nhiều phiếu đề xuất thành một hoặc tách một phiếu thành nhiều phiếu con theo nhà cung cấp

**Cần có trước:** Phiếu không ở trạng thái đã huỷ hoặc đã tách; người dùng có quyền trên phạm vi

**Kết quả:** Phiếu kết quả được tạo với liên kết nguồn và lịch sử đầy đủ

!!! warning "Lưu ý"

    - Gộp cần ít nhất 2 phiếu
    - Hàng ký gửi và mua bán không gộp chung → hệ thống tự tách riêng
    - Dòng chưa có NCC hoặc chưa có bảng giá → tách riêng để xử lý

**Xem cách làm chi tiết:** [Xem tổng hợp nhu cầu bổ sung hàng](../13-2-gop-tach-va-dieu-phoi/xem-tong-hop-nhu-cau.md) :material-play-circle:{ .vid-ico title="Có video" } · [Gộp nhiều phiếu đề xuất thành một phiếu](../13-2-gop-tach-va-dieu-phoi/gop-phieu-de-xuat.md) :material-play-circle:{ .vid-ico title="Có video" } · [Tách phiếu đề xuất thành nhiều phiếu con](../13-2-gop-tach-va-dieu-phoi/tach-phieu-de-xuat.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Kiểm tra tồn kho theo phạm vi { #buoc-5 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Kiểm tra khả năng đáp ứng của kho nội bộ cho từng dòng hàng để quyết định chuyển kho, đặt NCC hoặc gửi TCT

**Cần có trước:** Phiếu đề xuất đã tồn tại; người dùng có phạm vi tổ chức chứa các kho cần kiểm tra

**Kết quả:** Người dùng nắm khả năng đáp ứng nội bộ và chọn hướng điều phối phù hợp

!!! warning "Lưu ý"

    - Chỉ tạo phiếu chuyển kho khi phiếu đã duyệt, chưa gắn phiếu chuyển kho và chưa gắn phiếu đặt hàng
    - Sau khi chọn một hướng, hướng còn lại không khả dụng cho phiếu đó

**Xem cách làm chi tiết:** [Kiểm tra tồn kho nội bộ và tạo phiếu chuyển kho](../13-2-gop-tach-va-dieu-phoi/kiem-tra-ton-kho-va-chuyen-kho.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Gửi yêu cầu lên Tổng công ty { #buoc-6 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Nhân viên quản lý cấp trên (cấp tỉnh)</span>

**Mục đích:** Cấp tỉnh gửi yêu cầu hàng lên Tổng công ty khi kho nội bộ không đủ đáp ứng

**Cần có trước:** Phiếu ở trạng thái Đã duyệt; người dùng cấp tỉnh

**Kết quả:** Phiếu tỉnh phản ánh đúng kết quả xử lý của Tổng công ty

!!! warning "Lưu ý"

    - Kho nhận chỉ chọn được kho trung chuyển
    - Tỉnh từ chối nhận hàng → phiếu chuyển Từ chối nhận hàng

**Xem cách làm chi tiết:** [Gửi yêu cầu lên Tổng công ty](../13-2-gop-tach-va-dieu-phoi/gui-len-tong-cong-ty.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Đặt hàng nhà cung cấp { #buoc-7 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý các cấp (điểm bán POS PLUS, Bưu điện xã, Bưu điện tỉnh, Tổng công ty)</span>

**Mục đích:** Tạo phiếu đặt hàng gửi NCC, theo dõi gửi thư điện tử/kết nối hệ thống, ghi nhận NCC xác nhận

**Cần có trước:** Có phiếu đề xuất đã duyệt cần mua ngoài; nhà cung cấp và bảng giá sẵn sàng

**Kết quả:** Phiếu đặt hàng ở trạng thái Đã gửi NCC hoặc NCC xác nhận; phiếu đề xuất được đánh dấu đã đặt hàng

!!! warning "Lưu ý"

    - Phiếu cấp dưới đặt NCC cấp TCT phải gửi phê duyệt → Chờ TCT duyệt
    - Gửi nhà cung cấp trên chi tiết chỉ đổi trạng thái, không gửi thư — dùng Gửi NCC (n) trên danh sách
    - NCC chưa có email → không gửi thư, ghi log chưa có email

**Xem cách làm chi tiết:** [Tạo và gửi đơn đặt hàng nhà cung cấp](../13-3-dat-hang-va-nhap-hang/tao-don-dat-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Cấu hình mẫu thư đặt hàng và xem lịch sử gửi thư](../13-3-dat-hang-va-nhap-hang/mau-thu-dat-hang.md) :material-play-circle:{ .vid-ico title="Có video" } · [Theo dõi đơn và ghi nhận số lượng nhà cung cấp xác nhận](../13-3-dat-hang-va-nhap-hang/theo-doi-don-dat-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Nhập hàng và chuyển về kho yêu cầu { #buoc-8 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Ghi nhận hàng thực nhận từ NCC theo nhiều đợt, chuyển hàng về đúng kho có nhu cầu

**Cần có trước:** Phiếu đặt hàng ở trạng thái NCC xác nhận hoặc Giao một phần

**Kết quả:** Hàng về đúng kho yêu cầu; tồn kho và phiếu được cập nhật; phiếu Đã giao khi nhận đủ

!!! warning "Lưu ý"

    - Số thực nhận được phép lớn hơn số đặt nhưng không vượt dung sai của NCC
    - Mỗi lô phải có mã lô không trùng, ngày sản xuất, hạn sử dụng; serial không được trùng kể cả đợt trước
    - Nhập thiếu → phiếu giữ Giao một phần và mở nút Nhập kho cho đợt sau

**Xem cách làm chi tiết:** [Nhập hàng theo đơn đặt hàng, nhiều đợt](../13-3-dat-hang-va-nhap-hang/nhap-hang-theo-don.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xác nhận đơn giao thẳng và chuyển tiếp về kho yêu cầu](../13-3-dat-hang-va-nhap-hang/don-giao-thang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 9. Xác nhận nhận hàng chuyển kho { #buoc-9 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên kho tại điểm nhận</span>

**Mục đích:** Điểm nhận đối chiếu và xác nhận số lượng thực nhận, cập nhật tồn hai điểm

**Cần có trước:** Phiếu chuyển kho ở trạng thái chờ xác nhận hoặc đang đi đường

**Kết quả:** Tồn hai kho cập nhật; phiếu chuyển ở trạng thái Đã nhận

!!! warning "Lưu ý"

    - Số serial thực nhận phải bằng số lượng nhận
    - Mã lô nhận trùng lô có sẵn: chọn gộp hoặc sửa mã lô; chặn gộp nếu khác ngày SX/HSD

**Xem cách làm chi tiết:** [Xác nhận nhận hàng chuyển kho](../04-3-nhap-xuat-chuyen-kho/xac-nhan-nhan-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 10. Tải lên và đối soát hoá đơn điện tử (tệp XML) { #buoc-10 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên nghiệp vụ mua hàng</span>

**Mục đích:** Người dùng tải lên tệp hoá đơn điện tử (tệp XML); hệ thống đọc, lưu, tự khớp phiếu đặt hàng và đối soát

**Cần có trước:** Đã đăng nhập, có quyền đối soát; tệp XML hợp lệ

**Kết quả:** Hoá đơn được lưu kèm dòng hàng và tệp gốc; trạng thái đối soát (Khớp/Lệch/Chưa đối soát) được xác định

!!! warning "Lưu ý"

    - Tệp lỗi đọc không làm dừng cả lô — hệ thống báo số tệp lỗi
    - Hoá đơn trùng (ký hiệu + số + MST người bán) bị từ chối
    - Phiếu đã có hoá đơn gốc khác: hệ thống yêu cầu xác nhận thay thế

**Xem cách làm chi tiết:** [Tải hoá đơn điện tử của nhà cung cấp lên hệ thống](../27-doi-soat-hoa-don/tai-len-hoa-don-xml.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 11. Duyệt hoá đơn và gửi kế toán { #buoc-11 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên đối soát (mua hàng)</span>

**Mục đích:** Bộ phận đối soát duyệt hoá đơn đã khớp, gom thành bảng kê gửi kế toán

**Cần có trước:** Hoá đơn kết quả Khớp, trạng thái chưa xử lý hoặc Kiểm tra lại; phiếu do đơn vị người dùng nhận hàng; có quyền duyệt

**Kết quả:** Bảng kê ở trạng thái Chờ kế toán; công nợ chưa ghi cho tới khi kế toán duyệt

!!! warning "Lưu ý"

    - Duyệt nhầm: bấm Huỷ duyệt khi còn ở trạng thái Duyệt → hoá đơn về Kiểm tra lại
    - Hoá đơn không có PO: ở thẻ Hoá đơn chưa gắn PO dùng Duyệt ngoại lệ (gắn phiếu nhập lẻ hoặc không có phiếu nhập)
    - Hoá đơn điều chỉnh chưa rõ dấu: phải chọn tính chất (Tăng/Giảm/Không đổi) trước khi duyệt

**Xem cách làm chi tiết:** [Duyệt hoá đơn và gửi kế toán](../27-doi-soat-hoa-don/duyet-va-gui-ke-toan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 12. Kế toán duyệt bảng kê và xác nhận thanh toán { #buoc-12 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán</span>

**Mục đích:** Kế toán duyệt hoặc trả lại hoá đơn trong bảng kê, ghi nợ nhà cung cấp, xác nhận thanh toán

**Cần có trước:** Có bảng kê Chờ kế toán; người dùng có quyền kế toán duyệt công nợ NCC

**Kết quả:** Công nợ nhà cung cấp được ghi (Chốt) và thanh toán theo bảng kê

!!! warning "Lưu ý"

    - Trả lại: hoá đơn về Kiểm tra lại ở màn đối soát
    - Bảng kê chỉ chuyển Đã xử lý xong khi mọi hoá đơn đã duyệt hoặc trả lại
    - Thẻ Bảng kê theo NCC: chỉ xem nợ tổng, số tiền duyệt thanh toán, nợ tồn

**Xem cách làm chi tiết:** [Xác nhận thanh toán theo bảng kê](../27-doi-soat-hoa-don/bang-ke-thanh-toan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 13. Thanh toán công nợ nhà cung cấp { #buoc-13 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên kế toán công nợ</span>

**Mục đích:** Lập phiếu thanh toán nợ, ghi chứng từ thanh toán vào sổ, lập phiếu chi và phân bổ tiền về từng phiếu nhập

**Cần có trước:** NCC còn số dư nợ; đơn vị đã thiết lập quỹ tiền và phương thức thanh toán; người thao tác đang mở ca

**Kết quả:** Sổ công nợ có chứng từ thanh toán, phiếu chi được lập, số dư còn nợ giảm đúng

!!! warning "Lưu ý"

    - Chặn thanh toán cho phiếu nhập chưa hạch toán công nợ
    - Chặn thanh toán nếu NCC còn hàng ký gửi chưa đối soát

**Xem cách làm chi tiết:** [Thanh toán nợ cho nhà cung cấp](../12-3-cong-no-nha-cung-cap/thanh-toan-no-ncc.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-07">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
