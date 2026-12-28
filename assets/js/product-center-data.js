/*
 * Local Product Center catalog.
 *
 * The catalog mirrors the product groups and models shown in UROVO's Product
 * Center. Keeping it local means the page does not call the original site's
 * AJAX endpoints when a visitor filters or scrolls through the products.
 */
window.UROVO_PRODUCT_CATEGORIES = [
  { id: "payment", label: "Thiết bị thanh toán", icon: "assets/images/101WK7zZN.png" },
  { id: "mobile", label: "Máy tính di động", icon: "assets/images/73PXdG5S.png" },
  { id: "rfid", label: "Thiết bị RFID", icon: "assets/images/702NfASd.png" },
  { id: "healthcare", label: "Thiết bị y tế", icon: "assets/images/120BxhwrN.png" },
  { id: "tablet", label: "Máy tính bảng", icon: "assets/images/101hywhfN.png" },
  { id: "scanner", label: "Máy quét mã vạch", icon: "assets/images/82DanDDM.png" },
  { id: "printer", label: "Máy in", icon: "assets/images/876WSrdG.png" }
];

window.UROVO_PRODUCT_DATA = [
  {
    id: "i9200",
    model: "i9200",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Máy POS thanh toán thông minh i9200",
    image: "assets/images/untitled.114.png",
    status: "Mới",
    summary: "Thiết bị POS Android cho thanh toán và vận hành tại điểm bán.",
    specs: ["POS Android", "Thanh toán thẻ, NFC và QR"],
    featured: true
  },
  {
    id: "i9200-non-financial",
    model: "i9200 (Phi tài chính)",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị POS phi tài chính i9200",
    image: "assets/images/正面.414.png",
    status: "Mới",
    summary: "Phiên bản i9200 dành cho các quy trình bán hàng và dịch vụ không xử lý thanh toán tài chính.",
    specs: ["Thiết kế gọn nhẹ", "Hiệu năng cho điểm bán"]
  },
  {
    id: "i5300",
    model: "i5300",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị thanh toán i5300",
    image: "assets/images/113pepmAs.jpg",
    status: "Mới",
    summary: "Thiết bị thanh toán di động cho cửa hàng và dịch vụ tại hiện trường.",
    specs: ["Thiết bị thanh toán di động", "Kết nối không dây"]
  },
  {
    id: "i9100",
    model: "i9100",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị thanh toán i9100",
    image: "assets/images/72Qh7jdC.png",
    summary: "Thiết bị POS có màn hình cảm ứng lớn, máy in nhiệt và tùy chọn đầu đọc vân tay.",
    specs: ["Màn hình cảm ứng lớn", "Máy in nhiệt tùy chọn đầu đọc vân tay"]
  },
  {
    id: "i9000s",
    model: "i9000S",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị thanh toán i9000S",
    image: "assets/images/48HszHE4.png",
    summary: "Thiết bị POS di động cho giao dịch và phục vụ khách hàng.",
    specs: ["POS di động", "Hỗ trợ nghiệp vụ bán hàng"]
  },
  {
    id: "i5000",
    model: "i5000",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị POS Android i5000",
    image: "assets/images/50sK3Ge7.png",
    summary: "POS Android di động với bàn phím vật lý cho thao tác thanh toán nhanh.",
    specs: ["POS Android di động", "Bàn phím vật lý"]
  },
  {
    id: "q200",
    model: "Q200",
    category: "payment",
    subcategory: "Thiết bị thanh toán",
    title: "Thiết bị thanh toán Q200",
    image: "assets/images/88fTSQQm.png",
    summary: "Thiết bị thanh toán nhỏ gọn cho các quầy và điểm bán.",
    specs: ["Thiết kế nhỏ gọn", "Thanh toán tại điểm bán"]
  },
  {
    id: "sp35",
    model: "SP35",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Thiết bị mua sắm cá nhân SP35",
    image: "assets/images/83zc5EEn.png",
    status: "Mới",
    summary: "Thiết bị mua sắm cá nhân cho quét sản phẩm, định vị trong cửa hàng và tự thanh toán.",
    specs: ["Android 15", "Wi‑Fi 6E • 1D/2D • IP65"],
    detailUrl: "sp35.html",
    detailLabel: "Mở trang chi tiết",
    featured: true,
    technical: [
      ["CPU", "Octa-core 2.9 GHz", "assets/product-images/sp35/77Wsc3y7.webp"],
      ["Bộ nhớ", "6 GB RAM / 64 GB ROM", "assets/product-images/sp35/664ritXc.webp"],
      ["Màn hình", "5,0 inch • 1280 × 720", "assets/product-images/sp35/605QSmK7.webp"],
      ["Quét", "Đầu quét mã vạch 1D/2D", "assets/product-images/sp35/78RSB2Rm.webp"],
      ["Pin", "3,6 V • 4.900 mAh tiêu chuẩn", "assets/product-images/sp35/95sCQ73G.webp"],
      ["Kết nối", "Wi‑Fi 6E • Bluetooth 5.3", "assets/product-images/sp35/66mRFixM.webp"],
      ["Bảo vệ", "IP65 • chống rơi 1,5 m", "assets/product-images/sp35/1128xhxKW.webp"],
      ["Kích thước", "217,5 × 73 × 19 mm", "assets/product-images/sp35/67rEpRnT.webp"]
    ]
  },
  {
    id: "dt610",
    model: "DT610",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động doanh nghiệp DT610",
    image: "assets/images/74QpW3dy.png",
    status: "Mới",
    summary: "Máy tính di động doanh nghiệp cho bán lẻ, kho vận và thu thập dữ liệu.",
    specs: ["Máy tính di động doanh nghiệp", "Quét mã vạch tại hiện trường"],
    featured: true
  },
  {
    id: "dt66",
    model: "DT66",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động DT66",
    image: "assets/images/84scX2t8.jpg",
    status: "Mới",
    summary: "Thiết bị cầm tay bền chắc cho các nghiệp vụ cần di chuyển liên tục.",
    specs: ["Máy tính di động bền chắc", "Thu thập dữ liệu doanh nghiệp"]
  },
  {
    id: "dt630",
    model: "DT630",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động DT630",
    image: "assets/images/60GCkYZ2.png",
    status: "Mới",
    summary: "Thiết bị cầm tay doanh nghiệp cho kho, cửa hàng và vận hành ngoài hiện trường.",
    specs: ["Thiết bị cầm tay doanh nghiệp", "Quét và đồng bộ dữ liệu"]
  },
  {
    id: "rt30",
    model: "RT30",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động RT30",
    image: "assets/images/正面.508 小尺寸.png",
    status: "Mới",
    summary: "Thiết bị di động cho bán lẻ, logistics và các quy trình vận hành cần độ bền.",
    specs: ["Máy tính di động doanh nghiệp", "Thiết kế cho môi trường vận hành"]
  },
  {
    id: "dt50",
    model: "DT50",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động DT50",
    image: "assets/images/94xk3tGr.jpg",
    summary: "Nền tảng máy tính di động cho quản lý kho, giao nhận và bán lẻ.",
    specs: ["Máy tính di động cầm tay", "Quản lý kho và giao nhận"]
  },
  {
    id: "ct48c",
    model: "CT48C",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động CT48C",
    image: "assets/images/160106EkbfJm.png",
    summary: "Thiết bị cầm tay cho các ứng dụng thu thập dữ liệu và quản lý công việc.",
    specs: ["Máy tính di động cầm tay", "Thu thập dữ liệu tại hiện trường"]
  },
  {
    id: "ct58c",
    model: "CT58C",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động CT58C",
    image: "assets/images/7007C8nTP6.png",
    summary: "Thiết bị di động cho kho vận, bán lẻ và các nghiệp vụ doanh nghiệp.",
    specs: ["Thiết bị cầm tay doanh nghiệp", "Làm việc trong môi trường vận hành"]
  },
  {
    id: "dt50-5g",
    model: "DT50 5G",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động DT50 5G",
    image: "assets/images/6007xNxfXn.png",
    summary: "Máy tính di động có kết nối 5G cho các quy trình cần đồng bộ dữ liệu liên tục.",
    specs: ["Kết nối 5G", "Máy tính di động doanh nghiệp"]
  },
  {
    id: "dt40",
    model: "DT40",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động DT40",
    image: "assets/images/105z5WRfn.jpg",
    summary: "Thiết bị cầm tay cho vận hành kho, giao nhận và bán lẻ.",
    specs: ["Máy tính di động cầm tay", "Quét mã và quản lý công việc"]
  },
  {
    id: "rt40s",
    model: "RT40S",
    category: "mobile",
    subcategory: "Máy tính di động cầm tay",
    title: "Máy tính di động RT40S",
    image: "assets/images/94rpKamm.png",
    summary: "Thiết bị di động bền chắc cho các tác vụ vận hành doanh nghiệp.",
    specs: ["Máy tính di động doanh nghiệp", "Thu thập dữ liệu tại hiện trường"]
  },
  {
    id: "u2s",
    model: "U2S",
    category: "mobile",
    subcategory: "Máy tính đeo tay",
    title: "Máy tính đeo tay U2S",
    image: "assets/images/68iY7Td4.png",
    status: "Mới",
    summary: "Thiết bị đeo tay giúp người dùng thao tác rảnh tay trong kho và vận hành.",
    specs: ["Thiết kế đeo tay", "Thao tác rảnh tay"]
  },
  {
    id: "r7-series",
    model: "Dòng R7",
    category: "mobile",
    subcategory: "Máy tính đeo tay",
    title: "Máy tính đeo tay dòng R7",
    image: "assets/images/0944037YW2Cb.png",
    summary: "Dòng máy tính đeo tay cho nghiệp vụ cần di chuyển và thao tác liên tục.",
    specs: ["Máy tính đeo tay", "Hỗ trợ vận hành rảnh tay"]
  },
  {
    id: "dt50p-lite",
    model: "DT50P Lite",
    category: "rfid",
    subcategory: "Đầu đọc RFID cầm tay",
    title: "Đầu đọc RFID UHF cầm tay DT50P Lite",
    image: "assets/images/78YSmpjZ.jpg",
    status: "Mới",
    summary: "Đầu đọc RFID UHF cầm tay gọn nhẹ cho nhận diện và kiểm kê hàng hóa.",
    specs: ["RFID UHF cầm tay", "Kiểm kê và theo dõi tài sản"],
    featured: true
  },
  {
    id: "dt50-p",
    model: "DT50(P)",
    category: "rfid",
    subcategory: "Đầu đọc RFID cầm tay",
    title: "Đầu đọc RFID cầm tay DT50(P)",
    image: "assets/images/124XQhMDQ.png",
    summary: "Thiết bị RFID cầm tay cho nhận diện hàng hóa và quản lý tồn kho.",
    specs: ["Đầu đọc RFID cầm tay", "Nhận diện hàng hóa"]
  },
  {
    id: "dt50-d",
    model: "DT50(D)",
    category: "rfid",
    subcategory: "Đầu đọc RFID cầm tay",
    title: "Đầu đọc RFID cầm tay DT50(D)",
    image: "assets/images/123WBPwkC.png",
    summary: "Thiết bị RFID cầm tay phục vụ kiểm kê và theo dõi tài sản.",
    specs: ["Đầu đọc RFID cầm tay", "Kiểm kê tại hiện trường"]
  },
  {
    id: "fr7000-series",
    model: "Dòng FR7000",
    category: "rfid",
    subcategory: "Đầu đọc RFID cố định",
    title: "Đầu đọc RFID cố định dòng FR7000",
    image: "assets/images/92tsMEaj.png",
    status: "Mới",
    summary: "Đầu đọc RFID cố định cho các điểm kiểm soát, cổng đọc và dây chuyền.",
    specs: ["RFID cố định", "Theo dõi hàng hóa và tài sản"]
  },
  {
    id: "fr2000",
    model: "FR2000",
    category: "rfid",
    subcategory: "Đầu đọc RFID cố định",
    title: "Đầu đọc RFID cố định FR2000",
    image: "assets/images/120836eHRMXf.jpg",
    status: "Mới",
    summary: "Thiết bị RFID cố định cho nhận diện tự động trong vận hành doanh nghiệp.",
    specs: ["RFID cố định", "Đọc thẻ tại khu vực kiểm soát"]
  },
  {
    id: "fr1000",
    model: "FR1000",
    category: "rfid",
    subcategory: "Đầu đọc RFID cố định",
    title: "Đầu đọc RFID cố định FR1000",
    image: "assets/images/095346tce3CS.png",
    summary: "Đầu đọc RFID cố định cho các ứng dụng nhận diện và quản lý tài sản.",
    specs: ["RFID cố định", "Nhận diện tự động"]
  },
  {
    id: "rfg91",
    model: "RFG91",
    category: "rfid",
    subcategory: "Đầu đọc RFID gắn kèm (Sled)",
    title: "Đầu đọc RFID Sled RFG91",
    image: "assets/images/110202PB2BFR.png",
    status: "Mới",
    summary: "RFID Sled giúp mở rộng khả năng đọc UHF cho thiết bị di động.",
    specs: ["RFID Sled", "Mở rộng khả năng đọc UHF"]
  },
  {
    id: "k388-pro",
    model: "K388 Pro",
    category: "rfid",
    subcategory: "Máy in RFID",
    title: "Máy in RFID K388 Pro",
    image: "assets/images/94m3PXQK.jpg",
    status: "Mới",
    summary: "Máy in RFID cho in và mã hóa nhãn trong chuỗi cung ứng.",
    specs: ["Máy in RFID", "In và mã hóa nhãn RFID"]
  },
  {
    id: "d81r-series",
    model: "Dòng D81R",
    category: "rfid",
    subcategory: "Máy in RFID",
    title: "Máy in RFID dòng D81R",
    image: "assets/images/75XDhJk5.png",
    status: "Mới",
    summary: "Dòng máy in RFID cho các quy trình in nhãn và quản lý hàng hóa.",
    specs: ["Máy in RFID", "In nhãn cho chuỗi cung ứng"]
  },
  {
    id: "urovo-healthcare",
    model: "UROVO Healthcare",
    category: "healthcare",
    subcategory: "Thiết bị y tế",
    title: "Thiết bị y tế UROVO",
    image: "assets/images/86aCzfWG.png",
    summary: "Thiết bị di động chuyên dụng hỗ trợ số hóa quy trình chăm sóc và vận hành y tế.",
    specs: ["Thiết bị di động chuyên dụng", "Quy trình chăm sóc y tế"]
  },
  {
    id: "u100",
    model: "U100",
    category: "tablet",
    subcategory: "Máy tính bảng",
    title: "Máy kiểm tra giá U100",
    image: "assets/images/87zT54nt.png",
    status: "Mới",
    summary: "Thiết bị kiểm tra giá tại kệ với màn hình 10,1 inch, quét mã và tùy chọn RFID UHF.",
    specs: ["Android 13 • 10,1 inch", "Quét 1D/2D • NFC • PoE"],
    detailUrl: "u100.html",
    detailLabel: "Mở trang chi tiết",
    featured: true,
    technical: [
      ["CPU", "Quad-core A53 2.0 GHz", "assets/product-images/u100/77Wsc3y7.webp"],
      ["Bộ nhớ", "3 GB RAM / 32 GB ROM", "assets/product-images/u100/664ritXc.webp"],
      ["Màn hình", "10,1 inch • 800 × 1280 • 300 nits", "assets/product-images/u100/605QSmK7.webp"],
      ["Quét", "Tích hợp quét mã vạch 1D/2D", "assets/product-images/u100/78RSB2Rm.webp"],
      ["Camera", "Camera tự động lấy nét 8 MP", "assets/product-images/u100/1084WfsNM.webp"],
      ["RFID UHF", "Tùy chọn, khoảng đọc mặc định 20 cm", "assets/product-images/u100/102BttKzA.webp"],
      ["Nguồn", "Adapter 12 V/2 A • tương thích PoE", "assets/product-images/u100/4405hGjMDm.webp"],
      ["Kích thước", "248,8 × 214,2 × 48 mm • 710 g", "assets/product-images/u100/67rEpRnT.webp"]
    ]
  },
  {
    id: "p8100-4g",
    model: "P8100 4G",
    category: "tablet",
    subcategory: "Máy tính bảng",
    title: "Máy tính bảng doanh nghiệp P8100 4G",
    image: "assets/images/836CQh6F.png",
    summary: "Máy tính bảng doanh nghiệp có kết nối di động cho nhiều môi trường vận hành.",
    specs: ["Máy tính bảng doanh nghiệp", "Kết nối 4G"]
  },
  {
    id: "p8100p-series",
    model: "Dòng P8100P",
    category: "tablet",
    subcategory: "Máy tính bảng",
    title: "Máy tính bảng dòng P8100P",
    image: "assets/images/63YwEfh5.jpg",
    summary: "Dòng máy tính bảng bền chắc cho triển khai tại cửa hàng, kho và hiện trường.",
    specs: ["Máy tính bảng bền chắc", "Vận hành doanh nghiệp"]
  },
  {
    id: "k180",
    model: "K180",
    category: "scanner",
    subcategory: "Máy quét mã vạch",
    title: "Máy quét mã vạch không dây K180",
    image: "assets/images/094903NeJBb7.png",
    status: "Mới",
    summary: "Máy quét mã vạch không dây cho bán lẻ, kho và quầy thanh toán.",
    specs: ["Quét mã vạch 1D/2D", "Kết nối không dây"],
    featured: true
  },
  {
    id: "k200",
    model: "K200",
    category: "scanner",
    subcategory: "Máy quét mã vạch",
    title: "Máy quét mã vạch K200",
    image: "assets/images/65fxs3N2.png",
    status: "Mới",
    summary: "Máy quét mã vạch cho các nghiệp vụ bán hàng và thu thập dữ liệu.",
    specs: ["Máy quét mã vạch", "Thu thập dữ liệu tại quầy"]
  },
  {
    id: "k220",
    model: "K220",
    category: "scanner",
    subcategory: "Máy quét mã vạch",
    title: "Máy quét mã vạch K220",
    image: "assets/images/744C4mJ7.jpg",
    summary: "Máy quét mã vạch cho môi trường bán lẻ và vận hành doanh nghiệp.",
    specs: ["Máy quét mã vạch", "Quét nhanh tại điểm bán"]
  },
  {
    id: "k329",
    model: "K329",
    category: "printer",
    subcategory: "Máy in di động",
    title: "Máy in di động K329",
    image: "assets/images/91d4p8SM.png",
    summary: "Máy in di động cho biên nhận, tem nhãn và chứng từ tại hiện trường.",
    specs: ["Máy in di động", "In tại hiện trường"]
  },
  {
    id: "k419",
    model: "K419",
    category: "printer",
    subcategory: "Máy in di động",
    title: "Máy in di động K419",
    image: "assets/images/72MyRHp4.png",
    summary: "Máy in di động hỗ trợ các quy trình bán hàng, giao nhận và dịch vụ.",
    specs: ["Máy in di động", "In biên nhận và tem nhãn"]
  }
];
