#!/usr/bin/env python3
"""Draw one PNG: a perfectly innocent cat, betrayed by pawprints.

The gag in one glance: a red paint pot lies tipped over on the
left, a trail of red pawprints marches across the floor, and at
the end of the trail sits a cat — upright, eyes closed, halo of
pure innocence — with one front paw still dipped in red paint.
Writes /output/entry.png at 1024x1024.
"""

import math
import os

from PIL import Image, ImageDraw

SIZE = 1024
OUT = "/output/entry.png"

WALL = (250, 243, 225)
FLOOR = (222, 184, 135)
FLOOR_LINE = (198, 158, 108)
INK = (38, 36, 44)
CAT = (245, 150, 60)
CAT_DARK = (214, 116, 38)
CREAM = (255, 240, 218)
PINK = (244, 150, 160)
RED = (214, 40, 48)
RED_DARK = (168, 26, 36)
POT = (120, 128, 140)
POT_DARK = (88, 96, 108)
HALO = (250, 200, 60)
WHITE = (255, 255, 255)


def paw(draw, cx, cy, scale, angle_deg, color=RED):
    """One pawprint: a pad ellipse plus four toe beans, rotated."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def place(dx, dy):
        return (cx + (dx * ca - dy * sa) * scale,
                cy + (dx * sa + dy * ca) * scale)

    # Main pad.
    px, py = place(0, 10)
    r = 26 * scale
    draw.ellipse([px - r, py - r * 0.82, px + r, py + r * 0.82], fill=color)
    # Four toes fanning above the pad.
    for dx, dy, tr in ((-30, -16, 11), (-11, -26, 12),
                       (11, -26, 12), (30, -16, 11)):
        tx, ty = place(dx, dy)
        tr *= scale
        draw.ellipse([tx - tr, ty - tr * 1.25, tx + tr, ty + tr * 1.25],
                     fill=color)


def draw_room(draw):
    draw.rectangle([0, 0, SIZE, 700], fill=WALL)
    draw.rectangle([0, 700, SIZE, SIZE], fill=FLOOR)
    draw.line([0, 700, SIZE, 700], fill=FLOOR_LINE, width=6)
    for x in range(90, SIZE, 180):
        draw.line([x, 706, x - 60, SIZE], fill=FLOOR_LINE, width=4)


def draw_tipped_pot(draw):
    # Paint pot on its side at lower left, red paint spilling out.
    draw.ellipse([70, 800, 330, 920], fill=RED)
    draw.ellipse([120, 822, 300, 898], fill=RED_DARK)
    # Pot body lying sideways, mouth facing right toward the spill.
    draw.polygon([(96, 716), (262, 748), (262, 856), (96, 884)],
                 fill=POT, outline=INK)
    draw.ellipse([238, 744, 286, 860], fill=RED, outline=INK, width=5)
    draw.ellipse([252, 766, 276, 838], fill=RED_DARK)
    draw.line([96, 716, 96, 884], fill=INK, width=6)
    draw.line([120, 724, 120, 876], fill=POT_DARK, width=8)
    # Drips running from the mouth into the puddle.
    for x, y in ((300, 858), (330, 878), (286, 884)):
        draw.ellipse([x - 12, y - 8, x + 12, y + 8], fill=RED)


def draw_trail(draw):
    # Pawprints marching from the puddle straight to the cat,
    # alternating left and right like a little guilty parade.
    steps = [
        (372, 872, -18), (452, 824, 14), (520, 876, -16),
        (596, 826, 12), (660, 874, -14),
    ]
    for x, y, ang in steps:
        paw(draw, x, y, 0.92, ang)


def draw_cat(draw):
    cx = 800
    # Tail curling around the side, tip twitching up.
    draw.arc([cx + 60, 640, cx + 240, 900], start=300, end=130,
             fill=CAT, width=44)
    draw.arc([cx + 60, 640, cx + 240, 900], start=300, end=130,
             fill=CAT_DARK, width=6)
    # Body: a prim upright loaf.
    draw.ellipse([cx - 130, 520, cx + 130, 910], fill=CAT, outline=INK,
                 width=6)
    draw.ellipse([cx - 74, 620, cx + 74, 890], fill=CREAM)
    # Stripes on the flanks.
    for y in (600, 660, 720):
        draw.arc([cx - 128, y - 40, cx - 40, y + 40], 100, 200,
                 fill=CAT_DARK, width=10)
        draw.arc([cx + 40, y - 40, cx + 128, y + 40], -20, 80,
                 fill=CAT_DARK, width=10)
    # Head, held high and blameless.
    draw.polygon([(cx - 108, 420), (cx - 92, 286), (cx - 18, 368)],
                 fill=CAT, outline=INK)
    draw.polygon([(cx + 108, 420), (cx + 92, 286), (cx + 18, 368)],
                 fill=CAT, outline=INK)
    draw.polygon([(cx - 92, 396), (cx - 84, 322), (cx - 38, 366)],
                 fill=PINK)
    draw.polygon([(cx + 92, 396), (cx + 84, 322), (cx + 38, 366)],
                 fill=PINK)
    draw.ellipse([cx - 122, 340, cx + 122, 580], fill=CAT, outline=INK,
                 width=6)
    # Forehead stripes.
    for dx in (-44, 0, 44):
        draw.line([cx + dx, 356, cx + dx, 396], fill=CAT_DARK, width=10)
    # Eyes serenely closed: the face of total innocence.
    for sign in (-1, 1):
        ex = cx + sign * 52
        draw.arc([ex - 30, 440, ex + 30, 486], 15, 165, fill=INK, width=8)
    # Nose and a small, smug, closed-mouth smile.
    draw.polygon([(cx - 14, 492), (cx + 14, 492), (cx, 510)], fill=PINK,
                 outline=INK)
    draw.arc([cx - 34, 496, cx + 2, 532], 20, 120, fill=INK, width=6)
    draw.arc([cx - 2, 496, cx + 34, 532], 60, 160, fill=INK, width=6)
    # Whiskers, perfectly tidy.
    for sign in (-1, 1):
        for dy, tilt in ((-14, -16), (4, 0), (22, 16)):
            draw.line([cx + sign * 62, 500 + dy,
                       cx + sign * 168, 500 + dy + tilt],
                      fill=INK, width=4)
    # Halo, tilted a touch — innocence, but make it fashion.
    draw.ellipse([cx - 92, 216, cx + 80, 264], outline=HALO, width=16)
    # Front legs straight down, paws together like a choirboy —
    # except the left paw, which is still wearing the paint.
    for sign, color in ((-1, RED), (1, CREAM)):
        lx = cx + sign * 52
        draw.rounded_rectangle([lx - 30, 760, lx + 30, 896], radius=28,
                               fill=CAT, outline=INK, width=5)
        draw.ellipse([lx - 34, 862, lx + 34, 912], fill=color, outline=INK,
                     width=5)
    # One last red print right under the painted paw — the signature.
    paw(draw, cx - 96, 946, 0.8, -10)


def main():
    canvas = Image.new("RGB", (SIZE, SIZE), WALL)
    draw = ImageDraw.Draw(canvas)
    draw_room(draw)
    draw_tipped_pot(draw)
    draw_trail(draw)
    draw_cat(draw)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    canvas.save(OUT, "PNG")


if __name__ == "__main__":
    main()
