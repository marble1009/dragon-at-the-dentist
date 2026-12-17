import math
import os

try:
    from PIL import Image, ImageDraw
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

W = H = 1024
SS = 2  # supersample


def _output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not (os.path.isdir(out_dir) and os.access(out_dir, os.W_OK)):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def _fallback_write():
    # Sandbox has no Pillow: decode the pre-rendered PNG shipped as base64
    # text next to this file, using only the standard library.
    import base64
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry_png_b64.txt"), "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    out = _output_path()
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)
    print(out, len(data))


def S(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [S(x0), S(y0), S(x1), S(y1)]


def pts(seq):
    return [(S(x), S(y)) for x, y in seq]


def main():
    if not PIL_AVAILABLE:
        _fallback_write()
        return
    img = Image.new("RGB", (W * SS, H * SS), (214, 238, 240))
    d = ImageDraw.Draw(img, "RGBA")

    # clinic wall and floor
    d.rectangle(box(0, 0, 1024, 760), fill=(214, 238, 240))
    d.rectangle(box(0, 760, 1024, 1024), fill=(168, 205, 208))
    for x in range(0, 1024, 128):
        d.line([S(x), S(760), S(x - 60), S(1024)], fill=(150, 190, 194), width=S(3))
    # poster: giant tooth chart
    d.rounded_rectangle(box(56, 70, 300, 330), radius=S(14), fill=(255, 255, 255),
                        outline=(120, 170, 175), width=S(4))
    d.ellipse(box(118, 105, 238, 215), fill=(255, 255, 255), outline=(90, 140, 150), width=S(5))
    d.polygon(pts([(130, 200), (158, 200), (146, 262)]), fill=(255, 255, 255), outline=(90, 140, 150))
    d.polygon(pts([(198, 200), (226, 200), (210, 262)]), fill=(255, 255, 255), outline=(90, 140, 150))
    d.ellipse(box(150, 140, 168, 158), fill=(60, 80, 90))
    d.ellipse(box(190, 140, 208, 158), fill=(60, 80, 90))
    d.arc(box(155, 150, 205, 195), start=15, end=165, fill=(60, 80, 90), width=S(4))
    for i, wdt in enumerate((180, 140, 165)):
        d.rounded_rectangle(box(86, 282 + i * 0, 86 + wdt, 296), radius=S(7), fill=(180, 215, 218))
    # wall clock
    d.ellipse(box(852, 66, 972, 186), fill=(255, 255, 255), outline=(120, 170, 175), width=S(5))
    d.line([S(912), S(126), S(912), S(88)], fill=(60, 80, 90), width=S(6))
    d.line([S(912), S(126), S(944), S(140)], fill=(60, 80, 90), width=S(6))

    # dentist chair (reclined), drawn before dragon
    d.polygon(pts([(300, 800), (760, 800), (800, 880), (260, 880)]), fill=(70, 120, 140))
    d.rounded_rectangle(box(470, 860, 600, 960), radius=S(16), fill=(90, 140, 160))
    d.rounded_rectangle(box(400, 950, 680, 985), radius=S(14), fill=(70, 120, 140))
    # backrest tilted up to the left where the head rests
    d.polygon(pts([(330, 810), (250, 470), (360, 420), (470, 780)]), fill=(64, 165, 190))
    d.polygon(pts([(345, 790), (278, 495), (355, 458), (445, 765)]), fill=(84, 185, 208))
    # seat cushion
    d.polygon(pts([(430, 780), (790, 780), (830, 845), (420, 845)]), fill=(64, 165, 190))
    d.polygon(pts([(450, 792), (780, 792), (805, 832), (445, 832)]), fill=(84, 185, 208))
    # headrest
    d.rounded_rectangle(box(218, 392, 372, 478), radius=S(30), fill=(64, 165, 190))

    GREEN = (62, 168, 92)
    DARK = (38, 120, 64)
    BELLY = (250, 226, 160)

    # tail curling off the chair to the right, spade tip
    d.line(pts([(720, 760), (860, 800), (930, 740), (905, 650)]), fill=GREEN, width=S(64), joint="curve")
    d.polygon(pts([(905, 600), (862, 672), (948, 672)]), fill=DARK)
    # body sprawled on the chair
    d.ellipse(box(400, 560, 800, 830), fill=GREEN)
    d.ellipse(box(480, 620, 740, 825), fill=BELLY)
    for i in range(5):
        y = 655 + i * 36
        d.arc(box(505, y - 28, 715, y + 28), start=10, end=170, fill=(225, 195, 125), width=S(5))
    # back spikes
    for cx, cy, s in [(455, 575, 34), (545, 548, 40), (640, 552, 38), (725, 585, 32)]:
        d.polygon(pts([(cx - s, cy + 18), (cx, cy - s), (cx + s, cy + 18)]), fill=DARK)
    # wing folded behind body
    d.polygon(pts([(600, 575), (790, 430), (745, 585), (830, 540), (720, 660), (610, 650)]),
              fill=(120, 205, 140), outline=DARK, width=S(4))
    # legs: one dangling, feet with claws gripping the chair edge
    d.line(pts([(690, 800), (700, 905)]), fill=GREEN, width=S(58))
    d.ellipse(box(645, 885, 765, 945), fill=GREEN)
    for cx in (668, 705, 742):
        d.polygon(pts([(cx - 13, 938), (cx + 13, 938), (cx, 972)]), fill=(255, 250, 235))
    d.line(pts([(500, 815), (470, 900)]), fill=GREEN, width=S(54))
    d.ellipse(box(415, 882, 530, 940), fill=GREEN)
    for cx in (438, 472, 505):
        d.polygon(pts([(cx - 12, 934), (cx + 12, 934), (cx, 966)]), fill=(255, 250, 235))
    # arm clutching a tiny teddy for courage
    d.line(pts([(520, 640), (440, 720)]), fill=GREEN, width=S(46))
    d.ellipse(box(392, 700, 478, 786), fill=(196, 138, 90))
    d.ellipse(box(398, 668, 448, 718), fill=(196, 138, 90))
    d.ellipse(box(392, 660, 418, 686), fill=(196, 138, 90))
    d.ellipse(box(428, 660, 454, 686), fill=(196, 138, 90))
    d.ellipse(box(414, 688, 424, 698), fill=(60, 40, 30))
    d.ellipse(box(430, 688, 440, 698), fill=(60, 40, 30))
    d.ellipse(box(416, 716, 456, 752), fill=(232, 196, 150))

    # neck up to the head on the headrest
    d.line(pts([(480, 620), (380, 470)]), fill=GREEN, width=S(120))
    # head: big, tilted back, mouth wide open toward upper right
    d.ellipse(box(215, 250, 545, 520), fill=GREEN)
    # snout
    d.ellipse(box(400, 300, 640, 470), fill=GREEN)
    # horns
    d.polygon(pts([(280, 275), (215, 165), (345, 240)]), fill=(245, 232, 195), outline=(200, 180, 140))
    d.polygon(pts([(390, 252), (365, 140), (460, 225)]), fill=(245, 232, 195), outline=(200, 180, 140))
    # ear frills
    d.polygon(pts([(245, 360), (150, 330), (215, 430)]), fill=(120, 205, 140), outline=DARK, width=S(3))
    # open mouth: dark red wedge
    d.pieslice(box(360, 275, 700, 560), start=-38, end=42, fill=(120, 30, 40))
    d.pieslice(box(400, 320, 665, 520), start=-30, end=34, fill=(165, 45, 55))
    # tongue
    d.ellipse(box(470, 440, 640, 515), fill=(235, 110, 125))
    # upper teeth hanging down
    for i, cx in enumerate(range(455, 665, 42)):
        top = 322 + int(26 * math.sin((cx - 455) / 210 * math.pi))
        d.polygon(pts([(cx - 17, top), (cx + 17, top), (cx, top + 58)]), fill=(255, 252, 240))
    # lower teeth pointing up, one gold tooth
    for i, cx in enumerate(range(470, 650, 45)):
        bot = 492 - int(18 * math.sin((cx - 470) / 180 * math.pi))
        col = (250, 200, 60) if i == 2 else (255, 252, 240)
        d.polygon(pts([(cx - 15, bot), (cx + 15, bot), (cx, bot - 46)]), fill=col)
    # one sore tooth with a crack and a bandage on the cheek
    d.line([S(585), S(360), S(578), S(392)], fill=(120, 110, 90), width=S(3))
    # nostrils on snout top
    d.ellipse(box(585, 318, 612, 340), fill=DARK)
    d.ellipse(box(622, 330, 646, 350), fill=DARK)
    # smoke curling from one nostril
    for cx, cy, r, a in [(620, 285, 16, 120), (645, 248, 22, 95), (628, 205, 28, 70), (660, 158, 36, 45)]:
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(150, 160, 165, a))
    # nervous eye looking sideways at the dentist, raised brow, sweat drop
    d.ellipse(box(330, 320, 415, 405), fill=(255, 255, 255))
    d.ellipse(box(368, 345, 402, 380), fill=(35, 45, 40))
    d.ellipse(box(376, 350, 388, 362), fill=(255, 255, 255))
    d.arc(box(322, 292, 422, 372), start=195, end=330, fill=DARK, width=S(9))
    d.polygon(pts([(300, 300), (318, 258), (336, 300)]), fill=(120, 200, 235))
    d.ellipse(box(300, 292, 336, 322), fill=(120, 200, 235))
    # cheek blush + bandage
    d.ellipse(box(300, 430, 375, 475), fill=(245, 150, 140, 130))
    d.rounded_rectangle(box(255, 455, 340, 492), radius=S(10), fill=(245, 215, 170))
    d.ellipse(box(285, 464, 312, 484), fill=(255, 255, 255))

    # overhead dental lamp
    d.line([S(1024), S(120), S(820), S(210)], fill=(110, 140, 150), width=S(14))
    d.polygon(pts([(760, 190), (880, 190), (845, 262), (795, 262)]), fill=(240, 245, 246),
              outline=(110, 140, 150), width=S(4))
    d.polygon(pts([(795, 262), (845, 262), (720, 560), (560, 560)]), fill=(255, 240, 170, 55))

    # ladder up to the mouth
    for x in (742, 812):
        d.line([S(x), S(985), S(x - 30), S(455)], fill=(150, 110, 70), width=S(13))
    for i in range(8):
        y = 940 - i * 66
        xoff = -30 * (985 - y) / 465
        d.line([S(742 + xoff), S(y), S(812 + xoff), S(y)], fill=(175, 135, 90), width=S(11))

    # tiny dentist standing on the ladder, mirror in hand, peering in
    dx, dy = 735, 470  # feet position on a rung
    d.line([S(dx), S(dy), S(dx - 6), S(dy - 62)], fill=(70, 80, 110), width=S(17))   # legs
    d.line([S(dx + 26), S(dy), S(dx + 20), S(dy - 62)], fill=(70, 80, 110), width=S(17))
    d.rounded_rectangle(box(dx - 26, dy - 128, dx + 48, dy - 52), radius=S(16), fill=(255, 255, 255),
                        outline=(190, 205, 210), width=S(3))  # coat
    d.line([S(dx - 12), S(dy - 112), S(dx - 72), S(dy - 138)], fill=(255, 255, 255), width=S(15))  # arm to mouth
    d.ellipse(box(dx - 86, dy - 150, dx - 62, dy - 126), fill=(245, 200, 165))  # hand
    d.line([S(dx - 74), S(dy - 140), S(dx - 118), S(dy - 168)], fill=(150, 160, 165), width=S(5))  # mirror handle
    d.ellipse(box(dx - 142, dy - 196, dx - 108, dy - 162), fill=(200, 230, 240), outline=(120, 150, 160), width=S(4))
    d.line([S(dx + 38), S(dy - 110), S(dx + 70), S(dy - 70)], fill=(255, 255, 255), width=S(15))  # other arm
    d.ellipse(box(dx - 8, dy - 188, dx + 46, dy - 130), fill=(245, 200, 165))  # head
    d.pieslice(box(dx - 8, dy - 192, dx + 46, dy - 138), start=180, end=360, fill=(90, 70, 55))  # hair
    d.rounded_rectangle(box(dx - 16, dy - 152, dx + 30, dy - 124), radius=S(8), fill=(190, 225, 235))  # mask
    d.ellipse(box(dx + 2, dy - 166, dx + 12, dy - 156), fill=(50, 60, 70))  # eye

    # speech-free sparkle on the gold tooth
    gx, gy = 562, 452
    d.polygon(pts([(gx, gy - 26), (gx + 7, gy - 7), (gx + 26, gy), (gx + 7, gy + 7),
                   (gx, gy + 26), (gx - 7, gy + 7), (gx - 26, gy), (gx - 7, gy - 7)]),
              fill=(255, 235, 140))

    img = img.resize((W, H), Image.LANCZOS)
    out = _output_path()
    img.save(out)
    os.chmod(out, 0o644)
    print(out, img.size)


if __name__ == "__main__":
    main()
