"""Detect icons in Иконки.pdf export."""
import os
from PIL import Image

SHEET = r"D:\predreis-rf-site\img\home\_icons-pdf-page0.png"
OUT = r"D:\predreis-rf-site\img\home\_icons-pdf-crops"


def is_icon(r, g, b, a):
    if a < 30:
        return False
    # skip dark navy background
    if r < 60 and g < 65 and b < 100:
        return False
    return True


def main():
    im = Image.open(SHEET).convert("RGBA")
    w, h = im.size
    px = im.load()
    visited = set()
    boxes = []

    for y in range(h):
        for x in range(w):
            if (x, y) in visited or not is_icon(*px[x, y]):
                continue
            stack = [(x, y)]
            minx = maxx = x
            miny = maxy = y
            while stack:
                cx, cy = stack.pop()
                if (cx, cy) in visited:
                    continue
                if cx < 0 or cx >= w or cy < 0 or cy >= h:
                    continue
                if not is_icon(*px[cx, cy]):
                    continue
                visited.add((cx, cy))
                minx, maxx = min(minx, cx), max(maxx, cx)
                miny, maxy = min(miny, cy), max(maxy, cy)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    stack.append((nx, ny))
            bw, bh = maxx - minx + 1, maxy - miny + 1
            if bw > 80 and bh > 80:
                boxes.append((minx, miny, maxx, maxy, bw, bh))

    boxes.sort(key=lambda b: (b[1], b[0]))
    os.makedirs(OUT, exist_ok=True)
    print(f"found {len(boxes)} icons")
    for i, (minx, miny, maxx, maxy, bw, bh) in enumerate(boxes):
        pad = 20
        crop = im.crop((minx - pad, miny - pad, maxx + pad + 1, maxy + pad + 1))
        path = os.path.join(OUT, f"{i:02d}_{bw}x{bh}_y{miny}.png")
        crop.save(path)
        print(f"{i:02d} ({minx},{miny}) {bw}x{bh}")


if __name__ == "__main__":
    main()
