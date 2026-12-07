---
title: "Phát hành hoá đơn xuất trả hàng"
description: "Hóa đơn hàng trả lại – Phát hành hoá đơn xuất trả hàng"
---

# Phát hành hoá đơn xuất trả hàng

<span class="doc-code">Hướng dẫn 14.3.5 · Hóa đơn hàng trả lại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp đã thoả thuận để Bưu điện là bên lập hoá đơn cho hàng trả lại, và bạn phải phát hành hoá đơn xuất trả hàng cho một đợt trả. |
| **Trước khi bắt đầu** | Đợt trả chưa có hoá đơn. Từ 04/11/2026 không còn cấu hình bên lập hoá đơn theo nhà cung cấp: đợt chưa có hoá đơn thì hoặc nạp XML của nhà cung cấp, hoặc VNPost phát hành. Đợt trả phải đã có phiếu xuất kho trả nhà cung cấp hoàn tất, nếu không hệ thống không tổng hợp được bản nháp. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/19_m2plnU89rMiFxT8h_Fyn4Wr2L44kgZ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/19_m2plnU89rMiFxT8h_Fyn4Wr2L44kgZ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, mở màn hình chi tiết của phiếu rồi cuộn xuống khối **Các đợt trả nhà cung cấp**. Tìm đợt mang thẻ **VNPost phát hành** và **Chưa phát hành**.

2. Bấm **Phát hành hoá đơn** trên đợt đó.

    ![Nút Phát hành hoá đơn trong khối Hoá đơn điều chỉnh giảm được khoanh](img/hd_17_khoi_vnpost_phat_hanh.png){ loading=lazy }

    Màn hình **Phát hành hoá đơn xuất trả hàng** mở ra với bản nháp hệ thống tự tổng hợp từ hàng thực tế đã xuất trả:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Người bán** | — | Chỉ hiển thị: tên và mã số thuế đơn vị bạn |
    | **Người mua (NCC)** | — | Chỉ hiển thị: tên và mã số thuế nhà cung cấp |
    | **Địa chỉ người mua** | — | Chỉ hiển thị: địa chỉ nhà cung cấp trên hồ sơ |
    | **Mẫu số / Ký hiệu** | — | Chỉ hiển thị: mẫu số và ký hiệu hoá đơn cấu hình cho đơn vị phát hành |
    | **Hình thức thanh toán** | — | Chỉ hiển thị |
    | **Phiếu xuất trả kho** | — | Chỉ hiển thị: mã chứng từ xuất kho trả nhà cung cấp |
    | **Phiếu xuất trả NCC** | — | Chỉ hiển thị: mã phiếu xuất trả của đợt trả |
    | **Dòng diễn giải trên hoá đơn** | Có | Ô văn bản sửa được, đã điền sẵn nội dung dẫn chiếu hoá đơn gốc và lý do. Sửa lại cho đúng thực tế trước khi phát hành |

    *Bảng: Các trường của màn hình Phát hành hoá đơn xuất trả hàng*{ .tbl-cap }

    ![Màn hình Phát hành hoá đơn xuất trả hàng](img/hd_18_man_hinh_phat_hanh.png){ loading=lazy }

3. Soát bảng **Hàng hoá tổng hợp từ phiếu xuất trả** và khối tổng tiền ở góc dưới bên phải. Cột **Thuế suất** kèm thẻ cho biết hệ thống lấy thuế suất từ đâu.

4. Sửa ô **Dòng diễn giải trên hoá đơn** cho nêu rõ hoá đơn gốc được điều chỉnh và lý do trả hàng.

    ![Ô Dòng diễn giải trên hoá đơn được khoanh](img/hd_19_dong_dien_giai.png){ loading=lazy }

5. Bấm **Phát hành hoá đơn** ở cuối màn hình.

    ![Nút Phát hành hoá đơn ở cuối màn hình được khoanh](img/hd_20_nut_phat_hanh.png){ loading=lazy }

6. Bấm **Phát hành** trong hộp xác nhận.

    ![Hộp xác nhận phát hành hoá đơn xuất trả hàng](img/hd_21_xac_nhan_phat_hanh.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã phát hành hoá đơn xuất trả hàng**, lưu số hoá đơn, mã tra cứu và tệp hoá đơn, rồi đính kèm hoá đơn với phiếu xuất hàng trả lại và đợt trả. Khối hoá đơn của đợt chuyển sang hiển thị số hoá đơn, ngày, tiền giảm trừ và nút **Xem đối soát**.

![Khối hoá đơn của đợt trả sau khi phát hành](img/hd_01_man_hinh_chi_tiet.png){ loading=lazy }

!!! warning "Lưu ý"

    Hoá đơn phát hành xong là **không thu hồi được**. Hộp xác nhận nói rõ điều này — hãy soát kỹ số lượng, đơn giá, thuế suất và dòng diễn giải trước khi bấm.


!!! warning "Lưu ý"

    Còn dòng chưa xác định được thuế suất thì hệ thống **chặn phát hành**, nút bị khoá và dải đỏ nêu số dòng thiếu. Hệ thống đã tra theo thứ tự bảng giá nhà cung cấp, hoá đơn gốc của nhà cung cấp, phiếu đặt hàng rồi phiếu nhập gốc mà không suy được, nên kế toán phải nhập thuế suất tay. Hệ thống **không** tự mặc định thuế suất bằng không.


!!! warning "Lưu ý"

    Đợt trả chưa có phiếu xuất kho trả nhà cung cấp hoàn tất thì màn hình chỉ hiện dải cảnh báo **Chưa tổng hợp được bản nháp hoá đơn**. Hoàn tất việc xuất kho trước rồi quay lại.


!!! warning "Lưu ý"

    Phát hành thất bại thì hệ thống giữ nguyên trạng thái và cho phát hành lại. Việc phát hành lại **không tạo hoá đơn trùng** cho cùng một đợt trả, nên cứ thử lại thay vì lập đợt mới.


!!! tip "Mẹo"

    Bên lập hoá đơn khai theo **từng nhà cung cấp**, mặc định là nhà cung cấp lập. Nút bạn thấy là **Tiếp nhận hoá đơn NCC** thì nhà cung cấp lập; là **Phát hành hoá đơn** thì Bưu điện lập. Không phải chọn, hệ thống tự quyết theo hồ sơ nhà cung cấp.



---

<p class="kw">Từ khóa tìm kiếm: phát hành hoá đơn, hoá đơn xuất trả hàng, vnpost lập hoá đơn, thuế suất, dòng diễn giải</p>
