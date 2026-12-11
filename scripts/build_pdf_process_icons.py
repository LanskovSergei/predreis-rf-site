"""Build process icons from Иконки.pdf crops."""
import os
from PIL import Image

CROPS = r"D:\predreis-rf-site\img\home\_icons-pdf-crops"
OUT = r"D:\predreis-rf-site\img\home"

PHONE = "phone.png"
TOOLS = ("wrench.png", "steth.png")
CONTRACT = "contract.png"


def is_bg(r, g, b, a):
    if a < 20:
        return True
    return r < 70 and g < 75 and b < 110


def to_white_transparent(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if is_bg(r, g, b, a):
                px[x, y] = (0, 0, 0, 0)
            elif a > 20:
                px[x, y] = (255, 255, 255, a)
    return im


def trim(im: Image.Image, pad=2) -> Image.Image:
    bbox = im.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad))


def load(name):
    return trim(to_white_transparent(Image.open(os.path.join(CROPS, name))))


def resize_h(im, height):
    ratio = height / im.height
    return im.resize((max(1, int(im.width * ratio)), height), Image.LANCZOS)


def compose_tools():
    wrench = load(TOOLS[0])
    steth = load(TOOLS[1])
    target_h = 52
    wrench = resize_h(wrench, target_h)
    steth = resize_h(steth, target_h)
    gap = 14
    canvas = Image.new("RGBA", (wrench.width + gap + steth.width, target_h), (0, 0, 0, 0))
    canvas.paste(wrench, (0, 0), wrench)
    canvas.paste(steth, (wrench.width + gap, 0), steth)
    return canvas


def save(im, name):
    path = os.path.join(OUT, name)
    im.save(path)
    print(name, im.size)


def main():
    phone = resize_h(load(PHONE), 44)
    contract = resize_h(load(CONTRACT), 60)
    tools = compose_tools()
    save(phone, "process-phone.png")
    save(tools, "process-tools.png")
    save(contract, "process-contract.png")


if __name__ == "__main__":
    main()
