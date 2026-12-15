# Quỹ “Vì những trái tim bé bỏng” — Website

Website của Quỹ “Vì những trái tim bé bỏng” (For Little Hearts Fund), QN, thành lập theo Quyết định số 315/UBND.
Tên miền: https://vinhungtraitimbebong.info (GitHub Pages, file `CNAME`).

## Cấu trúc
- `index.html`, `gioi-thieu.html`, `chuong-trinh.html`, `hoat-dong.html`, `kien-thuc.html`, `minh-bach.html`, `lien-he.html`, `404.html` — các trang, **được sinh ra tự động**
- `tools/build.py` — nơi chứa toàn bộ nội dung (Việt + Anh). Sửa nội dung ở đây rồi chạy `python3 tools/build.py`
- `css/style.css`, `js/main.js` — giao diện, menu di động, nút chuyển ngôn ngữ
- `robots.txt` — chặn công cụ tìm kiếm lập chỉ mục (mọi trang cũng có thẻ noindex); Google Ads vẫn kiểm tra được trang đích
- `docs/google-ad-grants.md` — ghi chú chuẩn bị hồ sơ Google Ad Grants

## Ghi chú
- Mỗi trang có đủ tiếng Việt và tiếng Anh; mặc định mở tiếng Anh (`DEFAULT_LANG` trong `tools/build.py`).
- Số điện thoại đang để trống (`PHONE_SHOW`, `PHONE_TEL` trong `tools/build.py`); điền vào là hiện ở mọi trang.
- Website không kêu gọi và không nhận đóng góp trực tuyến.
- Mẫu liên hệ gửi qua FormSubmit.co tới `lienhe@vinhungtraitimbebong.info`.
- Google Analytics (GA4) đang tắt: thay `G-XXXXXXXXXX` bằng Measurement ID thật trong `tools/build.py` rồi bỏ dấu chú thích.
