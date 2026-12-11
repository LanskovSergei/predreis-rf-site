"""Detect and export individual icons from AI page 2 sprite sheet."""
import os
from PIL import Image

SHEET = r"D:\predreis-rf-site\img\home\ai-page2-3x.png"
OUT = r"D:\predreis-rf-site\img\home\_icon-crops"


def is_icon(r, g, b, a):
    if a < 30:
        return False
    return r > 90 or g > 90 or b > 90


def main():
    im = Image.open(SHEET).convert("RGBA")
    w, h = im.size
    px = im.load()
    start_x = w // 2
    visited = set()
    boxes = []

    for y in range(h):
        for x in range(start_x, w):
            if (x, y) in visited or not is_icon(*px[x, y]):
                continue
            stack = [(x, y)]
            minx = maxx = x
            miny = maxy = y
            while stack:
                cx, cy = stack.pop()
                if (cx, cy) in visited:
                    continue
                if cx < start_x or cx >= w or cy < 0 or cy >= h:
                    continue
                if not is_icon(*px[cx, cy]):
                    continue
                visited.add((cx, cy))
                minx, maxx = min(minx, cx), max(maxx, cx)
                miny, maxy = min(miny, cy), max(maxy, cy)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    stack.append((nx, ny))
            bw, bh = maxx - minx + 1, maxy - miny + 1
            if bw > 40 and bh > 40:
                boxes.append((minx, miny, maxx, maxy, bw, bh))

    boxes.sort(key=lambda b: (b[1], b[0]))
    os.makedirs(OUT, exist_ok=True)
    print(f"found {len(boxes)} icons")
    for i, (minx, miny, maxx, maxy, bw, bh) in enumerate(boxes):
        pad = 8
        crop = im.crop((minx - pad, miny - pad, maxx + pad + 1, maxy + pad + 1))
        path = os.path.join(OUT, f"{i:02d}_{bw}x{bh}_y{miny}.png")
        crop.save(path)
        print(f"{i:02d} box=({minx},{miny},{maxx},{maxy}) size={bw}x{bh}")


if __name__ == "__main__":
    main()
