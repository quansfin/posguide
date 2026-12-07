---
title: "Theo dõi và phát hành hóa đơn tổng cuối ngày"
description: "Hóa đơn điện tử – Theo dõi và phát hành hóa đơn tổng cuối ngày"
---

# Theo dõi và phát hành hóa đơn tổng cuối ngày

<span class="doc-code">Hướng dẫn 06.7 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đối soát hóa đơn tổng gom giao dịch khách không lấy hóa đơn trong ngày, phát hành lại một hóa đơn tổng bị lỗi, hoặc cần phát hành sớm trước mốc chốt cuối ngày. |
| **Trước khi bắt đầu** | Đơn vị có chính sách **Xuất hóa đơn tổng cuối ngày** (xem [Khai báo chính sách phát hành hóa đơn](../06-hoa-don-dien-tu/chinh-sach-phat-hanh.md)). Hệ thống tự gom sau mốc chốt; bạn chỉ cần thao tác khi muốn phát hành sớm hoặc xử lý hóa đơn lỗi. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Hóa đơn điện tử** › **Hóa đơn tổng cuối ngày**. Mỗi dòng là một hóa đơn tổng của một ngày và một đơn vị, kèm **Phạm vi**, **Số đơn / dòng**, **Số tiền** và **Trạng thái**.

    ![Màn hình Hóa đơn tổng cuối ngày](img/hd_70_hoa_don_tong.png){ loading=lazy }

2. Lọc theo **Ngày gom**, **Phạm vi gom** hoặc **Trạng thái** nếu cần.

3. Bấm mũi tên đầu dòng để xem danh sách đơn hàng đã gộp vào hóa đơn tổng (**Mã đơn**, **Điểm bán**, **Thời điểm bán**, **Số mặt hàng**, **Tiền hàng**, **Tiền thuế**).

    ![Danh sách đơn đã gộp khi bung một dòng hóa đơn tổng](img/hd_71_don_da_gop.png){ loading=lazy }

4. Với dòng **Chờ phát hành** hoặc **Lỗi phát hành**, đọc lý do dưới cột **Trạng thái**, xử lý nguyên nhân rồi bấm **Phát hành ngay** ở cột **Thao tác** và bấm **Phát hành** để xác nhận.

    ![Nút Phát hành ngay trên dòng hóa đơn tổng Chờ phát hành](img/hd_72_phat_hanh_ngay.png){ loading=lazy }

5. Muốn phát hành sớm khi chưa tới mốc chốt, chọn **Ngày gom** rồi bấm **Gom và phát hành ngay** ở góc trên bên phải, đọc cảnh báo và bấm **Phát hành**.

## Kết quả

Hệ thống báo **Đã gửi yêu cầu phát hành hóa đơn tổng**; dòng chuyển sang **Đang phát hành** rồi **Đã ký số** khi có kết quả.

!!! warning "Lưu ý"

    **Gom và phát hành ngay** chỉ gom giao dịch tới thời điểm bấm — giao dịch phát sinh sau đó **không nằm trong hóa đơn vừa phát hành** mà chờ lần gom kế tiếp. Hóa đơn đã phát hành không hủy được, chỉ xử lý tiếp bằng chứng từ điều chỉnh.


!!! warning "Lưu ý"

    Ở cấp Tổng công ty, **Gom và phát hành ngay** áp cho **mọi điểm bán trên cả nước**: hộp **Gom và phát hành cho TOÀN hệ thống** chỉ cho bấm **Phát hành toàn hệ thống** khi bạn gõ lại đúng ngày gom.


!!! warning "Lưu ý"

    **Phát hành ngay** trên một dòng chỉ đẩy lại đúng hóa đơn đã gom, không gom lại giao dịch. Hóa đơn tổng vượt **Số dòng tối đa mỗi hóa đơn** được cắt thành nhiều phần, ghi **Phần 1/2**, **Phần 2/2** dưới số hóa đơn.


!!! tip "Mẹo"

    Hóa đơn tổng chưa phát hành được thường do Bưu điện Tỉnh chưa khai báo mã số thuế hoặc chưa kết nối phần mềm hóa đơn điện tử. Khách đã yêu cầu hóa đơn (tại quầy hoặc qua mã QR) luôn có hóa đơn riêng, không nằm trong hóa đơn tổng.



---

<p class="kw">Từ khóa tìm kiếm: hóa đơn tổng, gom hóa đơn, phát hành ngay, gom và phát hành ngay, khách không lấy hóa đơn, đơn đã gộp</p>
