#!/usr/bin/env python3
"""Render the front page for 'The World Today - Saturday 5 December 2026'.

Local rendering script only. It uses Pillow, which is available on this
machine, but it is NOT run by the grader: the graded entry ships the
pre-rendered entry.png and a stdlib-only main.py that copies it.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (250, 248, 243)          # warm paper
INK = (18, 18, 18)            # near-black text
MUTED = (90, 88, 84)          # grey captions
RULE = (18, 18, 18)
ACCENT = (158, 27, 27)        # deep red masthead accent
PANEL_BG = (255, 255, 255)
PANEL_LINE = (205, 200, 192)
TAG_BG = (158, 27, 27)
TAG_FG = (255, 255, 255)
LEAD_BG = (24, 32, 54)        # dark navy lead panel
LEAD_FG = (255, 255, 255)
LEAD_SUB = (205, 210, 224)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_MAST = font("DejaVuSans-Bold.ttf", 62)
F_SUB = font("DejaVuSans.ttf", 21)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 34)
F_LEAD_BODY = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 16)
F_HEAD = font("DejaVuSans-Bold.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 17)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 17)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(draw, x, y, w, h, tag, headline, summary):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8,
                           fill=PANEL_BG, outline=PANEL_LINE, width=2)
    # tag chip
    tw = draw.textlength(tag, font=F_TAG)
    chip_w = int(tw) + 18
    chip_h = 26
    draw.rounded_rectangle([x + 14, y + 12, x + 14 + chip_w, y + 12 + chip_h],
                           radius=5, fill=TAG_BG)
    draw.text((x + 23, y + 16), tag, font=F_TAG, fill=TAG_FG)
    # headline, up to 2 lines
    hx, hy = x + 14, y + 48
    for line in wrap(draw, headline, F_HEAD, w - 28)[:2]:
        draw.text((hx, hy), line, font=F_HEAD, fill=INK)
        hy += 28
    # summary, up to 3 lines
    by = hy + 6
    for line in wrap(draw, summary, F_BODY, w - 28)[:3]:
        draw.text((hx, by), line, font=F_BODY, fill=MUTED)
        by += 24


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((32, 18), "THE WORLD TODAY", font=F_MAST, fill=INK)
    d.rectangle([32, 96, W - 32, 100], fill=ACCENT)
    d.text((32, 108), "Saturday 5 December 2026  ·  One day, one page",
           font=F_SUB, fill=MUTED)

    # ---- lead story: Fujian tunnel fire ----
    lx, ly, lw, lh = 32, 146, W - 64, 168
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=LEAD_BG)
    d.text((lx + 20, ly + 14), "CHINA  ·  LEAD STORY", font=F_TAG,
           fill=(255, 205, 120))
    for i, line in enumerate(wrap(d, "Tunnel fire kills 26 in Fujian",
                                  F_LEAD_HEAD, lw - 40)[:1]):
        d.text((lx + 20, ly + 44), line, font=F_LEAD_HEAD, fill=LEAD_FG)
    lead_body = ("A truck caught fire in the Jikeng Tunnel late on Friday, "
                 "trapping vehicles in thick smoke. Twenty-six people died, "
                 "most from smoke inhalation; the driver was arrested.")
    by = ly + 92
    for line in wrap(d, lead_body, F_LEAD_BODY, lw - 40)[:3]:
        d.text((lx + 20, by), line, font=F_LEAD_BODY, fill=LEAD_SUB)
        by += 26

    # ---- six story panels, 2 columns x 3 rows ----
    stories = [
        ("PAKISTAN",
         "Militants seize hostages at Reko Diq mine",
         "Baloch separatists stormed Barrick's copper-gold mine camp in "
         "Balochistan, taking about 30 hostages, including two "
         "Australians."),
        ("MIDDLE EAST",
         "US F-16 goes down near Hormuz; pilot rescued",
         "The jet crashed on Friday near the Strait of Hormuz; the pilot "
         "ejected and was rescued off Oman. Trump warned Iran of further "
         "action."),
        ("UKRAINE",
         "Russian missile hits Kyiv shopping centre",
         "A strike on the Oasis mall killed at least four people and "
         "wounded 12, as Russian attacks on the capital continued into "
         "the weekend."),
        ("UNITED STATES",
         "Bolton jailed six months over classified files",
         "Former national security adviser John Bolton was sentenced for "
         "unlawfully keeping classified files. He also faces a $2.25m "
         "fine."),
        ("TUNISIA",
         "23 migrants die as boat sinks off Tunisia",
         "At least 23 people, including four children, drowned when a "
         "migrant boat sank off the Tunisian coast."),
        ("THE GAMBIA",
         "Gambia votes as Barrow seeks third term",
         "Voters went to the polls on Saturday in a presidential election "
         "that could give Adama Barrow a third term in office."),
    ]
    gx, gy = 32, 330
    pw, ph = 480, 186
    gap = 16
    for i, (tag, head, summ) in enumerate(stories):
        x = gx + (i % 2) * (pw + gap)
        y = gy + (i // 2) * (ph + gap)
        draw_panel(d, x, y, pw, ph, tag, head, summ)

    # ---- markets strip ----
    fy = gy + 3 * ph + 2 * gap + 12          # 932
    d.rectangle([32, fy, W - 32, fy + 2], fill=RULE)
    d.text((32, fy + 10),
           "MARKETS  ·  S&P 500 −1.47%   Nasdaq −2.37%   Nikkei −2.70%   "
           "Gold $3,783 +0.33%   Brent $91.63",
           font=F_FOOT_B, fill=INK)
    d.text((32, fy + 38),
           "Sources: Reuters, CCTV, Horizon, OneTurn, Inshorts — "
           "reported Saturday 5 December 2026.",
           font=F_FOOT, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
