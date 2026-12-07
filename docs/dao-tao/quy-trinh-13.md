---
title: "Quy trình 13. Chỉ tiêu và báo cáo điều hành"
---

# Chỉ tiêu và báo cáo điều hành

<span class="doc-code">Quy trình E2E 13 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Tổng Công ty giao chỉ tiêu doanh thu, các cấp theo dõi kết quả hằng ngày qua báo cáo ngày, xếp hạng cửa hàng, báo cáo tuần, doanh thu, lãi lỗ. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 7 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S2["<b>2</b> · Quản lý chỉ tiêu doanh<br/>thu cửa hàng"]:::ct
    S7["<b>7</b> · Xem báo cáo lãi lỗ"]:::ct
  end
  subgraph L_TCT["Tổng công ty"]
    S1["<b>1</b> · Giao chỉ tiêu doanh<br/>thu đơn vị"]:::tct
  end
  subgraph L_ALL["Mọi cấp"]
    S3["<b>3</b> · Xem Báo cáo ngày và<br/>Dashboard"]:::all
    S4["<b>4</b> · Xem xếp hạng cửa hàng"]:::all
    S5["<b>5</b> · Xem báo cáo tuần"]:::all
    S6["<b>6</b> · Xem báo cáo doanh thu"]:::all
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span><span class="lane-chip lane-tct">Tổng công ty</span><span class="lane-chip lane-all">Mọi cấp</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Tổng công ty | Giao chỉ tiêu doanh thu đơn vị | KH đơn vị được lưu; phần chưa phân bổ hiện thành dòng 'KH chưa phân bổ' trong báo cáo |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Quản lý chỉ tiêu doanh thu cửa hàng | KH cửa hàng được lưu, dùng ở bản chốt kế tiếp |
| [3](#buoc-3) | Mọi cấp | Xem Báo cáo ngày và Dashboard | Báo cáo kinh doanh ngày hiển thị đúng theo phạm vi đơn vị người xem |
| [4](#buoc-4) | Mọi cấp | Xem xếp hạng cửa hàng | Bảng xếp hạng toàn chuỗi với điểm, nhóm và cảnh báo |
| [5](#buoc-5) | Mọi cấp | Xem báo cáo tuần | Báo cáo tuần với so sánh tuần trước và cùng tuần năm trước |
| [6](#buoc-6) | Mọi cấp | Xem báo cáo doanh thu | Số liệu doanh thu hiển thị đúng theo kỳ và phạm vi đã chọn |
| [7](#buoc-7) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Xem báo cáo lãi lỗ | Bảng kết quả kinh doanh hiển thị đầy đủ chỉ tiêu tài chính |

## Chi tiết từng bước

### Bước 1. Giao chỉ tiêu doanh thu đơn vị { #buoc-1 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Tổng công ty (giao/sửa/xoá); Bưu điện tỉnh (chỉ xem)</span>

**Mục đích:** Giao kế hoạch doanh thu tháng cho toàn chuỗi và từng tỉnh

**Cần có trước:** Có quyền quản lý chỉ tiêu; giao/sửa/xoá/nhập phải là Tổng công ty

**Kết quả:** KH đơn vị được lưu; phần chưa phân bổ hiện thành dòng 'KH chưa phân bổ' trong báo cáo

!!! warning "Lưu ý"

    - Không giao KH tỉnh thấp hơn tổng KH cửa hàng đã chia; không giao KH chuỗi thấp hơn phần đã chia
    - Chưa phân bổ âm (giao lố) tô đỏ
    - Cấp tỉnh chỉ xem KH của tỉnh mình; cấp xã/cửa hàng không có dòng

**Xem cách làm chi tiết:** [Giao chỉ tiêu doanh thu đơn vị](../36-bao-cao-kinh-doanh-ngay/kh-don-vi.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Quản lý chỉ tiêu doanh thu cửa hàng { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Tổng công ty, Bưu điện tỉnh (có quyền quản lý chỉ tiêu)</span>

**Mục đích:** Tra cứu, thêm, sửa, xoá, nhập Excel kế hoạch doanh thu tháng của từng cửa hàng

**Cần có trước:** Có quyền quản lý chỉ tiêu doanh thu

**Kết quả:** KH cửa hàng được lưu, dùng ở bản chốt kế tiếp

!!! warning "Lưu ý"

    - Cửa hàng phải thuộc phạm vi người dùng
    - Tổng KH cửa hàng không vượt KH giao tỉnh/toàn chuỗi
    - Nhập Excel tối đa 20.000 dòng; dòng lỗi trả về kèm số dòng, mã CH và lý do

**Xem cách làm chi tiết:** [Khai chỉ tiêu doanh thu cửa hàng](../36-bao-cao-kinh-doanh-ngay/chi-tieu-cua-hang.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Xem Báo cáo ngày và Dashboard { #buoc-3 }

<span class="lane-chip lane-all">Mọi cấp</span> <span class="who">Mọi cấp người dùng</span>

**Mục đích:** Xem bản chốt số liệu kinh doanh của một ngày qua thẻ Báo cáo ngày (tóm tắt, chỉ số, kết quả theo đơn vị) và thẻ Dashboard (biểu đồ, top/bottom)

**Cần có trước:** Đã đăng nhập, có quyền xem báo cáo kinh doanh ngày

**Kết quả:** Báo cáo kinh doanh ngày hiển thị đúng theo phạm vi đơn vị người xem

!!! warning "Lưu ý"

    - Ngày chưa có bản chốt: hiển thị thông báo, Tổng công ty được gợi ý bấm Tính lại
    - Bản chốt chưa đạt kiểm tra: hiện băng đỏ nêu tên mục chưa đạt
    - Không chọn được ngày hôm nay hoặc tương lai

**Xem cách làm chi tiết:** [Xem Báo cáo ngày và Dashboard](../36-bao-cao-kinh-doanh-ngay/xem-bao-cao-ngay.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Xem xếp hạng cửa hàng { #buoc-4 }

<span class="lane-chip lane-all">Mọi cấp</span> <span class="who">Mọi cấp người dùng</span>

**Mục đích:** Xem hạng, nhóm A/B/C, điểm tổng hợp và cảnh báo của cửa hàng trên toàn chuỗi

**Cần có trước:** Ngày báo cáo đã có bản chốt

**Kết quả:** Bảng xếp hạng toàn chuỗi với điểm, nhóm và cảnh báo

!!! warning "Lưu ý"

    - Chỉ số trống: không xếp, được 0 điểm phần đó
    - Cửa hàng không có KH: không bị gắn cảnh báo 'Dưới 80% target'

**Xem cách làm chi tiết:** [Xem tồn kho, xếp hạng cửa hàng, ngành hàng và xu hướng tháng](../36-bao-cao-kinh-doanh-ngay/ton-kho-xep-hang-nganh.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Xem báo cáo tuần { #buoc-5 }

<span class="lane-chip lane-all">Mọi cấp</span> <span class="who">Mọi cấp người dùng</span>

**Mục đích:** Xem doanh thu theo ngày trong tuần, chỉ số tuần, xếp hạng và doanh thu ngành tuần

**Cần có trước:** Ngày báo cáo là Chủ nhật và đã có bản chốt

**Kết quả:** Báo cáo tuần với so sánh tuần trước và cùng tuần năm trước

!!! warning "Lưu ý"

    - Ngày không phải Chủ nhật: hiển thị thông báo và nút chuyển sang Chủ nhật gần nhất
    - Chế độ Phẳng cho phép sắp xếp theo từng cột, dòng tổng luôn đứng đầu

**Xem cách làm chi tiết:** [Xem báo cáo tuần](../36-bao-cao-kinh-doanh-ngay/bao-cao-tuan.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Xem báo cáo doanh thu { #buoc-6 }

<span class="lane-chip lane-all">Mọi cấp</span> <span class="who">Nhân viên quản lý cấp trên, Nhân viên điểm bán</span>

**Mục đích:** Xem doanh thu, lợi nhuận theo kỳ (tháng/tuần/khoảng ngày), theo cấp tổ chức, ngành hàng và top sản phẩm

**Cần có trước:** Đã đăng nhập và có quyền xem báo cáo doanh thu

**Kết quả:** Số liệu doanh thu hiển thị đúng theo kỳ và phạm vi đã chọn

!!! warning "Lưu ý"

    - Đổi kỳ xem thì hệ thống thu gọn phân cấp về cấp gốc và bỏ ngành hàng đang chọn
    - Nút Tổng hợp lại chỉ có ở kỳ xem theo tháng
    - Xuất Excel có hai lựa chọn: xuất cấp đang xem hoặc xuất tất cả cấp

**Xem cách làm chi tiết:** [Xem báo cáo doanh thu theo kỳ, đơn vị và ngành hàng](../29-bao-cao/xem-bao-cao-doanh-thu.md) :material-play-circle:{ .vid-ico title="Có video" } · [Xuất dữ liệu báo cáo doanh thu ra Excel](../29-bao-cao/xuat-du-lieu-doanh-thu.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Xem báo cáo lãi lỗ { #buoc-7 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Xem kết quả kinh doanh theo tháng cho điểm bán hoặc toàn chuỗi

**Cần có trước:** Đã đăng nhập và có quyền xem báo cáo lãi lỗ

**Kết quả:** Bảng kết quả kinh doanh hiển thị đầy đủ chỉ tiêu tài chính

!!! warning "Lưu ý"

    - Không có chi phí hoạt động thì phần chi phí hiển thị bằng 0

**Xem cách làm chi tiết:** [Xem báo cáo lãi lỗ của điểm bán hoặc toàn chuỗi](../29-bao-cao/xem-bao-cao-lai-lo.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-13">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
