---
title: "Quy trình 5. Tiền bán hàng: nhân viên → điểm bán → Bưu điện xã/tỉnh → Tổng Công ty"
---

# Tiền bán hàng: nhân viên → điểm bán → Bưu điện xã/tỉnh → Tổng Công ty

<span class="doc-code">Quy trình E2E 05 / 12</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Tiền mặt bán trong ca là công nợ của nhân viên trực ca: kết ca bàn giao cho ca sau theo số đếm nhận, nhân viên lập phiếu nộp tiền, Bưu điện xã/tỉnh xác nhận thì gạch nợ; điểm bán chốt ngày; Bưu điện tỉnh đối soát, lập lệnh nộp tiền lên Tổng Công ty; hai cấp đối soát và quyết toán công nợ nội bộ. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 17 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S2["<b>2</b> · Kết ca và bàn giao<br/>tiền cho ca sau"]:::pos
    S3["<b>3</b> · Nhận ca: đếm nhận tiền<br/>bàn giao"]:::pos
    S4["<b>4</b> · Phân bổ chênh lệch bàn<br/>giao ca"]:::pos
    S5["<b>5</b> · Xử lý phiếu chênh lệch<br/>két cuối ca"]:::pos
    S7["<b>7</b> · Lập phiếu nộp tiền của<br/>nhân viên"]:::pos
    S11["<b>11</b> · Chốt ngày và tra soát<br/>giao dịch tạm nộp"]:::pos
  end
  subgraph L_TINH["Bưu điện tỉnh"]
    S12["<b>12</b> · Cấp tài khoản định<br/>danh ảo và đối soát<br/>chuyển khoản"]:::tinh
    S13["<b>13</b> · Đối soát công nợ bán<br/>hàng theo phương thức<br/>thanh toán"]:::tinh
    S14["<b>14</b> · Lập và duyệt lệnh nộp<br/>tiền lên Tổng công ty"]:::tinh
    S16["<b>16</b> · Khai báo thanh toán nợ"]:::tinh
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S1["<b>1</b> · Cấu hình chính sách<br/>thu nộp"]:::ct
    S6["<b>6</b> · Theo dõi công nợ tiền<br/>mặt của nhân viên"]:::ct
    S8["<b>8</b> · Xác nhận hoặc từ chối<br/>phiếu nộp tiền của<br/>nhân viên"]:::ct
    S9["<b>9</b> · Báo cáo thu nộp theo<br/>nhân viên và cảnh báo<br/>nợ"]:::ct
    S10["<b>10</b> · Đối chiếu tiền mặt bán<br/>hàng với công nợ nhân<br/>viên"]:::ct
  end
  subgraph L_TCT["Tổng công ty"]
    S15["<b>15</b> · Đối soát và ký biên<br/>bản quyết toán nội bộ"]:::tct
    S17["<b>17</b> · Phê duyệt phiếu thanh<br/>toán"]:::tct
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10 --> S11 --> S12 --> S13 --> S14 --> S15 --> S16 --> S17
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span><span class="lane-chip lane-tinh">Bưu điện tỉnh</span><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span><span class="lane-chip lane-tct">Tổng công ty</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Cấu hình chính sách thu nộp | Điểm bán trong phạm vi áp dụng chính sách mới |
| [2](#buoc-2) | Điểm bán | Kết ca và bàn giao tiền cho ca sau | Phiếu bàn giao chờ người nhận ca sau đếm nhận; tới lúc đó khoản tiền vẫn là nợ của người giao |
| [3](#buoc-3) | Điểm bán | Nhận ca: đếm nhận tiền bàn giao | Người giao giảm nợ, người nhận tăng nợ đúng bằng số đếm nhận; phần chênh lệch tạm ghi nợ người giao |
| [4](#buoc-4) | Điểm bán | Phân bổ chênh lệch bàn giao ca | Chênh lệch bàn giao được chia rõ cho từng người |
| [5](#buoc-5) | Điểm bán | Xử lý phiếu chênh lệch két cuối ca | Phiếu thừa két được xử lý; phần tiền nhân viên giữ lại được theo dõi trên công nợ nhân viên |
| [6](#buoc-6) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Theo dõi công nợ tiền mặt của nhân viên | Biết chính xác số tiền mặt từng nhân viên đang giữ và phải nộp |
| [7](#buoc-7) | Điểm bán | Lập phiếu nộp tiền của nhân viên | Phiếu nộp tiền ở trạng thái chờ xác nhận; nếu nộp từ két ca đang mở thì quỹ quầy giảm ngay. Công nợ chỉ giảm khi đơn vị nhận xác nhận (hoặc giảm ngay nếu chính sách đặt hậu kiểm) |
| [8](#buoc-8) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xác nhận hoặc từ chối phiếu nộp tiền của nhân viên | Phiếu có trạng thái Đã nhận hoặc Từ chối; công nợ nhân viên cập nhật tương ứng |
| [9](#buoc-9) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Báo cáo thu nộp theo nhân viên và cảnh báo nợ | Còn phải nộp của từng người bằng số dư nợ ở tab Công nợ nhân viên |
| [10](#buoc-10) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Đối chiếu tiền mặt bán hàng với công nợ nhân viên | Ngày bán bình thường có Nợ NV phát sinh bằng Tiền mặt, Chênh tiền mặt bằng 0 |
| [11](#buoc-11) | Điểm bán | Chốt ngày và tra soát giao dịch tạm nộp | Điểm bán có bản chốt ngày; giao dịch tạm nộp có kết quả tra soát |
| [12](#buoc-12) | Bưu điện tỉnh | Cấp tài khoản định danh ảo và đối soát chuyển khoản | Điểm bán có tài khoản định danh ảo; mỗi giao dịch chuyển khoản có kết quả đối chiếu |
| [13](#buoc-13) | Bưu điện tỉnh | Đối soát công nợ bán hàng theo phương thức thanh toán | Kỳ đối soát được ký đủ hai cấp, số liệu khoá; nợ cuối kỳ mang sang kỳ sau |
| [14](#buoc-14) | Bưu điện tỉnh | Lập và duyệt lệnh nộp tiền lên Tổng công ty | Lệnh ở trạng thái đã chuyển tiền, có bút toán treo dòng tiền tại hai đầu đơn vị |
| [15](#buoc-15) | Tổng công ty | Đối soát và ký biên bản quyết toán nội bộ | Kỳ quyết toán ở trạng thái đã cấn trừ, chốt sổ; công nợ được tất toán đối ứng |
| [16](#buoc-16) | Bưu điện tỉnh | Khai báo thanh toán nợ | Phiếu thanh toán ở trạng thái Chờ xác nhận; số còn nợ chưa thay đổi |
| [17](#buoc-17) | Tổng công ty | Phê duyệt phiếu thanh toán | Xác nhận: phiếu Đã xác nhận, số còn nợ giảm, lịch sử ghi thêm dòng. Từ chối: phiếu Từ chối, số liệu giữ nguyên |

## Chi tiết từng bước

### Bước 1. Cấu hình chính sách thu nộp { #buoc-1 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Tổng công ty, Bưu điện tỉnh, Bưu điện xã (mỗi đơn vị cấu hình cho phạm vi của mình)</span>

**Mục đích:** Đặt cách xác nhận phiếu nộp, số ngày quá hạn và hạn mức nợ cho các điểm bán

**Cần có trước:** Có quyền cấu hình chính sách thu nộp

**Kết quả:** Điểm bán trong phạm vi áp dụng chính sách mới

!!! warning "Lưu ý"

    - Cấp thấp hơn được ưu tiên: Xã trước Tỉnh, Tỉnh trước Tổng công ty
    - Chưa cấp nào cấu hình: phiếu nộp phải xác nhận và không có cảnh báo nợ
    - Mỗi đơn vị chỉ sửa, xoá dòng cấu hình của mình; xoá dòng xã thì điểm bán theo cấu hình tỉnh

**Xem cách làm chi tiết:** [Cấu hình chính sách thu nộp](../23-cong-no-diem-ban-tinh/chinh-sach.md)

### Bước 2. Kết ca và bàn giao tiền cho ca sau { #buoc-2 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng</span>

**Mục đích:** Nhân viên kết ca, khai số tiền mặt bàn giao lại trong két cho người nhận ca sau

**Cần có trước:** Nhân viên đang có ca mở

**Kết quả:** Phiếu bàn giao chờ người nhận ca sau đếm nhận; tới lúc đó khoản tiền vẫn là nợ của người giao

!!! warning "Lưu ý"

    - Khai thấp hơn sổ quỹ: phần chênh là tiền nhân viên giữ lại, vẫn là nợ của nhân viên (phiếu 'NV giữ lại — đã ghi nợ'), không bị coi là thiếu két
    - Khai cao hơn sổ quỹ: sinh phiếu Thừa két chờ cửa hàng trưởng xử lý
    - Kết ca làm tổng nợ điểm bán vượt hạn mức thì có thông báo ngay

**Xem cách làm chi tiết:** [Kết ca và bàn giao tiền cho ca sau](../23-cong-no-diem-ban-tinh/ket-ca.md) · [Chốt ca và xử lý lệch quỹ tiền mặt](../03b-ca-lam-viec-nhan-vien/chot-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Nhận ca: đếm nhận tiền bàn giao { #buoc-3 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng nhận ca</span>

**Mục đích:** Người nhận ca đếm tiền ca trước bàn giao; công nợ chuyển sang người nhận theo số đếm được

**Cần có trước:** Quầy có phiếu bàn giao của ca trước chờ nhận

**Kết quả:** Người giao giảm nợ, người nhận tăng nợ đúng bằng số đếm nhận; phần chênh lệch tạm ghi nợ người giao

!!! warning "Lưu ý"

    - Đếm nhận khác số khai giao thì chênh lệch chờ cửa hàng trưởng phân bổ
    - Đếm kỹ trước khi xác nhận: từ lúc này bạn chịu trách nhiệm số tiền đã nhận

**Xem cách làm chi tiết:** [Nhận ca: đếm nhận tiền bàn giao](../23-cong-no-diem-ban-tinh/nhan-ca.md)

### Bước 4. Phân bổ chênh lệch bàn giao ca { #buoc-4 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Cửa hàng trưởng</span>

**Mục đích:** Cửa hàng trưởng quyết định người giao và người nhận mỗi bên chịu bao nhiêu phần chênh lệch khi bàn giao ca

**Cần có trước:** Có dòng chênh lệch bàn giao ở trạng thái Chờ phân bổ

**Kết quả:** Chênh lệch bàn giao được chia rõ cho từng người

!!! warning "Lưu ý"

    - Mỗi phần nhập từ 0 đến đúng số chênh lệch
    - Phân bổ lại được: hộp phân bổ hiện số lần trước, lưu xong công nợ theo phân bổ mới, không cộng dồn
    - Nhân viên không có quyền duyệt thì không thấy nút Phân bổ

**Xem cách làm chi tiết:** [Phân bổ chênh lệch bàn giao ca](../23-cong-no-diem-ban-tinh/phan-bo.md)

### Bước 5. Xử lý phiếu chênh lệch két cuối ca { #buoc-5 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Cửa hàng trưởng (quản lý điểm bán)</span>

**Mục đích:** Cửa hàng trưởng xem và xử lý phiếu chênh lệch khi nhân viên kết ca khai số tiền bàn giao khác sổ quỹ quầy

**Cần có trước:** Có ca đã kết với số tiền bàn giao khác sổ quỹ quầy; người dùng có quyền duyệt

**Kết quả:** Phiếu thừa két được xử lý; phần tiền nhân viên giữ lại được theo dõi trên công nợ nhân viên

!!! warning "Lưu ý"

    - Khai bàn giao thấp hơn sổ quỹ không phải thiếu két: phần còn lại là tiền nhân viên giữ, vẫn là nợ của nhân viên
    - Khai đúng bằng sổ quỹ thì không sinh phiếu chênh lệch nào

**Xem cách làm chi tiết:** [Xử lý phiếu chênh lệch két cuối ca](../23-cong-no-diem-ban-tinh/chenh-lech-ket.md)

### Bước 6. Theo dõi công nợ tiền mặt của nhân viên { #buoc-6 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cửa hàng trưởng, nhân viên bán hàng; Bưu điện xã, tỉnh, Tổng công ty xem trong phạm vi quản lý</span>

**Mục đích:** Xem mỗi nhân viên đang nợ bao nhiêu tiền mặt bán hàng, nợ quá hạn và lịch sử phát sinh

**Cần có trước:** Có quyền xem công nợ nhân viên

**Kết quả:** Biết chính xác số tiền mặt từng nhân viên đang giữ và phải nộp

!!! warning "Lưu ý"

    - Chỉ tiền mặt mới vào công nợ; bán chuyển khoản, thẻ không làm tăng nợ
    - Hoàn tiền mặt khi trả hàng làm giảm nợ; đơn bán ngoại tuyến đồng bộ sau vẫn ghi vào đúng ca
    - Tổng nợ của điểm bán bằng tổng nợ các nhân viên của điểm bán đó

**Xem cách làm chi tiết:** [Theo dõi công nợ tiền mặt của nhân viên](../23-cong-no-diem-ban-tinh/theo-doi.md)

### Bước 7. Lập phiếu nộp tiền của nhân viên { #buoc-7 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên bán hàng (nộp của mình), cửa hàng trưởng (nộp hộ nhân viên)</span>

**Mục đích:** Nhân viên nộp tiền mặt bán hàng đang giữ (trong két ca đang mở hoặc giữ ngoài két) để giảm công nợ của mình

**Cần có trước:** Nhân viên còn dư nợ; người dùng có quyền lập phiếu nộp tiền

**Kết quả:** Phiếu nộp tiền ở trạng thái chờ xác nhận; nếu nộp từ két ca đang mở thì quỹ quầy giảm ngay. Công nợ chỉ giảm khi đơn vị nhận xác nhận (hoặc giảm ngay nếu chính sách đặt hậu kiểm)

!!! warning "Lưu ý"

    - Số tiền phải lớn hơn 0 và không vượt Số được nộp tối đa (dư nợ trừ phiếu đang chờ xác nhận)
    - Bắt buộc có ảnh bằng chứng với cả ba hình thức
    - Nộp giữa ca không làm thiếu két khi kết ca

**Xem cách làm chi tiết:** [Lập phiếu nộp tiền của nhân viên](../23-cong-no-diem-ban-tinh/lap-phieu-nop.md)

### Bước 8. Xác nhận hoặc từ chối phiếu nộp tiền của nhân viên { #buoc-8 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Trưởng Bưu điện xã (phiếu gửi về xã); Kế toán / lãnh đạo Bưu điện tỉnh (phiếu gửi về tỉnh)</span>

**Mục đích:** Đơn vị nhận tiền kiểm tra phiếu nộp của nhân viên; xác nhận thì công nợ của nhân viên được gạch

**Cần có trước:** Có phiếu nộp tiền gửi về đơn vị mình

**Kết quả:** Phiếu có trạng thái Đã nhận hoặc Từ chối; công nợ nhân viên cập nhật tương ứng

!!! warning "Lưu ý"

    - Mỗi đơn vị chỉ thấy phiếu gửi về mình (xã thấy phiếu gửi xã, tỉnh thấy phiếu gửi tỉnh)
    - Số thực nhận khác số trên phiếu: từ chối để nhân viên lập lại phiếu đúng số
    - Từ chối phiếu nộp từ két: tiền không quay lại quỹ quầy, nhân viên vẫn nợ khoản đó

**Xem cách làm chi tiết:** [Xác nhận hoặc từ chối phiếu nộp tiền của nhân viên](../23-cong-no-diem-ban-tinh/xac-nhan-phieu-nop.md)

### Bước 9. Báo cáo thu nộp theo nhân viên và cảnh báo nợ { #buoc-9 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Cửa hàng trưởng; Bưu điện xã, tỉnh, Tổng công ty</span>

**Mục đích:** Theo dõi theo ngày mỗi nhân viên phải nộp bao nhiêu, đã nộp bao nhiêu, còn phải nộp bao nhiêu

**Cần có trước:** Có quyền xem báo cáo

**Kết quả:** Còn phải nộp của từng người bằng số dư nợ ở tab Công nợ nhân viên

!!! warning "Lưu ý"

    - Còn phải nộp = Nợ đầu kỳ + Phải nộp + Nhận bàn giao + Khác − Đã nộp
    - Phiếu nộp đang chờ xác nhận chưa tính vào Đã nộp
    - Cấp quỹ, chi quỹ và phân bổ chênh lệch bàn giao nằm ở cột Khác

**Xem cách làm chi tiết:** [Báo cáo thu nộp theo nhân viên và cảnh báo nợ](../23-cong-no-diem-ban-tinh/bao-cao-thu-nop.md)

### Bước 10. Đối chiếu tiền mặt bán hàng với công nợ nhân viên { #buoc-10 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Kế toán Bưu điện tỉnh, Tổng công ty</span>

**Mục đích:** Kiểm tra tiền mặt theo hoá đơn khớp với tiền mặt đã ghi vào công nợ nhân viên

**Cần có trước:** Đơn vị có bán tiền mặt

**Kết quả:** Ngày bán bình thường có Nợ NV phát sinh bằng Tiền mặt, Chênh tiền mặt bằng 0

!!! warning "Lưu ý"

    - Hai cột chỉ tính các ngày trước hôm nay; đơn bán hôm nay được đối chiếu vào sáng hôm sau
    - Cấp quỹ, chi quỹ, phiếu nộp từ két và trả hàng hoàn tiền mặt không làm lệch
    - Số cấp trên bằng tổng các cấp dưới

**Xem cách làm chi tiết:** [Đối chiếu tiền mặt bán hàng với công nợ nhân viên](../23-cong-no-diem-ban-tinh/doi-chieu-tien-mat.md)

### Bước 11. Chốt ngày và tra soát giao dịch tạm nộp { #buoc-11 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán, Kế toán Bưu điện tỉnh</span>

**Mục đích:** Chốt ngày làm việc điểm bán và xử lý các giao dịch thanh toán chưa nhận được xác nhận từ cổng thanh toán

**Cần có trước:** Không còn ca chưa kết và không còn giao dịch tạm nộp chờ tra soát

**Kết quả:** Điểm bán có bản chốt ngày; giao dịch tạm nộp có kết quả tra soát

!!! warning "Lưu ý"

    - Còn ca chưa kết hoặc giao dịch chờ tra soát: hệ thống chặn chốt ngày kèm lý do
    - Hệ thống tự xác nhận giao dịch tạm nộp khi đối soát chuyển khoản khớp đủ nguồn

**Xem cách làm chi tiết:** [Chốt ngày và tra soát giao dịch tạm nộp](../23-cong-no-diem-ban-tinh/chot-ngay.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 12. Cấp tài khoản định danh ảo và đối soát chuyển khoản { #buoc-12 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Tổng công ty, Kế toán Bưu điện tỉnh</span>

**Mục đích:** Gắn tài khoản định danh ảo cho điểm bán; đối chiếu giao dịch quét mã trên 3 nguồn dữ liệu và kết luận khoản lệch

**Cần có trước:** Ngân hàng đã cấp số tài khoản cho điểm bán

**Kết quả:** Điểm bán có tài khoản định danh ảo; mỗi giao dịch chuyển khoản có kết quả đối chiếu

!!! warning "Lưu ý"

    - Mỗi điểm bán chỉ có một tài khoản còn hiệu lực; thu hồi trước khi cấp mới
    - Nguồn sao kê ngân hàng chưa sử dụng: hệ thống cảnh báo mới chỉ đối chiếu 2 nguồn
    - Giao dịch tạm nộp khớp đủ nguồn được tự xác nhận, không cần kế toán thao tác lại

**Xem cách làm chi tiết:** nhóm [Công nợ điểm bán – tỉnh](../23-cong-no-diem-ban-tinh/index.md)

### Bước 13. Đối soát công nợ bán hàng theo phương thức thanh toán { #buoc-13 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Bưu điện tỉnh, Lãnh đạo Bưu điện tỉnh, Quản lý điểm bán</span>

**Mục đích:** Bưu điện tỉnh đối chiếu doanh thu từng điểm bán theo nhóm phương thức thanh toán với số thực nhận, ký biên bản hai cấp

**Cần có trước:** Mọi điểm bán đã có nợ đầu kỳ đã ký; cùng pod với tỉnh

**Kết quả:** Kỳ đối soát được ký đủ hai cấp, số liệu khoá; nợ cuối kỳ mang sang kỳ sau

!!! warning "Lưu ý"

    - Còn giao dịch tạm nộp chưa tra soát trong kỳ: hệ thống chặn ký
    - Dựng lại số liệu chỉ được với kỳ chưa có chữ ký nào
    - Số Bưu điện tỉnh thực nhận do hệ thống tính từ chứng từ, không sửa tay

**Xem cách làm chi tiết:** [Đối soát công nợ bán hàng theo tháng](../23-cong-no-diem-ban-tinh/doi-soat-cong-no.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 14. Lập và duyệt lệnh nộp tiền lên Tổng công ty { #buoc-14 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Kế toán Bưu điện tỉnh, Lãnh đạo Bưu điện tỉnh</span>

**Mục đích:** Chuyển tiền quyết toán từ Bưu điện tỉnh về Tổng công ty, trình duyệt và ghi nhận giao dịch ngân hàng

**Cần có trước:** Bưu điện tỉnh có số dư tiền gửi trên sổ cái

**Kết quả:** Lệnh ở trạng thái đã chuyển tiền, có bút toán treo dòng tiền tại hai đầu đơn vị

!!! warning "Lưu ý"

    - Số tiền không vượt số dư tiền gửi của tỉnh trên sổ cái
    - Tiền treo trên tài khoản trung gian, không cấn trừ trực tiếp vào công nợ tiền hàng

**Xem cách làm chi tiết:** [Theo dõi tổng quan công nợ nộp tiền](../23-cong-no-diem-ban-tinh/tong-quan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 15. Đối soát và ký biên bản quyết toán nội bộ { #buoc-15 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Kế toán hai cấp, Lãnh đạo hai cấp</span>

**Mục đích:** So khớp năm cấu phần cuối kỳ giữa Bưu điện tỉnh và Tổng công ty, lập bút toán điều chỉnh, ký biên bản hai cấp để sinh bút toán cấn trừ

**Cần có trước:** Kỳ quyết toán đã được mở và tổng hợp số liệu

**Kết quả:** Kỳ quyết toán ở trạng thái đã cấn trừ, chốt sổ; công nợ được tất toán đối ứng

!!! warning "Lưu ý"

    - Chỉ ký biên bản khi chênh lệch bằng 0
    - Kỳ đã ký đủ hai cấp: không cho sửa số liệu hay lập thêm bút toán điều chỉnh
    - Mở kỳ chỉ có phía hệ thống, giao diện chưa có nút mở kỳ

**Xem cách làm chi tiết:** nhóm [Công nợ điểm bán – tỉnh](../23-cong-no-diem-ban-tinh/index.md)

### Bước 16. Khai báo thanh toán nợ { #buoc-16 }

<span class="lane-chip lane-tinh">Bưu điện tỉnh</span> <span class="who">Nhân viên kế toán Bưu điện tỉnh, Nhân viên kế toán Tổng công ty</span>

**Mục đích:** Lập phiếu thanh toán, phân bổ tiền vào từng phiếu nợ rồi gửi bên đối ứng xác nhận

**Cần có trước:** Cặp công nợ còn số dư nợ > 0; người dùng thuộc một trong hai đơn vị của cặp

**Kết quả:** Phiếu thanh toán ở trạng thái Chờ xác nhận; số còn nợ chưa thay đổi

!!! warning "Lưu ý"

    - Chưa chọn phiếu nợ → báo 'Vui lòng chọn ít nhất 1 invoice'
    - Số tiền phân bổ vượt phần còn nợ của phiếu → bị chặn
    - Tổng phân bổ phải bằng đúng số tiền phiếu

**Xem cách làm chi tiết:** nhóm [Công nợ tỉnh – Tổng công ty](../25-cong-no-tinh-va-tct/index.md)

### Bước 17. Phê duyệt phiếu thanh toán { #buoc-17 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Nhân viên kế toán Tổng công ty, Nhân viên kế toán Bưu điện tỉnh (bên đối ứng)</span>

**Mục đích:** Bên đối ứng xác nhận để cấn trừ tiền, hoặc từ chối kèm lý do

**Cần có trước:** Phiếu đang ở trạng thái Chờ xác nhận; người duyệt là bên đối ứng, đơn vị trong phạm vi quản lý

**Kết quả:** Xác nhận: phiếu Đã xác nhận, số còn nợ giảm, lịch sử ghi thêm dòng. Từ chối: phiếu Từ chối, số liệu giữ nguyên

!!! warning "Lưu ý"

    - Từ chối bắt buộc nhập lý do; bỏ trống → 'Vui lòng nhập lý do'
    - Số tiền vượt số còn nợ tại thời điểm xác nhận → bị chặn
    - Phiếu đã xác nhận hoặc từ chối không quay lại được

**Xem cách làm chi tiết:** nhóm [Công nợ tỉnh – Tổng công ty](../25-cong-no-tinh-va-tct/index.md)


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-05">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
