---
title: "Lập bảng giá mới"
description: "Bảng giá bán sản phẩm – Lập bảng giá mới"
---

# Lập bảng giá mới

<span class="doc-code">Hướng dẫn 10.2 · Bảng giá bán sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đơn vị của bạn cần ban hành một mức giá bán mới cho một nhóm hàng hoá — giá đầu năm, giá theo mùa, giá khung giờ vàng, hoặc giá riêng cho một số điểm bán. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm bảng giá. Sản phẩm phải đã được khai báo trong danh mục sản phẩm và cây đơn vị tổ chức phải đã được khai báo. Chuẩn bị trước: tên bảng giá (không được trùng với bảng giá nào khác), khoảng ngày hiệu lực, danh sách đơn vị áp dụng và danh sách sản phẩm kèm giá. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1YgwwgNHUQWRnmTIeD-bqEWMSayS37Gsk/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1YgwwgNHUQWRnmTIeD-bqEWMSayS37Gsk/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Quản lý bảng giá**, bấm **Thêm mới** ở góc trên bên phải.

    ![Nút Thêm mới ở góc trên bên phải màn hình danh sách](img/hd_06_nut_them_moi.png){ loading=lazy }

2. Màn hình **Thêm bảng giá** mở ra với bốn thẻ: **Thông tin chung**, **Phạm vi khu vực**, **Phạm vi khách hàng** và **Sản phẩm**. Bạn khai lần lượt từ trái sang phải. Thẻ phạm vi nào được mở tuỳ trường **Phạm vi áp dụng** ở thẻ đầu.

    ![Thẻ Thông tin chung của màn hình Thêm bảng giá](img/hd_07_thong_tin_chung.png){ loading=lazy }

Các trường của thẻ **Thông tin chung**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên bảng giá** | Có | Gõ tên bảng giá. Không được trùng tên với bảng giá nào khác còn tồn tại trong hệ thống. |
| **Tên phiên bản** | Có | Gõ nhãn phiên bản, ví dụ *PB-2026-01*. Dùng để phân biệt các lần ban hành giá của cùng nhóm hàng. |
| **Ngày bắt đầu** | Có | Chọn ngày trên lịch, định dạng ngày/tháng/năm. Không được sau **Ngày kết thúc**. |
| **Ngày kết thúc** | Không | Chọn ngày trên lịch. **Để trống nghĩa là bảng giá có hiệu lực vô thời hạn.** |
| **Giờ bắt đầu** | Có, khi bỏ tích **Không cài đặt khung giờ** | Chọn giờ và phút. Bị khoá khi ô **Không cài đặt khung giờ** đang được tích. |
| **Giờ kết thúc** | Có, khi bỏ tích **Không cài đặt khung giờ** | Chọn giờ và phút. Không được trước **Giờ bắt đầu**. Bị khoá khi ô **Không cài đặt khung giờ** đang được tích. |
| **Không cài đặt khung giờ** | Không | Ô tích, **được tích sẵn**. Đang tích thì bảng giá áp dụng cả ngày; bỏ tích mới nhập được hai trường giờ. |
| **Trạng thái** | Không | Chọn **Kích hoạt** hoặc **Ngừng kích hoạt**. Đã chọn sẵn **Kích hoạt**. |
| **Phương thức tính thuế VAT** | Không | Chọn **Đơn giá chưa bao gồm VAT (Giá trước thuế)** hoặc **Đơn giá đã bao gồm VAT (Giá sau thuế)**. Đã chọn sẵn phương án đã bao gồm VAT. |
| **Phạm vi áp dụng** | Có | **Theo khu vực** (mặc định): giá áp cho các đơn vị chọn ở thẻ **Phạm vi khu vực**. **Theo khách hàng**: giá chỉ áp cho nhóm khách hàng hoặc từng khách hàng chọn ở thẻ **Phạm vi khách hàng**; thẻ **Phạm vi khu vực** bị khoá. |
| **Mô tả** | Không | Gõ ghi chú, tối đa 100 ký tự; ô đếm số ký tự đã nhập ngay dưới khung. |

*Bảng: Các trường của thẻ Thông tin chung*{ .tbl-cap }

3. Cần bảng giá chỉ áp dụng trong một khoảng giờ nhất định thì **bỏ tích** ô **Không cài đặt khung giờ**, sau đó nhập **Giờ bắt đầu** và **Giờ kết thúc**.

    ![Ô Không cài đặt khung giờ và trường Giờ bắt đầu được khoanh](img/hd_08_khung_gio.png){ loading=lazy }

4. Chọn **Phương thức tính thuế VAT** đúng với cách đơn vị bạn niêm yết giá.

    ![Hai lựa chọn của trường Phương thức tính thuế VAT được khoanh](img/hd_09_phuong_thuc_thue.png){ loading=lazy }

5. Chọn **Phạm vi áp dụng**. Bảng giá cho riêng một nhóm khách (ví dụ khách doanh nghiệp) thì chọn **Theo khách hàng** và làm theo bước 7; còn lại giữ **Theo khu vực** và làm bước 6.

6. Với **Theo khu vực**: chuyển sang thẻ **Phạm vi khu vực**.

    ![Thẻ Phạm vi khu vực với ba cột đơn vị](img/hd_10_pham_vi_khu_vuc.png){ loading=lazy }

Các trường của thẻ **Phạm vi khu vực**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Áp dụng cho** | Có | Chọn **Bưu điện tỉnh**, **Bưu điện xã** hoặc **Điểm bán**. Quyết định cấp đơn vị được ghi nhận là phạm vi áp dụng, và quyết định hiện mấy cột bên dưới. |
| **Cấp Tỉnh** | Có, khi áp dụng cho cấp bưu điện tỉnh | Tích chọn đơn vị ở cột thứ nhất. Chỉ chọn được đơn vị thuộc phạm vi quản lý của bạn. Bấm vào **tên** đơn vị để mở danh sách cấp dưới ở cột kế tiếp. |
| **Cấp Xã / Phường** | Có, khi áp dụng cho cấp bưu điện xã | Tích chọn ở cột thứ hai. Cột này chỉ có dữ liệu sau khi bạn bấm vào tên một đơn vị ở cột thứ nhất. |
| **Điểm bán** | Có, khi áp dụng cho cấp điểm bán | Tích chọn ở cột thứ ba. Cột này chỉ có dữ liệu sau khi bạn bấm vào tên một xã hoặc phường ở cột thứ hai. |
| Ô tìm kiếm của từng cột | Không | Gõ tên đơn vị để lọc trong cột đó. Mỗi cột có ô tìm riêng. |
| **Hiển thị các đơn vị đã chọn** | Không | Ô tích, mặc định không tích. Tích vào thì các cột chỉ còn hiện những đơn vị bạn đã chọn. |
| **Lọc theo vùng** | Không | Chọn vùng để rút gọn danh sách đơn vị ở cột thứ nhất. |

*Bảng: Các trường của thẻ Phạm vi khu vực*{ .tbl-cap }

   Chọn cấp áp dụng ở mục **Áp dụng cho**, rồi tích các đơn vị cần áp dụng. Số đơn vị đang chọn hiện ở dòng **Đã chọn** phía trên.

7. Với **Theo khách hàng**: chuyển sang thẻ **Phạm vi khách hàng**, chọn **Phạm vi khách hàng** là **Nhóm khách hàng** hoặc **Khách hàng tùy chỉnh**.

    - **Nhóm khách hàng**: chọn một hoặc nhiều nhóm ở ô **Chọn nhóm khách hàng**; nhóm đã chọn hiện ở bảng **Danh sách nhóm khách hàng đã chọn**.
    - **Khách hàng tùy chỉnh**: gõ tên hoặc số điện thoại vào ô **Chọn khách hàng** để tìm và thêm từng người; danh sách hiện ở bảng **Danh sách khách hàng đã chọn** (**Mã KH**, **Tên KH**, **SĐT**). Bấm biểu tượng xoá ở cột **Thao tác** để bỏ một dòng.

    ![Ba lựa chọn của mục Áp dụng cho được khoanh](img/hd_11_chon_cap_ap_dung.png){ loading=lazy }

8. Chuyển sang thẻ **Sản phẩm**. Ở khối **Thêm Danh mục / Sản phẩm vào bảng giá**, chọn cách đưa sản phẩm vào: **Danh mục** hoặc **Mã SKU**.

    ![Mục Thêm theo và nút Thêm vào danh sách được khoanh](img/hd_12_them_san_pham.png){ loading=lazy }

Các trường của thẻ **Sản phẩm**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Thêm theo** | Có | Chọn **Danh mục** hoặc **Mã SKU**. Mặc định **Danh mục**. Quyết định hiện ô **Chọn danh mục** hay ô **Nhập mã SKU** bên cạnh. |
| **Loại sản phẩm** | Có | Chọn **Sản phẩm thường** hoặc **Combo sản phẩm**. **Bị khoá ở Sản phẩm thường** khi bảng giá đang chọn phương thức chưa bao gồm VAT. |
| **Chọn danh mục** | Có, khi **Thêm theo** là **Danh mục** | Bấm vào ô để mở cây danh mục, tích một hoặc nhiều ngành hàng. Có ô tìm kiếm và ô **Chọn tất cả**. |
| **Nhập mã SKU** | Có, khi **Thêm theo** là **Mã SKU** | Gõ mã SKU hoặc tên sản phẩm. Gõ xong bấm Enter cũng được, không cần bấm nút. |
| **Tìm kiếm mã, tên sản phẩm** | Không | Lọc trong danh sách sản phẩm đã đưa vào bảng giá, không phải để thêm sản phẩm mới. |
| **Loại sản phẩm** (ô lọc dưới) | Không | Lọc danh sách đã thêm theo **Sản phẩm** hoặc **Combo**. |
| **Lọc theo danh mục** | Không | Lọc danh sách đã thêm theo một hoặc nhiều ngành hàng. |
| **SKU** · **Tên sản phẩm** · **Loại sản phẩm** · **Danh mục** · **Đơn vị** | Không sửa được | Hệ thống lấy từ danh mục sản phẩm, chỉ hiển thị. |
| **Đơn giá** | Có | Gõ số tiền, không nhỏ hơn 0. Là **giá sau thuế** khi bảng giá chọn đã bao gồm VAT, là **giá trước thuế** khi chọn chưa bao gồm VAT. |

*Bảng: Các trường của thẻ Sản phẩm*{ .tbl-cap }

9. Thêm theo **Danh mục** thì bấm vào ô **Chọn danh mục** rồi tích các ngành hàng cần đưa vào bảng giá.

    ![Cây danh mục mở ra để tích chọn ngành hàng](img/hd_13_chon_danh_muc.png){ loading=lazy }

10. Bấm **Thêm vào danh sách**. Sản phẩm khớp điều kiện được đưa xuống khối **Danh sách sản phẩm được áp dụng bảng giá**.

11. Nhập **Đơn giá** cho từng dòng trong danh sách. Dòng nào cần bỏ thì bấm biểu tượng xoá ở cột **Thao tác**; muốn bỏ nhiều dòng thì tích chọn rồi bấm **Xóa hàng loạt**; muốn bỏ hết thì bấm **Xóa** ở góc trên bên phải khối danh sách.

    ![Danh sách sản phẩm được áp dụng bảng giá kèm ô nhập đơn giá](img/hd_14_danh_sach_san_pham.png){ loading=lazy }

12. Có sẵn danh sách trong tệp Excel thì bấm **Nhập từ Excel** thay cho hai bước trên.

    ![Nút Nhập từ Excel ở khối thêm sản phẩm được khoanh](img/hd_15_nut_nhap_excel.png){ loading=lazy }

13. Màn hình **Tạo bảng giá từ Excel** mở ra. Bấm **Tải file mẫu** để lấy biểu mẫu, điền dữ liệu theo đúng thứ tự cột **SKU, Tên sản phẩm, Loại sản phẩm, Danh mục, Đơn vị, Giá bán**, rồi kéo thả tệp `.xlsx` vào khung và bấm **Tạo từ Excel**.

14. Kiểm lại toàn bộ ba thẻ, sau đó bấm **Lưu** ở thanh cuối trang và bấm **Lưu** một lần nữa trên hộp xác nhận.

    ![Nút Lưu và nút Huỷ ở thanh cuối trang](img/hd_16_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Thêm bảng giá thành công"* và đưa bạn về màn hình danh sách. Bảng giá mới nằm ở đầu danh sách với cột **Trạng thái phê duyệt** là **Chờ phê duyệt** — giá **chưa** được dùng để bán hàng cho tới khi có người phê duyệt.

!!! warning "Lưu ý"

    Chọn **Theo khách hàng** mà chưa chọn nhóm hay khách hàng nào thì hệ thống báo *Vui lòng chọn ít nhất 1 nhóm khách hàng* hoặc *Vui lòng chọn ít nhất 1 khách hàng*. Đổi **Phạm vi áp dụng** khi đang ở thẻ phạm vi bị khoá thì màn hình tự quay về thẻ **Thông tin chung**.


!!! warning "Lưu ý"

    Bảng giá vừa lưu **chưa áp dụng ở điểm bán nào**, dù bạn đã chọn **Kích hoạt** và ngày hiệu lực đã tới. Giá chỉ xuống tới điểm bán sau khi được phê duyệt — xem công việc [Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt](../10-bang-gia-ban-san-pham/phe-duyet-va-doi-trang-thai.md).


!!! warning "Lưu ý"

    Thiếu trường bắt buộc ở thẻ **Thông tin chung** thì hệ thống tự **quay bạn về thẻ đó** và báo *"Vui lòng nhập đầy đủ thông tin chung bắt buộc"*. Tương tự, chưa chọn đơn vị thì bị đưa về thẻ **Phạm vi khu vực** với thông báo *"Vui lòng chọn khu vực áp dụng"*, chưa chọn sản phẩm thì bị đưa về thẻ **Sản phẩm** với thông báo *"Vui lòng chọn sản phẩm"*. Bấm **Lưu** mà màn hình tự nhảy thẻ tức là còn thiếu dữ liệu ở thẻ đó, không phải hệ thống lỗi.


!!! warning "Lưu ý"

    Bảng giá chọn **Đơn giá chưa bao gồm VAT** **không được chứa combo**, vì giá combo luôn quản lý theo giá sau thuế. Đã thêm combo rồi mới đổi sang phương thức chưa bao gồm VAT thì hệ thống hỏi xác nhận **xoá toàn bộ combo** đã thêm; bấm **Hủy** thì phương thức giữ như cũ. Nếu vẫn còn combo lúc bấm **Lưu**, hệ thống từ chối lưu với thông báo *"Không thể lưu bảng giá Chưa bao gồm VAT vì bảng giá đang có sản phẩm Combo."*


!!! warning "Lưu ý"

    Đổi **cấp áp dụng** ở mục **Áp dụng cho** sau khi đã tích đơn vị thì hệ thống hỏi xác nhận và **xoá toàn bộ lựa chọn hiện tại**. Chốt cấp áp dụng trước khi đi tích từng đơn vị, tránh phải chọn lại từ đầu.


!!! warning "Lưu ý"

    Tên bảng giá trùng với một bảng giá khác thì hệ thống báo *"Tên bảng giá đã tồn tại trong chuỗi"* và không lưu — kể cả khi bảng giá kia thuộc đơn vị khác. Đặt tên có kèm tên đơn vị và mốc thời gian để tránh trùng.


!!! tip "Mẹo"

    Ô **Không cài đặt khung giờ** **được tích sẵn**, nên mặc định bảng giá áp dụng cả ngày. Chỉ bỏ tích khi thật sự cần giới hạn giờ; bỏ tích rồi thì hai trường giờ trở thành bắt buộc.


!!! tip "Mẹo"

    Cột **Cấp Xã / Phường** và cột **Điểm bán** chỉ có dữ liệu sau khi bạn bấm vào **tên** đơn vị ở cột bên trái — tích vào ô vuông thì chưa mở cột kế tiếp. Cần chọn tới cấp điểm bán thì bấm tên tỉnh, rồi bấm tên xã, rồi mới tích điểm bán.



---

<p class="kw">Từ khóa tìm kiếm: lập bảng giá, thêm bảng giá, tạo bảng giá mới, nhập giá bán, nhập bảng giá từ excel, phạm vi áp dụng</p>
