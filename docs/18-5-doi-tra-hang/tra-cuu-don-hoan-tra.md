---
title: "Tra cứu danh sách đơn hàng hoàn trả"
description: "Đổi trả hàng – Tra cứu danh sách đơn hàng hoàn trả"
---

# Tra cứu danh sách đơn hàng hoàn trả

<span class="doc-code">Hướng dẫn 18.5.6 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Cần biết trong kỳ có bao nhiêu đơn khách trả lại, tổng tiền hoàn là bao nhiêu, hoặc tra lại một đơn hoàn trả cụ thể. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1N44tbwTnsLhNjzLTGFS6miJE1WCQUpS6/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1N44tbwTnsLhNjzLTGFS6miJE1WCQUpS6/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

Bạn cần quyền xem đơn hàng. Nếu ở cấp trên điểm bán, hãy chọn điểm bán cần xem trước.

Danh sách đơn hoàn trả nằm ở menu **Đơn hàng** › **Đơn hàng đổi trả**, trên màn hình mang tiêu đề **Đơn hàng hoàn trả**:

![Màn hình Đơn hàng hoàn trả với bộ lọc và bảng danh sách](img/hd_15_man_hinh_don_hoan_tra.png){ loading=lazy }

Các trường của vùng bộ lọc như sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Phân loại đơn | Có | Lọc theo loại đơn hoàn trả. Mặc định **Tất cả** |
| **Ngày bắt đầu**, **Ngày kết thúc** | Không | Khoảng thời gian cần tra. Mặc định là kỳ gần nhất |
| **Mã đơn** | Không | Gõ mã đơn hoàn trả hoặc mã đơn gốc để tìm nhanh |
| Trạng thái | Không | Ô gợi ý **Chọn trạng thái**. Ba giá trị: **Chờ duyệt**, **Đã duyệt/hoàn thành**, **Từ chối** |

Bảng: Các trường của vùng bộ lọc màn hình Đơn hàng hoàn trả

## Các bước thực hiện


1. Mở màn hình theo đường dẫn menu ở trên.

2. Chọn khoảng thời gian cần tra ở hai ô **Ngày bắt đầu** và **Ngày kết thúc**.

    ![Hai ô Ngày bắt đầu và Ngày kết thúc trên hàng bộ lọc được khoanh](img/hd_16_o_khoang_ngay.png){ loading=lazy }

3. Gõ mã đơn vào ô **Mã đơn** nếu cần tra một đơn cụ thể.

    ![Ô Mã đơn trên hàng bộ lọc được khoanh](img/hd_17_o_ma_don.png){ loading=lazy }

4. Đọc bảng danh sách. Các cột như sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **STT** | Số thứ tự dòng |
    | **Mã đơn trả** | Mã của đơn hoàn trả, bấm vào để xem chi tiết |
    | **Mã đơn hàng** | Mã đơn gốc mà đơn trả này tham chiếu |
    | **Khách hàng** | Khách trả hàng |
    | **Số tiền hoàn** | Số tiền bưu cục đã hoàn cho khách |
    | **Trạng thái** | **Chờ duyệt**, **Hoàn thành** hoặc **Từ chối** |
    | **Ngày tạo** | Thời điểm lập đơn hoàn trả |
    | **Hành động** | Biểu tượng **i** mở chi tiết đơn hoàn trả. Dòng **Chờ duyệt** có thêm dấu tích xanh để phê duyệt và dấu nhân đỏ để từ chối, chỉ hiện với người có quyền duyệt |

    *Bảng: Các cột của bảng Danh sách hoàn trả*{ .tbl-cap }

5. Bấm **Xuất Excel** ở góc trên bên phải để tải danh sách theo bộ lọc hiện tại.

    ![Nút Xuất Excel ở góc trên bên phải màn hình Đơn hàng hoàn trả được khoanh](img/hd_18_nut_xuat_excel_hoan_tra.png){ loading=lazy }

## Kết quả

Bảng **Danh sách hoàn trả** hiển thị đúng những đơn khớp bộ lọc, kèm số đơn ở tiêu đề bảng. Tệp Excel tải về chứa cùng danh sách đó.

!!! warning "Lưu ý"

    Đơn có số tiền hoàn vượt ngưỡng cấu hình của đơn vị được xếp vào nhóm **tiền hoàn bất thường** và theo dõi riêng. Đơn của bạn nằm trong nhóm này thì hãy chuẩn bị giải thích lý do khi bộ phận nghiệp vụ hỏi tới.


!!! warning "Lưu ý"

    Bấm **Mã đơn hàng** để mở đơn gốc, bấm **Mã đơn trả** để mở đơn hoàn trả. Hai mã khác nhau và mở ra hai màn hình khác nhau — đừng lẫn khi đối chiếu số liệu.


!!! warning "Lưu ý"

    Tệp Excel lấy theo **bộ lọc đang áp**. Còn mã đơn trong ô **Mã đơn** mà bạn không để ý thì tệp chỉ có một dòng.


!!! warning "Lưu ý"

    Đơn ở trạng thái **Chờ duyệt** là đơn lập sau thời hạn cho phép trả và **chưa có hiệu lực**: hàng chưa vào kho, tiền chưa hoàn. Đừng cộng số tiền của những đơn này vào tổng tiền đã hoàn thực tế của kỳ.


!!! tip "Mẹo"

    Lọc **Chờ duyệt** để thấy các đơn đang treo cần người có thẩm quyền xử lý — xem công việc [Duyệt hoặc từ chối đơn hoàn trả quá hạn](../18-5-doi-tra-hang/duyet-don-hoan-qua-han.md). Bấm **Mã đơn trả** hoặc biểu tượng **i** để mở chi tiết — xem [Xem chi tiết một đơn hoàn trả](../18-5-doi-tra-hang/xem-chi-tiet-don-hoan-tra.md).


!!! tip "Mẹo"

    Cuối kỳ so tổng cột **Số tiền hoàn** với báo cáo doanh thu để biết tỉ lệ hàng trả lại. Tỉ lệ tăng bất thường thường là dấu hiệu chất lượng hàng hoặc khâu giao nhận có vấn đề.



---

<p class="kw">Từ khóa tìm kiếm: đơn hoàn trả, tra cứu đơn trả, danh sách đổi trả, xuất excel đơn trả, tiền hoàn</p>
