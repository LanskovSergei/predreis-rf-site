"""Extract process block icons from иллюстрации_главная.ai page 2."""
import os
import sys

try:
    from PIL import Image
except ImportError:
    import subprocess

    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "-q"])
    from PIL import Image

try:
    import fitz
except ImportError:
    import subprocess

    subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf", "-q"])
    import fitz

AI_SRC = r"c:\Users\ayusu\Downloads\иллюстрации_главная.ai"
OUT_DIR = r"D:\predreis-rf-site\img\home"
SCALE = 3


def make_transparent(im: Image.Image, bg_threshold=45) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 20:
                continue
            # navy / dark background -> transparent
            if r < bg_threshold and g < bg_threshold + 10 and b < bg_threshold + 40:
                px[x, y] = (r, g, b, 0)
    return im


def trim(im: Image.Image, pad=4) -> Image.Image:
    bbox = im.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad))


def export_page2(scale=SCALE):
    pdf = fitz.open(AI_SRC)
    page = pdf[2]
    mat = fitz.Matrix(scale, scale)
    pix = page.get_pixmap(matrix=mat, alpha=True)
    path = os.path.join(OUT_DIR, "ai-page2-3x.png")
    pix.save(path)
    print("exported", path, pix.width, pix.height)
    return Image.open(path).convert("RGBA")


def crop_icon(sheet: Image.Image, box, name):
    crop = sheet.crop(box)
    crop = make_transparent(crop)
    crop = trim(crop, pad=6)
    out = os.path.join(OUT_DIR, name)
    crop.save(out)
    print(name, crop.size, "->", out)


def main():
    sheet = export_page2()
    w, h = sheet.size
    print("sheet", w, h)

    # Coordinates on 3x export of page 2 (660x1298 pt page)
    # Right column icons grid - tuned visually against ai-page2-3x.png
    icons = {
        # Row ~2: smartphone (call)
        "process-phone.png": (int(w * 0.52), int(h * 0.155), int(w * 0.72), int(h * 0.205)),
        # Row ~4-5: wrench + stethoscope side by side
        "process-tools.png": (int(w * 0.52), int(h * 0.355), int(w * 0.88), int(h * 0.415)),
        # Row ~2: clipboard with pencil (contract)
        "process-contract.png": (int(w * 0.52), int(h * 0.115), int(w * 0.72), int(h * 0.155)),
    }

    # contract icon is better from row 6 clipboard
    icons["process-contract.png"] = (
        int(w * 0.72),
        int(h * 0.455),
        int(w * 0.92),
        int(h * 0.505),
    )

    for name, box in icons.items():
        crop_icon(sheet, box, name)


if __name__ == "__main__":
    main()
