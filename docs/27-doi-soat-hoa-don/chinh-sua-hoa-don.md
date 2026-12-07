---
title: "Sửa lại thông tin hoá đơn và cho đối chiếu lại"
description: "Đối soát hóa đơn – Sửa lại thông tin hoá đơn và cho đối chiếu lại"
---

# Sửa lại thông tin hoá đơn và cho đối chiếu lại

<span class="doc-code">Hướng dẫn 27.5 · Đối soát hóa đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hệ thống đọc hoá đơn ra chưa đúng — thiếu dòng hàng, sai số lượng, sai mã phiếu đặt hàng nên hoá đơn không ghép được vào phiếu — và bạn cần sửa lại theo đúng tệp gốc rồi cho đối chiếu lại. |
| **Ai thực hiện** | <span class="role-chip">Nhân viên mua hàng</span> |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1PEiff9dUnSoe3rfDehGMRD6W0T3jc5Tj/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1PEiff9dUnSoe3rfDehGMRD6W0T3jc5Tj/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

- Mở tệp hoá đơn gốc ra đối chiếu, để sửa theo đúng hoá đơn nhà cung cấp phát hành.
- Bạn có quyền đối soát hoá đơn, chứng từ.

## Các bước thực hiện


1. Mở màn hình **Chi tiết hoá đơn** của hoá đơn cần sửa (xem [Xem nội dung một hoá đơn và các hoá đơn cùng phiếu](../27-doi-soat-hoa-don/xem-nhanh-hoa-don.md)).

2. Bấm **Chỉnh sửa** ở góc dưới bên phải màn hình **Chi tiết hoá đơn**.

    ![Nút Chỉnh sửa ở cuối màn hình Chi tiết hoá đơn](img/hd_40_nut_chinh_sua.png){ loading=lazy }

3. Màn hình **Chỉnh sửa hoá đơn** mở ra, mọi ô đã điền sẵn theo dữ liệu hệ thống đọc được:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Ký hiệu** | Không | Ký hiệu hoá đơn, ví dụ `1C26TDP`. Gõ theo đúng tệp gốc. |
    | **Số hoá đơn** | Không | Số hoá đơn, ví dụ `0000418`. |
    | **Ngày phát hành** | Không | Chọn ngày trên lịch, định dạng ngày/tháng/năm. |
    | **Nhà cung cấp** | Không | Tên bên bán ghi trên hoá đơn. |
    | **Mã số thuế** | Không | Mã số thuế bên bán. |
    | **Người mua** | Không | Tên đơn vị mua ghi trên hoá đơn. |
    | **Hình thức TT** | Không | Hình thức thanh toán ghi trên hoá đơn, ví dụ *Chuyển khoản*. |
    | **Tiền trước thuế** | Không | Tổng tiền chưa thuế của cả hoá đơn. |
    | **Tiền thuế** | Không | Tổng tiền thuế của cả hoá đơn. |
    | **Tổng tiền** | Không | Tổng tiền sau thuế của cả hoá đơn. |
    | Bảng **Dòng hàng** | Không | Mỗi dòng gồm STT, Tên hàng, ĐVT, SL, Đơn giá, Trước thuế, VAT%, Sau thuế. Sửa trực tiếp trong ô. |

    *Bảng: Các trường của màn hình Chỉnh sửa hoá đơn*{ .tbl-cap }

    ![Màn hình Chỉnh sửa hoá đơn với các ô thông tin và bảng dòng hàng](img/hd_41_man_chinh_sua.png){ loading=lazy }

4. Sửa các ô cần sửa. Thiếu một dòng hàng thì bấm **Thêm dòng** ở dưới bảng rồi điền vào dòng trắng vừa thêm; thừa dòng thì bấm biểu tượng thùng rác ở cuối dòng đó.

5. Bấm **Lưu thông tin & đối soát lại** ở cuối màn hình.

    ![Nút Lưu thông tin và đối soát lại](img/hd_43_nut_luu.png){ loading=lazy }

6. Cần cho hệ thống đối chiếu lại một hoá đơn mà không sửa gì — ví dụ phiếu nhập kho vừa được xác nhận sau khi hoá đơn đã về — thì quay ra danh sách, mở thẻ **Hoá đơn chưa gắn PO** và bấm biểu tượng làm mới ở cuối cột **Thao tác** của dòng đó.

    ![Biểu tượng chạy lại đối soát ở cuối cột Thao tác](img/hd_44_nut_chay_lai.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Đã lưu và đối soát lại hoá đơn"*, chạy lại việc so khớp với dữ liệu vừa sửa và cập nhật cột **Đối soát** ở danh sách.

!!! warning "Lưu ý"

    Sửa ở đây chỉ sửa **bản hệ thống đã đọc**, không sửa được tệp hoá đơn gốc của nhà cung cấp. Tệp gốc vẫn giữ nguyên để đối chiếu về sau. Vì vậy chỉ sửa cho đúng tệp gốc — đừng dùng thao tác này để "chỉnh cho khớp" số liệu.


!!! warning "Lưu ý"

    Ô **Hạch toán công nợ theo phiếu đặt hàng** hiện ở đầu màn hình chỉ để xem. Công nợ chỉ ghi khi kế toán duyệt bảng kê, xem [Kế toán duyệt bảng kê hoá đơn nhà cung cấp](../27-doi-soat-hoa-don/ke-toan-duyet-bang-ke.md).


!!! warning "Lưu ý"

    Lưu không thành công thì hệ thống báo *"Lưu thất bại"* và giữ nguyên dữ liệu cũ — nội dung bạn vừa gõ vẫn còn trên màn hình, không mất.


!!! tip "Mẹo"

    Hoá đơn ở trạng thái **Chưa đối soát** vì cột **Mã PO** trống thì sửa lại **Ký hiệu** và **Số hoá đơn** cho đúng tệp gốc rồi lưu — hệ thống tự tìm lại phiếu đặt hàng khi đối chiếu lại.



---

<p class="kw">Từ khóa tìm kiếm: sửa hoá đơn, đối soát lại, chạy lại đối soát, sửa dòng hàng hoá đơn</p>
