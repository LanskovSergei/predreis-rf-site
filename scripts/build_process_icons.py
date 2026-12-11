"""Build final process icons from detected crops."""
import os
from PIL import Image

CROPS = r"D:\predreis-rf-site\img\home\_icon-crops"
OUT = r"D:\predreis-rf-site\img\home"


def make_transparent(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 20:
                continue
            if r < 50 and g < 55 and b < 90:
                px[x, y] = (0, 0, 0, 0)
    return im


def trim(im: Image.Image, pad=2) -> Image.Image:
    bbox = im.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad))


def load_crop(name):
    path = os.path.join(CROPS, name)
    return trim(make_transparent(Image.open(path)))


def save_icon(im, name):
    path = os.path.join(OUT, name)
    im.save(path)
    print(name, im.size, "->", path)


def compose_tools():
    steth = load_crop("13_208x286_y1237.png")
    wrench = load_crop("26_131x178_y2303.png")

    target_h = 52
    steth_ratio = target_h / steth.height
    wrench_ratio = target_h / wrench.height
    steth = steth.resize((int(steth.width * steth_ratio), target_h), Image.LANCZOS)
    wrench = wrench.resize((int(wrench.width * wrench_ratio), target_h), Image.LANCZOS)

    gap = 12
    canvas = Image.new("RGBA", (steth.width + gap + wrench.width, target_h), (0, 0, 0, 0))
    canvas.paste(steth, (0, 0), steth)
    canvas.paste(wrench, (steth.width + gap, 0), wrench)
    return canvas


def main():
    phone = load_crop("04_124x239_y578.png")
    # scale phone to ~44px height like design
    ratio = 44 / phone.height
    phone = phone.resize((max(1, int(phone.width * ratio)), 44), Image.LANCZOS)

    contract = load_crop("03_181x242_y570.png")
    ratio = 60 / contract.height
    contract = contract.resize((max(1, int(contract.width * ratio)), 60), Image.LANCZOS)

    tools = compose_tools()

    save_icon(phone, "process-phone.png")
    save_icon(tools, "process-tools.png")
    save_icon(contract, "process-contract.png")


if __name__ == "__main__":
    main()
