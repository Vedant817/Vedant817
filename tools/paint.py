"""Render the Route 817 tile art. Run from the project root with Pillow."""

import math
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw

out = Path("site")
ink = "#232940"
W, H = 600, 336
stops = [
    (76, 172),
    (224, 151),
    (382, 162),
    (521, 172),
    (132, 276),
    (324, 265),
    (484, 277),
]


def box(x, y, w, h, color):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=color)


def oval(x, y, w, h, color):
    d.ellipse((x - w, y - h, x + w, y + h), fill=color)


def poly(points, color):
    d.polygon(points, fill=color)


def pine(x, y, h):
    a, b, c, e = foliage
    oval(x, y, h // 3, h // 10, shadow)
    box(x - 2, y - 12, 5, 13, "#553d3e")
    box(x - 2, y - 9, 2, 8, "#af6743")
    for i in range(3):
        r = int(h * (0.36 - i * 0.065))
        t = y - 5 - i * h // 5
        poly(
            [
                (x - r, t - 1),
                (x, t - h // 2),
                (x + r, t - 1),
                (x + 4, t - 3),
                (x + 1, t),
                (x - 4, t - 2),
            ],
            a,
        )
        poly(
            [
                (x - r + 2, t - 4),
                (x, t - h // 2),
                (x + r - 4, t - 6),
                (x + 3, t - 8),
                (x - 1, t - 4),
            ],
            b,
        )
        poly(
            [(x - r + 3, t - 5), (x, t - h // 2 + 1), (x - 2, t - 10), (x - 6, t - 8)],
            c,
        )
        box(x - 3, t - h // 2 + 5, 3, 2, e)


def house(x, y, n):
    roof, light, dark = [
        ("#df5540", "#ff9960", "#912e42"),
        ("#3787ae", "#67d6db", "#334571"),
        ("#e89834", "#ffda60", "#944433"),
        ("#71529c", "#ce8aea", "#48355e"),
        ("#318877", "#8bda96", "#244f64"),
        ("#4967ad", "#90ceef", "#383461"),
        ("#cb4650", "#ff9571", "#972d47"),
    ][n]
    w = [23, 26, 30, 18, 25, 21, 25][n]
    oval(x + 2, y, w + 7, 5, shadow)
    if n in (1, 3, 5):
        # Observatory lantern, antenna or clock tower.
        box(x - 10, y - 52, 21, 27, ink)
        box(x - 8, y - 50, 17, 25, "#ffdf9b")
        box(x + 3, y - 50, 5, 19, "#c58463")
        oval(x, y - 51, 11, 10, ink)
        oval(x, y - 51, 9, 8, roof)
        box(x - 5, y - 57, 5, 3, light)
        box(x - 12, y - 51, 25, 3, ink)
        box(x - 1, y - 70, 2, 10, ink)
        box(x + 1, y - 70, 10, 5, "#ff6846")
        box(x + 1, y - 70, 8, 1, "#ffe285")
    else:
        box(x + 9, y - 48, 9, 21, ink)
        box(x + 11, y - 46, 5, 15, "#c76445")
        box(x + 8, y - 50, 11, 4, ink)
    box(x - w, y - 25, w * 2 + 1, 26, ink)
    box(x - w + 2, y - 23, w * 2 - 3, 22, "#ffecb1")
    box(x - w + 2, y - 23, w * 2 - 3, 6, "#d58961")
    box(x - w + 2, y - 5, w * 2 - 3, 4, "#ad634e")
    for j in [-1, 1]:
        u = x + j * (w - 6)
        box(u - 4, y - 16, 9, 11, ink)
        box(u - 3, y - 15, 7, 8, "#ffad40")
        box(u - 3, y - 15, 7, 4, "#fffcab")
        box(u, y - 15, 1, 8, "#824041")
        box(u - 5, y - 6, 11, 2, ink)
    for i in range(23):
        a = w + 4 - i // 2
        box(x - a, y - 20 - i, 2 * a + 1, 1, ink)
        if 2 < i < 21:
            box(x - a + 2, y - 20 - i, 2 * a - 3, 1, dark if i % 5 == 2 else roof)
            box(x - a + 2, y - 20 - i, 3, 1, light)
            if i % 5 == 1:
                for k in range(x - a + 4, x + a - 4, 7):
                    box(k, y - 20 - i, 4, 1, light)
    box(x - w - 4, y - 21, w * 2 + 9, 2, ink)
    box(x - 6, y - 15, 13, 16, ink)
    box(x - 4, y - 13, 9, 13, "#634054")
    box(x + 2, y - 7, 2, 2, "#ffd352")
    box(x - 8, y, 17, 3, "#af7553")
    box(x - 7, y, 15, 1, "#ffebac")
    oval(x, y - 30, 9, 9, ink)
    oval(x, y - 30, 7, 7, "#fff4cb")
    # Unique insignia at each destination.
    for j, row in enumerate(
        [
            "010101111",
            "101010101",
            "111010111",
            "010111010",
            "110111011",
            "101111010",
            "101111010",
        ][n]
    ):
        if row == "1":
            box(x - 4 + j % 3 * 3, y - 34 + j // 3 * 3, 3, 3, dark)


def scenery(season):
    global d, foliage, shadow
    rng = Random(817)
    rand = rng.randrange
    grass, blade, shadow, foliage = {
        "spring": (
            "#97d763",
            "#68b85a",
            "#409763",
            ("#16435a", "#126156", "#229264", "#73c862"),
        ),
        "monsoon": (
            "#70c883",
            "#4dab75",
            "#368d72",
            ("#173755", "#185269", "#208776", "#6bc88c"),
        ),
        "autumn": (
            "#e6bf62",
            "#c99750",
            "#97814c",
            ("#592f4a", "#aa4342", "#df6539", "#ffb342"),
        ),
        "winter": (
            "#e5f4ed",
            "#c3e4ee",
            "#90bfd1",
            ("#244261", "#44718b", "#80bcc0", "#f4ffe9"),
        ),
    }[season]
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(140):
        p = min(1, y / 92)
        box(
            0,
            y,
            W,
            1,
            tuple(
                round(a + (b - a) * p) for a, b in zip((68, 165, 220), (255, 236, 174))
            ),
        )
    for x, y in [(70, 41), (181, 22), (464, 39), (551, 20), (319, 53), (-12, 14)]:
        for c, dy in [("#f4d7be", 4), ("#fff5d9", 0)]:
            for j in range(8):
                r = (6, 10, 12, 18, 14, 8, 5, 3)[j]
                oval(x + j * 7, y + dy, r, r, c)
            box(x - 17, y + dy, 86, 4, c)
        box(x - 27, y + 9, 35, 2, "#fff5d9")
    for layer, (a, b) in enumerate([("#859dc5", "#bebdd6"), ("#477c9d", "#72a3b4")]):
        for x in range(-45, 690, 79):
            y = rand(31, 63) + layer * 27
            for i in range(130 - y):
                r = int(i * 1.32 + rand(3))
                box(x - r, y + i, r * 2 + 1, 1, a)
                box(x - r, y + i, max(1, r + int(math.sin(i * 0.3) * 4) + i // 4), 1, b)
                if i < 13 and layer == 0:
                    box(x - r, y + i, max(1, r * 2 - i * rand(3) // 2), 1, "#ffefd5")
    for j in range(2):
        for x in range(0, W + 6, 4):
            y = 98 + j * 12 + int(math.sin(x / 26) * 6)
            poly(
                [(x - 7, 132), (x, y - rand(5, 20)), (x + 8, 132)],
                ["#377888", "#235c68"][j],
            )
    box(0, 119, W, 230, grass)
    for i in range(3200):
        x, y = rand(W), rand(120, H)
        box(x, y, rand(1, 5), 1, blade if i % 3 else "#fff9ae")
    for x in range(-5, W + 10, 12):
        pine(x, rand(121, 142), rand(23, 46))
    # The river splits the valley. Only the timber crossings are walkable.
    for y in range(93, H):
        for w, c in [
            (23, shadow),
            (20, "#8b5947"),
            (18, "#ffe2a5"),
            (16, "#237ba4"),
            (13, "#37bcc6"),
        ]:
            box(274 - w, y, w * 2, 1, c)
        box(rand(260, 281), y, rand(2, 9), 1, "#b7f5da" if y % 3 else "#549cc7")
        if y < 127:
            box(261, y, 26, 1, "#b9f9ff")
            for k in range(4):
                box(262 + 6 * k, y, rand(1, 4), 1, "#59badd")
    for i in range(30):
        oval(rand(258, 291), rand(125, 132), rand(2, 6), 2, "#edffff")
    paths = [[(0, 208), (600, 208)]] + [[(x, y), (x, 208)] for x, y in stops[:4]]
    paths += [
        [
            (x, 208),
            (x + (44 if x == 324 else -44), 208),
            (x + (44 if x == 324 else -44), 289),
            (x, 289),
            (x, y),
        ]
        for x, y in stops[4:]
    ]
    for size, c in [(21, blade), (17, "#db995b"), (15, "#f6ca7b"), (11, "#ffdc91")]:
        for path in paths:
            d.line(path, c, size, joint="curve")
    for _ in range(600):
        x, y = rand(W), rand(119, H)
        if im.getpixel((x, y)) == (255, 220, 145):
            box(x, y, 3, 1, "#e8ac69")
    for x in range(0, W, 14):
        box(x, 304, 5, 13, ink)
        box(x, 304, 4, 11, "#9a6645")
    for y in (305, 313):
        box(0, y, W, 3, ink)
        box(0, y, W, 1, "#c69369")
    for x in range(250, 300, 5):
        box(x, 195, 5, 28, ink)
        box(x, 196, 4, 26, "#c87f49")
        box(x, 198, 1, 22, "#ffe2a5")
    for y in (194, 218):
        box(248, y, 53, 4, ink)
        box(249, y, 51, 2, "#e9ab60")
        for x in (248, 297):
            box(x, y - 3, 5, 8, ink)
            box(x + 1, y - 2, 3, 3, "#ffe292")
    for x, y in [
        (12, 161),
        (34, 174),
        (126, 177),
        (148, 165),
        (179, 158),
        (326, 170),
        (435, 174),
        (462, 167),
        (568, 167),
        (590, 180),
        (19, 257),
        (44, 276),
        (194, 265),
        (214, 276),
        (235, 250),
        (389, 276),
        (410, 255),
        (554, 269),
        (583, 258),
        (175, 290),
        (598, 286),
    ]:
        pine(x, y, rand(35, 57))
    for i, (x, y) in enumerate(stops):
        house(x, y, i)
    for x in range(-5, 620, 15):
        pine(x, rand(353, 371), rand(33, 57))
    for i in range(300):
        x, y = rand(W), rand(144, 300)
        if im.getpixel((x, y)) == tuple(bytes.fromhex(grass[1:])):
            box(x, y, 1, 3, shadow)
            box(x - 1, y - 1, 3, 2, rng.choice(["#fffbe4", "#ff7351", "#ffdd39"]))
    im.save(out / f"{season}.png")


if __name__ == "__main__":
    for season in ("spring", "monsoon", "autumn", "winter"):
        scenery(season)
