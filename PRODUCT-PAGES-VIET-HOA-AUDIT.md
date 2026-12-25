# Audit Việt hóa trang sản phẩm

## Phạm vi hiện có trong repository

Repository hiện chỉ có hai trang chi tiết sản phẩm cục bộ:

- `sp35.html` — SP35, đã Việt hóa phần tiêu đề, nội dung tính năng, phụ kiện, thông số, biểu mẫu và metadata.
- `u100.html` — U100, đã Việt hóa phần tiêu đề, nội dung tính năng, phụ kiện, thông số, biểu mẫu và metadata.

`products.html` là trang danh mục. Các model khác trong menu hiện đang liên kết về `products.html`, chưa có file HTML chi tiết tương ứng trong workspace. Vì vậy không thể dịch chính xác 47 trang còn lại nếu chưa có source HTML và asset của từng trang; không tự dựng nội dung/specification khi chưa có nguồn.

## Các chỉnh sửa đã thực hiện

- Đặt `lang="vi"` cho SP35 và U100.
- Việt hóa metadata SEO, menu, nhãn thông số kỹ thuật, phụ kiện tùy chọn, biểu mẫu liên hệ, nút gửi/làm lại và thông báo quyền riêng tư.
- Giữ nguyên model, mã sản phẩm, số liệu, tiêu chuẩn, giao thức, tên thương hiệu và tên quốc gia.
- Giữ nguyên các nội dung nằm trong ảnh chụp màn hình thiết bị; đây là `product_screen_ui` và cần tài nguyên UI không chữ nếu muốn chỉnh tiếp.

## Cần bổ sung để làm hàng loạt

Mỗi model còn thiếu cần một file HTML gốc hoặc URL/source được phép sử dụng, cùng các asset riêng của trang. Sau khi nhận đủ source, quy trình sẽ là:

1. Lập manifest dịch cho từng trang.
2. Việt hóa HTML nhưng giữ nguyên model, thông số, logo và liên kết nội bộ.
3. Kiểm tra desktop/mobile, ảnh thiếu và chữ tiếng Anh còn sót.
4. Chỉ đưa từng trang vào production sau khi QC đạt.
