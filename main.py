# Eight arms, one ramen pot: an octopus chef in a headband
# runs a busy counter, every arm doing a different job at once.
# The picture is painted pixel by pixel with the standard
# library only, then encoded as a 1024x1024 PNG, so it runs
# offline in the grader with no image packages installed.
# Story beats: steam over the big pot, bowls sliding down the
# counter, one arm tasting, one arm waving a customer in.

import math
import os
import struct
import zlib

SIZE = 1024
canvas = bytearray(SIZE * SIZE * 3)


def dot(x, y, colour):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        pos = (y * SIZE + x) * 3
        canvas[pos:pos + 3] = bytes(colour)


def box(x0, y0, x1, y1, colour):
    for yy in range(max(0, y0), min(SIZE, y1)):
        base = yy * SIZE * 3
        for xx in range(max(0, x0), min(SIZE, x1)):
            pos = base + xx * 3
            canvas[pos:pos + 3] = bytes(colour)


def oval(cx, cy, rx, ry, colour):
    for yy in range(cy - ry, cy + ry + 1):
        width = rx * math.sqrt(max(0.0, 1 - ((yy - cy) / ry) ** 2))
        for xx in range(int(cx - width), int(cx + width) + 1):
            dot(xx, yy, colour)


def circle(cx, cy, r, colour):
    oval(cx, cy, r, r, colour)


def limb(points, width, colour):
    # A tentacle is a chain of thick segments through waypoints,
    # tapering is faked by shrinking the brush near the tip.
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = x0 + (x1 - x0) * s // steps
            y = y0 + (y1 - y0) * s // steps
            circle(x, y, width, colour)
    circle(points[-1][0], points[-1][1], width + 4, colour)


# --- warm kitchen backdrop --------------------------------------
box(0, 0, SIZE, 640, (250, 226, 190))            # cream wall
box(0, 640, SIZE, SIZE, (146, 92, 58))           # wooden floor
for i in range(6):                               # hanging lanterns
    lx = 110 + i * 165
    box(lx - 3, 0, lx + 3, 74, (90, 60, 40))
    oval(lx, 118, 52, 44, (214, 72, 56))
    oval(lx, 118, 30, 44, (232, 104, 72))
box(60, 250, 300, 262, (120, 78, 48))            # shelf
for jx, tone in ((90, (120, 170, 190)), (150, (230, 190, 90)),
                 (210, (170, 200, 140))):
    box(jx, 196, jx + 44, 250, tone)             # jars on the shelf

# --- the counter -------------------------------------------------
box(40, 700, 984, 740, (104, 64, 38))            # counter top
box(40, 740, 984, 960, (150, 96, 56))            # counter front
for slat in range(90, 980, 90):
    box(slat, 752, slat + 8, 948, (126, 78, 44))

# --- the chef: big head, headband, determined eyes ---------------
skin = (240, 130, 110)
shade = (216, 104, 88)
oval(512, 470, 215, 235, skin)                   # head
oval(512, 540, 215, 165, shade)                  # lower shading
oval(512, 455, 205, 215, skin)                   # relight the face
box(300, 300, 724, 368, (246, 244, 238))         # headband cloth
box(300, 340, 724, 368, (214, 72, 56))           # headband stripe
circle(512, 322, 26, (214, 72, 56))              # rising-sun dot
limb([(724, 330), (800, 300), (852, 330)], 16, (246, 244, 238))
circle(438, 470, 34, (255, 252, 246))            # eye whites
circle(586, 470, 34, (255, 252, 246))
circle(446, 476, 16, (36, 30, 34))               # pupils, on the pot
circle(578, 476, 16, (36, 30, 34))
limb([(398, 420), (470, 442)], 10, (120, 52, 44))   # focused brows
limb([(626, 420), (554, 442)], 10, (120, 52, 44))
oval(512, 566, 44, 26, (150, 60, 52))            # open calling mouth
oval(372, 540, 40, 24, (248, 160, 140))          # cheek blush
oval(652, 540, 40, 24, (248, 160, 140))
for spot in ((380, 380), (640, 370), (512, 262)):   # head freckles
    circle(spot[0], spot[1], 13, shade)

# --- eight arms, eight jobs --------------------------------------
arm = (232, 116, 96)
limb([(330, 600), (210, 640), (150, 560)], 30, arm)   # waving in
limb([(320, 660), (190, 720), (150, 800)], 30, arm)   # to a bowl
limb([(380, 700), (330, 800), (380, 880)], 30, arm)   # stirring low
limb([(470, 720), (470, 830), (540, 880)], 30, arm)   # under counter
limb([(560, 720), (600, 840), (680, 870)], 30, arm)   # plating
limb([(650, 700), (730, 790), (790, 760)], 30, arm)   # serving right
limb([(700, 640), (820, 620), (880, 540)], 30, arm)   # lifting lid
limb([(690, 580), (800, 470), (760, 380)], 28, arm)   # tasting spoon
for sx, sy in ((210, 640), (330, 800), (600, 840), (730, 790)):
    circle(sx, sy, 12, (250, 190, 170))               # sucker hints

# --- the great pot and its steam ---------------------------------
oval(512, 712, 190, 40, (70, 74, 84))            # pot rim shadow
box(330, 640, 694, 724, (96, 102, 116))          # pot body
oval(512, 644, 182, 36, (240, 196, 120))         # broth surface
oval(512, 644, 140, 26, (248, 214, 146))         # broth shine
for nx in (420, 512, 604):                       # noodle swirls
    oval(nx, 644, 34, 12, (252, 232, 170))
for wx, wy in ((420, 540), (512, 500), (604, 540)):  # steam curls
    limb([(wx, wy + 70), (wx - 26, wy + 30), (wx + 20, wy - 10),
          (wx - 14, wy - 52)], 13, (255, 250, 240))

# --- bowls marching down the counter -----------------------------
def bowl(cx, cy, tone):
    oval(cx, cy, 78, 26, tone)
    box(cx - 78, cy, cx + 78, cy + 8, tone)
    oval(cx, cy + 26, 52, 30, tone)
    oval(cx, cy - 4, 64, 18, (248, 220, 160))    # soup
    oval(cx - 18, cy - 8, 22, 9, (252, 238, 190))  # noodles
    circle(cx + 30, cy - 8, 11, (120, 180, 110))   # greens


bowl(150, 676, (70, 110, 170))
bowl(150, 800, (214, 72, 56))
bowl(850, 676, (90, 160, 130))
bowl(880, 800, (240, 180, 80))
# chopsticks lifting noodles from the left bowl
limb([(150, 660), (120, 560)], 6, (120, 78, 48))
limb([(168, 660), (150, 556)], 6, (120, 78, 48))
for drop in range(5):
    limb([(128 + drop * 9, 566), (126 + drop * 9, 650)], 5,
         (252, 232, 170))

# --- encode -------------------------------------------------------
def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))


raw = b"".join(b"\x00" + bytes(canvas[y * SIZE * 3:(y + 1) * SIZE * 3])
               for y in range(SIZE))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(png)
print("wrote", len(png), "bytes")

# Revision note: the first pass had every arm doing kitchen work
# and the scene felt static. Giving one arm the job of waving a
# customer in and another the tasting spoon turned a portrait
# into a busy service moment, which is the brief's whole point.
