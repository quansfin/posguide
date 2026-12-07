---
title: "Quy trình 1. Thiết lập mạng lưới, nhân sự và quầy bán"
---

# Thiết lập mạng lưới, nhân sự và quầy bán

<span class="doc-code">Quy trình E2E 01 / 13</span>

| Thông tin | Nội dung |
|---|---|
| **Mục tiêu** | Dựng đơn vị và điểm bán, khai báo nhân viên, gán vai trò để nhân viên đăng nhập được, tạo quầy thu ngân và ca làm việc – làm một lần khi mở điểm bán mới hoặc khi có thay đổi. |
| **Các cấp tham gia** | <span class="role-chip">Tổng công ty</span> <span class="role-chip">Bưu điện tỉnh/xã</span> <span class="role-chip">Điểm bán</span> |
| **Số bước** | 9 bước |

## Sơ đồ quy trình

Mỗi ô là một bước, đánh số theo thứ tự thực hiện; ô được xếp vào khung của **cấp thực hiện**. Đi theo mũi tên từ bước 1 đến bước cuối.

```mermaid
flowchart TB
  subgraph L_POS["Điểm bán"]
    S7["<b>7</b> · Quản lý quầy thu ngân<br/>(tạo / sửa / ngừng)"]:::pos
    S8["<b>8</b> · Quản lý ca làm việc"]:::pos
    S9["<b>9</b> · Quản lý lịch làm việc"]:::pos
  end
  subgraph L_CT["Cấp trên: Bưu điện tỉnh/xã, Tổng công ty"]
    S2["<b>2</b> · Thêm điểm bán"]:::ct
    S3["<b>3</b> · Khai báo nhân viên mới"]:::ct
    S4["<b>4</b> · Gắn nhân viên vào điểm<br/>bán"]:::ct
  end
  subgraph L_TCT["Tổng công ty"]
    S1["<b>1</b> · Thêm / sửa đơn vị tổ<br/>chức"]:::tct
    S5["<b>5</b> · Gán người dùng vào vai<br/>trò"]:::tct
  end
  subgraph L_ALL["Mọi cấp"]
    S6["<b>6</b> · Đăng nhập lần đầu và<br/>tự động khởi tạo hồ sơ"]:::all
  end
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9
  classDef pos fill:#FFF4D6,stroke:#E0A000,color:#002060
  classDef tinh fill:#E3F0FF,stroke:#005299,color:#002060
  classDef ct fill:#E3F0FF,stroke:#005299,color:#002060
  classDef tct fill:#DCE3F5,stroke:#002060,color:#002060
  classDef all fill:#EAF6EC,stroke:#2E7D32,color:#1B4D1F
  classDef sys fill:#F1F1F1,stroke:#888,color:#333,stroke-dasharray:4 3
```

<div class="lane-legend"><span class="lane-chip lane-pos">Điểm bán</span><span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span><span class="lane-chip lane-tct">Tổng công ty</span><span class="lane-chip lane-all">Mọi cấp</span></div>

## Tóm tắt các bước

| Bước | Ai làm | Việc cần làm | Kết quả |
|:-:|---|---|---|
| [1](#buoc-1) | Tổng công ty | Thêm / sửa đơn vị tổ chức | Đơn vị tổ chức được tạo mới hoặc cập nhật với đường dẫn cây tương ứng |
| [2](#buoc-2) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Thêm điểm bán | Điểm bán mới được tạo và xuất hiện trong danh sách; đơn vị tương ứng được tạo trong cây tổ chức |
| [3](#buoc-3) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Khai báo nhân viên mới | Hồ sơ nhân viên mới trạng thái Đang làm, tài khoản đăng nhập được tạo, phân công đơn vị ghi nhận |
| [4](#buoc-4) | Cấp trên: Bưu điện tỉnh/xã, Tổng công ty | Gắn nhân viên vào điểm bán | Danh sách nhân viên của điểm bán được cập nhật |
| [5](#buoc-5) | Tổng công ty | Gán người dùng vào vai trò | Danh sách người dùng giữ vai trò được cập nhật; quyền nhân viên được làm mới |
| [6](#buoc-6) | Mọi cấp | Đăng nhập lần đầu và tự động khởi tạo hồ sơ | Người dùng có phiên đăng nhập hợp lệ; lần đầu tự tạo hồ sơ nhân viên |
| [7](#buoc-7) | Điểm bán | Quản lý quầy thu ngân (tạo / sửa / ngừng) | Danh mục quầy được cập nhật; quỹ tiền mặt theo trạng thái quầy |
| [8](#buoc-8) | Điểm bán | Quản lý ca làm việc | Ca mới xuất hiện trong danh sách ca với trạng thái Hoạt động |
| [9](#buoc-9) | Điểm bán | Quản lý lịch làm việc | Lịch làm việc được tạo/hủy, trạng thái chấm công được ghi nhận |

## Chi tiết từng bước

### Bước 1. Thêm / sửa đơn vị tổ chức { #buoc-1 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Quản trị viên chuỗi</span>

**Mục đích:** Tạo mới hoặc cập nhật một đơn vị trong cây tổ chức của chuỗi

**Cần có trước:** Đã đăng nhập, có quyền quản trị cây tổ chức

**Kết quả:** Đơn vị tổ chức được tạo mới hoặc cập nhật với đường dẫn cây tương ứng

!!! warning "Lưu ý"

    - Mã đơn vị không sửa được ở chế độ cập nhật
    - Loại đơn vị ở trạng thái chỉ đọc, hệ thống tự suy từ đơn vị cha
    - Mã số thuế chỉ lưu cho Bưu điện tỉnh; TCT bắt buộc nhập nhưng không lưu riêng

**Xem cách làm chi tiết:** [Thêm và cập nhật đơn vị tổ chức](../32-mo-hinh-to-chuc/them-va-cap-nhat-don-vi.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 2. Thêm điểm bán { #buoc-2 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Tạo mới một điểm bán hoặc hub trong chuỗi

**Cần có trước:** Đã đăng nhập và có quyền tạo điểm bán

**Kết quả:** Điểm bán mới được tạo và xuất hiện trong danh sách; đơn vị tương ứng được tạo trong cây tổ chức

!!! warning "Lưu ý"

    - Mã trùng trong chuỗi → báo lỗi dừng
    - Phân loại không phù hợp cấp → báo lỗi dừng
    - Mã vượt 6 chữ số → hỏi lại nhưng vẫn cho lưu

**Xem cách làm chi tiết:** [Thêm điểm bán hoặc hub mới](../01-quan-ly-diem-ban/them-diem-ban.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 3. Khai báo nhân viên mới { #buoc-3 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên, Quản trị viên</span>

**Mục đích:** Thêm nhân viên mới vào chuỗi, tạo tài khoản đăng nhập và phân công đơn vị

**Cần có trước:** Có quyền thêm nhân viên; cây đơn vị và danh mục vai trò đã sẵn sàng

**Kết quả:** Hồ sơ nhân viên mới trạng thái Đang làm, tài khoản đăng nhập được tạo, phân công đơn vị ghi nhận

!!! warning "Lưu ý"

    - Mã nhân viên trùng → báo 'Mã nhân viên đã tồn tại'
    - Tên đăng nhập tối thiểu 6 ký tự, chỉ gồm chữ, số, dấu chấm, gạch ngang, gạch dưới
    - Hai dòng phân công cùng đơn vị → từ chối lưu

**Xem cách làm chi tiết:** [Thêm nhân viên mới](../02-quan-ly-nhan-vien/them-nhan-vien.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 4. Gắn nhân viên vào điểm bán { #buoc-4 }

<span class="lane-chip lane-ct">Cấp trên: Bưu điện tỉnh/xã, Tổng công ty</span> <span class="who">Nhân viên quản lý cấp trên</span>

**Mục đích:** Phân công nhân viên kèm vai trò cho một điểm bán

**Cần có trước:** Đã đăng nhập, có quyền gắn nhân viên; điểm bán tồn tại và không phải hub

**Kết quả:** Danh sách nhân viên của điểm bán được cập nhật

!!! warning "Lưu ý"

    - Thiếu nhân viên/vai trò/trạng thái → báo lỗi tại dòng
    - Nhân viên trùng vai trò ở nhiều dòng → báo lỗi, không lưu
    - Chỉ một phần lưu được → hệ thống báo số đã gán và liệt kê từng nhân viên chưa gán kèm lý do

**Xem cách làm chi tiết:** [Gắn nhân viên và vai trò cho điểm bán](../01-quan-ly-diem-ban/gan-nhan-vien.md) :material-play-circle:{ .vid-ico title="Có video" } · [Cho nhân viên thôi việc tại điểm bán](../01-quan-ly-diem-ban/go-nhan-vien.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 5. Gán người dùng vào vai trò { #buoc-5 }

<span class="lane-chip lane-tct">Tổng công ty</span> <span class="who">Quản trị viên</span>

**Mục đích:** Chọn danh sách nhân viên được cấp một vai trò, gắn với đơn vị/chi nhánh và trạng thái làm việc

**Cần có trước:** Đã tồn tại vai trò, danh mục nhân viên và cây đơn vị; có quyền gán nhân viên

**Kết quả:** Danh sách người dùng giữ vai trò được cập nhật; quyền nhân viên được làm mới

!!! warning "Lưu ý"

    - Vai trò phạm vi Tổng công ty: đơn vị/chi nhánh cố định không cho đổi
    - Nhân viên trùng trong cùng đơn vị/chi nhánh sẽ bị chặn lưu
    - Dòng phân công đã lưu không cho xóa trực tiếp; chỉ dòng vừa thêm mới được gỡ

**Xem cách làm chi tiết:** [Gán nhân viên vào vai trò](../31-quan-ly-phan-quyen/gan-nhan-vien-vao-vai-tro.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 6. Đăng nhập lần đầu và tự động khởi tạo hồ sơ { #buoc-6 }

<span class="lane-chip lane-all">Mọi cấp</span> <span class="who">Nhân viên (mọi cấp)</span>

**Mục đích:** Xác thực qua cổng đăng nhập tập trung của Tổng công ty và tự động tạo hồ sơ nhân viên khi đăng nhập lần đầu

**Cần có trước:** Có tài khoản định danh dùng chung trên cổng đăng nhập tập trung; thông tin kết nối đã cấu hình

**Kết quả:** Người dùng có phiên đăng nhập hợp lệ; lần đầu tự tạo hồ sơ nhân viên

!!! warning "Lưu ý"

    - cổng đăng nhập tập trung lỗi hoặc chưa cấu hình → hệ thống chuyển sang kiểm tra tài khoản nội bộ, không gián đoạn
    - Tài khoản bị tạm khoá → từ chối dù cổng đăng nhập tập trung xác thực thành công
    - Đơn vị không kèm mã vai trò → gán vai trò mặc định là giao dịch viên

**Xem cách làm chi tiết:** [Theo dõi trạng thái đăng nhập của nhân viên](../02-quan-ly-nhan-vien/trang-thai-dang-nhap.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 7. Quản lý quầy thu ngân (tạo / sửa / ngừng) { #buoc-7 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán, Nhân viên quản lý cấp trên</span>

**Mục đích:** Khai báo mới, cập nhật, hoặc ngừng hoạt động quầy thu ngân của điểm bán

**Cần có trước:** Đã đăng nhập, có quyền quản lý quầy; cấp trên đã chọn điểm bán

**Kết quả:** Danh mục quầy được cập nhật; quỹ tiền mặt theo trạng thái quầy

!!! warning "Lưu ý"

    - Mã quầy trùng → 'Mã quầy thu ngân đã tồn tại'
    - Tên quầy trùng → 'Tên quầy thu ngân đã tồn tại'
    - Quầy còn ca chưa chốt → không ngừng được

**Xem cách làm chi tiết:** [Khai báo một quầy thu ngân mới](../17-quan-ly-quay-thu-ngan/tao-quay-thu-ngan.md) :material-play-circle:{ .vid-ico title="Có video" } · [Cập nhật tên quầy thu ngân](../17-quan-ly-quay-thu-ngan/cap-nhat-quay-thu-ngan.md) :material-play-circle:{ .vid-ico title="Có video" } · [Ngừng hoạt động và kích hoạt lại quầy thu ngân](../17-quan-ly-quay-thu-ngan/ngung-kich-hoat-lai-quay.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 8. Quản lý ca làm việc { #buoc-8 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán</span>

**Mục đích:** Khai báo, chỉnh sửa, ngừng hoạt động và xoá ca làm việc của điểm bán

**Cần có trước:** Đã đăng nhập, có quyền quản lý chấm công tại điểm bán

**Kết quả:** Ca mới xuất hiện trong danh sách ca với trạng thái Hoạt động

!!! warning "Lưu ý"

    - Không tạo được ca qua đêm (giờ kết thúc phải sau giờ bắt đầu)
    - Ca đã có phiên chốt sổ: không sửa được khung giờ, chỉ đổi tên hoặc ngừng hoạt động
    - Ca đã sử dụng không xoá được, chỉ chuyển sang ngừng hoạt động

**Xem cách làm chi tiết:** [Khai báo ca làm việc](../03a-quan-ly-ca-lich-lam-viec/khai-bao-ca.md) :material-play-circle:{ .vid-ico title="Có video" } · [Sửa, ngừng hoạt động và xoá ca làm việc](../03a-quan-ly-ca-lich-lam-viec/sua-xoa-ca.md) :material-play-circle:{ .vid-ico title="Có video" }

### Bước 9. Quản lý lịch làm việc { #buoc-9 }

<span class="lane-chip lane-pos">Điểm bán</span> <span class="who">Nhân viên quản lý điểm bán (xếp/hủy/chấm công hộ), Nhân viên trực ca (chấm công)</span>

**Mục đích:** Xếp lịch hàng loạt, hủy lịch, chấm công vào/ra theo lịch, chấm công hộ

**Cần có trước:** Đã đăng nhập; điểm bán có ít nhất một ca đang hoạt động

**Kết quả:** Lịch làm việc được tạo/hủy, trạng thái chấm công được ghi nhận

!!! warning "Lưu ý"

    - Không xếp nhân viên vào ca ngừng hoạt động — giao diện khoá chọn kèm nhãn
    - Hai ca tiếp giáp nhau (kết thúc = bắt đầu) không tính là trùng
    - Lịch trỏ ca đã ngừng hoạt động bị bỏ qua khi so trùng

**Xem cách làm chi tiết:** [Xếp lịch làm việc cho nhân viên](../03a-quan-ly-ca-lich-lam-viec/xep-lich.md) :material-play-circle:{ .vid-ico title="Có video" } · [Huỷ lịch làm việc đã xếp](../03a-quan-ly-ca-lich-lam-viec/huy-lich.md) :material-play-circle:{ .vid-ico title="Có video" } · [Chấm công đến và chấm công về](../03b-ca-lam-viec-nhan-vien/cham-cong.md) :material-play-circle:{ .vid-ico title="Có video" }


## Tự kiểm tra

<a class="md-button md-button--primary" href="../quiz/#qt-01">Làm quiz quy trình này (10 câu)</a> <a class="md-button" href="../slide/">Slide trình chiếu</a>
