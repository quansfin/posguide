---
title: "Đối soát với nhà cung cấp theo file và xác nhận số lượng"
description: "Hàng ký gửi – Đối soát với nhà cung cấp theo file và xác nhận số lượng"
---

# Đối soát với nhà cung cấp theo file và xác nhận số lượng

<span class="doc-code">Hướng dẫn 16.3 · Hàng ký gửi</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi kỳ đã gom đủ số và cần đối chiếu số bán với nhà cung cấp, chốt số lượng làm căn cứ thanh toán. |
| **Trước khi bắt đầu** | Kỳ ở trạng thái **Đang gom số**. Bạn có quyền đối soát hàng ký gửi. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1BrmcqBh-iWjYw25F_K4yoEhSVUHGpzh5/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1BrmcqBh-iWjYw25F_K4yoEhSVUHGpzh5/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở **Chi tiết** kỳ. Thẻ **Nhập xuất tồn** cho số liệu từng mặt hàng (tồn đầu, nhập, xuất bán, khuyến mại, trả nhà cung cấp, chênh lệch kiểm kê, tồn cuối, **SL phải trả**); chọn đơn vị ở ô lọc nếu chỉ xem một tỉnh, xã, điểm bán.

    ![Ô lọc đơn vị trên chi tiết kỳ](img/hd_16_loc_don_vi_ky.png){ loading=lazy }

2. Chuyển sang thẻ **Đối soát với NCC**, chọn mục **Số bán** (hoặc **Nhập hàng theo DMH** khi đối soát nhập hàng). Dải các bước hiện: **Chụp số liệu (File 1)** → **File 2 của NCC** → **BĐT xác nhận** → **File Final** → **Xác nhận số lượng**.

    ![Thẻ Đối soát với NCC trên chi tiết kỳ](img/hd_51_doi_soat_ncc.png){ loading=lazy }

3. Bấm **Bắt đầu đối soát** và xác nhận. Hệ thống chụp số liệu, dựng **File 1** và kỳ chuyển sang **Đang đối soát NCC**. Bấm **Xuất file** › **File 1 gửi NCC (chi tiết BĐT/TP)** để gửi nhà cung cấp.

4. Nhận file nhà cung cấp gửi lại, bấm **Tải File 2 (NCC)**. Hệ thống so từng dòng và đánh dấu **Khớp**, **Chênh lệch** hoặc **Dòng lạ**.

5. Các Bưu điện tỉnh (BĐT) xem dòng chênh, nhập **Số BĐT đề xuất** và **Lý do BĐT**, bấm **Lưu đề xuất** rồi **BĐT xác nhận** (bấm **Rút xác nhận** nếu cần sửa).

6. Khi đã thống nhất với nhà cung cấp, bấm **Tải File Final** và chọn file số liệu cuối cùng.

7. Bấm **Xác nhận số lượng đối soát** và xác nhận.


## Kết quả

Kỳ chuyển sang **Đã chốt kỳ**; số lượng theo File Final là căn cứ ghi nhận hoá đơn và ghi nợ nhà cung cấp.

!!! warning "Lưu ý"

    Nút **Xác nhận số lượng đối soát** chỉ bấm được khi đã có **File Final**. Sai sót trước bước này thì bấm **Huỷ đối soát, chụp lại**: bản chụp và File 1 bị xoá, kỳ quay về **Đang gom số**.


!!! warning "Lưu ý"

    Khi kỳ không còn **Đang gom số**, các chứng từ ký gửi có ngày thuộc kỳ đó bị chặn. Chỉ bắt đầu đối soát khi các điểm bán đã nhập đủ chứng từ.


!!! warning "Lưu ý"

    **Chênh lệch kiểm kê** chỉ để theo dõi, **không tính vào số phải trả** nhà cung cấp. **SL phải trả** = xuất bán + khuyến mại + dùng nội bộ + xuất huỷ − khách trả lại; hàng tặng của chương trình khuyến mại tính vào số phải trả.


!!! tip "Mẹo"

    **Xuất file** còn có **File cảnh báo đối chiếu số bán**, **Biên bản đối soát NCC – TCT**, **Biên bản theo BĐT/TP** và **Kết quả so sánh** (tất cả dòng hoặc chỉ dòng chênh).



---

<p class="kw">Từ khóa tìm kiếm: chốt kỳ, rà soát kỳ, biên bản đối soát, nhập xuất tồn ký gửi, chênh lệch kiểm kê</p>
