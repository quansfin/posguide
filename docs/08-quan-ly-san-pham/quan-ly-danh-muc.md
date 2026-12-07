---
title: "Quản lý danh mục sản phẩm"
description: "Quản lý sản phẩm – Quản lý danh mục sản phẩm"
---

# Quản lý danh mục sản phẩm

<span class="doc-code">Hướng dẫn 08.6 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần dựng hoặc chỉnh cây danh mục để phân loại sản phẩm. Phải làm việc này **trước** khi thêm sản phẩm, vì mỗi sản phẩm buộc phải nằm trong một danh mục cấp cuối. |
| **Trước khi bắt đầu** | Bạn cần quyền quản trị sản phẩm. Chuẩn bị trước mã danh mục và tên danh mục theo quy ước của đơn vị, và biết danh mục mới nằm dưới danh mục cha nào. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1UYpM6M4UyXTvjTgp5JylNFhnIQKnUc5U/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1UYpM6M4UyXTvjTgp5JylNFhnIQKnUc5U/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách sản phẩm, bấm **Quản lý danh mục** ở thanh tiêu đề.

    Màn hình này không có trong menu bên trái — chỉ vào được từ đây.

    ![Nút Quản lý danh mục trên màn hình danh sách sản phẩm](img/hd_17_nut_quan_ly_danh_muc.png){ loading=lazy }

2. Màn hình **Quản lý danh mục** hiển thị cây danh mục nhiều cấp. Mỗi dòng ghi *mã - tên*, thụt lề theo cấp, kèm số lượng danh mục cấp con và trạng thái.

    Lọc bằng ô **Tìm kiếm theo mã, tên danh mục**, bộ lọc **Trạng thái** và bộ lọc **Cấp danh mục**.

    ![Màn hình Quản lý danh mục với cây danh mục nhiều cấp](img/hd_18_danh_sach_danh_muc.png){ loading=lazy }

3. Bấm **Thêm mới** ở góc trên bên phải để tạo danh mục.

4. Màn hình **Thêm danh mục** mở ra. Điền theo bảng dưới rồi bấm **Xác nhận** ở góc trên bên phải.

    ![Màn hình Thêm danh mục](img/hd_19_them_danh_muc.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Loại danh mục** | Có | Hệ thống điền sẵn theo loại sản phẩm bạn đang mở và **khoá không cho sửa**. |
| **Mã danh mục** | Có | Chỉ gồm chữ cái, số, dấu gạch dưới và dấu gạch ngang. **Không sửa được sau khi lưu.** |
| **Tên danh mục** | Có | Tên hiển thị của danh mục. |
| **Danh mục cha** | Không | Chọn từ cây danh mục. Bỏ trống thì danh mục nằm ở cấp 1. |
| **Ghi chú** | Không | Diễn giải thêm về danh mục. |

*Bảng: Các trường của màn hình Thêm danh mục*{ .tbl-cap }

**Sửa một danh mục:** Mở menu **Thao tác** trên dòng danh mục rồi chọn **Xem chi tiết**. Trên màn hình **Chi tiết danh mục**, bấm **Chỉnh sửa** ở góc trên bên phải. Bảng trường giống màn hình thêm mới, riêng **Mã danh mục** bị khoá.

![Màn hình Chi tiết danh mục với nút Chỉnh sửa](img/hd_20_chi_tiet_danh_muc.png){ loading=lazy }

**Ngừng kích hoạt một danh mục:** Mở menu **Thao tác** rồi chọn **Cấu hình Ngừng kích hoạt**. Cách chọn phạm vi khu vực giống hệt sản phẩm, xem [Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại](../08-quan-ly-san-pham/ngung-kich-hoat.md).

**Xoá một danh mục:** Mở menu **Thao tác** rồi chọn **Xóa**. Hệ thống hỏi *Hành động này sẽ không thể hoàn tác, bạn có chắc chắn muốn xóa?* — bấm **Đồng ý** thì hệ thống báo *Xoá thành công*.

**Nhập và xuất danh mục qua Excel:** Bấm **Nhập từ Excel** để nạp cả cây danh mục từ tệp, hoặc **Xuất Excel** để tải danh mục hiện có về máy. Cách nạp tệp giống nhập sản phẩm, xem [Nhập sản phẩm từ tệp Excel](../08-quan-ly-san-pham/nhap-excel.md).

## Kết quả

Cây danh mục cập nhật theo thao tác của bạn, và danh mục mới xuất hiện trong ô **Danh mục** khi thêm sản phẩm.

!!! warning "Lưu ý"

    **Mã danh mục** không sửa được sau khi lưu. Đặt sai mã thì phải xoá danh mục và tạo lại — mà danh mục đã có sản phẩm bên trong lại không xoá được. Kiểm mã kỹ trước khi bấm **Xác nhận**.


!!! warning "Lưu ý"

    Ngừng kích hoạt một danh mục thì **mọi sản phẩm thuộc danh mục đó cũng bị ngừng bán** ở các khu vực bạn chọn, và người dùng **không bỏ tích được** các khu vực này ở cấu hình của từng sản phẩm. Đây là cách khoá nhanh cả một nhóm hàng, nhưng cũng dễ khoá quá tay — kiểm lại số sản phẩm trong danh mục trước khi áp.


!!! tip "Mẹo"

    Sản phẩm chỉ xếp được vào **danh mục cấp cuối**. Nếu một danh mục có cột **Số lượng danh mục cấp con** lớn hơn 0 thì nó không chọn được khi thêm sản phẩm — hãy chọn nhánh sâu hơn.



---

<p class="kw">Từ khóa tìm kiếm: danh mục sản phẩm, thêm danh mục, cây danh mục, danh mục cha, sửa danh mục, xoá danh mục</p>
