---
title: "Thiết lập điểm bán mới (tồn đầu kỳ, nhân viên, lịch làm việc)"
description: "Quản lý điểm bán – Thiết lập điểm bán mới (tồn đầu kỳ, nhân viên, lịch làm việc)"
---

# Thiết lập điểm bán mới (tồn đầu kỳ, nhân viên, lịch làm việc)

<span class="doc-code">Hướng dẫn 01.3 · Quản lý điểm bán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Ngay sau khi tạo một điểm bán Pos mini hoặc Pos plus, để đưa điểm bán vào trạng thái sẵn sàng bán hàng: khai số tồn ban đầu, gán nhân viên và xếp lịch làm việc. Bạn cũng mở lại được màn hình này bất cứ lúc nào để làm nốt bước còn dở. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa điểm bán. Điểm bán phải là Pos mini hoặc Pos plus — Hub không có màn hình này. Nếu định khai tồn đầu kỳ, chuẩn bị sẵn danh sách sản phẩm và số lượng tồn. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/18ieKk_dWlRCKsFeXvtkhgJz7f2x3sCLn/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/18ieKk_dWlRCKsFeXvtkhgJz7f2x3sCLn/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Màn hình **Thiết lập điểm bán — &lt;tên điểm bán>** tự mở ngay sau khi bạn thêm điểm bán thành công. Muốn mở lại sau này, vào **Vận hành** › **Quản lý cửa hàng** và bấm biểu tượng **Thiết lập** (bánh răng màu xanh lá) ở cột **Hành động** trên dòng điểm bán đó.

    ![Biểu tượng Thiết lập ở cột Hành động](img/hd_14_nut_thiet_lap.png){ loading=lazy }

    Màn hình gồm ba bước đi lần lượt: **Tồn kho đầu kỳ** → **Nhân viên** → **Xếp lịch**. Bước nào chưa cần thì bấm **Tiếp tục** hoặc **Bỏ qua** để xuống bước sau; bấm **Quay lại** để về bước trước.

2. Bước **Tồn kho đầu kỳ**: bấm **Tải file mẫu**, điền danh sách sản phẩm và số lượng tồn vào file, rồi bấm **Chọn file và tải lên** (hoặc kéo thả file vào vùng giữa màn hình). Hệ thống chỉ nhận một file Excel định dạng .xlsx hoặc .xls.

    ![Bước Tồn kho đầu kỳ](img/hd_15_thiet_lap_ton_kho.png){ loading=lazy }

    Đọc xong file, hệ thống báo số dòng hợp lệ trên tổng số dòng, ví dụ *48/50 dòng hợp lệ, 2 dòng lỗi*. Có dòng lỗi thì bấm **Mở màn tồn đầu kỳ để sửa các dòng lỗi** — màn hình tồn đầu kỳ mở ở thẻ mới để bạn sửa từng dòng.

3. Bấm **Tiếp tục** để sang bước **Nhân viên**. Bảng hiện các nhân viên đang gán cho điểm bán, kèm vai trò, trạng thái và số điện thoại.

4. Bấm **Gán nhân viên** để mở màn hình gán nhân viên, thêm nhân viên và vai trò như ở [Gắn nhân viên và vai trò cho điểm bán](../01-quan-ly-diem-ban/gan-nhan-vien.md). Gán xong, bảng ở bước này tự cập nhật.

    ![Bước Nhân viên](img/hd_16_thiet_lap_nhan_vien.png){ loading=lazy }

5. Bấm **Tiếp tục** để sang bước **Xếp lịch**. Hệ thống điền sẵn: toàn bộ nhân viên đang làm chưa có lịch, cả hai ca vừa tạo, đủ các ngày **T2** đến **CN**, từ hôm nay tới cuối tháng.

    ![Bước Xếp lịch đã điền sẵn](img/hd_17_thiet_lap_xep_lich.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Nhân viên** | Có | Chọn một hoặc nhiều nhân viên. Nhân viên đã có lịch trong khoảng này không hiện trong danh sách. |
| **Áp dụng chung một ca / khung ngày cho tất cả nhân viên** | Không | Tích sẵn. Bỏ tích thì mỗi nhân viên đã chọn có một nhóm **Ca**, **Ngày trong tuần**, **Từ ngày — đến ngày** riêng. |
| **Ca** | Có | Chọn một hoặc nhiều ca, hiện dạng *Tên ca (giờ bắt đầu - giờ kết thúc)*. |
| **Ngày trong tuần** | Có | Chọn các ngày từ **T2** đến **CN**. |
| **Từ ngày — đến ngày** | Có | Khoảng ngày áp dụng lịch, định dạng ngày/tháng/năm. |

*Bảng: Các trường của bước Xếp lịch*{ .tbl-cap }

6. Sửa các trường nếu cần, rồi bấm **Xếp lịch**.

7. Hệ thống báo *Đã xếp lịch làm việc*. Bấm **Hoàn tất**, màn hình hiện *Đã thiết lập xong điểm bán*; bấm **Đóng** để quay về danh sách.

    ![Màn hình báo đã thiết lập xong điểm bán](img/hd_18_thiet_lap_xong.png){ loading=lazy }

## Kết quả

Điểm bán đã có tồn đầu kỳ (nếu bạn tải file), có nhân viên và có lịch làm việc — nhân viên đăng nhập là mở ca bán hàng được.

!!! warning "Lưu ý"

    Bước **Xếp lịch** chỉ làm được khi điểm bán đã có nhân viên **đang làm** và có ca làm việc. Chưa gán ai thì màn hình báo *Chưa thể xếp lịch vì điểm bán chưa được gán nhân viên* và chỉ còn nút **Bỏ qua**. Quay lại bước **Nhân viên** để gán trước.


!!! warning "Lưu ý"

    Gặp thông báo vàng **Chưa tạo đủ ca làm việc / quầy thu ngân** ở đầu màn hình nghĩa là điểm bán đã tạo xong nhưng phần tạo sẵn ca hoặc quầy bị lỗi. Nhân viên sẽ chưa mở ca bán hàng được cho tới khi bạn bổ sung ca ở màn hình quản lý ca và quầy ở màn hình quản lý quầy thu ngân.


!!! tip "Mẹo"

    Mọi bước đều bỏ qua được, đóng màn hình giữa chừng cũng không mất điểm bán đã tạo. Khi có đủ dữ liệu, bấm lại biểu tượng **Thiết lập** trên dòng điểm bán để làm tiếp. Các bước đã có dữ liệu sẽ hiện trạng thái đã có — ví dụ *Tất cả nhân viên tại điểm bán đã được xếp lịch.* — và không tạo trùng.


!!! tip "Mẹo"

    Cần chỉnh lịch phức tạp hơn (đổi ca theo tuần, nghỉ lễ) thì làm ở màn hình **Lịch làm việc**; bước này chỉ để xếp nhanh lần đầu.



---

<p class="kw">Từ khóa tìm kiếm: thiết lập điểm bán, khai trương điểm bán, tồn đầu kỳ điểm bán mới, xếp lịch điểm bán mới, gán nhân viên điểm bán mới, bánh răng</p>
