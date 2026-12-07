---
title: "Thu bằng nhiều phương thức trong một đơn"
description: "Thanh toán và biên lai – Thu bằng nhiều phương thức trong một đơn"
---

# Thu bằng nhiều phương thức trong một đơn

<span class="doc-code">Hướng dẫn 18.3.6 · Thanh toán và biên lai</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách trả một phần bằng tiền mặt, phần còn lại quẹt thẻ hoặc quét mã. Hoặc khách dùng điểm tích luỹ cho một phần và trả tiền phần còn lại. |
| **Trước khi bắt đầu** | Đã mở màn hình **Thanh toán** và chọn hình thức **Thanh toán hết**. Cần thu bằng thẻ hay quét mã thì điểm bán phải có tài khoản nhận tương ứng. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Dr6Q2PRboPYR0_zpqgbhq2NQuVumCWam/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Dr6Q2PRboPYR0_zpqgbhq2NQuVumCWam/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Chọn phương thức **Đa phương thức** ở cột trái màn hình **Thanh toán**.

    ![Phương thức Đa phương thức ở cột trái được khoanh](img/hd_16_phuong_thuc_da_pt.png){ loading=lazy }

2. Nhập số tiền cho từng phương thức trong khối **Thanh toán đa phương thức**. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tiền mặt** | Không | Phần tiền khách trả bằng tiền mặt |
    | **Thẻ/POS ngân hàng** | Không | Phần tiền khách quẹt thẻ qua máy POS |
    | **Số điểm sử dụng** | Không | Số điểm khách dùng, kèm dòng nhắc điểm khả dụng. Chỉ hiện khi đơn có khách hàng và chương trình đổi điểm đang chạy |
    | **Thanh toán bằng điểm** | Không | Số tiền quy đổi từ điểm, hệ thống tính theo số điểm bạn nhập |
    | **VietQR** | Không | Phần tiền khách quét mã trả. Chọn xong thì phải chọn thêm tài khoản ở ô **Chọn ngân hàng nhận VietQR** |
    | **Chọn ngân hàng nhận VietQR** | Có nếu dùng VietQR | Tài khoản nhận tiền quét mã của điểm bán |

    *Bảng: Các trường của khối Thanh toán đa phương thức*{ .tbl-cap }

    ![Các ô nhập số tiền theo từng phương thức trong khối Thanh toán đa phương thức được khoanh](img/hd_17_o_chia_tien.png){ loading=lazy }

3. Đối chiếu dòng tổng ở cuối khối: tổng các phương thức phải bằng đúng **Tổng cần thanh toán**. Ô của phương thức còn lại được hệ thống tự điền phần thiếu.

    ![Dòng tổng ở cuối khối đa phương thức được khoanh](img/hd_18_dong_tong_da_pt.png){ loading=lazy }

4. Bấm **Xác nhận thanh toán** ở chân màn hình. Hệ thống mở lần lượt từng bước thu tiền theo các phương thức bạn đã chia.

    ![Nút Xác nhận thanh toán ở chân màn hình được khoanh](img/hd_09_nut_xac_nhan_thanh_toan.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã hoàn tất thanh toán đa phương thức** rồi ghi nhận đơn. Lịch sử thanh toán của đơn có một dòng cho mỗi phương thức, tiện cho việc đối soát tiền mặt và tiền qua ngân hàng.

!!! warning "Lưu ý"

    Tổng các phương thức phải bằng **đúng** số tiền cần thanh toán. Lệch một đồng là hệ thống báo **Tổng các phương thức phải bằng số tiền thanh toán lần này** và chặn hoàn tất.


!!! warning "Lưu ý"

    Hệ thống mở **lần lượt** từng bước thu tiền, không mở cùng lúc. Phải hoàn tất bước đang mở mới sang bước sau — hệ thống báo **Vui lòng hoàn tất lần lượt các màn thanh toán SDK**. Đừng đóng giữa chừng, vì phần tiền đã ghi nhận ở bước trước vẫn nằm trên đơn.


!!! warning "Lưu ý"

    Bỏ trống hết các ô rồi bấm xác nhận thì hệ thống báo **Vui lòng nhập ít nhất một phương thức thanh toán**.


!!! tip "Mẹo"

    Nhập tay số tiền cho một phương thức rồi để hệ thống tự điền phần thiếu vào phương thức còn lại — nhanh hơn và không lo tính lệch.



---

<p class="kw">Từ khóa tìm kiếm: đa phương thức, chia tiền, vừa tiền mặt vừa chuyển khoản, nhiều phương thức</p>
