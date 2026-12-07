---
title: "Quy trình 6. Tiền bán hàng: điểm bán → Bưu điện tỉnh → Tổng Công ty"
---

# Tiền bán hàng: điểm bán → Bưu điện tỉnh → Tổng Công ty

<span class="doc-code">Quy trình E2E 06 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Cuối ca chốt két, điểm bán nộp tiền về quỹ và bàn giao tiền mặt, chốt ngày; Bưu điện tỉnh xác nhận tiền thực thu, đối soát, lập lệnh nộp tiền lên Tổng Công ty; hai cấp đối soát và quyết toán công nợ nội bộ. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 12 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S1["<b>1</b> · Chốt ca"]:::pos
    S2["<b>2</b> · Duyệt chênh lệch két<br/>cuối ca"]:::pos
    S3["<b>3</b> · Nộp tiền bán hàng về<br/>quỹ điểm bán"]:::pos
    S4["<b>4</b> · Lập và bàn giao phiếu<br/>nộp tiền mặt"]:::pos
    S5["<b>5</b> · Chốt ngày và tra soát<br/>giao dịch tạm nộp"]:::pos
  end
  subgraph L_TINH["Bưu điện tỉnh"]
    S6["<b>6</b> · Xác nhận dòng tiền<br/>thực thu về Bưu điện<br/>tỉnh"]:::tinh
    S7["<b>7</b> · Cấp tài khoản định<br/>danh ảo và đối soát<br/>chuyển khoản"]:::tinh
    S8["<b>8</b> · Đối soát công nợ bán<br/>hàng theo phương thức<br/>thanh toán"]:::tinh
    S9["<b>9</b> · Lập và duyệt lệnh nộp<br/>tiền lên Tổng công ty"]:::tinh
    S11["<b>11</b> · Khai báo thanh toán nợ"]:::tinh
  end
  subgraph L_TCT["Tổng công ty"]
    S10["<b>10</b> · Đối soát và ký biên<br/>bản quyết toán nội bộ"]:::tct
    S12["<b>12</b> · Phê duyệt phiếu thanh<br/>toán"]:::tct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10 --> S11 --> S12
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span><span class="lane-chip lane-tinh">Bưu điện tỉnh</span><span class="lane-chip lane-tct">Tổng công ty</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Điểm bán | Chốt ca | Ca chuyển sang Đã chốt; báo cáo ca được tạo; phiếu chênh lệch (nếu có) |
| [2](#buoc-2) | Điểm bán | Duyệt chênh lệch két cuối ca | Phiếu có trạng thái duyệt cuối cùng; phiếu đã duyệt có bút toán và sổ quỹ khớp tiền đếm thực tế |
| [3](#buoc-3) | Điểm bán | Nộp tiền bán hàng về quỹ điểm bán | Tiền mặt đang giữ giảm, quỹ tiền mặt tăng tương ứng, phiếu nộp lưu lịch sử |
| [4](#buoc-4) | Điểm bán | Lập và bàn giao phiếu nộp tiền mặt | Phiếu chuyển sang trạng thái đã bàn giao với biên lai, niêm phong và bút toán; chứng từ nộp tiền nội bộ được cấp |
| [5](#buoc-5) | Điểm bán | Chốt ngày và tra soát giao dịch tạm nộp | Điểm bán có bản chốt ngày; giao dịch tạm nộp có kết quả tra soát |
| [6](#buoc-6) | Bưu điện tỉnh | Xác nhận dòng tiền thực thu về Bưu điện tỉnh | Chuyến đã xác nhận; phiếu chuyển sang trạng thái tỉnh đã nhận; khoản lệch ghi vào sổ nợ đơn vị vận chuyển |
| [7](#buoc-7) | Bưu điện tỉnh | Cấp tài khoản định danh ảo và đối soát chuyển khoản | Điểm bán có tài khoản định danh ảo; mỗi giao dịch chuyển khoản có kết quả đối chiếu |
| [8](#buoc-8) | Bưu điện tỉnh | Đối soát công nợ bán hàng theo phương thức thanh toán | Kỳ đối soát được ký đủ hai cấp, số liệu khoá; nợ cuối kỳ mang sang kỳ sau |
| [9](#buoc-9) | Bưu điện tỉnh | Lập và duyệt lệnh nộp tiền lên Tổng công ty | Lệnh ở trạng thái đã chuyển tiền, có bút toán treo dòng tiền tại hai đầu đơn vị |
| [10](#buoc-10) | Tổng công ty | Đối soát và ký biên bản quyết toán nội bộ | Kỳ quyết toán ở trạng thái đã cấn trừ, chốt sổ; công nợ được tất toán đối ứng |
| [11](#buoc-11) | Bưu điện tỉnh | Khai báo thanh toán nợ | Phiếu thanh toán ở trạng thái Chờ xác nhận; số còn nợ chưa thay đổi |
| [12](#buoc-12) | Tổng công ty | Phê duyệt phiếu thanh toán | Xác nhận: phiếu Đã xác nhận, số còn nợ giảm, lịch sử ghi thêm dòng. Từ chối: phiếu Từ chối, số liệu giữ nguyên |

## Chi tiết từng bước

### Bước 1. Chốt ca { #buoc-1 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên thu ngân</span>

**Mục đích:** Kết thúc ca làm việc đang mở, đối soát tiền mặt cuối ca và lập báo cáo

**Cần có trước:** Có ca đang mở của nhân viên tại quầy

**Kết quả:** Ca chuyển sang Đã chốt; báo cáo ca được tạo; phiếu chênh lệch (nếu có)

!!! warning "Lưu ý"

    - Kho có sản phẩm tồn âm → cảnh báo, cho phép tiếp tục
    - Ca lệch quỹ mà chưa nhập lý do → 'Vui lòng nhập lý do chênh lệch'
    - Phiếu chênh lệch không cản việc chốt ca

**Xem cách làm chi tiết:** [Chốt ca và xử lý lệch quỹ tiền mặt](../03b-ca-lam-viec-nhan-vien/chot-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Duyệt chênh lệch két cuối ca { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán</span>

**Mục đích:** Quản lý điểm bán xét duyệt giải trình chênh lệch thừa/thiếu quỹ của từng ca kết

**Cần có trước:** Ca đã kết với tiền kiểm đếm lệch tiền hệ thống; người dùng có quyền duyệt

**Kết quả:** Phiếu có trạng thái duyệt cuối cùng; phiếu đã duyệt có bút toán và sổ quỹ khớp tiền đếm thực tế

!!! warning "Lưu ý"

    - Phiếu do hệ thống tự lập khi kết ca lệch tiền, không chặn kết ca
    - Thiếu cấu hình tài khoản: phiếu vẫn được duyệt, bút toán vào hàng đợi lỗi, hiển thị cảnh báo đỏ

**Xem cách làm chi tiết:** [Duyệt chênh lệch két cuối ca](../23-cong-no-diem-ban-tinh/duyet-chenh-lech-ket.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Nộp tiền bán hàng về quỹ điểm bán { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Giao dịch viên, Nhân viên quản lý điểm bán</span>

**Mục đích:** Giao dịch viên nộp tiền mặt đang giữ về quỹ tiền mặt điểm bán để giảm trách nhiệm nộp tiền

**Cần có trước:** Giao dịch viên còn tiền mặt đang giữ

**Kết quả:** Tiền mặt đang giữ giảm, quỹ tiền mặt tăng tương ứng, phiếu nộp lưu lịch sử

!!! warning "Lưu ý"

    - Số tiền nộp không được vượt số đang giữ hoặc nhỏ hơn/bằng 0
    - Công nợ khách hàng hiển thị riêng, không cộng gộp với tiền mặt đang giữ

**Xem cách làm chi tiết:** [Xác nhận phiếu nộp tiền điểm bán tự ghi](../23-cong-no-diem-ban-tinh/xac-nhan-phieu-tu-ghi.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Lập và bàn giao phiếu nộp tiền mặt { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán</span>

**Mục đích:** Lập phiếu nộp tiền từ két điểm bán và bàn giao cho đơn vị vận chuyển để nộp lên Bưu điện tỉnh

**Cần có trước:** Điểm bán có quỹ tiền mặt gắn quầy và còn tiền chưa lập phiếu

**Kết quả:** Phiếu chuyển sang trạng thái đã bàn giao với biên lai, niêm phong và bút toán; chứng từ nộp tiền nội bộ được cấp

!!! warning "Lưu ý"

    - Tổng số thực giao phải khớp số trên biên lai đơn vị vận chuyển
    - Đơn vị vận chuyển không đến: bấm 'Báo không đến', tiền quay lại danh sách két cho lượt sau
    - Tiền giữ nguyên ngày làm việc gốc, không cộng dồn sang ngày hôm sau

**Xem cách làm chi tiết:** [Lập và bàn giao phiếu nộp tiền mặt](../23-cong-no-diem-ban-tinh/phieu-nop-tien-mat.md)

### Bước 5. Chốt ngày và tra soát giao dịch tạm nộp { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán, Kế toán Bưu điện tỉnh</span>

**Mục đích:** Chốt ngày làm việc điểm bán và xử lý các giao dịch thanh toán chưa nhận được xác nhận từ cổng thanh toán

**Cần có trước:** Không còn ca chưa kết và không còn giao dịch tạm nộp chờ tra soát

**Kết quả:** Điểm bán có bản chốt ngày; giao dịch tạm nộp có kết quả tra soát

!!! warning "Lưu ý"

    - Còn ca chưa kết hoặc giao dịch chờ tra soát: hệ thống chặn chốt ngày kèm lý do
    - Hệ thống tự xác nhận giao dịch tạm nộp khi đối soát chuyển khoản khớp đủ nguồn

**Xem cách làm chi tiết:** [Chốt ngày và tra soát giao dịch tạm nộp](../23-cong-no-diem-ban-tinh/chot-ngay.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Xác nhận dòng tiền thực thu về Bưu điện tỉnh { #buoc-6 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Bưu điện tỉnh, Thủ quỹ Bưu điện tỉnh</span>

**Mục đích:** Bưu điện tỉnh lập chuyến bàn giao, kiểm đếm từng túi tiền và xác nhận thực nhận; tất toán tiền đang chuyển

**Cần có trước:** Có phiếu nộp tiền ở trạng thái đã bàn giao

**Kết quả:** Chuyến đã xác nhận; phiếu chuyển sang trạng thái tỉnh đã nhận; khoản lệch ghi vào sổ nợ đơn vị vận chuyển

!!! warning "Lưu ý"

    - Mỗi kỳ chỉ có một chuyến còn hiệu lực; muốn lập lại phải huỷ chuyến cũ (kèm lý do)
    - Bỏ trống ô thực nhận là chưa đếm, không phải nhận 0 đồng
    - Thẻ Quét số dư tài khoản ảo chỉ để theo dõi tiền điện tử

**Xem cách làm chi tiết:** [Lập chuyến bàn giao và xác nhận thực nhận tiền mặt](../23-cong-no-diem-ban-tinh/tinh-nhan-tien.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Cấp tài khoản định danh ảo và đối soát chuyển khoản { #buoc-7 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Tổng công ty, Kế toán Bưu điện tỉnh</span>

**Mục đích:** Gắn tài khoản định danh ảo cho điểm bán; đối chiếu giao dịch quét mã trên 3 nguồn dữ liệu và kết luận khoản lệch

**Cần có trước:** Ngân hàng đã cấp số tài khoản cho điểm bán

**Kết quả:** Điểm bán có tài khoản định danh ảo; mỗi giao dịch chuyển khoản có kết quả đối chiếu

!!! warning "Lưu ý"

    - Mỗi điểm bán chỉ có một tài khoản còn hiệu lực; thu hồi trước khi cấp mới
    - Nguồn sao kê ngân hàng chưa sử dụng: hệ thống cảnh báo mới chỉ đối chiếu 2 nguồn
    - Giao dịch tạm nộp khớp đủ nguồn được tự xác nhận, không cần kế toán thao tác lại

**Xem cách làm chi tiết:** nhóm [Công nợ điểm bán – tỉnh](../23-cong-no-diem-ban-tinh/index.md)

### Bước 8. Đối soát công nợ bán hàng theo phương thức thanh toán { #buoc-8 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Bưu điện tỉnh, Lãnh đạo Bưu điện tỉnh, Quản lý điểm bán</span>

**Mục đích:** Bưu điện tỉnh đối chiếu doanh thu từng điểm bán theo nhóm phương thức thanh toán với số thực nhận, ký biên bản hai cấp

**Cần có trước:** Mọi điểm bán đã có nợ đầu kỳ đã ký; cùng pod với tỉnh

**Kết quả:** Kỳ đối soát được ký đủ hai cấp, số liệu khoá; nợ cuối kỳ mang sang kỳ sau

!!! warning "Lưu ý"

    - Còn giao dịch tạm nộp chưa tra soát trong kỳ: hệ thống chặn ký
    - Dựng lại số liệu chỉ được với kỳ chưa có chữ ký nào
    - Số Bưu điện tỉnh thực nhận do hệ thống tính từ chứng từ, không sửa tay

**Xem cách làm chi tiết:** [Đối soát công nợ bán hàng theo tháng](../23-cong-no-diem-ban-tinh/doi-soat-cong-no.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 9. Lập và duyệt lệnh nộp tiền lên Tổng công ty { #buoc-9 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Bưu điện tỉnh, Lãnh đạo Bưu điện tỉnh</span>

**Mục đích:** Chuyển tiền quyết toán từ Bưu điện tỉnh về Tổng công ty, trình duyệt và ghi nhận giao dịch ngân hàng

**Cần có trước:** Bưu điện tỉnh có số dư tiền gửi trên sổ cái

**Kết quả:** Lệnh ở trạng thái đã chuyển tiền, có bút toán treo dòng tiền tại hai đầu đơn vị

!!! warning "Lưu ý"

    - Số tiền không vượt số dư tiền gửi của tỉnh trên sổ cái
    - Tiền treo trên tài khoản trung gian, không cấn trừ trực tiếp vào công nợ tiền hàng

**Xem cách làm chi tiết:** nhóm [Công nợ tỉnh – Tổng công ty](../25-cong-no-tinh-va-tct/index.md)

### Bước 10. Đối soát và ký biên bản quyết toán nội bộ { #buoc-10 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Kế toán hai cấp, Lãnh đạo hai cấp</span>

**Mục đích:** So khớp năm cấu phần cuối kỳ giữa Bưu điện tỉnh và Tổng công ty, lập bút toán điều chỉnh, ký biên bản hai cấp để sinh bút toán cấn trừ

**Cần có trước:** Kỳ quyết toán đã được mở và tổng hợp số liệu

**Kết quả:** Kỳ quyết toán ở trạng thái đã cấn trừ, chốt sổ; công nợ được tất toán đối ứng

!!! warning "Lưu ý"

    - Chỉ ký biên bản khi chênh lệch bằng 0
    - Kỳ đã ký đủ hai cấp: không cho sửa số liệu hay lập thêm bút toán điều chỉnh
    - Mở kỳ chỉ có phía hệ thống, giao diện chưa có nút mở kỳ

**Xem cách làm chi tiết:** nhóm [Công nợ tỉnh – Tổng công ty](../25-cong-no-tinh-va-tct/index.md)

### Bước 11. Khai báo thanh toán nợ { #buoc-11 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Nhân viên kế toán Bưu điện tỉnh, Nhân viên kế toán Tổng công ty</span>

**Mục đích:** Lập phiếu thanh toán, phân bổ tiền vào từng phiếu nợ rồi gửi bên đối ứng xác nhận

**Cần có trước:** Cặp công nợ còn số dư nợ > 0; người dùng thuộc một trong hai đơn vị của cặp

**Kết quả:** Phiếu thanh toán ở trạng thái Chờ xác nhận; số còn nợ chưa thay đổi

!!! warning "Lưu ý"

    - Chưa chọn phiếu nợ → báo 'Vui lòng chọn ít nhất 1 invoice'
    - Số tiền phân bổ vượt phần còn nợ của phiếu → bị chặn
    - Tổng phân bổ phải bằng đúng số tiền phiếu

**Xem cách làm chi tiết:** [Khai báo phiếu thanh toán công nợ nội bộ](../25-cong-no-tinh-va-tct/khai-bao-thanh-toan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 12. Phê duyệt phiếu thanh toán { #buoc-12 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Nhân viên kế toán Tổng công ty, Nhân viên kế toán Bưu điện tỉnh (bên đối ứng)</span>

**Mục đích:** Bên đối ứng xác nhận để cấn trừ tiền, hoặc từ chối kèm lý do

**Cần có trước:** Phiếu đang ở trạng thái Chờ xác nhận; người duyệt là bên đối ứng, đơn vị trong phạm vi quản lý

**Kết quả:** Xác nhận: phiếu Đã xác nhận, số còn nợ giảm, lịch sử ghi thêm dòng. Từ chối: phiếu Từ chối, số liệu giữ nguyên

!!! warning "Lưu ý"

    - Từ chối bắt buộc nhập lý do; bỏ trống → 'Vui lòng nhập lý do'
    - Số tiền vượt số còn nợ tại thời điểm xác nhận → bị chặn
    - Phiếu đã xác nhận hoặc từ chối không quay lại được

**Xem cách làm chi tiết:** [Xác nhận hoặc từ chối phiếu thanh toán](../25-cong-no-tinh-va-tct/xac-nhan-thanh-toan.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-06">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
