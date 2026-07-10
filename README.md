# Hà An Yoga — Tập Yoga Tại Nhà

Website bán hàng cho dịch vụ hướng dẫn tập yoga tại nhà theo lộ trình 90 ngày.

**Bản live:** https://cuongproai.github.io/yoga-tai-nha/

## Cấu trúc

- `index.html` — Trang chủ (landing page): hero, lộ trình 6 chặng, khóa học, gói 90 ngày, giới thiệu HLV, cảm nhận học viên, FAQ. Kèm JSON-LD (Organization + Product + FAQPage) cho Google.
- `hoc-vien.html` — Khu học viên: danh sách khóa học, banner mở khóa bằng mật mã, thanh tiến độ.
- `404.html` — Trang lỗi phong cách thiền (GitHub Pages tự dùng khi URL không tồn tại).
- `img/` — Bộ tranh thiền tối giản vẽ bằng code: `hero-zen.jpg`, `coach.jpg`, `og.jpg` (ảnh chia sẻ MXH).
- `tools/gen_images.py` — Script vẽ lại bộ tranh (cần Python 3 + Pillow, chạy: `python3 tools/gen_images.py`).
- `sitemap.xml`, `robots.txt` — SEO.

## Chạy thử

Mở trực tiếp `index.html` bằng trình duyệt — trang tĩnh thuần HTML/CSS/JS, không cần cài đặt.

## Trước khi bán thật, thay các thông tin mẫu

- Tên thương hiệu `Hà An Yoga` và tên HLV
- Số Zalo `09xx xxx xxx`, email `haanyoga@gmail.com`
- Giá, số bài học, đánh giá của từng khóa
- Ảnh thật của HLV (khung ảnh trong phần "Người đồng hành")
- Nối form "Nhập mật mã" với hệ thống học viên thật (hiện đang ở chế độ demo)
