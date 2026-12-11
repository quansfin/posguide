---
title: "Chốt ca và xử lý lệch quỹ tiền mặt"
description: "Ca làm việc của nhân viên – Chốt ca và xử lý lệch quỹ tiền mặt"
---

# Chốt ca và xử lý lệch quỹ tiền mặt

<span class="doc-code">Hướng dẫn 03b.4 · Ca làm việc của nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Cuối ca, sau khi ngừng bán hàng. Chốt ca khoá số liệu của ca và đối soát tiền mặt trong két. |
| **Trước khi bắt đầu** | Ca phải đang mở. **Đếm sẵn tiền mặt cuối ca** theo số tờ từng mệnh giá. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1CRJqiGv0alktH_almdJqRRJF7Gofzkwu/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1CRJqiGv0alktH_almdJqRRJF7Gofzkwu/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Ca làm việc**, bấm **Chốt ca** trên thẻ ca đang mở.

    ![Nút Chốt ca trên thẻ ca](img/hd_08_nut_chot_ca.png){ loading=lazy }

2. Màn hình **Chốt ca đang mở** hiện thông tin ca và các ô nhập tiền mặt.

    ![Màn hình Chốt ca đang mở](img/hd_09_man_hinh_chot_ca.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Nhân viên**, **Ca làm việc**, **Quầy thu ngân**, **Thời gian mở**, **Tiền mở ca** | — | Hệ thống điền sẵn, chỉ để xem |
| **Số tờ theo từng mệnh giá** | Có | Chín ô từ 1.000đ đến 500.000đ. Nhập số tờ đếm được cuối ca. **Ẩn đi sau khi đã tạm chốt** |
| **Tổng tiền mặt thực tế** | — | Hệ thống tự cộng. Đây là số dùng để đối soát |
| **Tiền dự kiến** | — | Số hệ thống tính ra là phải có trong két. **Chỉ hiện sau khi tạm chốt** |
| **Tiền thực tế** | — | Số bạn đã khai. **Chỉ hiện sau khi tạm chốt** |
| **Chênh lệch** | — | Tiền thực tế trừ tiền dự kiến. Bằng 0 hiện màu xanh, khác 0 hiện màu đỏ. **Chỉ hiện sau khi tạm chốt** |
| **Xử lý chênh lệch** | — | Chỉ hiện khi có chênh lệch: *Chuyển quản lý điểm bán duyệt sau khi chốt ca* |
| **Ghi chú** / **Giải trình chênh lệch** | Có điều kiện | Trước khi tạm chốt là **Ghi chú**, không bắt buộc. Sau khi tạm chốt mà chênh lệch khác 0, hoặc hệ thống **chưa tính được** chênh lệch, thì đổi tên thành **Giải trình chênh lệch** và **bắt buộc nhập** |

*Bảng: Các trường của màn hình Chốt ca đang mở*{ .tbl-cap }

3. Nhập số tờ từng mệnh giá theo số tiền đếm được, rồi bấm **Tạm chốt**.

    Kho của điểm bán đang có sản phẩm **tồn âm** thì hộp **Kho đang có sản phẩm tồn âm** hiện ra trước, báo số sản phẩm bị âm. Bấm **Xem chi tiết** để mở danh sách sản phẩm hết hàng và lập phiếu nhập bù, hoặc **Tiếp tục Tạm chốt** để chốt ca trước, bù tồn sau.

    Tiếp đó hộp **Xác nhận tạm chốt** nhắc lại số tiền mặt trong két; bấm **Xác nhận**.

    ![Nút Tạm chốt](img/hd_10_nut_tam_chot.png){ loading=lazy }

4. Hệ thống tổng hợp số liệu và hiện **Tiền dự kiến**, **Tiền thực tế** và **Chênh lệch**. Đối chiếu ba số này.

    ![Kết quả đối soát sau khi tạm chốt](img/hd_11_ket_qua_doi_soat.png){ loading=lazy }

5. Chênh lệch khác 0 thì nhập **Giải trình chênh lệch**. Ô này bắt buộc, bỏ trống thì hệ thống báo *Vui lòng nhập lý do chênh lệch* và không chốt được.

    ![Ô Lý do chênh lệch](img/hd_12_ly_do_chenh_lech.png){ loading=lazy }

6. Bấm **Xác nhận chốt ca**.

    ![Nút Xác nhận chốt ca](img/hd_13_nut_xac_nhan_chot.png){ loading=lazy }

## Kết quả

Ca chuyển sang trạng thái đã chốt, số liệu bị khoá lại và hệ thống in phiếu chốt ca. Nút trên thẻ ca đổi thành **In chốt ca**.

!!! danger "Quan trọng"

    Chốt ca có **hai bước**, không phải một. **Tạm chốt** chỉ tính toán để bạn kiểm tra — ca **chưa** đóng. Phải bấm tiếp **Xác nhận chốt ca** thì ca mới thực sự kết. Bỏ dở giữa chừng thì thẻ ca hiện nhãn cam *Phiên đang tạm chốt*, và lần sau vào bạn sẽ thấy nút **Tiếp tục chốt**.


!!! warning "Lưu ý"

    Nội dung giải trình bạn nhập sẽ **thành phiếu chênh lệch gửi quản lý điểm bán duyệt**. Ca vẫn kết được ngay, không phải chờ duyệt — nhưng hãy ghi lý do thật và cụ thể, vì quản lý sẽ đọc.


!!! warning "Lưu ý"

    Sau khi tạm chốt, các ô nhập số tờ **bị ẩn đi**. Phát hiện đếm sai lúc đó thì không sửa được số tờ nữa — hãy đếm lại cho chắc **trước khi** bấm **Tạm chốt**.


!!! warning "Lưu ý"

    Ca có đơn bán offline chưa đồng bộ hết thì hệ thống có thể **chưa tính được chênh lệch**. Lúc đó ô **Giải trình chênh lệch** vẫn bắt buộc — ghi lý do số tiền thực tế khác dự kiến (nếu biết) để quản lý đối soát sau. Ca vẫn chốt được ngay; số liệu được tính lại ở màn **Báo cáo chốt ca** khi đơn về đủ.


!!! tip "Mẹo"

    Chênh lệch bằng 0 hiện màu xanh và giải trình không bắt buộc. Thấy màu đỏ là biết ngay có lệch, không cần đọc kỹ con số.


!!! tip "Mẹo"

    Tiền thực tế bạn khai **thấp hơn** tiền dự kiến thì phần chênh là tiền bạn giữ lại và **vẫn là công nợ của bạn**, không bị coi là thiếu két; khai **cao hơn** thì sinh phiếu thừa két chờ cửa hàng trưởng. Xem [Kết ca và bàn giao tiền cho ca sau](../23-cong-no-diem-ban-tinh/ket-ca.md) và [Lập phiếu nộp tiền của nhân viên](../23-cong-no-diem-ban-tinh/lap-phieu-nop.md).



---

<p class="kw">Từ khóa tìm kiếm: chốt ca, kết ca, đối soát tiền mặt, lệch quỹ, chênh lệch tiền, tạm chốt</p>
