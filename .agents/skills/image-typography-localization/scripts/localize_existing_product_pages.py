"""Apply the approved Vietnamese UI/content corrections to local product pages.

The repository currently contains only the local SP35 and U100 detail pages.
This script intentionally edits those two files only; the /en copies remain the
English source of record.
"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]

META = {
    "sp35.html": {
        "description": "UROVO cung cấp các thiết bị đầu cuối Android chuyên nghiệp và giải pháp máy tính di động, kết hợp phần mềm doanh nghiệp tùy biến hiệu quả.",
        "keywords": "urovo, thiết bị đầu cuối Android, máy tính di động, SP35",
    },
    "u100.html": {
        "description": "U100 là thiết bị kiểm tra giá của UROVO, kết hợp RFID, thành viên và dịch vụ tự phục vụ trong một điểm tương tác tại kệ hàng.",
        "keywords": "urovo, thiết bị kiểm tra giá, RFID, U100, bán lẻ",
    },
}


REPLACEMENTS = (
    ("SoftPHệ điều hành", "SoftPOS"),
    ("PHệ điều hành", "hệ điều hành"),
    ("Non-financial", "Phi tài chính"),
    ("R7 Series", "Dòng R7"),
    ("FR7000 Series", "Dòng FR7000"),
    ("P8100P Series", "Dòng P8100P"),
    ("D81R Series", "Dòng D81R"),
    ("<i class=\"hot\">New</i>", "<i class=\"hot\">Mới</i>"),
    (">New<", ">Mới<"),
    ("Pioneer of mobile computers <br>\nand payment terminals manufacturer", "Tiên phong trong lĩnh vực máy tính di động<br>và thiết bị thanh toán"),
    (">Partner<", ">Đối tác<"),
    ("alt=\"Partner\"", "alt=\"Đối tác\""),
    ("Global - English", "Toàn cầu - Tiếng Anh"),
    (">English<", ">Tiếng Anh<"),
    (">Inquiry<", ">Yêu cầu<"),
    ("Inquiry Type ：", "Loại yêu cầu ："),
    ("Device ID", "Mã thiết bị"),
    (">Country：<", ">Quốc gia：<"),
    (">Country ：<", ">Quốc gia：<"),
    ("Be Urovo Partner", "Trở thành Đối tác UROVO"),
    ("Optional Accessories", "Phụ kiện tùy chọn"),
    (">OS<", ">Hệ điều hành<"),
    ('alt="OS"', 'alt="Hệ điều hành"'),
    (">Memory<", ">Bộ nhớ<"),
    ('alt="Memory"', 'alt="Bộ nhớ"'),
    (">Display<", ">Màn hình<"),
    ('alt="Display"', 'alt="Màn hình"'),
    (">Dimensions<", ">Kích thước<"),
    ('alt="Dimensions"', 'alt="Kích thước"'),
    (">Scanning<", ">Quét mã<"),
    ('alt="Scanning"', 'alt="Quét mã"'),
    (">Sensor<", ">Cảm biến<"),
    ('alt="Sensor"', 'alt="Cảm biến"'),
    (">Interface<", ">Giao diện kết nối<"),
    ('alt="Interface"', 'alt="Giao diện kết nối"'),
    (">Positioning<", ">Định vị<"),
    ('alt="Positioning"', 'alt="Định vị"'),
    (">Power<", ">Nguồn điện<"),
    ('alt="Power"', 'alt="Nguồn điện"'),
    (">Accessories<", ">Phụ kiện<"),
    ('alt="Accessories"', 'alt="Phụ kiện"'),
    (
        "* Please note that this introduction will be adjusted with the product updates, and the information is subject to change without prior notice.",
        "*Lưu ý: Nội dung giới thiệu sẽ được điều chỉnh theo cập nhật sản phẩm và thông tin có thể thay đổi mà không cần thông báo trước.",
    ),
    (
        "*Urovo is dedicated to protecting your personal data against unauthorized usage.\nYour information will not be shared. See our",
        "*UROVO cam kết bảo vệ dữ liệu cá nhân của bạn khỏi việc sử dụng trái phép.\nThông tin của bạn sẽ không được chia sẻ. Xem",
    ),
    ('value="Submit"', 'value="Gửi"'),
    ('value="Reset"', 'value="Đặt lại"'),
    (
        "If have purchased Urovo device, please provide the Device SN related with your inquiry. It will help us to quickly solve your problem.",
        "Nếu bạn đã mua thiết bị UROVO, vui lòng cung cấp số sê-ri liên quan đến yêu cầu. Thông tin này giúp chúng tôi hỗ trợ bạn nhanh hơn.",
    ),
)


def update_page(filename: str) -> bool:
    path = ROOT / filename
    source = path.read_text(encoding="utf-8")
    text = source
    text = re.sub(r'<html\s+lang="[^"]+"', '<html lang="vi"', text, count=1)
    meta = META[filename]
    text = re.sub(
        r'<meta name="description" content="[^"]*">',
        f'<meta name="description" content="{meta["description"]}">',
        text,
        count=1,
    )
    text = re.sub(
        r'<meta name="keywords" content="[^"]*">',
        f'<meta name="keywords" content="{meta["keywords"]}">',
        text,
        count=1,
    )
    text = re.sub(
        r'("description"\s*:\s*)"[^"]*"',
        lambda match: f'{match.group(1)}"{meta["description"]}"',
        text,
        count=1,
    )
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    if text == source:
        return False
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


if __name__ == "__main__":
    changed = [name for name in META if update_page(name)]
    print(f"Updated {len(changed)} local Vietnamese product pages: {', '.join(changed)}")
