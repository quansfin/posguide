# Hướng dẫn sử dụng hệ thống POS – trang web tài liệu

Trang tài liệu tĩnh (MkDocs Material) sinh từ bộ hướng dẫn thao tác `hdsh_tasks`:
53 nhóm chức năng, 355 hướng dẫn, 1.371 ảnh màn hình, 358 video, trang theo vai trò, hỏi đáp và bài kiểm tra;
kèm phần **Đào tạo**: tổng quan hệ thống, lộ trình học theo vai trò và 13 quy trình nghiệp vụ E2E có sơ đồ.

## Chạy trên máy (local)

```bash
cd /Users/quanngo/Working/SFIN/POS/HDSD
./chay.sh
```

Trình duyệt tự mở http://127.0.0.1:8000 (lần đầu tự cài môi trường `.venv`). Sửa tệp trong `docs/` thì trang tự tải lại. `Ctrl+C` để tắt.

Khi bộ hướng dẫn gốc `hdsh_tasks` trên Google Drive thay đổi (nội dung hoặc ảnh):

```bash
./cap_nhat.sh
```

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `docs/<nhóm>/index.md` | Trang nhóm: video tổng hợp + danh sách thao tác |
| `docs/<nhóm>/<thao-tác>.md` | Trang hướng dẫn từng thao tác (có video nếu có) |
| `docs/<nhóm>/img/` | Ảnh chụp màn hình của nhóm (chép tự động từ `hdsh_tasks/<nhóm>/screenshots/`) |
| `docs/vai-tro/` | Danh sách hướng dẫn theo vai trò (TCT, tỉnh, xã, điểm bán) |
| `docs/dao-tao/` | Phần đào tạo: `tong-quan.md`, `lo-trinh.md`, `quy-trinh-01..13.md` (sinh tự động) |
| `docs/slides/<đối tượng>/index.html` | Slide trình chiếu: `diem-ban`, `tinh`, `tct` (sinh tự động); khung `docs/slides/assets/` (viết tay) |
| `docs/dao-tao/quiz.md` + `docs/javascripts/quiz-e2e*.js` | Quiz theo quy trình / bài cuối theo đối tượng (dữ liệu sinh tự động, ứng dụng chấm viết tay) |
| `docs/hoi-dap.md`, `docs/kiem-tra.md` | Hỏi đáp và bài kiểm tra trắc nghiệm |
| `mkdocs.base.yml` | Cấu hình gốc (tên site, địa chỉ repo…) – **sửa ở đây** |
| `mkdocs.yml` | Sinh tự động (cấu hình gốc + menu) – không sửa tay |
| `_tools/build_site.py` | Bộ sinh trang từ `hdsh_tasks` (gọi luôn `build_daotao.py`) |
| `_tools/build_daotao.py` | Bộ sinh phần Đào tạo: nội dung trang tổng quan, sơ đồ quy trình, ghép bước ↔ hướng dẫn chi tiết |
| `_tools/build_slides.py` | Bộ sinh slide theo đối tượng + câu hỏi quiz (gọi từ `build_daotao.py`) |
| `_tools/daotao_data.json` | Dữ liệu 13 quy trình E2E (bước, mục đích, điều kiện, kết quả, lưu ý) và chương trình 2 ngày |
| `_tools/videos.json` | Danh sách video Google Drive (tên tệp + mã) |
| `_tools/danh_sach_anh_can_bo_sung.csv` | Danh sách ảnh theo trang, cột `da_co` đánh dấu ảnh đã có |

## Đưa lên GitHub Pages (lần đầu)

1. Tạo repo mới trên GitHub, ví dụ `huongdan-pos` (Public, hoặc Private nếu tài khoản có gói hỗ trợ Pages riêng tư).
2. Sửa `site_url`, `repo_url` trong `mkdocs.base.yml` theo tài khoản của bạn, rồi chạy lại bộ sinh (mục dưới) để cập nhật `mkdocs.yml`.
3. Đẩy mã lên:
   ```bash
   cd /Users/quanngo/Working/SFIN/POS/HDSD
   git init -b main
   git add .
   git commit -m "Trang hướng dẫn sử dụng hệ thống POS"
   git remote add origin https://github.com/quansfin/posguide.git
   git push -u origin main
   ```
4. Trên GitHub: **Settings › Pages › Build and deployment › Source = GitHub Actions**.
   Mỗi lần push lên `main`, workflow `.github/workflows/deploy.yml` tự build và xuất bản.
   Địa chỉ trang: `https://quansfin.github.io/posguide/`.


## Video

Video được nhúng trực tiếp từ thư mục Google Drive "HDSD video v2". Người xem chỉ phát được video khi
tệp/thư mục đang chia sẻ **"Bất kỳ ai có đường liên kết – Người xem"**. Nếu đổi quyền chia sẻ, video trên trang sẽ báo lỗi quyền truy cập.

Quy tắc ghép video theo tên tệp:

- `video_23_020_xxx.mp4` → hướng dẫn số 020 của nhóm 23.
- `video_32_010_030_xxx.mp4` → dùng chung cho các hướng dẫn 010–030 của nhóm 32 (hiện ở từng trang và trang nhóm).
- `video_04_3_nhap_kho.mp4`, `video_18_1_full_...mp4` → video tổng hợp, hiện ở trang nhóm.

Thêm video mới: cập nhật `_tools/videos.json` (mỗi dòng `{"title": tên tệp, "id": mã tệp trên Drive}`) rồi chạy lại bộ sinh.

## Ảnh chụp màn hình

Ảnh lấy từ `hdsh_tasks/<nhóm>/screenshots/` và được bộ sinh chép sang `docs/<nhóm>/img/` (chỉ chép tệp mới hoặc đã thay đổi).
Hiện có đủ 1.371 ảnh cho 1.430 vị trí ảnh. Thay ảnh: sửa trong `hdsh_tasks/<nhóm>/screenshots/` rồi chạy lại bộ sinh.
Nếu một ảnh bị thiếu, trang hiện khung "Ảnh minh họa đang cập nhật"; `_tools/danh_sach_anh_can_bo_sung.csv` liệt kê ảnh theo trang (cột `da_co`).

## Sinh lại trang khi bộ hướng dẫn `hdsh_tasks` thay đổi

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
python3 _tools/build_site.py "<đường dẫn hdsh_tasks>" . _tools/videos.json [thư_mục_digest_hỏi_đáp]   # hoặc ./cap_nhat.sh
.venv/bin/mkdocs serve        # xem thử tại http://127.0.0.1:8000
```

Bộ sinh chỉ ghi lại các tệp `.md` trong `docs/` và `mkdocs.yml`; ảnh trong `docs/**/img/`, CSS, JS được giữ nguyên.
Tham số thứ 4 (thư mục digest) dùng để sinh lại trang Hỏi đáp và Bài kiểm tra; bỏ trống thì hai trang hiện có được giữ nguyên.

## Phần đào tạo

- Nội dung trang **Tổng quan hệ thống** viết trực tiếp trong `_tools/build_daotao.py` (sửa ở đó rồi chạy lại bộ sinh).
- Bước, mô tả của 13 quy trình nằm ở `_tools/daotao_data.json`. Mỗi bước tự liên kết sang trang hướng dẫn chi tiết
  (theo nguồn tài liệu và tên thao tác); muốn chỉ định tay thì thêm vào `STEP_LINKS` trong `build_daotao.py`.
- Cấp thực hiện của từng bước (màu ô trên sơ đồ) suy ra từ người thực hiện; chỉnh tay qua `LANE_OVR`.
- Sơ đồ vẽ bằng Mermaid (khối ```` ```mermaid ````), trình duyệt tự vẽ khi mở trang.

## Slide trình chiếu và quiz

- Mở: tab **Đào tạo › Slide trình chiếu**, hoặc trực tiếp `http://127.0.0.1:8000/slides/diem-ban/` (`tinh/`, `tct/`).
- Phím: ←/→ chuyển slide, `F` toàn màn hình, `S` cửa sổ ghi chú giảng viên, `O` mục lục, `P` in/lưu PDF.
- Mỗi bộ (~50–60 slide): bìa → bản đồ buổi học → tổng quan dạng mô hình (POS là gì, 4 cấp + việc của bạn,
  hàng – tiền – dữ liệu, "Xác nhận thanh toán" cho điểm bán, 6 quy tắc) → mỗi quy trình: 1 slide workflow
  (ô biểu tượng zig-zag, tô màu theo cấp, bước của mình nổi bật) + 1–4 slide thẻ "Các bước của bạn" (2–3 thẻ có ảnh)
  + 1 câu hỏi nhanh kèm QR → bài kiểm tra cuối.
- Bố cục và nội dung hình: `_tools/slide_design.py` (biểu tượng lấy từ bộ Material Design Icons của mkdocs-material,
  bảng `STEP_ICON` gán biểu tượng theo từ khoá tên bước); ghi chú giảng viên (phím `S`) chứa đầy đủ mục đích, điều kiện, lưu ý, thao tác.
- Quiz: `dao-tao/quiz/#qt-06` (quy trình 6, 10 câu), `#dt-diem-ban` / `#dt-tinh` / `#dt-tct` (bài cuối 20 câu); đạt từ 80%,
  lịch sử lưu trên trình duyệt, nút **Tải kết quả (CSV)** để nộp giảng viên (site tĩnh nên không thu điểm tập trung).
- Câu hỏi = câu tự sinh từ dữ liệu quy trình (mục đích, kết quả, bước tiếp theo) + câu của ngân hàng hỏi đáp gán theo phân hệ.
- Sửa nội dung slide: sửa `_tools/build_slides.py` (văn bản tổng quan, thứ tự quy trình `ORDER`) hoặc dữ liệu quy trình, rồi chạy lại bộ sinh.
- **Mã QR** trên slide quiz (cần `segno`, đã có trong `.venv`) trỏ tới `site_url` trong `mkdocs.base.yml`.
  Sau khi sửa `site_url` thành địa chỉ GitHub Pages thật, chạy lại `./cap_nhat.sh` để QR trỏ đúng.
  Muốn học viên quét QR khi chạy trên máy giảng viên trong cùng mạng LAN:
  `QR_BASE=http://<IP-máy-giảng-viên>:8000/ ./cap_nhat.sh` rồi chạy server với `-a 0.0.0.0:8000`.

### Slide: nội dung loại trừ và ảnh cắt
- Slide **không** đưa nội dung bán chịu / bán nợ khách hàng và công nợ nhân viên: quy trình "Bán chịu…" bị bỏ, bước/lưu ý/câu hỏi khớp `BC_RE` trong `_tools/slide_design.py` bị lọc (công nợ NCC, nội bộ, vận chuyển vẫn giữ). Câu hỏi bị lọc có cờ `x` trong `quiz-e2e-data.js`, không vào bài kiểm tra cuối.
- Ảnh trong thẻ bước là ảnh **cắt sát vùng khoanh đỏ** (`_tools/crop_slide_images.py`, cần numpy + Pillow — python3 hệ thống macOS có sẵn), lưu ở `docs/slides/img/`. Ảnh gốc của trang hướng dẫn giữ nguyên.
- Phần **Tổng quan** của slide (`_tools/slide_overview.py`): Hệ thống POS là gì (hai cửa vào + kết nối HĐĐT, CAS, ngân hàng, cổng đăng nhập, vận chuyển) · Bản đồ 9 nhóm phân hệ (bấm mở hướng dẫn; nhóm của đối tượng tô vàng) · Cây tổ chức (SVG, tô cấp của đối tượng) · Việc của bạn · POS làm được gì (12 ô) · Một ngày làm việc với POS. Sửa nội dung ở các bảng `MODULES`, `HOT`, `CAN`, `DAY` đầu tệp.
