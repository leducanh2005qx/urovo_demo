"""Nén ảnh hàng loạt: giữ nguyên tên và định dạng, sao lưu bản gốc trước khi ghi đè."""
import io
import shutil
from pathlib import Path

from PIL import Image, ImageOps

THU_MUC = Path(r"F:\test\test\assets\images")
BACKUP = Path(r"F:\images_backup")  # nằm ngoài project

RONG_TOI_DA = 1920          # ảnh rộng hơn sẽ được thu nhỏ
CHAT_LUONG = 80             # cho JPG / WebP
BO_QUA_DUOI = 100 * 1024    # không đụng vào ảnh dưới 100 KB


def nen(path):
    """Trả về dữ liệu ảnh đã nén, hoặc None nếu nên giữ nguyên."""
    with Image.open(path) as goc:
        dinh_dang = goc.format
        if dinh_dang not in ("JPEG", "PNG", "WEBP") or getattr(goc, "is_animated", False):
            return None
        icc = goc.info.get("icc_profile") if goc.mode in ("RGB", "RGBA") else None
        anh = ImageOps.exif_transpose(goc)
        co_alpha = anh.mode in ("RGBA", "LA", "PA") or "transparency" in anh.info
        anh = anh.convert("RGBA" if co_alpha and dinh_dang != "JPEG" else "RGB")

    if anh.width > RONG_TOI_DA:
        cao = max(1, round(anh.height * RONG_TOI_DA / anh.width))
        anh = anh.resize((RONG_TOI_DA, cao), Image.Resampling.LANCZOS)

    buf = io.BytesIO()
    them = {"icc_profile": icc} if icc else {}
    if dinh_dang == "JPEG":
        anh.save(buf, "JPEG", quality=CHAT_LUONG, optimize=True, progressive=True, **them)
    elif dinh_dang == "WEBP":
        anh.save(buf, "WEBP", quality=CHAT_LUONG, method=6, **them)
    else:
        kieu = Image.Quantize.FASTOCTREE if anh.mode == "RGBA" else Image.Quantize.MEDIANCUT
        anh.quantize(256, method=kieu).save(buf, "PNG", optimize=True, **them)
    return buf.getvalue()


def main():
    if not THU_MUC.is_dir():
        print("Không tìm thấy thư mục:", THU_MUC)
        return

    truoc = sau = so_anh = 0
    for path in sorted(THU_MUC.rglob("*")):
        if path.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        cu = path.stat().st_size
        ban_luu = BACKUP / path.relative_to(THU_MUC)
        if cu < BO_QUA_DUOI or ban_luu.exists():  # nhỏ hoặc đã nén rồi
            continue
        try:
            data = nen(path)
            if data is None or len(data) >= cu:
                continue
            ban_luu.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, ban_luu)
            path.write_bytes(data)
        except Exception as loi:
            print(f"LỖI {path.name}: {loi}")
            continue
        truoc += cu
        sau += len(data)
        so_anh += 1
        print(f"{path.name}: {cu / 1024:.0f} KB -> {len(data) / 1024:.0f} KB")

    print(f"\nĐã nén {so_anh} ảnh: {truoc / 1048576:.1f} MB -> {sau / 1048576:.1f} MB")


if __name__ == "__main__":
    main()