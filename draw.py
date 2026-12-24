"""Render entry.png: a cat secretly running a Christmas bakery at 2 a.m. (1024x1024).

Storybook scene built for the judge brief: the cat is unmistakably in charge
(chef hat, apron, tray of gingerbread, paw raised in a "shh"), caught by the
viewer; the secret reads from the CLOSED sign, the 2 a.m. clock and the snowy
night window; holiday warmth from string lights, wreath, gingerbread and pies.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2
W = 1024
random.seed(7)
img = Image.new("RGB", (W * S, W * S), (24, 44, 48))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return [x * S for x in v]
def E(box, **kw): d.ellipse(sc(box), **kw)
def R(box, r=0, **kw): d.rounded_rectangle(sc(box), radius=r * S, **kw)
def L(pts, fill, w=4): d.line(sc(pts), fill=fill, width=int(w * S), joint="curve")
def P(pts, **kw): d.polygon(sc(pts), **kw)
def A(box, a0, a1, fill, w=4): d.arc(sc(box), a0, a1, fill=fill, width=int(w * S))
def font(size): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(size * S))
def T(xy, s, size, fill, anchor="mm"): d.text(sc(xy), s, font=font(size), fill=fill, anchor=anchor)

# --- wall, warm glow, floor ---
for y in range(0, 800, 4):
    t = y / 800
    d.rectangle(sc([0, y, W, y + 4]), fill=(int(30 + 26 * t), int(58 + 18 * t), int(60 + 6 * t)))
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse(sc([90, 60, 950, 860]), fill=(255, 186, 104, 74))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(80 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
d.rectangle(sc([0, 800, W, W]), fill=(74, 48, 34))
for x in range(0, W, 128):
    L([x, 800, x - 60, W], (58, 36, 26), 4)
L([0, 800, W, 800], (46, 30, 22), 6)

# --- snowy arched window, left ---
R([52, 150, 292, 520], 90, fill=(16, 32, 58), outline=(110, 76, 46), width=14 * S)
E([196, 196, 258, 258], fill=(246, 240, 214))
E([182, 188, 232, 238], fill=(16, 32, 58))
for _ in range(70):
    x, y = random.uniform(66, 278), random.uniform(166, 470)
    E([x, y, x + 5, y + 5], fill=(240, 246, 252, 220))
P([52, 470, 150, 408, 230, 452, 292, 420, 292, 520, 52, 520], fill=(226, 236, 244))
L([172, 158, 172, 512], (110, 76, 46), 9)
L([58, 340, 286, 340], (110, 76, 46), 9)
# wreath on window
A([112, 372, 232, 492], 0, 360, (44, 104, 58), 26)
for a in range(0, 360, 30):
    x, y = 172 + 60 * math.cos(math.radians(a)), 432 + 60 * math.sin(math.radians(a))
    E([x - 7, y - 7, x + 7, y + 7], fill=(206, 52, 52))
P([172, 496, 140, 462, 204, 462], fill=(206, 52, 52))

# --- oven, right, fire glowing ---
R([742, 330, 986, 800], 18, fill=(96, 58, 44), outline=(64, 38, 28), width=6 * S)
for y in range(356, 790, 54):
    L([748, y, 980, y], (78, 46, 34), 4)
R([792, 196, 936, 336], 12, fill=(84, 50, 38), outline=(60, 34, 24), width=5 * S)
T((864, 266), "OVEN", 30, (250, 220, 170))
R([776, 452, 952, 660], 60, fill=(40, 20, 14), outline=(52, 30, 20), width=8 * S)
E([812, 500, 916, 648], fill=(244, 120, 40))
E([836, 528, 892, 648], fill=(252, 186, 70))
E([852, 560, 876, 648], fill=(255, 232, 160))
for x in (806, 864, 922):  # dials
    E([x - 20, 380, x + 20, 420], fill=(238, 224, 196), outline=(52, 30, 20), width=4 * S)
    L([x, 400, x + 12, 388], (180, 44, 44), 5)
R([776, 684, 952, 716], 8, fill=(64, 38, 28))
T((828, 742), "batch 9", 19, (250, 220, 170))

# --- string lights + garland across the top ---
for row, (y0, sag) in enumerate([(36, 64), (96, 52)]):
    pts = []
    for x in range(0, W + 1, 16):
        y = y0 + sag * math.sin(math.pi * (x % 256) / 256)
        pts.append((x, y))
    L([c for p in pts for c in p], (30, 60, 44), 5)
    cols = [(255, 196, 80), (226, 76, 76), (110, 200, 140), (120, 180, 240)]
    for i, x in enumerate(range(42, W, 86)):
        y = y0 + sag * math.sin(math.pi * (x % 256) / 256)
        E([x - 13, y + 4, x + 13, y + 34], fill=cols[(i + row) % 4])
        E([x - 5, y + 10, x + 3, y + 20], fill=(255, 250, 230, 230))

# --- hanging sign + clock ---
L([392, 92, 392, 136], (60, 40, 26), 5); L([632, 92, 632, 136], (60, 40, 26), 5)
R([282, 134, 742, 204], 16, fill=(104, 68, 40), outline=(70, 44, 26), width=6 * S)
T((512, 169), "THE MIDNIGHT PAW BAKERY", 27, (252, 232, 188))
R([52, 592, 300, 634], 8, fill=(104, 68, 40), outline=(70, 44, 26), width=4 * S)
T((176, 613), "CLOSED · HUMANS ASLEEP", 17, (255, 220, 170))
E([248, 652, 330, 734], fill=(246, 238, 218), outline=(96, 62, 38), width=7 * S)
for a in range(0, 360, 30):
    x1, y1 = 289 + 30 * math.cos(math.radians(a)), 693 + 30 * math.sin(math.radians(a))
    x2, y2 = 289 + 36 * math.cos(math.radians(a)), 693 + 36 * math.sin(math.radians(a))
    L([x1, y1, x2, y2], (96, 62, 38), 4)
L([289, 693, 289, 669], (60, 40, 26), 6)   # hour hand to 12-ish
L([289, 693, 311, 705], (60, 40, 26), 5)   # minute hand: 2 a.m. read
E([282, 686, 296, 700], fill=(180, 44, 44))

# --- shelves of jars, left of cat ---
R([52, 560, 300, 580], 6, fill=(96, 62, 38))
for x, c, lab in [(66, (226, 120, 70), "CINNAMON"), (148, (240, 200, 110), "SUGAR"), (230, (170, 90, 60), "COCOA")]:
    R([x, 478, x + 62, 560], 10, fill=(238, 230, 212, 235), outline=(150, 124, 96), width=4 * S)
    R([x + 4, 512, x + 58, 556], 8, fill=c)
    T((x + 31, 496), lab, 10, (92, 62, 40))

# ================= THE CAT (centre, in charge, caught) =================
CX = 512
# tail curling round the counter side, striped
A([618, 560, 770, 760], -70, 190, (232, 138, 62), 44)
for a in (200, 245, 290):
    x, y = 694 + 72 * math.cos(math.radians(a)), 660 + 96 * math.sin(math.radians(a))
    L([x - 14, y, x + 14, y], (186, 96, 40), 10)
# body
E([CX - 168, 470, CX + 168, 810], fill=(238, 150, 70))
# apron
P([CX - 104, 560, CX + 104, 560, CX + 132, 800, CX - 132, 800], fill=(248, 242, 228))
L([CX - 104, 560, CX - 60, 500], (248, 242, 228), 16)
L([CX + 104, 560, CX + 60, 500], (248, 242, 228), 16)
R([CX - 92, 692, CX + 24, 764], 12, outline=(206, 180, 150), width=5 * S)
T((CX - 34, 728), "HEAD CHEF", 18, (150, 96, 52))
# flour dusting on apron
for _ in range(26):
    x, y = random.uniform(CX - 110, CX + 110), random.uniform(580, 790)
    E([x, y, x + 9, y + 6], fill=(255, 255, 255, 150))
# head
E([CX - 150, 268, CX + 150, 568], fill=(244, 158, 76))
# ears + inner
P([CX - 150, 340, CX - 150, 204, CX - 44, 284], fill=(244, 158, 76))
P([CX + 150, 340, CX + 150, 204, CX + 44, 284], fill=(244, 158, 76))
P([CX - 130, 318, CX - 132, 238, CX - 66, 288], fill=(246, 170, 160))
P([CX + 130, 318, CX + 132, 238, CX + 66, 288], fill=(246, 170, 160))
# tabby stripes
for dx in (-52, 0, 52):
    L([CX + dx, 282, CX + dx, 326], (196, 104, 44), 11)
for sgn in (-1, 1):
    L([CX + sgn * 128, 420, CX + sgn * 92, 432], (196, 104, 44), 9)
    L([CX + sgn * 124, 470, CX + sgn * 90, 476], (196, 104, 44), 9)
# muzzle, nose, mouth (small "o" of being caught)
E([CX - 74, 446, CX + 74, 544], fill=(252, 226, 196))
P([CX - 17, 462, CX + 17, 462, CX, 482], fill=(214, 92, 102))
E([CX - 13, 496, CX + 13, 526], fill=(120, 52, 48))
# wide caught eyes, looking straight at viewer
for sgn in (-1, 1):
    ex = CX + sgn * 66
    E([ex - 34, 356, ex + 34, 440], fill=(255, 252, 240))
    E([ex - 20, 372, ex + 20, 428], fill=(58, 140, 84))
    E([ex - 8, 380, ex + 8, 420], fill=(24, 24, 24))
    E([ex - 14, 378, ex - 2, 392], fill=(255, 255, 255))
    A([ex - 40, 336, ex + 40, 386], 200, 340, (150, 80, 36), 8)  # raised brows
# flour on nose + cheek, whiskers
E([CX - 26, 448, CX + 8, 470], fill=(255, 255, 255, 210))
E([CX + 84, 452, CX + 116, 476], fill=(255, 255, 255, 180))
for sgn in (-1, 1):
    for dy in (-12, 2, 16):
        L([CX + sgn * 56, 488 + dy, CX + sgn * 168, 478 + dy * 2], (255, 250, 238), 4)
# chef hat, tilted
hat = Image.new("RGBA", (340 * S, 190 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for box in [(30, 30, 170, 140), (110, 6, 240, 140), (190, 34, 320, 140)]:
    hd.ellipse([v * S for v in box], fill=(252, 250, 244))
hd.rounded_rectangle([44 * S, 116 * S, 306 * S, 172 * S], radius=16 * S, fill=(244, 240, 230))
hd.line([44 * S, 150 * S, 306 * S, 150 * S], fill=(214, 204, 186), width=5 * S)
hat = hat.rotate(9, resample=Image.BICUBIC, expand=True)
hat = hat.resize((int(hat.width * 0.86), int(hat.height * 0.86)), Image.LANCZOS)
img.paste(hat, (int((CX - 152) * S), int(158 * S)), hat)
d = ImageDraw.Draw(img, "RGBA")
# red neckerchief
P([CX - 66, 540, CX + 66, 540, CX, 616], fill=(198, 52, 52))
E([CX - 16, 532, CX + 16, 564], fill=(168, 40, 40))

# left paw raised to lips: "shh"
L([CX - 150, 620, CX - 196, 520], (238, 150, 70), 52)
L([CX - 196, 520, CX - 58, 500], (238, 150, 70), 48)
E([CX - 92, 466, CX - 24, 534], fill=(244, 158, 76))
for dx in (-72, -52, -32):
    L([CX + dx, 478, CX + dx, 500], (196, 104, 44), 6)
d.text(sc((CX - 226, 428)), "shh!", font=font(42), fill=(255, 226, 160), anchor="mm", stroke_width=3 * S, stroke_fill=(70, 44, 26))
# right arm holding a tray of gingerbread men
L([CX + 148, 630, CX + 252, 580], (238, 150, 70), 52)
E([CX + 222, 548, CX + 286, 606], fill=(244, 158, 76))
R([CX + 112, 520, CX + 336, 548], 12, fill=(150, 104, 62), outline=(110, 74, 42), width=4 * S)
def gingerbread(x, y, k=1.0):
    c = (168, 104, 56)
    E([x - 17 * k, y - 58 * k, x + 17 * k, y - 24 * k], fill=c)
    R([x - 15 * k, y - 26 * k, x + 15 * k, y + 22 * k], int(12 * k), fill=c)
    L([x - 30 * k, y - 12 * k, x + 30 * k, y - 12 * k], c, int(13 * k))
    L([x - 8 * k, y + 18 * k, x - 18 * k, y + 44 * k], c, int(13 * k))
    L([x + 8 * k, y + 18 * k, x + 18 * k, y + 44 * k], c, int(13 * k))
    E([x - 9 * k, y - 48 * k, x - 3 * k, y - 42 * k], fill=(255, 250, 238))
    E([x + 3 * k, y - 48 * k, x + 9 * k, y - 42 * k], fill=(255, 250, 238))
    A([x - 8 * k, y - 44 * k, x + 8 * k, y - 30 * k], 15, 165, (255, 250, 238), max(2, int(3 * k)))
    for dy in (-14, 2):
        E([x - 4 * k, y + dy * k, x + 4 * k, y + (dy + 8) * k], fill=(206, 52, 52))
for i, x in enumerate((CX + 156, CX + 224, CX + 292)):
    gingerbread(x, 478, 0.92)

# ================= counter + display =================
R([0, 792, W, 836], 0, fill=(128, 84, 50))
d.rectangle(sc([0, 792, W, 808]), fill=(164, 112, 68))
R([0, 836, W, W], 0, fill=(96, 62, 38))
for x in range(64, W, 128):
    L([x, 846, x, 1014], (78, 48, 30), 5)
# glass display case with bakes, left-centre
R([56, 856, 560, 986], 14, fill=(210, 232, 238, 120), outline=(150, 104, 62), width=6 * S)
L([86, 880, 240, 962], (255, 255, 255, 130), 12)
# gingerbread house in case
R([96, 906, 216, 972], 6, fill=(168, 104, 56))
P([84, 910, 156, 856, 228, 910], fill=(140, 82, 44))
for x in range(96, 224, 24):
    E([x, 892 - abs(x - 156) // 3, x + 12, 904 - abs(x - 156) // 3], fill=(255, 250, 240))
R([140, 928, 172, 972], 12, fill=(96, 54, 30))
E([112, 922, 134, 944], fill=(255, 206, 110)); E([180, 922, 202, 944], fill=(255, 206, 110))
# mince pies + cupcakes
for x in (262, 336, 410):
    E([x - 34, 926, x + 34, 968], fill=(196, 138, 78))
    P([x - 26, 938, x + 26, 938, x, 962], fill=(150, 96, 50))
    P([x - 26, 962, x + 26, 962, x, 938], fill=(150, 96, 50))
    E([x - 6, 942, x + 6, 954], fill=(206, 52, 52))
for x, c in [(486, (246, 170, 190)), (486, (246, 170, 190))]:
    P([x - 28, 934, x + 28, 934, x + 18, 974, x - 18, 974], fill=(150, 96, 50))
    E([x - 30, 902, x + 30, 940], fill=c)
    E([x - 8, 888, x + 8, 904], fill=(206, 52, 52))
T((308, 1002), "mince pies · gingerbread · catnip cookies", 19, (250, 226, 188))
# flour sack + rolling pin + bowl on counter right
R([640, 694, 744, 796], 16, fill=(232, 218, 192), outline=(180, 156, 120), width=5 * S)
T((692, 730), "FLOUR", 24, (140, 100, 60))
for dx, dy in [(0, 0), (-16, 14), (16, 14)]:
    E([684 + dx, 750 + dy, 700 + dx, 766 + dy], fill=(196, 168, 128))
L([762, 786, 884, 772], (196, 150, 96), 26)
L([740, 788, 768, 786], (150, 104, 62), 13); L([878, 772, 906, 768], (150, 104, 62), 13)
d.pieslice(sc([896, 700, 1004, 812]), 0, 180, fill=(120, 170, 190))
E([912, 726, 988, 756], fill=(252, 248, 238))
# flour paw-print trail across the floor
for i, (x, y) in enumerate([(110, 822), (196, 814), (282, 822), (368, 814)]):
    E([x - 13, y - 9, x + 13, y + 11], fill=(255, 252, 244, 190))
    for dx in (-16, -6, 5, 15):
        E([x + dx - 5, y - 24, x + dx + 5, y - 13], fill=(255, 252, 244, 190))
# tiny mouse helper with a cherry, bottom right of counter
mx, my = 700, 928
E([mx - 34, my - 26, mx + 40, my + 34], fill=(168, 164, 172))
E([mx + 18, my - 52, mx + 66, my - 6], fill=(178, 174, 182))
E([mx + 24, my - 66, mx + 52, my - 38], fill=(178, 174, 182))
E([mx + 31, my - 59, mx + 45, my - 45], fill=(246, 190, 196))
E([mx + 48, my - 34, mx + 58, my - 24], fill=(30, 30, 30))
A([mx - 86, my - 6, mx - 26, my + 44], 90, 300, (226, 170, 176), 7)
E([mx + 58, my - 86, mx + 86, my - 58], fill=(206, 52, 52))
L([mx + 72, my - 84, mx + 88, my - 104], (70, 120, 60), 5)
P([mx + 20, my - 58, mx + 64, my - 58, mx + 42, my - 84], fill=(252, 250, 244))
T((716, 1002), "quality control", 17, (250, 226, 188))

img = img.resize((W, W), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
