---
title: "Cấu hình định khoản theo bản chất nghiệp vụ"
description: "Kế toán – Cấu hình định khoản theo bản chất nghiệp vụ"
---

# Cấu hình định khoản theo bản chất nghiệp vụ

<span class="doc-code">Hướng dẫn 28.2 · Kế toán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đổi tài khoản Nợ, Có của một bản chất nghiệp vụ, hoặc tách quy tắc riêng cho một nhóm hàng, loại khách, loại sở hữu. |
| **Trước khi bắt đầu** | Việc này dành cho kế toán trưởng: quy tắc ảnh hưởng mọi chứng từ phát sinh sau ngày áp dụng. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Kế toán** › **Cấu hình định khoản**, thẻ **Theo bản chất nghiệp vụ**. Bảng liệt kê **Nhóm chứng từ**, **Bản chất nghiệp vụ**, **Nhóm hàng hoá**, **Loại khách hàng**, **Loại sở hữu**, **Tài khoản Nợ**, **Tài khoản Có**, **Phiên bản** và công tắc **Áp dụng**.

    ![Thẻ Theo bản chất nghiệp vụ của Cấu hình định khoản](img/hd_20_quy_tac.png){ loading=lazy }

2. Bấm **Sửa** trên dòng cần đổi. Màn hình **Sửa quy tắc định khoản** mở ra.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Bản chất nghiệp vụ** | Có | Khóa khi sửa. |
| **Nhóm chứng từ** | Không | Chỉ để gom nhóm và lọc, không tham gia tra cứu định khoản. |
| **Nhóm hàng hoá** | Không | Để trống = quy tắc mặc định cho mọi trường hợp của bản chất này. |
| **Loại khách hàng** | Không | Tham gia khóa tra cứu; để trống = mọi loại khách. |
| **Loại sở hữu hàng** | Có | Ví dụ **Hàng mua đứt**, hàng ký gửi. |
| **Áp dụng từ ngày** | Có | Chứng từ có ngày sớm hơn mốc này không tra thấy quy tắc. |
| **Tài khoản Nợ** / **Tài khoản Có** | Không | Để trống một vế = nghiệp vụ trung tính, hệ thống không sinh bút toán. |

*Bảng: Các trường của màn hình Sửa quy tắc định khoản*{ .tbl-cap }

3. Sửa tài khoản và các điều kiện, rồi bấm **Lưu cấu hình**.

    ![Màn hình Sửa quy tắc định khoản](img/hd_21_sua_quy_tac.png){ loading=lazy }

## Kết quả

Quy tắc lên **Phiên bản** mới; chứng từ phát sinh từ ngày áp dụng hạch toán theo quy tắc mới.

!!! warning "Lưu ý"

    Quy tắc đã dùng để ghi sổ **không được xoá** — cần giữ lại để truy vết bút toán cũ. Tắt công tắc **Áp dụng** để ngừng áp dụng từ thời điểm hiện tại.


!!! warning "Lưu ý"

    Khai bù quy tắc cho phiếu cũ đang treo thì phải lùi **Áp dụng từ ngày** về trước ngày phiếu cũ nhất, nếu không phiếu đó vẫn không tra thấy quy tắc.



---

<p class="kw">Từ khóa tìm kiếm: cấu hình định khoản, quy tắc định khoản, tài khoản nợ có, bản chất nghiệp vụ, ngừng áp dụng</p>
