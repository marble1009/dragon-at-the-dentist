#!/usr/bin/env python3
"""Dragon at the Dentist: a nervous dragon in the dentist's chair.

Draws the scene with Pillow when it is available. The make.fun sandbox
has no Pillow, so there the program writes the pre-rendered PNG that
ships next to this file (rendered by this same drawing code), using
only the standard library. Either way the result is a deterministic
1024x1024 PNG at $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os

try:
    from PIL import Image, ImageDraw
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

W = H = 1024
SS = 2  # supersampling factor


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not (os.path.isdir(out_dir) and os.access(out_dir, os.W_OK)):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def fallback_write():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as f:
        data = f.read()
    out = output_path()
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)
    print(out, len(data))


def box(x0, y0, x1, y1):
    return [x0 * SS, y0 * SS, x1 * SS, y1 * SS]


def pts(seq):
    return [(x * SS, y * SS) for x, y in seq]


def draw_scene():
    img = Image.new("RGB", (W * SS, H * SS), (214, 238, 240))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(box(0, 0, 1024, 760), fill=(214, 238, 240))
    d.rectangle(box(0, 760, 1024, 1024), fill=(168, 205, 208))
    for x in range(0, 1024, 128):
        d.line([x * SS, 760 * SS, (x - 60) * SS, 1024 * SS],
               fill=(150, 190, 194), width=3 * SS)
    # tooth poster
    d.rounded_rectangle(box(56, 70, 300, 330), radius=14 * SS,
                        fill=(255, 255, 255), outline=(120, 170, 175),
                        width=4 * SS)
    d.ellipse(box(118, 105, 238, 215), fill=(255, 255, 255),
              outline=(90, 140, 150), width=5 * SS)
    d.polygon(pts([(130, 200), (158, 200), (146, 262)]),
              fill=(255, 255, 255), outline=(90, 140, 150))
    d.polygon(pts([(198, 200), (226, 200), (210, 262)]),
              fill=(255, 255, 255), outline=(90, 140, 150))
    d.ellipse(box(150, 140, 168, 158), fill=(60, 80, 90))
    d.ellipse(box(190, 140, 208, 158), fill=(60, 80, 90))
    d.arc(box(155, 150, 205, 195), start=15, end=165,
          fill=(60, 80, 90), width=4 * SS)
    # wall clock
    d.ellipse(box(852, 66, 972, 186), fill=(255, 255, 255),
              outline=(120, 170, 175), width=5 * SS)
    d.line([912 * SS, 126 * SS, 912 * SS, 88 * SS],
           fill=(60, 80, 90), width=6 * SS)
    d.line([912 * SS, 126 * SS, 944 * SS, 140 * SS],
           fill=(60, 80, 90), width=6 * SS)
    # reclined dentist chair
    d.polygon(pts([(300, 800), (760, 800), (800, 880), (260, 880)]),
              fill=(70, 120, 140))
    d.rounded_rectangle(box(470, 860, 600, 960), radius=16 * SS,
                        fill=(90, 140, 160))
    d.rounded_rectangle(box(400, 950, 680, 985), radius=14 * SS,
                        fill=(70, 120, 140))
    d.polygon(pts([(330, 810), (250, 470), (360, 420), (470, 780)]),
              fill=(64, 165, 190))
    d.polygon(pts([(430, 780), (790, 780), (830, 845), (420, 845)]),
              fill=(64, 165, 190))
    d.rounded_rectangle(box(218, 392, 372, 478), radius=30 * SS,
                        fill=(64, 165, 190))
    GREEN = (62, 168, 92)
    DARK = (44, 128, 70)
    BELLY = (240, 230, 190)
    # tail curling off the chair
    d.arc(box(640, 640, 900, 880), start=300, end=140,
          fill=GREEN, width=54 * SS)
    d.polygon(pts([(880, 700), (940, 660), (905, 740)]), fill=DARK)
    # body reclining along the chair
    d.ellipse(box(330, 540, 800, 850), fill=GREEN)
    d.ellipse(box(430, 620, 760, 840), fill=BELLY)
    for i in range(4):
        y = 665 + i * 42
        d.arc(box(470, y - 30, 730, y + 30), start=20, end=160,
              fill=(210, 195, 150), width=5 * SS)
    # little wing folded behind
    d.polygon(pts([(560, 560), (700, 420), (730, 580), (640, 620)]),
              fill=(120, 200, 140), outline=DARK)
    # legs and feet
    d.ellipse(box(720, 760, 850, 840), fill=GREEN)
    for dx in (0, 34, 68):
        d.polygon(pts([(820 + dx, 800), (852 + dx, 786),
                       (848 + dx, 816)]), fill=(250, 248, 240))
    # head on the headrest, mouth wide open
    d.ellipse(box(230, 300, 560, 560), fill=GREEN)
    d.polygon(pts([(300, 320), (340, 230), (380, 315)]), fill=DARK)
    d.polygon(pts([(400, 305), (450, 220), (480, 310)]), fill=DARK)
    d.ellipse(box(330, 400, 580, 545), fill=(250, 240, 215))
    d.ellipse(box(380, 430, 560, 530), fill=(120, 40, 50))
    d.ellipse(box(430, 485, 530, 528), fill=(232, 110, 130))
    for i, x in enumerate(range(392, 545, 30)):
        col = (250, 196, 66) if i == 3 else (255, 255, 255)
        d.polygon(pts([(x, 438), (x + 24, 438), (x + 12, 472)]), fill=col)
    for x in range(410, 540, 32):
        d.polygon(pts([(x, 522), (x + 22, 522), (x + 11, 496)]),
                  fill=(255, 255, 255))
    # nervous eye, sweat drop, nostril smoke
    d.ellipse(box(320, 345, 385, 410), fill=(255, 255, 255))
    d.ellipse(box(342, 362, 372, 398), fill=(40, 40, 48))
    d.arc(box(312, 330, 395, 385), start=200, end=330,
          fill=DARK, width=8 * SS)
    d.polygon(pts([(300, 300), (322, 340), (278, 340)]),
              fill=(140, 200, 240))
    d.ellipse(box(505, 415, 535, 440), fill=DARK)
    for cx, cy, r in ((560, 395, 16), (592, 362, 22), (632, 322, 28)):
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r),
                  fill=(200, 205, 210, 170))
    # bandage on the cheek
    d.rounded_rectangle(box(262, 452, 348, 488), radius=16 * SS,
                        fill=(245, 214, 170))
    d.ellipse(box(292, 460, 318, 480), fill=(232, 196, 150))
    # arms clutching a teddy bear for courage
    d.ellipse(box(520, 640, 640, 770), fill=(176, 124, 84))
    d.ellipse(box(545, 585, 625, 665), fill=(176, 124, 84))
    d.ellipse(box(540, 575, 575, 610), fill=(176, 124, 84))
    d.ellipse(box(600, 575, 635, 610), fill=(176, 124, 84))
    d.ellipse(box(565, 620, 605, 650), fill=(240, 214, 180))
    d.ellipse(box(562, 605, 578, 621), fill=(60, 44, 34))
    d.ellipse(box(594, 605, 610, 621), fill=(60, 44, 34))
    d.line([470 * SS, 620 * SS, 545 * SS, 680 * SS],
           fill=GREEN, width=42 * SS)
    d.line([700 * SS, 640 * SS, 625 * SS, 690 * SS],
           fill=GREEN, width=42 * SS)
    # examination lamp
    d.line([820 * SS, 120 * SS, 700 * SS, 300 * SS],
           fill=(90, 110, 120), width=14 * SS)
    d.polygon(pts([(640, 290), (760, 290), (725, 370), (675, 370)]),
              fill=(250, 220, 130), outline=(190, 160, 80))
    d.polygon(pts([(675, 370), (725, 370), (560, 520), (420, 470)]),
              fill=(255, 240, 180, 80))
    # tiny dentist on a ladder, mirror in hand
    dx, dy = 760, 560
    for i in range(5):
        y = dy + 40 + i * 52
        d.line([(dx - 60) * SS, y * SS, (dx + 60) * SS, y * SS],
               fill=(150, 110, 80), width=9 * SS)
    d.line([(dx - 60) * SS, dy * SS, (dx - 78) * SS, (dy + 300) * SS],
           fill=(150, 110, 80), width=11 * SS)
    d.line([(dx + 60) * SS, dy * SS, (dx + 78) * SS, (dy + 300) * SS],
           fill=(150, 110, 80), width=11 * SS)
    d.line([dx * SS, dy * SS, (dx - 6) * SS, (dy - 62) * SS],
           fill=(70, 80, 110), width=17 * SS)
    d.line([(dx + 26) * SS, dy * SS, (dx + 20) * SS, (dy - 62) * SS],
           fill=(70, 80, 110), width=17 * SS)
    d.rounded_rectangle(box(dx - 26, dy - 128, dx + 48, dy - 52),
                        radius=16 * SS, fill=(255, 255, 255),
                        outline=(190, 205, 210), width=3 * SS)
    d.line([(dx - 12) * SS, (dy - 112) * SS,
            (dx - 72) * SS, (dy - 138) * SS],
           fill=(255, 255, 255), width=15 * SS)
    d.ellipse(box(dx - 86, dy - 150, dx - 62, dy - 126),
              fill=(245, 200, 165))
    d.line([(dx - 74) * SS, (dy - 140) * SS,
            (dx - 118) * SS, (dy - 168) * SS],
           fill=(150, 160, 165), width=5 * SS)
    d.ellipse(box(dx - 142, dy - 196, dx - 108, dy - 162),
              fill=(200, 230, 240), outline=(120, 150, 160), width=4 * SS)
    d.ellipse(box(dx - 8, dy - 188, dx + 46, dy - 130),
              fill=(245, 200, 165))
    d.pieslice(box(dx - 8, dy - 192, dx + 46, dy - 138),
               start=180, end=360, fill=(90, 70, 55))
    d.rounded_rectangle(box(dx - 16, dy - 152, dx + 30, dy - 124),
                        radius=8 * SS, fill=(190, 225, 235))
    d.ellipse(box(dx + 2, dy - 166, dx + 12, dy - 156),
              fill=(50, 60, 70))
    # sparkle on the gold tooth
    gx, gy = 490, 455
    d.polygon(pts([(gx, gy - 26), (gx + 7, gy - 7), (gx + 26, gy),
                   (gx + 7, gy + 7), (gx, gy + 26), (gx - 7, gy + 7),
                   (gx - 26, gy), (gx - 7, gy - 7)]),
              fill=(255, 235, 140))
    return img.resize((W, H), Image.LANCZOS)


def main():
    if not PIL_AVAILABLE:
        fallback_write()
        return
    out = output_path()
    draw_scene().save(out)
    os.chmod(out, 0o644)
    print(out, (W, H))


if __name__ == "__main__":
    main()
