#!/usr/bin/env python3
"""Render 'The Cat Is Innocent': a serene cat sitting in the goldfish bowl,
the evicted goldfish glaring from a teacup. Flat shapes, 4x supersampled."""
import math
from PIL import Image, ImageDraw

S = 4  # supersample factor; all coordinates below are in 1024-space


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


WALL = (21, 94, 99)
WALL_DARK = (16, 74, 79)
FLOOR = (217, 154, 98)
FLOOR_LINE = (196, 132, 78)
RUG = (246, 231, 200)
RUG_RING = (214, 90, 82)
GLOW = (249, 235, 192)
CAT = (35, 32, 43)
CAT_SOFT = (52, 48, 64)
CREAM = (255, 247, 234)
PINK = (244, 154, 193)
NOSE = (240, 110, 150)
RED = (230, 57, 70)
RED_DARK = (190, 38, 52)
GOLD = (255, 201, 60)
GLASS = (168, 222, 238)
GLASS_EDGE = (205, 240, 248)
WATER = (79, 179, 217)
FISH = (255, 140, 46)
FISH_DARK = (232, 104, 26)
FISH_LIGHT = (255, 183, 102)
INK = (30, 28, 36)

img = Image.new("RGB", (1024 * S, 1024 * S), WALL)
d = ImageDraw.Draw(img, "RGBA")

# ---- room: wall, floor, rug, saintly glow behind the cat ----
d.rectangle(box(0, 0, 1024, 768), fill=WALL)
for x in range(0, 1025, 128):  # faint wall panels
    d.line(pts([(x, 0), (x, 768)]), fill=WALL_DARK + (70,), width=sc(3))
d.rectangle(box(0, 768, 1024, 1024), fill=FLOOR)
for y in (828, 898, 968):
    d.line(pts([(0, y), (1024, y)]), fill=FLOOR_LINE, width=sc(4))
d.ellipse(box(42, 742, 982, 952), fill=RUG)
d.ellipse(box(78, 762, 946, 932), outline=RUG_RING, width=sc(7))
d.ellipse(box(96, 36, 724, 664), fill=GLOW + (90,))

# ---- floor shadows + spilled-water trail from bowl to teacup ----
d.ellipse(box(150, 852, 690, 922), fill=(90, 50, 30, 70))
d.ellipse(box(672, 856, 952, 916), fill=(90, 50, 30, 70))
for cx, cy, rx, ry in [(648, 884, 34, 12), (700, 862, 24, 9), (742, 888, 17, 7)]:
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=WATER + (190,))

# ---- back half of the bowl rim, behind the cat ----
d.arc(box(245, 428, 585, 516), start=180, end=360,
      fill=GLASS_EDGE, width=sc(13))

# ---- cat body inside the bowl (glass goes over it later) ----
d.ellipse(box(248, 408, 582, 872), fill=CAT)
d.ellipse(box(356, 548, 474, 800), fill=CREAM)  # modest white chest

# ---- head ----
for ear in [[(292, 238), (268, 92), (402, 158)], [(538, 238), (562, 92), (428, 158)]]:
    d.polygon(pts(ear), fill=CAT)
for ear in [[(308, 208), (296, 126), (372, 166)], [(522, 208), (534, 126), (458, 166)]]:
    d.polygon(pts(ear), fill=PINK)
d.ellipse(box(250, 132, 580, 462), fill=CAT)
for sx in (372, 415, 458):  # forehead tabby stripes
    d.line(pts([(sx, 158), (sx, 196)]), fill=CAT_SOFT, width=sc(13))
d.ellipse(box(322, 330, 508, 456), fill=CREAM)  # muzzle
d.ellipse(box(276, 330, 336, 382), fill=PINK + (120,))  # blush
d.ellipse(box(494, 330, 554, 382), fill=PINK + (120,))

# serene closed eyes (happy arcs) + raised innocent brows
for cx in (342, 488):
    d.arc(box(cx - 42, 252, cx + 42, 322), start=195, end=345,
          fill=CREAM, width=sc(13))
    d.arc(box(cx - 34, 214, cx + 34, 262), start=205, end=335,
          fill=CAT_SOFT, width=sc(9))
# nose + tiny smug mouth
d.polygon(pts([(394, 356), (436, 356), (415, 382)]), fill=NOSE)
d.arc(box(380, 372, 415, 408), start=15, end=150, fill=INK, width=sc(8))
d.arc(box(415, 372, 450, 408), start=30, end=165, fill=INK, width=sc(8))
# whiskers
for side in (-1, 1):
    for i, dy in enumerate((-14, 6, 26)):
        x0 = 415 + side * 62
        x1 = 415 + side * 196
        d.line(pts([(x0, 384 + dy), (x1, 372 + dy + i * 10)]),
               fill=CREAM, width=sc(6))

# ---- golden halo, tilted, on its own layer ----
halo = Image.new("RGBA", (340 * S, 120 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse(box(14, 22, 326, 98), outline=GOLD + (255,), width=sc(17))
halo = halo.rotate(7, resample=Image.BICUBIC, expand=True)
img.paste(halo, (int(sc(245)), int(sc(18))), halo)
d = ImageDraw.Draw(img, "RGBA")

# sparkles around the halo
for cx, cy, r in [(196, 150, 26), (640, 196, 20), (604, 96, 15)]:
    star = []
    for i in range(8):
        ang = math.pi / 2 * (i // 2) + (math.pi / 4 if i % 2 else 0)
        rad = r if i % 2 == 0 else r * 0.34
        star.append((cx + rad * math.cos(ang), cy - rad * math.sin(ang)))
    d.polygon(pts(star), fill=GLOW)

# ---- fishbowl glass over the body, water left in the bottom ----
glass = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glass)
gd.ellipse(box(120, 380, 710, 915), fill=GLASS + (66,))
gd.ellipse(box(190, 742, 640, 900), fill=WATER + (120,))  # leftover water
mask = Image.new("L", img.size, 0)
md = ImageDraw.Draw(mask)
md.ellipse(box(120, 380, 710, 915), fill=255)
md.rectangle(box(0, 0, 1024, 468), fill=0)  # glass starts below the rim
img.paste(glass, (0, 0), Image.composite(
    glass.split()[3], Image.new("L", img.size, 0), mask))
d = ImageDraw.Draw(img, "RGBA")
d.arc(box(120, 380, 710, 915), start=-6, end=186,
      fill=GLASS_EDGE, width=sc(11))
# glass highlight streak
d.arc(box(172, 478, 424, 856), start=102, end=150,
      fill=(255, 255, 255, 120), width=sc(18))
# front half of the rim, in front of the chest, below the chin
d.arc(box(245, 428, 585, 516), start=0, end=180,
      fill=GLASS_EDGE, width=sc(13))

# ---- tail curling out of the bowl on the left, white tip lifted ----
tail_path = [(272, 502), (204, 530), (158, 586), (146, 662),
             (168, 736), (216, 782), (262, 788)]
d.line(pts(tail_path), fill=CAT, width=sc(44), joint="curve")
for x, y in tail_path:
    d.ellipse(box(x - 22, y - 22, x + 22, y + 22), fill=CAT)
d.ellipse(box(238, 764, 286, 812), fill=CREAM)

# ---- front paws draped innocently over the rim ----
for cx in (300, 530):
    d.rounded_rectangle(box(cx - 40, 462, cx + 40, 596), radius=sc(40),
                        fill=CAT)
    d.ellipse(box(cx - 34, 538, cx + 34, 596), fill=CREAM)
    for dx in (-15, 15):
        d.line(pts([(cx + dx, 564), (cx + dx, 588)]), fill=INK, width=sc(6))

# ---- red bowtie: dressed for the alibi ----
d.polygon(pts([(415, 482), (322, 440), (322, 524)]), fill=RED)
d.polygon(pts([(415, 482), (508, 440), (508, 524)]), fill=RED)
d.polygon(pts([(415, 482), (322, 524), (360, 482)]), fill=RED_DARK)
d.polygon(pts([(415, 482), (508, 524), (470, 482)]), fill=RED_DARK)
d.ellipse(box(392, 458, 438, 506), fill=RED_DARK)

# ---- the evicted goldfish, crammed in a teacup, glaring back ----
cup_x = 812
# saucer
d.ellipse(box(664, 836, 960, 908), fill=CREAM)
d.ellipse(box(664, 836, 960, 908), outline=(214, 200, 178), width=sc(5))
d.ellipse(box(712, 852, 912, 896), fill=(240, 228, 206))
# cup handle behind body
d.arc(box(884, 724, 972, 824), start=-72, end=96, fill=CREAM, width=sc(26))
# fish body rising well out of the cup, tail fan up behind it
d.polygon(pts([(cup_x + 38, 548), (cup_x + 132, 472), (cup_x + 118, 556),
                (cup_x + 144, 618), (cup_x + 50, 626)]), fill=FISH_DARK)
d.ellipse(box(cup_x - 76, 490, cup_x + 76, 764), fill=FISH)
d.ellipse(box(cup_x - 46, 610, cup_x + 46, 758), fill=FISH_LIGHT)
# side fin, pointing accusingly at the cat
d.polygon(pts([(cup_x - 58, 646), (cup_x - 132, 682), (cup_x - 50, 714)]),
          fill=FISH_DARK)
# scales
for sx, sy in [(-32, 694), (2, 706)]:
    d.arc(box(cup_x + sx - 17, sy - 14, cup_x + sx + 17, sy + 16),
          start=15, end=165, fill=FISH_DARK, width=sc(6))
# annoyed face: big eye locked on the cat, flat mouth, angled brow
d.ellipse(box(cup_x - 60, 552, cup_x + 6, 620), fill=(255, 255, 255))
d.ellipse(box(cup_x - 58, 568, cup_x - 24, 602), fill=INK)
d.ellipse(box(cup_x - 52, 573, cup_x - 38, 587), fill=(255, 255, 255))
d.line(pts([(cup_x - 64, 538), (cup_x + 8, 554)]), fill=FISH_DARK,
       width=sc(11))
d.line(pts([(cup_x - 48, 644), (cup_x + 18, 644)]), fill=INK, width=sc(9))
# cup body over the fish's lower half, water surface at the brim
d.polygon(pts([(cup_x - 118, 716), (cup_x + 118, 716),
                (cup_x + 88, 856), (cup_x - 88, 856)]), fill=CREAM)
d.ellipse(box(cup_x - 88, 824, cup_x + 88, 876), fill=CREAM)
d.polygon(pts([(cup_x - 108, 762), (cup_x + 108, 762),
                (cup_x + 100, 800), (cup_x - 100, 800)]), fill=RED)
d.ellipse(box(cup_x - 118, 692, cup_x + 118, 740), fill=WATER)
d.ellipse(box(cup_x - 118, 692, cup_x + 118, 740),
          outline=GLASS_EDGE, width=sc(7))
# droplets the fish splashed out
for cx, cy, r in [(700, 596, 10), (940, 640, 11)]:
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=WATER + (220,))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("innocent.png", optimize=True)
print("saved innocent.png")
