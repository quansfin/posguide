---
title: "Trình duyệt, duyệt và áp dụng quyết định tách gộp"
description: "Mô hình tổ chức – Trình duyệt, duyệt và áp dụng quyết định tách gộp"
---

# Trình duyệt, duyệt và áp dụng quyết định tách gộp

<span class="doc-code">Hướng dẫn 32.8 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau khi đã lập quyết định tách / gộp ở trạng thái nháp và cần đưa nó đi qua các nấc trình duyệt, duyệt rồi áp dụng; hoặc khi cần từ chối, huỷ một quyết định. |
| **Trước khi bắt đầu** | Trình duyệt cần quyền lập quyết định; duyệt, từ chối và áp dụng cần quyền duyệt quyết định; huỷ cần quyền huỷ quyết định. **Người duyệt phải khác người lập** — một người không tự duyệt quyết định của mình. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bblxVVzaBog2Au5F1toq5m80zS09U2zs/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bblxVVzaBog2Au5F1toq5m80zS09U2zs/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Vận hành** › **Tách / gộp đơn vị** để mở danh sách quyết định.

    ![Danh sách quyết định tách / gộp với các trạng thái khác nhau](img/hd_31_ds_quyet_dinh.png){ loading=lazy }

2. Thu hẹp danh sách bằng ô tìm kiếm theo số quyết định hoặc mã đơn vị, ô **Loại quyết định**, ô **Trạng thái** và khoảng ngày **Hiệu lực từ — đến**.

    ![Ba ô lọc số quyết định, loại quyết định và khoảng ngày hiệu lực được khoanh](img/hd_37_bo_loc_quyet_dinh.png){ loading=lazy }

3. Với quyết định đang ở trạng thái **Nháp**, bấm **Trình duyệt** ở cột **Thao tác**.

    ![Nút Trình duyệt trên dòng quyết định ở trạng thái Nháp được khoanh](img/hd_38_nut_trinh_duyet.png){ loading=lazy }

4. Đọc hộp xác nhận rồi bấm **Xác nhận**.

    ![Hộp xác nhận Trình duyệt quyết định](img/hd_39_xac_nhan_trinh_duyet.png){ loading=lazy }

5. Với quyết định đang **Chờ duyệt**, bấm **Duyệt** để đồng ý, hoặc **Từ chối** để trả lại.

    ![Hai nút Duyệt và Từ chối trên dòng quyết định Chờ duyệt được khoanh](img/hd_40_nut_duyet_tu_choi.png){ loading=lazy }

6. Đọc hộp xác nhận rồi bấm **Xác nhận**.

    ![Hộp xác nhận Duyệt quyết định](img/hd_41_xac_nhan_duyet.png){ loading=lazy }

7. Với quyết định **Áp dụng lỗi**, xử lý nguyên nhân ghi ở dòng **Lỗi áp dụng** trong chi tiết rồi bấm **Áp dụng**; muốn bỏ quyết định chưa áp dụng thì bấm **Huỷ**.

    ![Hai nút Áp dụng và Huỷ trên dòng quyết định đã duyệt được khoanh](img/hd_42_nut_ap_dung_huy.png){ loading=lazy }

8. Với quyết định **Đã áp dụng** còn bước sau áp dụng bị lỗi, bấm **Chạy lại** để chạy lại các bước lỗi.

    ![Nút Chạy lại trên dòng quyết định đã áp dụng được khoanh](img/hd_54_nut_chay_lai.png){ loading=lazy }

## Kết quả

Hệ thống báo thao tác thành công và làm mới danh sách; cột **Trạng thái** của dòng đổi sang nấc tiếp theo, cột **Người duyệt** được điền tên người vừa duyệt.

!!! warning "Lưu ý"

    Sau khi **trình duyệt**, quyết định **không sửa được nữa** và các đơn vị liên quan bị giữ (không đổi cha, đổi trạng thái, xoá được). Khi trình và khi duyệt, hệ thống kiểm lại toàn bộ điều kiện; có lỗi thì báo hết và giữ nguyên trạng thái.


!!! warning "Lưu ý"

    Đã duyệt thì hệ thống **tự áp dụng lúc 00:05 sáng ngày hiệu lực**. Bấm **Áp dụng** trước ngày hiệu lực sẽ bị từ chối; nút này dùng cho quyết định **Áp dụng lỗi**.


!!! warning "Lưu ý"

    **Chứng từ dở dang không chặn áp dụng.** Lúc áp dụng, hệ thống tự huỷ chứng từ nháp, giao một số chứng từ sang đơn vị mới, số còn lại chạy nốt ở đơn vị cũ — đơn vị cũ ở trạng thái **Đang đóng** cho tới khi hết chứng từ mở rồi tự đóng hẳn.


!!! warning "Lưu ý"

    Công nợ nội bộ giữa các đơn vị gộp được hệ thống tự tất toán, bù trừ và kết chuyển cùng số dư sổ kế toán sang đơn vị sau gộp; không cần tất toán tay trước.


!!! warning "Lưu ý"

    Quyết định **đã áp dụng thì không huỷ được**. Quyết định bị **Từ chối** thì người lập bấm **Sửa** để chỉnh rồi trình lại.


!!! warning "Lưu ý"

    Sau khi áp dụng, người dùng thuộc đơn vị thay đổi bị đăng xuất và phải đăng nhập lại. Dữ liệu phát sinh **trước** ngày hiệu lực giữ nguyên đơn vị cũ.


!!! tip "Mẹo"

    Cột **Thao tác** chỉ hiện các nút phù hợp với trạng thái của dòng. Không thấy nút mong đợi thì đọc cột **Trạng thái** trước, đừng nghĩ là thiếu quyền.


!!! tip "Mẹo"

    Hướng dẫn đầy đủ hơn (chi tiết các bước sau áp dụng, đơn vị đang đóng, lịch sử tách / gộp) nằm ở tài liệu Tách / gộp đơn vị. Lập quyết định xem [Lập quyết định tách hoặc gộp đơn vị](../32-mo-hinh-to-chuc/lap-quyet-dinh-tach-gop.md).



---

<p class="kw">Từ khóa tìm kiếm: trình duyệt quyết định, duyệt quyết định, từ chối, áp dụng ngay, huỷ quyết định, chạy lại, áp dụng lỗi</p>
