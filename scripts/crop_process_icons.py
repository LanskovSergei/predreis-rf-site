from PIL import Image

im = Image.open(r"D:\predreis-rf-site\img\home\ai-page2-3x.png").convert("RGBA")
w, h = im.size
px = im.load()


def is_icon_pixel(r, g, b, a):
    if a < 20:
        return False
    return r > 80 or g > 80 or b > 80


boxes = []
visited = set()

for y in range(h):
    for x in range(w // 2, w):
        if (x, y) in visited:
            continue
        if not is_icon_pixel(*px[x, y]):
            continue
        stack = [(x, y)]
        minx = maxx = x
        miny = maxy = y
        while stack:
            cx, cy = stack.pop()
            if (cx, cy) in visited:
                continue
            if cx < w // 2 or cx >= w or cy < 0 or cy >= h:
                continue
            if not is_icon_pixel(*px[cx, cy]):
                continue
            visited.add((cx, cy))
            minx = min(minx, cx)
            maxx = max(maxx, cx)
            miny = min(miny, cy)
            maxy = max(maxy, cy)
            for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                stack.append((nx, ny))
        bw, bh = maxx - minx + 1, maxy - miny + 1
        if bw > 30 and bh > 30:
            boxes.append((minx, miny, maxx, maxy, bw, bh))

boxes.sort(key=lambda b: (b[1], b[0]))
print("found", len(boxes), "blobs")
for i, b in enumerate(boxes):
    print(i, b)

# save each blob preview
out_dir = r"D:\predreis-rf-site\img\home\_icon-crops"
import os

os.makedirs(out_dir, exist_ok=True)
for i, (minx, miny, maxx, maxy, bw, bh) in enumerate(boxes):
    crop = im.crop((minx - 5, miny - 5, maxx + 6, maxy + 6))
    crop.save(os.path.join(out_dir, f"icon-{i:02d}.png"))
