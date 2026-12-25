"""Render Vietnamese homepage banner copy without changing product artwork.

The script uses the already cleaned artwork copies in assets/images/vi-home for
simple backgrounds. For banners where the first pass removed too much artwork,
it starts from the untouched source and inpaints only the known text boxes.
Outputs are written to assets/images/vi-home-v2 for visual review before the
site references are switched.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[4]
SOURCE_DIR = ROOT / "assets" / "images"
BASE_DIR = SOURCE_DIR / "vi-home"
OUTPUT_DIR = SOURCE_DIR / "vi-home-v2"

FONT_DIR = Path(r"C:\Windows\Fonts")
FONT_FILES = {
    "regular": FONT_DIR / "arial.ttf",
    "bold": FONT_DIR / "arialbd.ttf",
    "italic": FONT_DIR / "ariali.ttf",
    "bold_italic": FONT_DIR / "arialbi.ttf",
}


def load_image(relative: str) -> Image.Image:
    return Image.open(SOURCE_DIR / relative).convert("RGB")


def load_base(output_name: str) -> Image.Image:
    return Image.open(BASE_DIR / output_name).convert("RGB")


def font(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    path = FONT_FILES.get(weight, FONT_FILES["regular"])
    if not path.exists():
        path = FONT_FILES["regular"]
    return ImageFont.truetype(str(path), int(size))


def fit_font(draw: ImageDraw.ImageDraw, text: str, size: int, max_width: int, weight: str) -> ImageFont.FreeTypeFont:
    candidate = int(size)
    while candidate > 10:
        current = font(candidate, weight)
        widths = [draw.textbbox((0, 0), line, font=current)[2] for line in text.split("\n")]
        if max(widths, default=0) <= max_width:
            return current
        candidate -= 1
    return font(10, weight)


def draw_text(
    image: Image.Image,
    text: str,
    xy: tuple[int, int],
    size: int,
    fill: str | tuple[int, int, int],
    weight: str = "regular",
    max_width: int | None = None,
    spacing: int = 6,
) -> None:
    drawer = ImageDraw.Draw(image)
    selected = fit_font(drawer, text, size, max_width, weight) if max_width else font(size, weight)
    drawer.multiline_text(xy, text, font=selected, fill=fill, spacing=spacing)


def draw_center(
    image: Image.Image,
    text: str,
    center_x: int,
    y: int,
    size: int,
    fill: str | tuple[int, int, int],
    weight: str = "regular",
    max_width: int | None = None,
) -> None:
    drawer = ImageDraw.Draw(image)
    selected = fit_font(drawer, text, size, max_width, weight) if max_width else font(size, weight)
    box = drawer.multiline_textbbox((0, 0), text, font=selected, spacing=6, align="center")
    x = center_x - (box[2] - box[0]) // 2
    drawer.multiline_text((x, y), text, font=selected, fill=fill, spacing=6, align="center")


def inpaint(
    image: Image.Image,
    boxes: list[tuple[int, int, int, int]],
    radius: float = 3.0,
    method: int = cv2.INPAINT_TELEA,
) -> Image.Image:
    """Repair only the supplied text boxes using OpenCV's local inpainting."""
    rgb = np.asarray(image.convert("RGB"))
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    mask = np.zeros((rgb.shape[0], rgb.shape[1]), dtype=np.uint8)
    for left, top, right, bottom in boxes:
        cv2.rectangle(mask, (left, top), (right, bottom), 255, thickness=-1)
    repaired = cv2.inpaint(bgr, mask, radius, method)
    return Image.fromarray(cv2.cvtColor(repaired, cv2.COLOR_BGR2RGB))


def inpaint_text(
    image: Image.Image,
    regions: list[tuple[int, int, int, int]],
    pad: int = 2,
    clip_polygon: list[tuple[int, int]] | None = None,
) -> Image.Image:
    """Remove only bright text pixels inside safe regions.

    This is narrower than rectangular inpainting. It is important for the K388
    mobile banner because the photo boundary runs immediately beside the copy.
    """
    rgb = np.asarray(image.convert("RGB"))
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    mask = np.zeros((rgb.shape[0], rgb.shape[1]), dtype=np.uint8)
    for left, top, right, bottom in regions:
        crop = bgr[top:bottom, left:right]
        blue, green, red = cv2.split(crop)
        high = np.maximum(np.maximum(red, green), blue)
        low = np.minimum(np.minimum(red, green), blue)
        neutral = (red > 35) & (green > 80) & (blue > 80) & ((high - low) < 130)
        yellow = (red > 35) & (green > 70) & ((red.astype(np.int16) - blue.astype(np.int16)) > 20)
        local = ((neutral | yellow).astype(np.uint8) * 255)
        if pad:
            kernel = np.ones((pad * 2 + 1, pad * 2 + 1), np.uint8)
            local = cv2.dilate(local, kernel, iterations=1)
        mask[top:bottom, left:right] = np.maximum(mask[top:bottom, left:right], local)
    if clip_polygon:
        clip = np.zeros_like(mask)
        polygon = np.asarray(clip_polygon, dtype=np.int32)
        cv2.fillPoly(clip, [polygon], 255)
        mask = cv2.bitwise_and(mask, clip)
    repaired = cv2.inpaint(bgr, mask, 3.0, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(repaired, cv2.COLOR_BGR2RGB))


def save(image: Image.Image, output_name: str) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    image.save(OUTPUT_DIR / output_name, format="WEBP", quality=98, method=6)


def job_dt610_desktop() -> Image.Image:
    image = load_base("vi-dt610-desktop.webp")
    draw_text(image, "DT610", (320, 325), 98, "#08a4e5", "bold")
    draw_text(image, "Một nền tảng. Hai thiết kế.", (320, 445), 30, "#111111", "regular")
    draw_text(image, "Được thiết kế cho nhiều nhu cầu doanh nghiệp.", (320, 494), 27, "#62666b", "regular")
    draw_text(image, "DT610 · Bản tiêu chuẩn", (837, 276), 27, "#ffffff", "italic")
    draw_text(image, "DT610 · Bản chuyên nghiệp", (1180, 160), 27, "#ffffff", "italic")
    return image


def job_dt610_mobile() -> Image.Image:
    image = load_base("vi-dt610-mobile.webp")
    image = inpaint(image, [(430, 300, 730, 375)])
    draw_text(image, "DT610", (70, 57), 58, "#08a4e5", "bold")
    draw_text(image, "Một nền tảng. Hai thiết kế.", (70, 184), 31, "#111111", "regular", max_width=630)
    draw_text(image, "Được thiết kế cho nhiều nhu cầu doanh nghiệp.", (70, 240), 28, "#62666b", "regular", max_width=630)
    draw_text(image, "DT610 · Bản tiêu chuẩn", (70, 470), 21, "#ffffff", "italic")
    draw_text(image, "DT610 · Bản chuyên nghiệp", (452, 322), 20, "#ffffff", "italic", max_width=260)
    return image


def job_sp35_desktop() -> Image.Image:
    image = load_base("vi-sp35-desktop.webp")
    draw_text(image, "SP35", (334, 205), 78, "#1462d8", "bold")
    draw_text(image, "Thiết bị mua sắm cá nhân", (307, 332), 48, "#061b4d", "bold", max_width=590)
    draw_text(image, "Mua sắm thông minh, bán lẻ hiệu quả", (307, 405), 30, "#123b87", "regular", max_width=650)
    for y, line in zip(
        (482, 546, 610, 675),
        (
            "Kiểm tra giá và quản lý giỏ hàng",
            "Hướng dẫn tìm vị trí sản phẩm",
            "Liên lạc nhấn để nói",
            "Tự quét và tự thanh toán",
        ),
    ):
        draw_text(image, line, (307, y), 22, "#111111", "regular", max_width=620)
    return image


def job_sp35_mobile() -> Image.Image:
    image = load_base("vi-sp35-mobile.webp")
    draw_text(image, "Đổi mới", (55, 124), 58, "#08a4e5", "bold")
    draw_text(image, "trải nghiệm", (55, 208), 55, "#061b4d", "bold")
    draw_text(image, "mua sắm", (55, 287), 55, "#061b4d", "bold")
    draw_text(image, "SP35 · Thiết bị mua sắm cá nhân", (55, 389), 28, "#061b4d", "regular", max_width=620)
    draw_text(image, "Mua sắm thông minh.\nBán lẻ hiệu quả.", (55, 430), 25, "#5f6368", "regular", max_width=620, spacing=4)
    return image


def job_rfid_desktop() -> Image.Image:
    image = load_base("vi-rfid-desktop.webp")
    draw_text(image, "Sản phẩm RFID UROVO", (95, 325), 49, "#1b1b1b", "bold", max_width=650)
    draw_text(image, "Hỗ trợ Impinj Gen2X", (95, 395), 35, "#078be0", "regular", max_width=560)
    return image


def job_rfid_mobile() -> Image.Image:
    image = load_base("vi-rfid-mobile.webp")
    draw_text(image, "Sản phẩm RFID UROVO", (87, 92), 34, "#1b1b1b", "bold", max_width=600)
    draw_text(image, "Hỗ trợ Impinj Gen2X", (87, 161), 28, "#078be0", "regular", max_width=570)
    return image


def job_gold_desktop() -> Image.Image:
    image = load_base("vi-gold-desktop.webp")
    draw_text(image, "UROVO", (222, 225), 52, "#111111", "bold")
    draw_text(image, "Đối tác Vàng Android Enterprise", (222, 335), 31, "#0879d9", "regular", max_width=620)
    return image


def job_gold_mobile() -> Image.Image:
    image = load_base("vi-gold-mobile.webp")
    draw_center(image, "Đối tác Vàng Android Enterprise", 768, 1600, 40, "#0879d9", "bold", max_width=1100)
    return image


def job_dt630() -> Image.Image:
    image = load_image("96bctC26.png")
    image = inpaint(image, [(150, 195, 900, 270), (220, 260, 850, 330), (340, 380, 505, 438), (545, 380, 720, 438), (290, 600, 705, 650)])
    draw_text(image, "Điện thoại bền chắc DT630", (175, 215), 45, "#161616", "bold", max_width=760)
    draw_center(image, "Đổi mới cách làm việc", 540, 280, 31, "#161616", "regular", max_width=600)
    draw_text(image, "Siêu nhẹ", (370, 386), 22, "#222222", "regular")
    draw_text(image, "240 g", (382, 411), 20, "#08a4e5", "bold")
    draw_text(image, "Mỏng hơn", (575, 386), 22, "#222222", "regular")
    draw_text(image, "10,4 mm", (582, 411), 20, "#08a4e5", "bold")
    draw_text(image, "Thiết kế siêu nhẹ và mỏng", (300, 608), 26, "#ffffff", "bold", max_width=390)
    return image


def job_u100_desktop() -> Image.Image:
    image = load_image("2907NH7JYC.png")
    repair_boxes = [
        (1220, 105, 1510, 195),
        (1015, 625, 1170, 720),
        (1175, 625, 1330, 720),
        (1335, 625, 1490, 720),
        (1495, 625, 1660, 720),
    ]
    image = inpaint(image, repair_boxes)
    draw_text(image, "Thiết bị kiểm tra giá", (1240, 141), 31, "#08a9e8", "bold", max_width=340)
    cards = [
        (1035, 645, "RFID\nHiệu suất RFID\nhàng đầu"),
        (1194, 645, "Giảm việc\nkiểm tra lặp lại"),
        (1350, 645, "Đơn giản hóa\nso sánh nhiều\nsản phẩm"),
        (1510, 645, "Giúp khách\nquyết định\nnhanh hơn"),
    ]
    for x, y, text in cards:
        draw_center(image, text, x + 55, y, 16, "#254d70", "regular", max_width=130)
    return image


def job_u100_mobile() -> Image.Image:
    image = load_image("68S4E2Cz.png")
    image = inpaint(image, [(190, 90, 500, 155), (30, 160, 720, 235), (35, 970, 180, 1050), (195, 970, 350, 1050), (370, 970, 525, 1050), (545, 970, 735, 1050)])
    draw_text(image, "Thiết bị kiểm tra giá", (205, 112), 31, "#111111", "bold", max_width=510)
    draw_text(image, "Kết hợp giá bán, RFID, thành viên\nvà dịch vụ tự phục vụ trong một trải nghiệm.", (38, 172), 22, "#111111", "regular", max_width=680, spacing=3)
    cards = [
        (92, "Quyết định mua sắm\nnhanh hơn"),
        (270, "Giảm gián đoạn\ncho nhân viên"),
        (445, "Tận dụng RFID\nhiệu quả hơn"),
        (630, "Nâng cao năng suất\ntại kệ"),
    ]
    for x, text in cards:
        draw_center(image, text, x, 980, 18, "#ffffff", "regular", max_width=145)
    return image


def job_k388_desktop() -> Image.Image:
    image = load_image("0930043fXfGP.png")
    image = inpaint(
        image,
        [
            (90, 190, 900, 255),
            (90, 250, 680, 315),
            (90, 315, 180, 355),
            (175, 360, 700, 430),
            (175, 440, 650, 505),
            (175, 520, 600, 590),
            (175, 600, 570, 675),
            (835, 665, 1130, 750),
        ],
    )
    draw_text(image, "K388 Pro · Máy in nhãn di động", (98, 198), 42, "#ffffff", "bold", max_width=760)
    draw_text(image, "Tốc độ trong tay, độ chính xác tại điểm in", (98, 260), 29, "#ffffff", "regular", max_width=680)
    lines = [
        "Tốc độ in lên đến 120 mm/giây",
        "Thiết bị cầm tay nguyên khối, chống rơi đến 1,5 m",
        "Thiết bị đầu cuối dữ liệu hiệu năng cao",
        "Kết nối ổn định ở mọi nơi, mọi lúc",
    ]
    for y, line in zip((370, 450, 530, 610), lines):
        draw_text(image, line, (180, y), 21, "#ffffff", "bold", max_width=670)
    draw_text(image, "*Hỗ trợ mã hóa RFID\n(Tùy chọn)", (850, 675), 19, "#ffffff", "bold", max_width=260, spacing=2)
    return image


def job_k388_mobile() -> Image.Image:
    image = load_image("51rH8tSS.jpg")
    image = inpaint_text(
        image,
        [
            (25, 105, 690, 158),
            (25, 160, 590, 205),
            (25, 205, 80, 240),
            (90, 270, 390, 330),
            (90, 350, 390, 410),
            (90, 430, 400, 490),
            (90, 510, 390, 580),
        ],
        pad=4,
        clip_polygon=[
            (0, 0), (750, 0), (750, 130), (700, 180),
            (640, 240), (580, 300), (520, 360), (470, 420),
            (410, 480), (350, 540), (300, 600), (250, 700),
            (210, 800), (175, 900), (140, 1000), (110, 1080),
            (90, 1180), (0, 1180),
        ],
    )
    image = inpaint(image, [(495, 135, 530, 165)], radius=1.0, method=cv2.INPAINT_NS)
    image = inpaint_text(image, [(220, 1082, 450, 1135)], pad=4)
    draw_text(image, "K388 Pro · Máy in nhãn di động", (28, 120), 31, "#ffffff", "bold", max_width=700)
    draw_text(image, "Tốc độ trong tay, độ chính xác tại điểm in", (28, 177), 22, "#ffffff", "regular", max_width=650)
    for y, line, max_width in zip(
        (278, 358, 438, 518),
        (
            "Tốc độ in lên đến 120 mm/giây",
            "Thiết bị nguyên khối, chống rơi đến 1,5 m",
            "Thiết bị đầu cuối dữ liệu hiệu năng cao",
            "Kết nối ổn định ở mọi nơi, mọi lúc",
        ),
        (300, 300, 280, 280),
    ):
        draw_text(image, line, (96, y), 15, "#ffffff", "bold", max_width=max_width)
    draw_text(image, "*Hỗ trợ mã hóa RFID (Tùy chọn)", (205, 1088), 15, "#ffffff", "bold", max_width=360)
    return image


def job_rfg91_desktop() -> Image.Image:
    image = load_base("vi-rfg91-desktop.webp")
    draw_text(image, "UROVO", (115, 175), 62, "#ffffff", "bold")
    draw_text(image, "Thu thập dữ liệu dễ dàng", (115, 260), 39, "#ffffff", "bold", max_width=700)
    draw_text(image, "Đầu đọc RFID dạng tay cầm RFG91", (115, 325), 27, "#ffffff", "regular", max_width=700)
    return image


def job_rfg91_mobile() -> Image.Image:
    image = load_base("vi-rfg91-mobile.webp")
    draw_text(image, "Thu thập dữ liệu dễ dàng", (42, 72), 32, "#ffffff", "bold", max_width=650)
    draw_text(image, "Đầu đọc RFID dạng tay cầm RFG91", (42, 125), 23, "#ffffff", "regular", max_width=650)
    return image


def job_pos_desktop() -> Image.Image:
    image = load_base("vi-pos-desktop.webp")
    draw_text(image, "i9200", (270, 250), 63, "#111111", "bold")
    draw_text(image, "Thiết bị POS thanh toán thông minh", (270, 340), 36, "#111111", "bold", max_width=700)
    draw_text(image, "Thanh lịch kết hợp sức mạnh – sẵn sàng cho thanh toán tương lai", (270, 405), 25, "#222222", "regular", max_width=700)
    return image


def job_pos_mobile() -> Image.Image:
    image = load_base("vi-pos-mobile.webp")
    draw_text(image, "i9200", (50, 52), 49, "#111111", "bold")
    draw_text(image, "Thiết bị POS thanh toán thông minh", (50, 120), 29, "#111111", "bold", max_width=620)
    draw_text(image, "Thanh lịch kết hợp sức mạnh – sẵn sàng\ncho thanh toán tương lai", (50, 172), 21, "#222222", "regular", max_width=620, spacing=3)
    return image


def job_upad() -> Image.Image:
    image = load_image("968cbn5a.png")
    image = inpaint(image, [(450, 45, 1510, 150)])
    draw_center(image, "Máy tính bảng thương mại thông minh", 960, 65, 42, "#111111", "bold", max_width=1100)
    return image


def job_dt50() -> Image.Image:
    image = load_image("122j2WKDt.png")
    image = inpaint(image, [(400, 40, 1510, 125), (520, 140, 1410, 210), (1310, 520, 1710, 600), (1310, 600, 1720, 670)])
    draw_center(image, "Máy tính di động doanh nghiệp DT50", 960, 58, 46, "#111111", "bold", max_width=1120)
    draw_center(image, "Nâng cấp phần cứng. Mở khóa năng suất.", 960, 150, 31, "#111111", "regular", max_width=1000)
    draw_center(image, "Số thiết bị xuất xưởng đã vượt", 1510, 530, 23, "#ffffff", "regular", max_width=360)
    draw_center(image, "1 triệu chiếc", 1510, 598, 35, "#ffffff", "bold", max_width=320)
    return image


def job_nrf_desktop() -> Image.Image:
    image = load_image("NRF27 NYC.png")
    image = inpaint(
        image,
        [
            (100, 120, 820, 235),
            (100, 235, 900, 325),
            (195, 375, 720, 440),
            (195, 450, 835, 545),
        ],
    )
    draw_text(image, "NRF2027", (115, 130), 94, "#06295d", "bold", max_width=720)
    draw_text(image, "Triển lãm bán lẻ lớn tại NYC", (115, 250), 52, "#06295d", "bold", max_width=850)
    draw_text(image, "10 – 12 tháng 1 năm 2027", (205, 390), 37, "#06295d", "bold", max_width=700)
    draw_text(
        image,
        "Trung tâm Hội nghị Jacob K. Javits,\nNew York",
        (205, 458),
        31,
        "#06295d",
        "bold",
        max_width=760,
        spacing=3,
    )
    return image


def job_nrf_mobile() -> Image.Image:
    image = load_image("NRF2027_%E7%AB%96%E7%89%88Banner_602x954.png")
    image = inpaint(
        image,
        [
            (35, 150, 470, 225),
            (35, 235, 500, 285),
            (100, 325, 570, 380),
            (100, 390, 570, 465),
        ],
    )
    draw_text(image, "NRF2027", (43, 160), 54, "#06295d", "bold", max_width=430)
    draw_text(image, "Triển lãm bán lẻ lớn tại NYC", (43, 242), 24, "#06295d", "bold", max_width=470)
    draw_text(image, "10 – 12 tháng 1 năm 2027", (110, 337), 23, "#06295d", "bold", max_width=450)
    draw_text(
        image,
        "Trung tâm Hội nghị Jacob K. Javits,\nNew York",
        (110, 400),
        19,
        "#06295d",
        "bold",
        max_width=430,
        spacing=3,
    )
    return image


JOBS: list[tuple[str, Any]] = [
    ("vi-dt610-desktop.webp", job_dt610_desktop),
    ("vi-dt610-mobile.webp", job_dt610_mobile),
    ("vi-sp35-desktop.webp", job_sp35_desktop),
    ("vi-sp35-mobile.webp", job_sp35_mobile),
    ("vi-rfid-desktop.webp", job_rfid_desktop),
    ("vi-rfid-mobile.webp", job_rfid_mobile),
    ("vi-gold-desktop.webp", job_gold_desktop),
    ("vi-gold-mobile.webp", job_gold_mobile),
    ("vi-dt630.webp", job_dt630),
    ("vi-u100-desktop.webp", job_u100_desktop),
    ("vi-u100-mobile.webp", job_u100_mobile),
    ("vi-k388-desktop.webp", job_k388_desktop),
    ("vi-k388-mobile.webp", job_k388_mobile),
    ("vi-rfg91-desktop.webp", job_rfg91_desktop),
    ("vi-rfg91-mobile.webp", job_rfg91_mobile),
    ("vi-pos-desktop.webp", job_pos_desktop),
    ("vi-pos-mobile.webp", job_pos_mobile),
    ("vi-upad.webp", job_upad),
    ("vi-dt50.webp", job_dt50),
    ("vi-nrf-desktop.webp", job_nrf_desktop),
    ("vi-nrf-mobile.webp", job_nrf_mobile),
]


def main() -> None:
    if OUTPUT_DIR.exists():
        for path in OUTPUT_DIR.glob("*.webp"):
            path.unlink()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    for output_name, builder in JOBS:
        image = builder()
        save(image, output_name)
        records.append(
            {
                "output": f"assets/images/vi-home/{output_name}",
                "locale": "vi-VN",
                "status": "approved",
                "dimensions": [image.width, image.height],
            }
        )
    (OUTPUT_DIR / "homepage-vi.translations.json").write_text(
        json.dumps(
            {
                "source": "assets/images/* homepage banner artwork",
                "locale": "vi-VN",
                "protected_tokens": ["UROVO", "DT610", "DT630", "SP35", "U100", "K388 Pro", "RFG91", "i9200", "UPad", "DT50", "RFID", "Impinj Gen2X", "Android Enterprise"],
                "items": records,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Rendered {len(records)} Vietnamese banner assets in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
