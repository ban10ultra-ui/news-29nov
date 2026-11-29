"""Render entry.png: a 1024x1024 infographic summing up 29 Nov 2026 world news.

Drawn with Pillow from the verified stories below (sources in the footer).
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_ITALIC = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (19, 34, 56)
GOLD = (232, 180, 74)
RED = (176, 58, 46)
INK = (30, 30, 30)
GREY = (90, 86, 78)
PANEL = (255, 255, 255)
BORDER = (217, 210, 192)

# (tag, accent colour, headline, summary, source, icon)
STORIES = [
    ("SPAIN", (176, 58, 46),
     "Spain votes as far right nears power",
     "Spaniards vote in a snap election dominated by housing; the far right "
     "stands closer to power than in half a century.",
     "Reuters", "ballot"),
    ("UKRAINE", (183, 149, 11),
     "Russia hits Kharkiv factory, 11 hurt",
     "Russia strikes a Philip Morris factory in Kharkiv, injuring 11 "
     "including two children; a fire in Vinnytsia kills two.",
     "Reuters", "burst"),
    ("PERU", (17, 122, 101),
     "El Ni\u00f1o floods swamp Peru, Ecuador",
     "Rivers overflow in Peru and Ecuador as a powerful El Ni\u00f1o drenches "
     "the region, flooding cities and swamping towns.",
     "Associated Press", "storm"),
    ("UNITED STATES", (46, 80, 144),
     "Hackers breach US Air Force cloud",
     "Hackers got into the Air Force's flagship Cloud One computing "
     "platform; the military says no mission-critical systems were hit.",
     "Associated Press", "shield"),
    ("MIDDLE EAST", (31, 111, 139),
     "Pakistan sends troops to Saudi Arabia",
     "Pakistan sends army troops to Saudi Arabia a day after a Mecca "
     "Alliance defence meeting, following Houthi attacks.",
     "Reuters", "flag"),
    ("SPACE", (108, 52, 131),
     "First Pakistani astronaut heads home",
     "China's Shenzhou-23 undocks from Tiangong with Zeeshan Ali, the "
     "first Pakistani in orbit, after five days aboard the station.",
     "Reuters", "rocket"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to the pixel width; returns a list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tint(rgb, frac=0.13):
    """Mix a colour toward white for the icon-circle fill."""
    return tuple(int(c + (255 - c) * frac) for c in rgb)


def draw_icon(d, kind, cx, cy, colour):
    """Simple line-art glyph, centred on (cx, cy), in the accent colour."""
    if kind == "ballot":
        d.rectangle([cx - 15, cy - 4, cx + 15, cy + 16], outline=colour, width=4)
        d.line([cx - 10, cy - 4, cx + 10, cy - 4], fill=colour, width=4)
        d.rectangle([cx - 8, cy - 18, cx + 8, cy - 4], outline=colour, width=3)
        d.line([cx - 6, cy + 6, cx - 1, cy + 11, cx + 8, cy - 1], fill=colour, width=3)
    elif kind == "burst":
        # explosion burst: short rays around a centre dot
        for dx, dy in [(0, -20), (14, -14), (20, 0), (14, 14), (0, 20),
                       (-14, 14), (-20, 0), (-14, -14)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=colour, width=4)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=colour)
    elif kind == "storm":
        d.ellipse([cx - 20, cy - 10, cx - 2, cy + 6], outline=colour, width=4)
        d.ellipse([cx - 8, cy - 16, cx + 12, cy + 2], outline=colour, width=4)
        d.ellipse([cx + 2, cy - 8, cx + 20, cy + 8], outline=colour, width=4)
        d.polygon([(cx - 2, cy + 4), (cx - 8, cy + 18), (cx - 2, cy + 18),
                   (cx - 6, cy + 26), (cx + 6, cy + 8)], fill=colour)
    elif kind == "shield":
        d.polygon([(cx, cy - 18), (cx + 16, cy - 12), (cx + 16, cy + 2),
                   (cx, cy + 18), (cx, cy + 18), (cx - 16, cy + 2), (cx - 16, cy - 12)],
                  outline=colour, width=4)
        d.rectangle([cx - 7, cy - 2, cx + 7, cy + 10], outline=colour, width=3)
        d.arc([cx - 6, cy - 10, cx + 6, cy + 2], 180, 360, fill=colour, width=3)
    elif kind == "flag":
        d.line([cx - 12, cy - 20, cx - 12, cy + 20], fill=colour, width=4)
        d.polygon([(cx - 12, cy - 20), (cx + 18, cy - 12), (cx - 12, cy - 4)],
                  fill=colour)
        d.line([cx - 18, cy + 20, cx + 18, cy + 20], fill=colour, width=4)
    elif kind == "rocket":
        d.polygon([(cx, cy - 22), (cx + 9, cy - 4), (cx - 9, cy - 4)],
                  outline=colour, width=3)
        d.rectangle([cx - 9, cy - 4, cx + 9, cy + 12], outline=colour, width=3)
        d.polygon([(cx - 9, cy + 12), (cx - 16, cy + 20), (cx - 9, cy + 16)],
                  fill=colour)
        d.polygon([(cx + 9, cy + 12), (cx + 16, cy + 20), (cx + 9, cy + 16)],
                  fill=colour)
        d.polygon([(cx - 4, cy + 12), (cx + 4, cy + 12), (cx, cy + 24)],
                  fill=colour)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.text((30, 22), "WORLD NEWS", font=font(FONT_BOLD, 62), fill=(255, 255, 255))
    d.text((32, 100), "SUNDAY, 29 NOVEMBER 2026",
           font=font(FONT_BOLD, 28), fill=GOLD)
    # Globe glyph, top right
    gx, gy, gr = 918, 76, 50
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=4)
    d.ellipse([gx - 22, gy - gr, gx + 22, gy + gr], outline=GOLD, width=3)
    d.line([gx - gr, gy, gx + gr, gy], fill=GOLD, width=3)
    d.arc([gx - gr, gy - 24, gx + gr, gy + 24], 0, 180, fill=GOLD, width=3)
    d.rectangle([0, 150, W, 156], fill=RED)

    # Subhead
    d.text((30, 170), "The day in six stories \u2014 from Madrid to Tiangong",
           font=font(FONT_REG, 26), fill=INK)

    # Story grid: 2 columns x 3 rows
    px, py = 28, 214
    pw, ph = 476, 232
    gapx, gapy = 16, 14
    for i, (tag, colour, headline, summary, source, icon) in enumerate(STORIES):
        x = px + (i % 2) * (pw + gapx)
        y = py + (i // 2) * (ph + gapy)
        d.rectangle([x, y, x + pw, y + ph], fill=PANEL, outline=BORDER, width=2)
        d.rectangle([x, y, x + 10, y + ph], fill=colour)
        # Tag
        d.text((x + 24, y + 14), tag, font=font(FONT_BOLD, 20), fill=colour)
        # Icon circle, top right
        icx, icy = x + pw - 46, y + 42
        d.ellipse([icx - 30, icy - 30, icx + 30, icy + 30], fill=tint(colour))
        draw_icon(d, icon, icx, icy, colour)
        # Headline, wrapped beside the icon
        hl = wrap(d, headline, font(FONT_BOLD, 26), pw - 48 - 84)
        hy = y + 46
        for line in hl[:2]:
            d.text((x + 24, hy), line, font=font(FONT_BOLD, 26), fill=INK)
            hy += 32
        # Summary, full width
        sy = y + 46 + 2 * 32 + 8
        for line in wrap(d, summary, font(FONT_REG, 20), pw - 48)[:3]:
            d.text((x + 24, sy), line, font=font(FONT_REG, 20), fill=(64, 62, 58))
            sy += 26
        # Source
        d.text((x + 24, y + ph - 30), "Source: " + source,
               font=font(FONT_ITALIC, 18), fill=GREY)

    # Footer
    d.line([28, 950, W - 28, 950], fill=BORDER, width=2)
    d.text((30, 962), "Sources: Reuters \u00b7 Associated Press",
           font=font(FONT_REG, 19), fill=GREY)
    d.text((W - 30, 962), "29 Nov 2026", font=font(FONT_BOLD, 19),
           fill=GREY, anchor="ra")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {size} bytes "
          f"({'OK' if size <= 1048576 else 'OVER 1 MiB'})")


if __name__ == "__main__":
    main()
