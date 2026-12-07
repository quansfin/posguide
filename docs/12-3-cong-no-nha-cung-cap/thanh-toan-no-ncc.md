---
title: "Thanh toán nợ cho nhà cung cấp"
description: "Công nợ nhà cung cấp – Thanh toán nợ cho nhà cung cấp"
---

# Thanh toán nợ cho nhà cung cấp

<span class="doc-code">Hướng dẫn 12.3.4 · Công nợ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đơn vị chi tiền trả nhà cung cấp và bạn cần ghi nhận khoản chi đó vào sổ công nợ. |
| **Trước khi bắt đầu** | Bạn cần quyền cập nhật công nợ. Chuẩn bị sẵn: số tiền chi, phương thức chi, tài khoản chi nếu chuyển khoản, và ảnh chứng từ nếu có. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1RabVaEanvEFzSq0cChGYt_dCzKwuy1v0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1RabVaEanvEFzSq0cChGYt_dCzKwuy1v0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở màn hình lịch sử công nợ của nhà cung cấp bằng nút **Chi tiết**, rồi bấm **Thanh toán** ở cuối màn hình.

    ![Nút Thanh toán ở cuối màn hình lịch sử công nợ được khoanh](img/hd_15_nut_thanh_toan.png){ loading=lazy }

2. Màn hình **Thanh toán nợ nhà cung cấp** mở ra. Điền các trường theo bảng dưới đây.

    ![Màn hình Thanh toán nợ nhà cung cấp](img/hd_16_man_hinh_thanh_toan.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Thời gian** | Có | Ngày giờ ghi nhận khoản chi. Hệ thống điền sẵn thời điểm hiện tại và khoá ô này. |
    | **Chế độ thanh toán nợ** | Có | Chọn **Thanh toán nợ cũ nhất**, **Thanh toán nợ mới nhất** hoặc **Thanh toán nợ trong khoảng thời gian**. Mặc định là nợ cũ nhất. |
    | **Khoảng thời gian** | Có điều kiện | Chỉ hiện khi chọn chế độ theo khoảng thời gian. Chọn ngày bắt đầu và kết thúc để lọc ra các phiếu cần trả. |
    | **Nợ hiện tại** | — | Hệ thống tự điền, chỉ để đọc. |
    | **Số tiền thanh toán** | Có | Gõ số tiền chi. Phải lớn hơn 0 và không vượt quá số còn nợ. |
    | **Phương thức thanh toán** | Có | Chọn **Tiền mặt** hoặc **Chuyển khoản**. Mặc định là tiền mặt. |
    | **Chi tiền từ tài khoản** | Có điều kiện | Chỉ hiện và bắt buộc khi chọn **Chuyển khoản**. Chọn tài khoản ngân hàng đứng ra chi. |
    | **Ghi chú** | Không | Gõ diễn giải khoản chi. |
    | **Hình ảnh chứng từ đính kèm** | Không | Bấm **Thêm ảnh** để tải lên ảnh uỷ nhiệm chi hoặc biên nhận. Tối đa 20 ảnh, mỗi ảnh không quá 800Kb. |

    *Bảng: Các trường của màn hình Thanh toán nợ nhà cung cấp*{ .tbl-cap }

3. Chọn **Chế độ thanh toán nợ**. Chọn **Thanh toán nợ trong khoảng thời gian** thì màn hình hiện thêm bảng **Thông tin các phiếu được thanh toán nợ**.

    ![Nhóm nút Chế độ thanh toán nợ được khoanh](img/hd_17_che_do_thanh_toan.png){ loading=lazy }

4. Với chế độ theo khoảng thời gian, tích chọn từng phiếu cần trả trong bảng và điều chỉnh số tiền phân bổ cho từng phiếu.

    ![Bảng Thông tin các phiếu được thanh toán nợ với các ô tích chọn](img/hd_18_bang_phieu_thanh_toan.png){ loading=lazy }

5. Nhập **Số tiền thanh toán**, chọn **Phương thức thanh toán**, và chọn **Chi tiền từ tài khoản** nếu chuyển khoản.

    ![Ô Số tiền thanh toán và ô Phương thức thanh toán được khoanh](img/hd_19_so_tien_va_phuong_thuc.png){ loading=lazy }

6. Bấm **Xác nhận** ở cuối màn hình.

    ![Nút Xác nhận ở cuối màn hình thanh toán được khoanh](img/hd_20_xac_nhan_thanh_toan.png){ loading=lazy }

## Kết quả

Hệ thống báo thêm thành công, số **Tổng còn nợ** giảm đi đúng số tiền vừa chi, và khoản chi xuất hiện ở thẻ **Lịch sử thanh toán**.

!!! warning "Lưu ý"

    Ba chế độ thanh toán quyết định tiền được trừ vào phiếu nào. **Nợ cũ nhất** và **nợ mới nhất** để hệ thống tự phân bổ; **trong khoảng thời gian** để bạn tự chọn từng phiếu. Chọn sai chế độ thì tổng số dư vẫn đúng nhưng đối chiếu từng phiếu với nhà cung cấp sẽ lệch.


!!! warning "Lưu ý"

    Với chế độ theo khoảng thời gian, tổng số tiền phân bổ cho các phiếu đã chọn **không được vượt quá** số tiền thanh toán đã nhập.


!!! warning "Lưu ý"

    Chọn **Chuyển khoản** mà bỏ trống **Chi tiền từ tài khoản** thì hệ thống không lưu được phiếu. Đây là chỗ hay quên vì ô này chỉ xuất hiện sau khi bạn đổi phương thức.


!!! warning "Lưu ý"

    Hệ thống chỉ cho chi tiền cho **phiếu nhập đã hạch toán công nợ**. Nếu trong số phiếu được gạch nợ có phiếu chưa hạch toán, phiếu thanh toán **không được ghi nhận gì cả** và hệ thống báo *Chỉ được thanh toán phiếu nhập đã hạch toán công nợ*. Nhờ kế toán hạch toán phiếu nhập đó trước rồi thanh toán lại.


!!! warning "Lưu ý"

    Nhà cung cấp còn **hàng ký gửi chưa đối soát** thì không chi tiền được — hệ thống báo *Nhà cung cấp còn hàng ký gửi chưa đối soát, chưa được chi tiền*. Phải chốt biên bản đối soát hàng ký gửi trước. Đây là chỗ hay tưởng lỗi hệ thống vì số dư nợ vẫn hiện bình thường.


!!! tip "Mẹo"

    Đính kèm ảnh uỷ nhiệm chi ngay lúc lập phiếu. Sau này đối chiếu với nhà cung cấp thì mở đúng phiếu là thấy chứng từ, không phải đi tìm trong hồ sơ giấy.



---

<p class="kw">Từ khóa tìm kiếm: thanh toán nợ ncc, trả tiền nhà cung cấp, chi tiền ncc, chuyển khoản ncc, chế độ thanh toán</p>
