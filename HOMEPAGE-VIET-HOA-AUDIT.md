# Kiểm tra Việt hóa trang chủ

Phạm vi kiểm tra: `index.html` bản tiếng Việt, gồm banner desktop, banner mobile, slider nội dung, ảnh tin tức và các ảnh sản phẩm được gọi trực tiếp trên trang chủ.

## Đã xử lý

Chữ quảng bá tiếng Anh trong các ảnh banner sau đã được xử lý trên bản sao dành riêng cho trang tiếng Việt tại `assets/images/vi-home/`. Phần chữ marketing được loại khỏi ảnh nền bằng xử lý ảnh thủ công, sau đó dựng lại bằng HTML/CSS đúng vùng chữ và tỷ lệ của bố cục gốc. Không dùng mảng nền lớn để đè lên banner; ảnh sản phẩm, logo chứng nhận và tỷ lệ thiết kế được giữ nguyên, không kéo méo hoặc thay thế bằng ảnh AI:

- `assets/images/90cGGyH8.png` và `78tR2QYB.png` — DT610.
- `assets/images/93Jbf2rY.png` và `0922002bH2pK.jpg` — SP35.
- `assets/images/105n2jemD.png` và `6407Ki8saD.png` — RFID / Impinj Gen2X.
- `assets/images/694xTdMa.png` và `126wiDNzw.png` — Android Enterprise.
- `assets/images/96bctC26.png` và `96bctC26.webp` — DT630.
- `assets/images/2907NH7JYC.png` và `68S4E2Cz.png` — U100.
- `assets/images/0930043fXfGP.png` và `51rH8tSS.jpg` — K388 Pro.
- `assets/images/3704BAtHtM.png` và `140202eixtGs.png` — RFG91.
- `assets/images/banner-1920×780(1).jpg` và `banner-750×1180(1).jpg` — i9200.
- `assets/images/968cbn5a.png` — ảnh tin UPad.
- `assets/images/122j2WKDt.png` — ảnh tin DT50.

## Phân loại nội dung

### Văn bản HTML

Các tiêu đề, mô tả, điều hướng và nội dung hiển thị trực tiếp trên trang chủ đã là tiếng Việt. Phần copy mới cho banner nằm trong `index.html` và kiểu hiển thị nằm trong `assets/css/home-vietnamese.css`.

### Văn bản nằm trong hình ảnh

Các bản ảnh `vi-home` là bản sao đã loại phần slogan/mô tả marketing tiếng Anh, còn sản phẩm thật, logo thương hiệu/chứng nhận và bố cục hình nền vẫn được giữ lại. Lớp HTML/CSS trong `index.html` chỉ đặt chữ Việt vào đúng vị trí tương ứng, không chồng một hộp lớn lên ảnh.

### Văn bản nằm trong video

Trang chủ không chứa thẻ `<video>`, file video, iframe YouTube hoặc Vimeo. Mục “Video” chỉ là một thẻ hình ảnh liên kết đến `blog.html`.

### Tên thương hiệu, model và thuật ngữ giữ nguyên

`UROVO`, `DT610`, `DT630`, `SP35`, `U100`, `K388 Pro`, `RFG91`, `i9200`, `DT50`, `UPad`, `Impinj`, `Gen2X`, `Android Enterprise`, `Google Mobile Services`, `ARCore`, `EMVCo`, `Qualcomm`, `RAIN Alliance`, `RFID`, `NFC`, `OCR`, `AI`, `5G`, `IP68` và các tên sự kiện/địa điểm chính thức được giữ nguyên.

## Tài nguyên cần chỉnh thủ công nếu muốn Việt hóa cả giao diện nằm bên trong màn hình sản phẩm

Đây không phải slogan của trang mà là chữ nằm trong ảnh chụp màn hình thiết bị; muốn sửa đúng cần có ảnh UI gốc không chứa chữ hoặc file thiết kế gốc:

- `assets/images/5008CXzsNA.png` — màn hình SP35 có `USTORE`, `HELLO`, `Pick me up to get started`.
- `assets/images/6007xNxfXn.png` — màn hình thiết bị có các nhãn ứng dụng như `Enterprise Launcher`, `Gallery`, `Phone`, `Scanwedge`, `WiFi Diag` và `Battery Manager`.
- `assets/images/7007C8nTP6.png` — màn hình CT58C có các nhãn ứng dụng tiếng Anh tương tự.
- `assets/images/90cGGyH8.png` và `78tR2QYB.png` — chữ ngày/giờ và thao tác trên màn hình DT610; các logo chứng nhận được giữ nguyên.
- `assets/images/2907NH7JYC.png` và `68S4E2Cz.png` — chữ trong giao diện cửa hàng hiển thị trên màn hình U100.
- `assets/images/122j2WKDt.png` — chữ trong giao diện Android trên thiết bị DT50.
- `assets/images/NRF27 NYC.png` và `assets/images/NRF2027_%E7%AB%96%E7%89%88Banner_602x954.png` — tên chính thức `NRF’27`, `Retail’s Big Show`, địa điểm và gian hàng; hiện giữ nguyên vì là thông tin sự kiện/địa danh chính thức.

Nếu có file thiết kế gốc không chữ cho các tài nguyên cuối danh sách, có thể thay phần ảnh UI bằng bản đó rồi tiếp tục dựng chữ tiếng Việt bằng HTML/CSS mà không ảnh hưởng đến sản phẩm thật.

## QC bản render trực tiếp — 25/12/2026

- Đã render và kiểm tra 19 banner desktop/mobile trong `assets/images/vi-home/`.
- Kích thước và tỷ lệ từng ảnh được giữ nguyên theo artwork gốc; không kéo méo sản phẩm, người mẫu, logo hoặc biểu tượng chứng nhận.
- Chữ marketing tiếng Việt được dựng trực tiếp vào bản artwork riêng theo đúng vị trí, màu và cấu trúc ban đầu.
- Lớp chữ HTML vẫn được giữ trong `index.html` cho ngữ nghĩa/trợ năng nhưng đã ẩn bằng `assets/css/home-vietnamese.css`, vì vậy không còn lớp chữ hoặc hộp nền thứ hai chồng lên banner.
- Các tên `UROVO`, model, mã sản phẩm, RFID/Impinj Gen2X, Android Enterprise và chữ trong màn hình sản phẩm/chứng nhận được giữ nguyên theo quy tắc bảo vệ thuật ngữ.
- Manifest kết quả: `assets/images/vi-home/homepage-vi.translations.json`.

## NRF2027

- Banner desktop/mobile NRF2027 đã có bản Việt hóa tại `assets/images/vi-home/vi-nrf-desktop.webp` và `assets/images/vi-home/vi-nrf-mobile.webp`.
- Banner giữ nguyên `NRF2027`, `NRF’27`, `Retail’s Big Show`, UROVO, ngày sự kiện, tên địa điểm chính thức và mã gian hàng; phần mô tả, ngày và địa điểm hiển thị chính đã được dàn lại bằng tiếng Việt.
- Các banner NRF trên `index.html` hiện liên kết đến trang nội bộ `nrf.html`, không còn trỏ trực tiếp tới ảnh remote.
