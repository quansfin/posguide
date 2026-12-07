---
title: "Ghi nhận tiền khách trả cho các phiếu còn nợ"
description: "Công nợ nhân viên – Ghi nhận tiền khách trả cho các phiếu còn nợ"
---

# Ghi nhận tiền khách trả cho các phiếu còn nợ

<span class="doc-code">Hướng dẫn 24.4 · Công nợ nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi khách hàng mang tiền tới trả cho một hoặc nhiều đơn còn nợ do nhân viên này lập, và bạn cần ghi nhận số tiền đó vào hệ thống. |
| **Trước khi bắt đầu** | Bạn đăng nhập bằng vai trò **cấp điểm bán** và đang xem đúng điểm bán của mình — người dùng cấp xã, tỉnh, Tổng công ty chỉ xem, không thấy nút **Thanh toán**. Bạn đang đứng ở thẻ **Công nợ nhân viên** trong hồ sơ nhân viên (xem [Xem chi tiết công nợ theo đơn hàng của một nhân viên](../24-cong-no-nhan-vien/xem-chi-tiet-cong-no-theo-don-hang.md)). Chuẩn bị sẵn số tiền khách nộp, hình thức nộp và ảnh chứng từ nếu có. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

## Các bước thực hiện


1. Bấm **Thanh toán** ở cột **Hành động** trên dòng phiếu của khách hàng cần thu tiền.

    ![Nút Thanh toán trên dòng phiếu được khoanh](img/hd_16_nut_thanh_toan_khach.png){ loading=lazy }

    Màn hình **Thanh toán nợ khách hàng** mở ra, liệt kê toàn bộ phiếu còn nợ của đúng khách hàng trên dòng bạn vừa chọn.

    ![Màn hình Thanh toán nợ khách hàng](img/hd_17_man_hinh_thanh_toan_khach.png){ loading=lazy }

    Các trường của màn hình này:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Thời gian** | Có | Điền sẵn thời điểm hiện tại, sửa được nếu bạn ghi nhận muộn hơn lúc thực thu. |
    | **Cửa hàng** | Có | Điền sẵn điểm bán bạn đang xem, không cần đổi. |
    | **Khách hàng** | Có | Điền sẵn theo khách trên dòng bạn vừa bấm. |
    | **Nhân viên tạo phiếu** | Có | Chọn người lập phiếu thu này. |
    | **Nợ hiện tại** | Không | Chỉ đọc, hệ thống tự điền tổng số tiền khách còn nợ. |
    | **Số tiền thanh toán** | Không | Chỉ đọc, tự cộng theo số tiền bạn điền vào từng phiếu ở bảng bên dưới. |
    | **Phương thức thanh toán** | Không | Chọn hình thức khách nộp tiền. Mặc định là **Tiền mặt**. |
    | **Quỹ thu** | Không | Chọn quỹ nhận tiền. |
    | **Ghi chú** | Không | Ghi lý do hoặc thông tin thu tiền. |
    | **Hình ảnh chứng từ đính kèm** | Không | Tải ảnh chứng từ lên, mỗi ảnh không quá 800Kb. |

    *Bảng: Các trường của màn hình Thanh toán nợ khách hàng*{ .tbl-cap }

2. Chọn **Đơn hàng nợ cũ** hoặc **Đơn hàng nợ mới** ở ô phía trên bảng để quyết định thứ tự phiếu được ưu tiên gạch nợ.

    ![Ô chọn thứ tự phiếu nợ được khoanh](img/hd_18_thu_tu_phieu_no.png){ loading=lazy }

3. Tích chọn các phiếu cần thu tiền, rồi nhập số tiền vào cột **Thanh toán** của từng phiếu. Số tiền của mỗi phiếu không vượt được số ở cột **Còn nợ**.

    ![Ô nhập số tiền ở cột Thanh toán được khoanh](img/hd_19_so_tien_thanh_toan_khach.png){ loading=lazy }

4. Chọn **Phương thức thanh toán** và **Quỹ thu** ở phần **Thông tin phiếu**.

    ![Ô Phương thức thanh toán và ô Quỹ thu được khoanh](img/hd_20_phuong_thuc_va_quy.png){ loading=lazy }

5. Bấm **Lưu** ở góc trên bên phải để ghi nhận phiếu thu.

    ![Nút Lưu được khoanh](img/hd_21_nut_luu_khach.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thêm thành công**, đóng màn hình và tính lại số còn nợ của các phiếu vừa thu tiền. Phiếu được trả đủ chuyển sang trạng thái **Đã thanh toán**.

!!! warning "Lưu ý"

    Bấm **Lưu** khi chưa nhập số tiền nào thì hệ thống báo **Số tiền phải lớn hơn 0** và không ghi nhận gì. Hãy kiểm tra lại cột **Thanh toán** của các phiếu đã tích chọn.


!!! warning "Lưu ý"

    Màn hình chỉ liệt kê phiếu của **một khách hàng** — đúng khách trên dòng bạn đã bấm. Muốn thu tiền của khách khác thì phải đóng lại và bấm **Thanh toán** trên dòng của khách đó.


!!! warning "Lưu ý"

    Ảnh chứng từ phải là ảnh và không quá 800Kb. Ảnh chụp bằng điện thoại thường vượt mức này, hãy giảm dung lượng trước khi tải lên.


!!! tip "Mẹo"

    Việc thu tiền này ghi vào công nợ của **khách hàng**, không làm giảm khoản nhân viên nợ cửa hàng. Hai loại nợ này hoàn toàn tách biệt.



---

<p class="kw">Từ khóa tìm kiếm: thu tiền khách, khách trả nợ, thanh toán nợ khách hàng, gạch nợ đơn hàng</p>
