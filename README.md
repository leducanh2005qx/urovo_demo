# UROVO Vietnam — Bộ Website Hoàn Chỉnh

Thư mục này chứa toàn bộ website **8 trang** đã được gom gọn, khử trùng lặp tài nguyên và đặt **Tiếng Việt** làm ngôn ngữ chính, sẵn sàng chạy cục bộ hoặc triển khai lên hosting/server tĩnh.

## Cách chạy sản phẩm
- **Cách 1 (khuyên dùng):** Nhấp đúp vào `start.bat` để chạy máy chủ cục bộ (`http://localhost:8080/index.html`) và tự mở trình duyệt. *(Cần cài Python 3)*
- **Cách 2 (mở trực tiếp):** Nhấp đúp mở `index.html` bằng trình duyệt bất kỳ.
- **Cách 3 (deploy):** Tải toàn bộ nội dung thư mục này lên Netlify, Vercel, GitHub Pages, Nginx hoặc Apache.

## Cấu trúc thư mục
```text
./
├── index.html      # Trang chủ (Tiếng Việt - mặc định)
├── products.html   # Trung tâm sản phẩm
├── about.html      # Giới thiệu & Cột mốc phát triển
├── software.html   # Phần mềm & Công cụ UEE
├── service.html    # Dịch vụ & Hỗ trợ
├── partner.html    # Đối tác
├── contact.html    # Liên hệ & Phản hồi
├── blog.html       # Blog
├── en/             # Phiên bản tiếng Anh (7 trang) chuyển đổi từ menu Ngôn ngữ
├── assets/
│   ├── css/        # CSS dùng chung (13 file)
│   ├── js/         # JavaScript dùng chung (15 file)
│   └── images/     # Hình ảnh dùng chung đã khử trùng lặp (232 file)
├── start.bat       # Khởi chạy nhanh server cục bộ trên Windows
└── README.md
```

## Ghi chú
- Tất cả **8 trang** đã được nối liên kết nội bộ qua lại (`Trang chủ`, `Sản phẩm`, `Phần mềm`, `Dịch vụ`, `Đối tác`, `Giới thiệu`, `Liên hệ`, `Blog`).
- Toàn bộ nút **Liên hệ / Liên hệ chúng tôi / Phản hồi** đều dẫn trực tiếp đến `contact.html`.
- Bộ chuyển ngôn ngữ **Tiếng Việt ↔ English** hoạt động trực tiếp giữa các trang ở thư mục gốc và `en/`.
