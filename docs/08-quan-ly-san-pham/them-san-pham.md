---
title: "Thêm sản phẩm mới"
description: "Quản lý sản phẩm – Thêm sản phẩm mới"
---

# Thêm sản phẩm mới

<span class="doc-code">Hướng dẫn 08.2 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có một mặt hàng mới cần đưa vào danh mục để các điểm bán nhập kho và bán ra. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm sản phẩm và phải đang đứng ở cấp Tổng công ty. Chuẩn bị trước: tên sản phẩm, danh mục sẽ xếp vào (danh mục phải đã có trong cây, xem [Quản lý danh mục sản phẩm](../08-quan-ly-san-pham/quan-ly-danh-muc.md)), mã kế toán, mức VAT đầu ra, đơn vị tính gốc, và mã vạch in trên bao bì nếu có. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1LvVywNjnyv_FHbnKqIGT5pgiWMFWYt4s/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1LvVywNjnyv_FHbnKqIGT5pgiWMFWYt4s/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách sản phẩm, bấm **Thêm mới** ở góc trên bên phải.

    Muốn khai báo sản phẩm sản xuất thì bấm nút **…** ngay cạnh **Thêm mới** rồi chọn **Sản phẩm sản xuất**.

    ![Nút Thêm mới trên màn hình danh sách sản phẩm](img/hd_05_nut_them_moi.png){ loading=lazy }

2. Màn hình **Thêm sản phẩm** mở ra, gồm năm khối: **Thông tin cơ bản**, **Biến thể & Đơn vị quy đổi**, **Kho hàng**, **Thông tin vật lý** và **Thông tin bổ sung**.

3. Điền khối **Thông tin cơ bản** theo bảng dưới.

    ![Khối Thông tin cơ bản của màn hình Thêm sản phẩm](img/hd_06_them_thong_tin_co_ban.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên sản phẩm** | Có | Gõ tên đầy đủ của mặt hàng. |
| **Danh mục** | Có | Chọn từ cây danh mục. Chỉ chọn được **danh mục cấp cuối**. Chưa có danh mục phù hợp thì bấm **Thêm danh mục** để tạo ngay tại đây. |
| **SKU ( Dành cho người bán )** | Có | Hệ thống **điền sẵn một mã ngẫu nhiên**, bạn sửa lại theo quy ước của đơn vị. Bấm biểu tượng bánh răng bên phải để sinh mã mới. Mã không được trùng. Trường này bị khoá khi sản phẩm có biến thể — khi đó SKU khai theo từng biến thể. |
| **Mã barcode (sử dụng máy quét)** | Không | Gõ hoặc quét mã vạch trên bao bì. Bấm bánh răng để sinh mã ngẫu nhiên. Bị khoá khi sản phẩm có biến thể. Hàng không có mã vạch thì để trống. |
| **Mã barcode phụ** | Không | Các mã vạch khác cùng trỏ về mặt hàng này. Nhập hoặc quét từng mã, mỗi mã kết thúc bằng phím Enter. |
| **Mã PLU** | Không | Mã cân điện tử, **đúng 5 chữ số**, không trùng với đơn vị quy đổi hay biến thể khác của cùng sản phẩm. Sản phẩm có biến thể thì khai PLU cho từng biến thể ở bảng bên dưới. |
| **Mã kế toán** | Có | Mã dùng để hạch toán, do kế toán cấp. |
| **Mã nội bộ** | Không | Mã riêng của đơn vị nếu có. |
| **VAT (bán hàng)** | Có | Chọn mức thuế suất. Hệ thống điền sẵn mức theo cấu hình thuế của hệ thống. |
| **Thương hiệu** | Không | Chọn trong danh sách thương hiệu của hệ thống. Chưa có thì bấm **Thêm thương hiệu**. |
| **Loại đơn vị quản lý** | Có | Chọn **Tập trung** (Tổng công ty quản lý, bán toàn hệ thống) hoặc **Tự doanh** (một bưu điện tỉnh tự quản lý). Mặc định **Tập trung**. |
| **Đơn vị quản lý** | Có | Đơn vị chịu trách nhiệm về sản phẩm. Với **Tập trung** là Tổng công ty, khoá không sửa. Với **Tự doanh** chọn **một hoặc nhiều** Bưu điện tỉnh cùng quản lý sản phẩm. |
| **Phân nhóm báo cáo** | Không | Nhóm dùng để thống kê báo cáo. |
| **Loại hàng hóa / vật tư** | Không | Chọn **Không phân loại**, **Hàng hóa** hoặc **Vật tư, ấn phẩm**. Mặc định **Không phân loại**. |
| **Hình thức phân phối** | Có | Chọn **Mua bán** hoặc **Ký gửi**. Mặc định **Mua bán**. Chọn **Ký gửi** thì hiện thêm trường **Loại hàng ký gửi** và bắt buộc chọn. Trường này bị khoá với sản phẩm sản xuất. |
| **Tích điểm** | Không | Bật sẵn. Bỏ tích nếu mặt hàng này không cộng điểm cho khách. |
| **Là nguyên liệu sản xuất** | Không | Tắt sẵn. Bật khi mặt hàng dùng làm nguyên liệu cho sản phẩm sản xuất. Trường này bị ẩn với sản phẩm sản xuất và hàng ký gửi. |

*Bảng: Các trường khối Thông tin cơ bản của màn hình Thêm sản phẩm*{ .tbl-cap }

4. Ở khối **Biến thể & Đơn vị quy đổi**, nhập **Đơn vị** — đây là đơn vị gốc, đơn vị nhỏ nhất mà bạn quản lý tồn kho theo nó.

    ![Khối Biến thể và Đơn vị quy đổi của màn hình Thêm sản phẩm](img/hd_07_don_vi_quy_doi.png){ loading=lazy }

5. Cần bán theo đơn vị lớn hơn thì bấm **Thêm đơn vị quy đổi** rồi điền một dòng trong **Bảng quy đổi đơn vị**. Mỗi dòng có cột **Mã PLU** riêng nếu đơn vị đó được bán qua cân điện tử.

    Mỗi dòng gồm **Tên đơn vị quy đổi**, **Số lượng quy đổi**, **Đơn vị quy đổi gốc**, **SKU**, **Barcode** và **Barcode phụ**. Ví dụ: thêm đơn vị **Hộp**, số lượng quy đổi **20**, đơn vị quy đổi gốc **Chiếc** nghĩa là 1 Hộp = 20 Chiếc. Đơn vị lớn hơn nữa có thể quy đổi về đơn vị vừa tạo, ví dụ 1 Thùng = 10 Hộp.

6. Sản phẩm có nhiều lựa chọn như màu sắc hoặc kích cỡ thì bấm **Thêm phân loại**, nhập tên phân loại và các giá trị. Hệ thống tự sinh danh sách biến thể để bạn khai SKU, mã vạch và giá cho từng biến thể.

7. Ở khối **Kho hàng**, chọn **Phương pháp tính giá vốn**.

    Bốn phương pháp: **Bình quân gia quyền** (mặc định), **Nhập trước xuất trước (FIFO)**, **Thực tế đích danh**, **Giá tiêu chuẩn**. Chọn **Thực tế đích danh** thì hiện thêm ô tích **Quản lý giá vốn theo từng sản phẩm cụ thể (serial / mã vạch)**.

    ![Khối Kho hàng của màn hình Thêm sản phẩm](img/hd_08_kho_hang_gia_von.png){ loading=lazy }

8. Điền **Thông tin vật lý** nếu cần: **Khối lượng**, **Thể tích**, **Chiều dài**, **Chiều rộng**, **Chiều cao** kèm đơn vị đo. Các trường này không bắt buộc.

9. Ở khối **Thông tin bổ sung**, thêm **Thuộc tính** (cặp tên và giá trị), **Ảnh minh họa** và **Mô tả** nếu muốn. Tất cả đều không bắt buộc.

10. Bấm **Xác nhận** ở góc dưới bên phải màn hình.

    ![Nút Xác nhận ở đáy màn hình Thêm sản phẩm](img/hd_09_nut_xac_nhan.png){ loading=lazy }

## Kết quả

Hệ thống báo *Thêm thành công*, màn hình nhập đóng lại và sản phẩm mới xuất hiện trong danh sách với trạng thái **Kích hoạt**, nằm trong nhóm danh mục bạn đã chọn.

!!! warning "Lưu ý"

    Ảnh minh họa chỉ nhận định dạng **JPG, PNG hoặc WEBP**, mỗi ảnh tối đa **5 MB** sau khi hệ thống tự nén, tối đa **20 ảnh** cho một sản phẩm và mỗi lần chỉ tải lên được **10 ảnh**. Chọn quá 10 ảnh thì hệ thống nhận 10 ảnh đầu và nhắc bạn chọn tiếp phần còn lại.


!!! warning "Lưu ý"

    Chưa nhập **Đơn vị** gốc mà đã bấm **Thêm đơn vị quy đổi** thì hệ thống báo *Hãy thêm đơn vị tính cơ bản trước khi thêm các đơn vị quy đổi* và không thêm dòng nào. Nhập đơn vị gốc trước.


!!! warning "Lưu ý"

    Với **sản phẩm sản xuất**, khối **Cấu hình nguyên liệu sản xuất** là bắt buộc — phải khai ít nhất một nguyên liệu, nếu không hệ thống báo *Vui lòng thêm nguyên liệu cho sản phẩm sản xuất* và chặn lưu.


!!! tip "Mẹo"

    Đang ở khối nào mà bấm **Xác nhận** rồi thấy màn hình tự cuộn về một trường tô đỏ, nghĩa là trường đó còn thiếu hoặc sai — hệ thống đưa con trỏ tới đúng chỗ cần sửa.


### Các thông báo thường gặp khi lưu không thành công

| Thông báo | Nghĩa là | Cách xử lý |
|---|---|---|
| Vui lòng nhập tên sản phẩm | Chưa điền tên | Nhập tên sản phẩm |
| Vui lòng chọn danh mục! | Chưa chọn danh mục | Chọn một danh mục cấp cuối |
| Vui lòng chỉ chọn danh mục cấp cuối cùng | Đã chọn danh mục còn danh mục con bên dưới | Bung danh mục ra và chọn nhánh sâu nhất |
| Vui lòng nhập SKU | Sản phẩm không có biến thể mà bỏ trống SKU | Nhập SKU hoặc bấm bánh răng để sinh mã |
| Mã PLU phải gồm đúng 5 chữ số | PLU nhập thiếu, thừa số hoặc có chữ | Nhập lại đúng 5 chữ số |
| Mã PLU bị trùng lặp trong danh sách đơn vị hoặc biến thể | Hai đơn vị hoặc biến thể của cùng sản phẩm dùng một PLU | Đổi PLU của một trong hai dòng |
| Vui lòng chọn đơn vị quản lý | Chọn **Tự doanh** mà chưa chọn tỉnh nào | Chọn ít nhất một Bưu điện tỉnh |
| Vui lòng nhập mã kế toán | Chưa điền mã kế toán | Hỏi kế toán mã tương ứng rồi nhập |
| Đơn vị quy đổi trùng tên | Hai dòng quy đổi cùng tên đơn vị | Đổi tên một trong hai dòng |
| Mức VAT không hợp lệ | Mức thuế chọn không nằm trong danh sách cho phép | Chọn lại mức VAT trong danh sách |
| Vui lòng thêm nguyên liệu cho sản phẩm sản xuất | Sản phẩm sản xuất chưa có nguyên liệu nào | Thêm ít nhất một nguyên liệu |
| Vui lòng điền đầy đủ các thông tin được yêu cầu | Còn trường bắt buộc bỏ trống | Xem trường nào tô đỏ rồi điền tiếp |

*Bảng: Thông báo lỗi khi thêm sản phẩm*{ .tbl-cap }


---

<p class="kw">Từ khóa tìm kiếm: thêm sản phẩm, khai báo sản phẩm mới, tạo sản phẩm, biến thể, đơn vị quy đổi, giá vốn</p>
