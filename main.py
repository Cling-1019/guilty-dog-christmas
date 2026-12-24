import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(nodes[i], nodes[i + 1] + 1):
                set_px(x, y, color)


def thick_line(x0, y0, x1, y1, r, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(int(x0 + (x1 - x0) * i / steps), int(y0 + (y1 - y0) * i / steps), r, color)


def save_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


WALL = (240, 228, 208)
FLOOR = (150, 104, 66)
BROWN = (168, 112, 66)
DARK = (70, 46, 30)
CREAM = (252, 244, 226)
PINK = (242, 176, 168)
RED = (198, 64, 58)
GREEN = (58, 128, 76)
GOLD = (255, 204, 110)
TURKEY = (186, 116, 62)


def draw():
    rect(0, 0, W, H, WALL)
    rect(0, 760, W, H, FLOOR)
    # Christmas tree
    polygon([(150, 90), (300, 420), (0, 420)], GREEN)
    polygon([(150, 240), (340, 600), (-40, 600)], GREEN)
    polygon([(150, 400), (370, 760), (-70, 760)], (48, 112, 66))
    rect(128, 750, 175, 820, DARK)
    polygon([(150, 40), (168, 82), (212, 82), (176, 108), (190, 150),
             (150, 124), (110, 150), (124, 108), (88, 82), (132, 82)], GOLD)
    for i, (x, y) in enumerate([(150, 260), (105, 380), (205, 400), (80, 540),
                                (180, 560), (265, 620), (120, 680), (230, 720)]):
        circle(x, y, 17, [RED, GOLD, (120, 190, 240)][i % 3])
    # table with ruined dinner
    rect(560, 640, 1010, 680, (120, 80, 48))
    rect(600, 680, 640, 900, (100, 66, 40))
    rect(930, 680, 970, 900, (100, 66, 40))
    polygon([(560, 640), (1010, 640), (960, 760), (610, 760)], CREAM)
    # turkey platter, mostly bones
    ellipse(800, 625, 150, 36, (210, 214, 218))
    ellipse(800, 600, 105, 58, TURKEY)
    thick_line(720, 575, 660, 520, 16, CREAM)
    circle(652, 512, 20, CREAM)
    circle(678, 500, 18, CREAM)
    thick_line(880, 575, 940, 520, 16, CREAM)
    circle(948, 512, 20, CREAM)
    circle(922, 500, 18, CREAM)
    # fallen glass, scattered peas and cranberry sauce
    polygon([(620, 600), (680, 585), (690, 640), (630, 655)], (190, 220, 230))
    ellipse(665, 665, 70, 18, RED)
    for x, y in [(590, 700), (640, 725), (720, 700), (900, 715), (950, 690), (760, 735)]:
        circle(x, y, 11, GREEN)
    ellipse(930, 640, 52, 20, CREAM)
    circle(930, 622, 24, (240, 170, 90))
    # guilty dog sitting beside the table, sauce on muzzle
    thick_line(330, 850, 240, 800, 30, BROWN)
    ellipse(470, 720, 190, 175, BROWN)
    ellipse(470, 765, 115, 115, CREAM)
    ellipse(330, 430, 62, 140, DARK)
    ellipse(610, 430, 62, 140, DARK)
    ellipse(470, 440, 185, 170, BROWN)
    ellipse(470, 520, 125, 92, CREAM)
    # sideways guilty eyes
    circle(405, 430, 38, CREAM)
    circle(535, 430, 38, CREAM)
    circle(425, 438, 18, DARK)
    circle(555, 438, 18, DARK)
    thick_line(365, 375, 440, 360, 9, DARK)
    thick_line(575, 375, 500, 360, 9, DARK)
    ellipse(470, 500, 36, 26, DARK)
    thick_line(470, 525, 470, 548, 5, DARK)
    thick_line(470, 548, 440, 562, 5, DARK)
    thick_line(470, 548, 500, 562, 5, DARK)
    # cranberry sauce smears: red-pawed evidence
    ellipse(548, 548, 36, 21, RED)
    ellipse(420, 570, 26, 16, RED)
    ellipse(395, 880, 60, 30, CREAM)
    ellipse(545, 880, 60, 30, CREAM)
    ellipse(545, 872, 40, 20, RED)
    for dx in (-30, -10, 10, 30):
        circle(545 + dx, 845, 10, RED)
    # Santa hat slipped over one ear
    polygon([(380, 300), (560, 260), (640, 150)], RED)
    ellipse(470, 305, 130, 34, CREAM)
    circle(648, 145, 34, CREAM)
    # sauce paw prints across the floor
    for cx, cy in [(650, 920), (740, 955), (840, 925)]:
        ellipse(cx, cy, 18, 14, RED)
        for dx in (-22, -8, 8, 22):
            circle(cx + dx, cy - 22, 7, RED)


def main():
    draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    save_png(os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
