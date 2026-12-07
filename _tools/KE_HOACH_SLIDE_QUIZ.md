# Kế hoạch: slide trình chiếu + quiz cho phần Đào tạo

> **Đã thực hiện 07/12/2026.** Khác kế hoạch: tự viết khung trình chiếu (không dùng reveal.js), sơ đồ dựng bằng HTML thay Mermaid; chưa có mã QR (hiện địa chỉ quiz thay thế); bỏ dạng câu "Ai thực hiện" vì dễ gây tranh cãi.

Mục tiêu: giảng viên trình chiếu ngay trên site (không cần PowerPoint); học viên mở điện thoại/máy tính làm quiz theo đúng bài vừa học.
Văn phong người dùng cuối: không SRS, phiên bản, mã UC/BR, tên quyền kỹ thuật.

## 1. Hình thức slide

- **HTML slide bằng reveal.js**, bản thư viện chép vào `docs/slides/lib/` (chạy được trên GitHub Pages và khi không có Internet).
- Mỗi đối tượng một bộ: `docs/slides/tct.html`, `docs/slides/tinh.html` (Bưu điện tỉnh/xã), `docs/slides/diem-ban.html`.
  Thêm trang `docs/dao-tao/slide.md` liệt kê 3 bộ (nút "Trình chiếu", "Tải PDF") và nút trên trang chủ/trang Đào tạo.
- Giao diện theo màu site (xanh #005299, vàng #FDB813), khổ 16:9, phím `F` toàn màn hình, `S` ghi chú giảng viên, `?print-pdf` để in PDF.
- Sơ đồ: Mermaid vẽ trong slide (dọc, ít bước mỗi slide); ảnh màn hình lấy từ `docs/<nhóm>/img/`; video mở bằng liên kết sang trang hướng dẫn (không nhúng iframe trong slide để nhẹ).

## 2. Nội dung mỗi bộ (sinh tự động từ `_tools/daotao_data.json` + dữ liệu hướng dẫn)

1. Bìa (đối tượng, thời lượng), mục tiêu buổi học.
2. Tổng quan: hệ thống POS là gì → 4 cấp tổ chức → vai trò của chính đối tượng này → 6 quy tắc chung.
3. Với mỗi quy trình đối tượng tham gia (lấy theo lộ trình: ★ trước, rồi các quy trình còn lại; TCT/tỉnh/điểm bán khác nhau):
   - Slide mở đầu quy trình (mục tiêu, các cấp tham gia).
   - Sơ đồ luồng (tô màu theo cấp; bước của đối tượng được nhấn mạnh, bước của cấp khác làm mờ).
   - 1 slide cho mỗi bước *của đối tượng*: mục đích, cần có trước, kết quả, 1 ảnh màn hình tiêu biểu, lưu ý; ghi chú giảng viên chứa thao tác chi tiết.
   - Bước của cấp khác gom thành 1 slide "Cấp khác làm gì".
   - **Slide quiz giữa bài** (3–5 câu), kèm mã QR dẫn tới quiz của quy trình đó.
4. Tổng kết, quiz cuối buổi (QR), hỏi đáp.

Ước lượng: TCT ~90 slide, tỉnh/xã ~110, điểm bán ~60 (sẽ chốt theo dữ liệu thực).

## 3. Quiz

- **Trên slide**: câu hỏi hiện từng câu, giảng viên bấm để lật đáp án và giải thích (chế độ thảo luận cả lớp).
- **Học viên tự làm**: trang `docs/dao-tao/quiz/<doi-tuong>.md` và quiz theo từng quy trình `quiz/quy-trinh-NN.md`, dùng lại `quiz-data.js`/JS chấm điểm hiện có, thêm:
  - đảo câu + đảo phương án, chấm điểm, hiện giải thích, ngưỡng đạt 80 %;
  - lưu kết quả trong trình duyệt (localStorage), có nút "Tải kết quả" (ảnh/CSV) để nộp giảng viên — site tĩnh nên không thu điểm tập trung.
- **Nguồn câu hỏi**:
  1. Ngân hàng 203 câu hiện có (theo phân hệ) → gán vào quy trình qua trường `phan_he` của các bước; lọc bỏ câu còn chữ kỹ thuật.
  2. Câu tự sinh từ dữ liệu quy trình (chính xác theo dữ liệu): "Ai thực hiện bước…?", "Bước nào phải làm trước…?", "Kết quả của bước… là gì?", "Điều kiện cần trước khi…?".
  3. Mỗi quy trình mục tiêu ≥ 8 câu; mỗi đối tượng bài cuối 20 câu ngẫu nhiên từ các quy trình của mình.

## 4. Kỹ thuật

- Bộ sinh mới `_tools/build_slides.py` (gọi từ `build_site.py` như `build_daotao.py`), mẫu HTML `_tools/slide_template.html`.
- Sinh mã QR thành SVG (thư viện `segno`, thêm vào `requirements.txt`) trỏ tới `site_url` + đường dẫn quiz.
- Kiểm tra: build mkdocs không cảnh báo; mở từng bộ slide, chụp vài slide kiểm tra tràn chữ; quiz chấm đúng; rà chữ kỹ thuật.
- Xuất thêm PDF từng bộ (in từ trình duyệt bằng `?print-pdf`) để gửi trước cho học viên.

## 5. Thứ tự thực hiện

1. Dữ liệu quiz theo quy trình + câu tự sinh (`_tools/quiz_build.py`).
2. Khung reveal.js + mẫu giao diện; sinh bộ **Điểm bán** trước để duyệt mẫu.
3. Sinh bộ Bưu điện tỉnh/xã và Tổng công ty.
4. Trang quiz học viên + QR; trang danh sách slide; menu.
5. Kiểm tra hiển thị, rà thuật ngữ, cập nhật README.
