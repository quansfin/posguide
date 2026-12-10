---
title: Tổng quan hệ thống
---

# Tổng quan hệ thống POS

<span class="doc-code">Bài 1 · Đọc trước khi học các quy trình</span>

## 1. Hệ thống POS là gì?

POS là hệ thống quản lý **bán hàng và vận hành chuỗi điểm bán** của Bưu điện Việt Nam (quy mô khoảng 11.000 điểm bán tại 34 tỉnh).
Mọi việc – từ khai báo sản phẩm, mua hàng, nhập kho, bán tại quầy, thu tiền, đến nộp tiền về tỉnh, về Tổng công ty và báo cáo –
đều làm trên **một hệ thống chung**, dữ liệu tự chuyển giữa các bước.

Người dùng làm việc trên hai phần:

| Phần | Ai dùng | Dùng để làm gì |
|---|---|---|
| **Màn hình bán hàng** | Thu ngân, giao dịch viên, nhân viên điểm bán | Mở ca, bán hàng, thu tiền, in biên lai, xuất hoá đơn, đổi trả, chốt ca |
| **Trang quản trị** (trên trình duyệt web) | Tổng công ty, Bưu điện tỉnh, Bưu điện xã, quản lý điểm bán | Thiết lập tổ chức, sản phẩm, giá, khuyến mại, mua hàng, kho, tiền – công nợ, kế toán, báo cáo |

## 2. Bốn cấp tổ chức

```mermaid
flowchart TD
  TCT["<b>Cấp 1 · Tổng công ty</b><br/>Dữ liệu gốc · cấu hình · hạn mức duyệt<br/>giao chỉ tiêu · quyết toán nội bộ"]:::tct
  T["<b>Cấp 2 · Bưu điện tỉnh</b><br/>Kho tỉnh · gộp đề xuất · sản phẩm tự doanh<br/>xác nhận tiền · nộp tiền lên Tổng công ty"]:::tinh
  X["<b>Cấp 3 · Bưu điện xã</b><br/>Duyệt phiếu cấp xã · bảng giá cấp xã<br/>theo dõi điểm bán thuộc xã"]:::tinh
  D["<b>Cấp 4 · Điểm bán</b><br/>Mở ca · bán hàng · thu tiền<br/>nhập/kiểm kho · đề xuất đặt hàng · chốt ca"]:::pos
  TCT --> T --> X --> D
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
```

- Cấp trên **xem được** dữ liệu của các cấp dưới mình; tỉnh này **không xem được** tỉnh khác.
- Mỗi điểm bán là **một kho riêng**; hàng đi giữa các kho phải có phiếu.
- Mỗi người dùng được gán **vai trò** tại một đơn vị; vai trò quyết định menu và nút bấm người đó nhìn thấy.

## 3. Ai làm gì trên hệ thống

| Cấp | Người dùng tiêu biểu | Việc chính |
|---|---|---|
| **Tổng công ty** | Lãnh đạo, các ban nghiệp vụ, kế toán, quản trị hệ thống | Dựng cây tổ chức, phân quyền; sản phẩm dùng chung, nhà cung cấp, hợp đồng; cấu hình hệ thống; giao chỉ tiêu; phê duyệt quyết toán công nợ nội bộ; theo dõi báo cáo toàn mạng |
| **Bưu điện tỉnh / xã** | Quản lý kinh doanh, mua hàng, kho, đối soát, kế toán, thủ quỹ, lãnh đạo đơn vị | Mở điểm bán, khai báo nhân viên; bảng giá, khuyến mại trong phạm vi; duyệt và gộp đề xuất, đặt hàng, nhập – chuyển hàng; xác nhận tiền thực thu, nộp tiền lên Tổng công ty; kế toán, báo cáo tỉnh |
| **Điểm bán** | Quản lý điểm bán, thu ngân / giao dịch viên, nhân viên kho | Mở ca, bán hàng, thu tiền, đổi trả; nộp tiền, chốt ngày; nhận hàng, kiểm kho; đề xuất đặt hàng, trả hàng nhà cung cấp |

## 4. Bức tranh toàn cảnh: hàng – tiền – dữ liệu

Toàn bộ nghiệp vụ được gói trong **13 quy trình xuyên suốt (E2E)**. Sơ đồ dưới cho thấy quy trình nào đi trước, quy trình nào nhận kết quả của quy trình nào.

```mermaid
flowchart TB
  P1["01 · Thiết lập mạng lưới,<br/>nhân sự, quầy bán"]:::tct
  P2["02 · Sản phẩm, giá,<br/>khuyến mại xuống quầy"]:::tct
  P7["07 · Đặt hàng NCC →<br/>nhập kho → thanh toán"]:::tinh
  P8["08 · Kho: nhập, chuyển,<br/>kiểm kho, chốt tồn"]:::tinh
  P9["09 · Trả hàng<br/>nhà cung cấp"]:::tinh
  P10["10 · Hàng ký gửi"]:::tinh
  P11["11 · Giao hàng –<br/>vận chuyển"]:::tinh
  P3["03 · Một ca bán hàng<br/>tại quầy"]:::pos
  P4["04 · Đổi trả hàng"]:::pos
  P5["05 · Bán chịu, thu hồi<br/>công nợ khách hàng"]:::pos
  P6["06 · Tiền bán hàng:<br/>điểm bán → tỉnh → TCT"]:::pos
  P12["12 · Hoá đơn điện tử,<br/>kế toán, đồng bộ CAS"]:::tct
  P13["13 · Chỉ tiêu và<br/>báo cáo điều hành"]:::tct
  P1 --> P2 --> P3
  P1 --> P7 --> P8 --> P3
  P8 --> P9
  P10 --> P8
  P7 --> P11
  P3 --> P4
  P3 --> P5
  P3 -- "tiền" --> P6
  P3 -- "hoá đơn, chứng từ" --> P12
  P6 --> P12
  P12 --> P13
  P3 -- "doanh thu" --> P13
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
```

<div class="lane-legend"><span class="lane-chip lane-tct">Chủ yếu Tổng công ty / kế toán</span><span class="lane-chip lane-ct">Chủ yếu cấp trên (tỉnh/xã)</span><span class="lane-chip lane-pos">Chủ yếu điểm bán</span></div>

| Dòng chảy | Đi qua các quy trình |
|---|---|
| **Hàng hoá** | [Sản phẩm – giá – khuyến mại](quy-trinh-02.md) → [Đặt hàng nhà cung cấp](quy-trinh-07.md) → [Nhập, chuyển kho](quy-trinh-08.md) → [Bán tại quầy](quy-trinh-03.md) → [Đổi trả](quy-trinh-04.md) / [Trả hàng NCC](quy-trinh-09.md) |
| **Tiền** | [Thu tiền tại quầy](quy-trinh-03.md) → [Nộp tiền điểm bán → tỉnh → Tổng công ty](quy-trinh-06.md) ; [Công nợ khách hàng](quy-trinh-05.md) ; [Thanh toán nhà cung cấp](quy-trinh-07.md) |
| **Chứng từ, số liệu** | Hoá đơn, phiếu thu, phiếu kho → [Kế toán, đồng bộ CAS](quy-trinh-12.md) → [Báo cáo điều hành](quy-trinh-13.md) |

## 5. Một lần bấm "Xác nhận thanh toán" ở quầy

Đây là thao tác quan trọng nhất của hệ thống. Khi thu ngân bấm **Xác nhận thanh toán**, hệ thống tự làm cùng lúc:

```mermaid
flowchart LR
  A["Thu ngân bấm<br/><b>Xác nhận thanh toán</b>"]:::pos --> B["Kiểm tra tồn kho<br/>lần cuối"]:::sys
  B --> C["Trừ tồn kho<br/>của điểm bán"]:::sys
  B --> D["Sinh phiếu thu<br/>vào sổ quỹ quầy"]:::sys
  B --> E["Phát hành hoá đơn<br/>điện tử (nếu chọn)"]:::sys
  B --> F["Tích điểm khách hàng<br/>thân thiết"]:::sys
  B --> G["Ghi công nợ khách<br/>nếu trả chưa đủ"]:::sys
  C & D & E & F & G --> H["Cộng vào số liệu ca<br/>→ báo cáo"]:::all
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef sys fill:#F1F1F1,stroke:#888,color:#333
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
```

Vì vậy: không đủ hàng thì hệ thống **chặn** thanh toán; phiếu thu sinh tự động **không sửa, không xoá** được; mọi số liệu ca, ngày, tháng đều lấy từ các đơn đã thanh toán.

## 6. Sáu quy tắc chung cần nhớ

| # | Quy tắc | Nghĩa là |
|:-:|---|---|
| 1 | Dữ liệu gốc tập trung | Sản phẩm dùng chung do Tổng công ty tạo; tỉnh chỉ tạo **sản phẩm tự doanh** của tỉnh |
| 2 | Người lập khác người duyệt | Bảng giá, khuyến mại, đề xuất mua hàng, điều chỉnh công nợ, hợp đồng phải có người khác duyệt |
| 3 | Không xoá cứng | Điểm bán thì **tạm ngừng**, nhân viên thì **khoá tài khoản**, chứng từ sai thì lập chứng từ điều chỉnh |
| 4 | Mọi thay đổi đều được lưu vết | Ai sửa, lúc nào, giá trị cũ – mới: xem ở [Lịch sử thao tác người dùng](../33-lich-su-thao-tac-nguoi-dung/index.md) |
| 5 | Mỗi điểm bán một kho | Chuyển hàng giữa các kho phải có phiếu chuyển và xác nhận nhận hàng |
| 6 | Đã chốt là khoá | Ca đã chốt không sửa; kỳ kho đã chốt không ghi thêm phiếu |

## 7. Bản đồ chức năng

Các chức năng của hệ thống xếp theo 8 mảng; bấm vào tên nhóm để xem các thao tác chi tiết:

| Mảng | Gồm các nhóm chức năng |
|---|---|
| :material-cash-register: **Bán hàng tại điểm bán** | [Ca làm việc của nhân viên](../03b-ca-lam-viec-nhan-vien/index.md) · [Quản lý quầy thu ngân](../17-quan-ly-quay-thu-ngan/index.md) · [Bán hàng tại quầy](../18-1-ban-hang-tai-quay/index.md) · [Khách hàng và ưu đãi trên đơn](../18-2-khach-hang-va-uu-dai/index.md) · [Thanh toán và biên lai](../18-3-thanh-toan-va-bien-lai/index.md) · [Quản lý đơn hàng](../18-4-quan-ly-don-hang/index.md) · [Đổi trả hàng](../18-5-doi-tra-hang/index.md) |
| :material-account-heart: **Khách hàng, giá và khuyến mại** | [Quản lý khách hàng](../19-quan-ly-khach-hang/index.md) · [Khách hàng thân thiết](../20-khach-hang-than-thiet/index.md) · [Khuyến mại](../11-khuyen-mai/index.md) · [Bảng giá bán sản phẩm](../10-bang-gia-ban-san-pham/index.md) |
| :material-warehouse: **Sản phẩm và kho hàng** | [Quản lý sản phẩm](../08-quan-ly-san-pham/index.md) · [Sản phẩm sản xuất](../09-san-pham-san-xuat/index.md) · [Cảnh báo tồn kho](../04-1-canh-bao-ton-kho/index.md) · [Tồn kho đầu kỳ](../04-2-ton-kho-dau-ky/index.md) · [Nhập, xuất và chuyển kho](../04-3-nhap-xuat-chuyen-kho/index.md) · [Kiểm kho](../04-4-kiem-kho/index.md) · [Quản lý tồn kho](../04-5-quan-ly-ton-kho/index.md) · [Quản lý vận chuyển](../15-quan-ly-van-chuyen/index.md) |
| :material-truck-delivery: **Mua hàng và nhà cung cấp** | [Hồ sơ nhà cung cấp](../12-1-ho-so-nha-cung-cap/index.md) · [Sản phẩm và bảng giá nhà cung cấp](../12-2-san-pham-va-bang-gia-ncc/index.md) · [Công nợ nhà cung cấp](../12-3-cong-no-nha-cung-cap/index.md) · [Hợp đồng và khuyến mại nhà cung cấp](../12-4-hop-dong-va-khuyen-mai-ncc/index.md) · [Phiếu đề xuất và phê duyệt](../13-1-phieu-de-xuat-va-phe-duyet/index.md) · [Gộp, tách và điều phối đề xuất](../13-2-gop-tach-va-dieu-phoi/index.md) · [Đặt hàng và nhập hàng](../13-3-dat-hang-va-nhap-hang/index.md) · [Lập và duyệt phiếu xuất trả](../14-1-lap-va-duyet-phieu-xuat-tra/index.md) · [Gom, tách và xử lý hàng trả](../14-2-gom-tach-va-xu-ly-hang-tra/index.md) · [Hóa đơn hàng trả lại](../14-3-hoa-don-hang-tra-lai/index.md) · [Hàng ký gửi](../16-hang-ky-gui/index.md) |
| :material-calculator-variant: **Tiền, công nợ, hóa đơn và kế toán** | [Công nợ điểm bán – tỉnh](../23-cong-no-diem-ban-tinh/index.md) · [Công nợ nhân viên](../24-cong-no-nhan-vien/index.md) · [Công nợ tỉnh – Tổng công ty](../25-cong-no-tinh-va-tct/index.md) · [Công nợ khách hàng](../34-cong-no-khach-hang/index.md) · [Phiếu thu](../26-phieu-thu/index.md) · [Hóa đơn điện tử](../06-hoa-don-dien-tu/index.md) · [Đối soát hóa đơn](../27-doi-soat-hoa-don/index.md) · [Kế toán](../28-ke-toan/index.md) · [Đồng bộ chứng từ sang CAS](../37-dong-bo-cas/index.md) |
| :material-chart-box: **Báo cáo** | [Báo cáo kinh doanh ngày](../36-bao-cao-kinh-doanh-ngay/index.md) · [Báo cáo](../29-bao-cao/index.md) · [Báo cáo chương trình khuyến mại](../30-bao-cao-ctkm/index.md) |
| :material-sitemap: **Tổ chức, nhân sự và phân quyền** | [Mô hình tổ chức](../32-mo-hinh-to-chuc/index.md) · [Tách, gộp đơn vị](../35-tach-gop-don-vi/index.md) · [Quản lý điểm bán](../01-quan-ly-diem-ban/index.md) · [Quản lý nhân viên](../02-quan-ly-nhan-vien/index.md) · [Quản lý ca và lịch làm việc](../03a-quan-ly-ca-lich-lam-viec/index.md) · [Quản lý phân quyền](../31-quan-ly-phan-quyen/index.md) · [Lịch sử thao tác người dùng](../33-lich-su-thao-tac-nguoi-dung/index.md) |
| :material-cog: **Cấu hình hệ thống** | [Cấu hình chung](../07-1-cau-hinh-chung/index.md) · [Cấu hình kho](../07-2-cau-hinh-kho/index.md) · [Cấu hình đơn hàng và thanh toán](../07-3-don-hang-va-thanh-toan/index.md) · [Cấu hình vận hành](../07-4-van-hanh/index.md) |

## 8. Thuật ngữ

| Từ | Nghĩa đơn giản |
|---|---|
| Trang quản trị | Phần làm việc trên trình duyệt web dành cho quản lý các cấp |
| Màn hình bán hàng | Phần dùng tại quầy để bán và thu tiền |
| Hub | Đơn vị kho trung chuyển (cấp Tổng công ty hoặc tỉnh), không bán lẻ tại quầy |
| Sản phẩm tự doanh | Mặt hàng do tỉnh tự khai báo, chỉ bán trong tỉnh |
| Vai trò | Gói chức năng gán cho một người tại một đơn vị |
| Ca / Quầy | Ca là khoảng thời gian làm việc; quầy là nơi thu tiền, mỗi quầy có quỹ tiền mặt riêng |
| Tạm chốt / Chốt ca | Hai bước cuối ca: đếm tiền, xem chênh lệch → khoá số liệu ca |
| Phiếu đề xuất | Yêu cầu mua hàng của điểm bán, phải được cấp trên duyệt theo hạn mức |
| Đơn đặt hàng | Đơn gửi nhà cung cấp sau khi đề xuất được duyệt |
| Đối soát hoá đơn | So hoá đơn của nhà cung cấp với đơn đặt hàng và phiếu nhập kho |
| Định mức tồn tối thiểu / tối đa | Mức tồn để hệ thống cảnh báo sắp hết hoặc tồn quá nhiều |
| CAS | Phần mềm kế toán; chứng từ bán hàng được tự động gửi sang |

[Tiếp theo: Lộ trình học theo vai trò :material-arrow-right:](lo-trinh.md){ .md-button .md-button--primary }
