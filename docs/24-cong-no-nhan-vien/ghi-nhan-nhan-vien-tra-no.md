---
title: "Gạch nợ khi nhân viên nộp tiền trả nợ cửa hàng"
description: "Công nợ nhân viên – Gạch nợ khi nhân viên nộp tiền trả nợ cửa hàng"
---

# Gạch nợ khi nhân viên nộp tiền trả nợ cửa hàng

<span class="doc-code">Hướng dẫn 24.7 · Công nợ nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhân viên đã nộp tiền trả khoản nợ với cửa hàng (trả đủ hoặc một phần) mà khoản nợ chưa được hệ thống tự gạch. Nhân viên trả nợ theo một trong hai cách: **chuyển khoản vào tài khoản của điểm bán**, hoặc **nộp tiền mặt cho nhân viên thu gom** — hai bên ký chứng từ và chứng từ được đưa lên POS. |
| **Trước khi bắt đầu** | Việc gạch nợ bằng tay do **kế toán Bưu điện xã** thực hiện. Bạn đang ở màn hình **Chi tiết công nợ nhân viên** (xem [Xem chi tiết công nợ nhân viên với cửa hàng](../24-cong-no-nhan-vien/xem-chi-tiet-cong-no-voi-cua-hang.md)) và nhân viên còn ít nhất một khoản nợ chưa trả hết. Có sẵn chứng từ nộp tiền: giao dịch chuyển khoản vào tài khoản điểm bán, hoặc chứng từ nộp tiền mặt có chữ ký của nhân viên thu gom đã đưa lên POS. |
| **Ai thực hiện** | [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/101ouNBnHXAXZKHG1oBacpAou5sD4_JeR/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/101ouNBnHXAXZKHG1oBacpAou5sD4_JeR/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm **Thanh toán** ở cuối màn hình **Chi tiết công nợ nhân viên**.

    ![Nút Thanh toán ở cuối màn hình chi tiết được khoanh](img/hd_30_nut_thanh_toan_cua_hang.png){ loading=lazy }

    Màn hình **Thanh toán công nợ nhân viên** mở ra, đã điền sẵn số tiền còn lại của từng khoản nợ và tổng tiền bằng toàn bộ số còn nợ.

    ![Màn hình Thanh toán công nợ nhân viên](img/hd_31_man_hinh_thanh_toan_nv.png){ loading=lazy }

    Các trường của màn hình này:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tổng số tiền thanh toán** | Có | Điền sẵn bằng tổng số còn nợ. Nhập lại nếu nhân viên chỉ trả một phần; hệ thống tự chia số này vào các khoản theo thứ tự cũ trước, mới sau. Không nhập vượt tổng còn nợ. |
    | **Phương thức thanh toán** | Có | Chọn **Chuyển khoản** nếu nhân viên chuyển vào tài khoản điểm bán, **Tiền mặt** nếu nhân viên nộp cho nhân viên thu gom. Mặc định là **Tiền mặt**. |
    | **Ghi chú** | Không | Ghi số, ngày của chứng từ nộp tiền (giao dịch chuyển khoản hoặc chứng từ thu gom) để hậu kiểm. |
    | **Số tiền trả** | Có điều kiện | Cột cuối của bảng khoản nợ, điền sẵn số còn lại của từng khoản. Sửa được từng dòng, không vượt quá số ở cột **Còn lại**. Ít nhất một dòng phải lớn hơn 0 mới ghi nhận được. |

    *Bảng: Các trường của màn hình Thanh toán công nợ nhân viên*{ .tbl-cap }

2. Nhập lại **Tổng số tiền thanh toán** đúng bằng số tiền nhân viên vừa nộp. Hệ thống tự chia số này vào các khoản, ưu tiên khoản ghi nợ sớm nhất.

    ![Ô Tổng số tiền thanh toán được khoanh](img/hd_32_tong_tien_thanh_toan.png){ loading=lazy }

3. Sửa **Số tiền trả** của từng khoản trong bảng nếu bạn muốn chỉ định cụ thể khoản nào được trả trước. Ô tổng tiền phía trên tự tính lại theo tổng các dòng.

    ![Ô nhập Số tiền trả của một khoản nợ được khoanh](img/hd_34_so_tien_tung_khoan.png){ loading=lazy }

4. Chọn **Phương thức thanh toán** đúng với cách nhân viên nộp tiền.

    ![Ô Phương thức thanh toán được khoanh](img/hd_33_phuong_thuc_thanh_toan.png){ loading=lazy }

5. Nhập **Ghi chú** rồi bấm **Thanh toán**.

    ![Ô Ghi chú và nút Thanh toán được khoanh](img/hd_35_ghi_chu_va_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thanh toán công nợ thành công**, đóng màn hình và cập nhật lại số liệu. Khoản được trả đủ chuyển sang **Đã thanh toán**, khoản trả chưa đủ chuyển sang **Thanh toán một phần**, và số **Còn lại** trong sổ công nợ của nhân viên giảm tương ứng.

!!! warning "Lưu ý"

    Khoản nhân viên nộp có thể được **hệ thống tự gạch nợ**, sau đó kế toán hậu kiểm. Trước khi gạch tay, xem cột **Còn lại** để chắc khoản nợ chưa được tự gạch, tránh gạch hai lần.


!!! warning "Lưu ý"

    Đây là thao tác **ghi nhận tiền đã thu thật**, không phải xoá nợ. Bấm **Thanh toán** rồi thì khoản nợ đã được giảm trong sổ; sửa lại phải nhờ bộ phận quản trị.


!!! warning "Lưu ý"

    Nếu bạn để mọi ô **Số tiền trả** bằng 0, hệ thống báo **Vui lòng nhập số tiền thanh toán** và không ghi gì. Nhập vượt số còn lại của một khoản thì ô nhập tự hạ về đúng số còn lại — hãy nhìn lại con số sau khi gõ.


!!! warning "Lưu ý"

    Nhập tổng tiền lớn hơn tổng còn nợ thì hệ thống tự hạ xuống bằng đúng tổng còn nợ rồi mới chia. Không thu dư được, và cũng không sinh ra khoản trả trước cho lần sau.


!!! tip "Mẹo"

    Nhân viên nộp một khoản chung cho nhiều lần thiếu hụt thì cứ nhập tổng tiền và để hệ thống tự phân bổ — thứ tự cũ trước, mới sau đúng với thông lệ đối chiếu công nợ. Chỉ sửa tay khi cần trả dứt điểm một khoản cụ thể.



---

<p class="kw">Từ khóa tìm kiếm: nhân viên trả nợ, gạch nợ nhân viên, nộp tiền trả nợ, tài khoản điểm bán, nhân viên thu gom, hậu kiểm</p>
