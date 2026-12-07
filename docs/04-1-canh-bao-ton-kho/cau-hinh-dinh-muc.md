---
title: "Cài đặt định mức tồn tối thiểu và tối đa"
description: "Cảnh báo tồn kho – Cài đặt định mức tồn tối thiểu và tối đa"
---

# Cài đặt định mức tồn tối thiểu và tối đa

<span class="doc-code">Hướng dẫn 04.1.2 · Cảnh báo tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bắt đầu vận hành một điểm bán, hoặc khi mức tiêu thụ của một số mặt hàng thay đổi và bạn muốn hệ thống cảnh báo sớm hơn hay muộn hơn. |
| **Trước khi bắt đầu** | Bạn cần quyền cấu hình cảnh báo tồn kho. Nắm trước mức tồn muốn giữ cho từng nhóm hàng. Người dùng từ cấp Bưu điện xã trở lên cần chọn tổ chức hoặc điểm bán muốn cài đặt. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1TjFHHG_barEsl8FkLCGh_6Wnuu4804SC/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1TjFHHG_barEsl8FkLCGh_6Wnuu4804SC/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Cảnh báo tồn kho**, bấm **Cài đặt cảnh báo** ở góc trên bên phải.

    ![Nút Cài đặt cảnh báo trên màn hình Cảnh báo tồn kho](img/hd_06_nut_cai_dat_canh_bao.png){ loading=lazy }

2. Nếu bạn không ở cấp điểm bán: bấm ô **Chọn tổ chức / đơn vị** rồi chọn phạm vi cài đặt. Chọn một đơn vị (tỉnh, xã) thì cấu hình áp cho cả cấp dưới; chọn một điểm bán thì cấu hình chỉ áp cho điểm bán đó.

    Người dùng Tổng công ty có thêm lựa chọn **Một đơn vị** / **Nhiều tỉnh / theo vùng miền** ở đầu màn hình. Chọn **Nhiều tỉnh / theo vùng miền** để cài một lần cho nhiều tỉnh: chọn **Vùng miền** để nạp nhanh các tỉnh thuộc vùng, rồi thêm hoặc bớt từng tỉnh ở ô **Bưu điện tỉnh** (bấm **Bỏ chọn tất cả** để làm lại). Dòng chữ bên dưới cho biết đang áp cho bao nhiêu tỉnh.

    ![Chọn tổ chức hoặc điểm bán cần cài đặt](img/hd_07_chon_to_chuc.png){ loading=lazy }

3. Ở thẻ **Cài đặt nhanh**, chọn nhóm sản phẩm muốn áp và nhập ngưỡng theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Áp dụng cho** | Có | Chọn một trong bốn mức: **Tất cả sản phẩm**, **Sản phẩm chưa cài ngưỡng (chưa có cả Min lẫn Max)**, **Sản phẩm chưa cài mức Min**, **Sản phẩm chưa cài mức Max**. Mặc định là **Tất cả sản phẩm**. |
| **Ngưỡng Min** | Có, trừ khi chọn **Sản phẩm chưa cài mức Max** | Số không âm, nhập tới hai chữ số thập phân. Bị khoá khi chọn **Sản phẩm chưa cài mức Max**. |
| **Ngưỡng Max** | Không, trừ khi chọn **Sản phẩm chưa cài mức Max** thì bắt buộc | Số không âm, phải lớn hơn ngưỡng Min — nhập Min lớn hơn hoặc bằng Max thì hệ thống chặn ngay. Bị khoá khi chọn **Sản phẩm chưa cài mức Min**. |

*Bảng: Các trường của thẻ Cài đặt nhanh*{ .tbl-cap }

   ![Thẻ Cài đặt nhanh với ngưỡng Min và Max](img/hd_08_cai_dat_nhanh.png){ loading=lazy }

4. Bấm nút áp dụng ở cuối thẻ. Nhãn nút đổi theo lựa chọn ở trường **Áp dụng cho**, ví dụ **Áp dụng cho tất cả sản phẩm**.

5. Chọn **Áp dụng** ở màn hình xác nhận nếu bạn đang áp cho tất cả sản phẩm.

6. Muốn cài riêng cho vài mặt hàng: chuyển sang thẻ **Theo từng sản phẩm**, gõ tên, mã SKU hoặc mã vạch vào ô tìm sản phẩm rồi chọn sản phẩm cần cài.

    ![Thêm sản phẩm cần cài ngưỡng riêng](img/hd_10_theo_tung_san_pham.png){ loading=lazy }

7. Nhập **Ngưỡng Min** và **Ngưỡng Max** cho từng dòng trong bảng, rồi bấm **Lưu cài đặt** ở góc dưới bên phải bảng.

    ![Nhập ngưỡng riêng cho từng sản phẩm rồi lưu](img/hd_11_luu_cai_dat.png){ loading=lazy }

8. Mở thẻ **Đã cài đặt** để kiểm tra lại toàn bộ cấu hình hiện có của phạm vi này.

    ![Danh sách cấu hình đã cài đặt](img/hd_12_da_cai_dat.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Cài đặt giá trị cảnh báo thành công* hoặc *Cài đặt thành công*. Ba thẻ số ở đầu màn hình (**Tổng phân loại SP**, **Đã cài ngưỡng**, **Chưa cài ngưỡng**) cập nhật lại, và sản phẩm vừa cài xuất hiện ở thẻ **Đã cài đặt**.

!!! warning "Lưu ý"

    Cài theo **Nhiều tỉnh / theo vùng miền** sẽ **ghi đè** ngưỡng hiện có của mọi tỉnh được chọn. Kiểm danh sách tỉnh trước khi lưu.


!!! warning "Lưu ý"

    Ngưỡng Min phải nhỏ hơn ngưỡng Max. Nhập ngược lại, hệ thống chặn lưu và nêu rõ sản phẩm bị sai.


!!! warning "Lưu ý"

    Chọn **Tất cả sản phẩm** sẽ biến **mọi** sản phẩm của điểm bán thành *tự cấu hình*, tức là định mức của Bưu điện tỉnh và Tổng công ty không còn được áp cho điểm bán này nữa. Chỉ dùng khi bạn thực sự muốn điểm bán tự quyết định toàn bộ định mức.


!!! warning "Lưu ý"

    Ngưỡng Min và Max luôn được lưu theo **đơn vị cơ bản** của sản phẩm (đơn vị có hệ số quy đổi bằng 1), không theo đơn vị bạn tình cờ chọn khi tìm sản phẩm. Cột **Đơn vị tính** trong bảng cho biết đơn vị đang được dùng — hãy đối chiếu trước khi nhập số.


!!! warning "Lưu ý"

    Khi bạn cài cho một **đơn vị** (tỉnh hoặc xã) chứ không cho một điểm bán, màn hình tách thành hai thẻ: **Sản phẩm của tỉnh** (hoặc **Sản phẩm của xã**) và **Sản phẩm của Tổng công ty**. Cài ngưỡng cho hàng do Tổng công ty phát hành thì phải mở đúng thẻ thứ hai. Mục **Cấu hình Tổng công ty** ở đầu màn hình chỉ để tham chiếu mức mặc định của cấp trên, không phải chỗ nhập. Thẻ **Đã cài đặt** ở cấp này còn hai cột **Chu kỳ đặt (ngày)** và **Tồn an toàn (ngày)** dùng cho việc tính đề xuất nhập hàng.


!!! tip "Mẹo"

    Cách nhanh nhất khi mở điểm bán mới: dùng **Cài đặt nhanh** với mức **Sản phẩm chưa cài ngưỡng** để phủ toàn bộ danh mục, rồi mới vào thẻ **Theo từng sản phẩm** chỉnh riêng các mặt hàng bán chạy.



---

<p class="kw">Từ khóa tìm kiếm: cài đặt cảnh báo, định mức tồn, ngưỡng min, ngưỡng max, mức tồn tối thiểu</p>
