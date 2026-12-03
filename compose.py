#!/usr/bin/env python3
"""Compose 1024x1024 newspaper front page for 2026-12-03 world news."""
from PIL import Image, ImageDraw, ImageFont
import os, glob, textwrap

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
W = H = 1024
BG = (247, 243, 232)
BLACK = (12, 12, 12)
RED = (178, 24, 24)
DARK = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def find(keyword):
    hits = sorted(glob.glob(os.path.join(ASSETS, f"*{keyword}*")))
    if not hits:
        raise FileNotFoundError(keyword)
    return hits[0]

def paste_cover(canvas, path, box):
    x0, y0, x1, y1 = box
    tw, th = x1 - x0, y1 - y0
    im = Image.open(path).convert("RGB")
    scale = max(tw / im.width, th / im.height)
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    # portrait sources: face sits in the upper-middle, so crop ~28% down
    top = int((nh - th) * 0.28) if im.height >= im.width else (nh - th) // 2
    top = min(top, nh - th)
    im = im.crop((left, top, left + tw, top + th))
    canvas.paste(im, (x0, y0))

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def main():
    canvas = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    # masthead
    d.rectangle([0, 0, W, 108], fill=BLACK)
    d.text((W//2, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 52), fill=(255,255,255), anchor="ma")
    d.text((W//2, 76), "Thursday, 3 December 2026  •  One image. The day's world news.", font=font(SANS, 19), fill=(220,220,220), anchor="ma")
    # hero
    paste_cover(canvas, find("hero-kyiv"), (32, 122, 992, 402))
    d.rectangle([32, 402, 992, 434], fill=RED)
    d.text((48, 408), "TOP STORY  —  UKRAINE WAR", font=font(SANS_B, 21), fill=(255,255,255))
    # headline
    y = 444
    for ln in wrap(d, "Russian strikes kill 25 in Ukraine; drone hits German embassy in Kyiv", font(SERIF_B, 38), 960):
        d.text((32, y), ln, font=font(SERIF_B, 38), fill=BLACK)
        y += 43
    sub = "In overnight strikes, the U.S. Secretary of State Rubio warns the war risks spreading. Poland urges NATO to shoot down Russian missiles."
    y += 2
    for ln in wrap(d, sub, font(SANS, 19), 960):
        d.text((32, y), ln, font=font(SANS, 19), fill=DARK)
        y += 24
    # divider
    y += 8
    d.line([32, y, 992, y], fill=BLACK, width=3)
    y += 14
    # three columns
    cols = [
        ("buffett", "WARREN BUFFETT, 96 — TRIBUTES POUR IN", "The legendary investor died on 1 December; tributes continued worldwide."),
        ("beijing", "KIM MEETS XI IN BEIJING", "Kim Jong Un's first state visit to China in over a decade. Xi pledges deeper China-North Korea ties."),
        ("congo", "CONGO EBOLA VACCINE TRIAL", "Congo begins an Ebola vaccine trial as the outbreak's death toll passes 6,000."),
    ]
    col_w = 304
    for i, (key, title, caption) in enumerate(cols):
        x = 32 + i * (col_w + 24)
        paste_cover(canvas, find(key), (x, y, x + col_w, y + 108))
        ty = y + 114
        for ln in wrap(d, title, font(SANS_B, 18), col_w):
            d.text((x, ty), ln, font=font(SANS_B, 18), fill=BLACK)
            ty += 22
        ty += 2
        for ln in wrap(d, caption, font(SANS, 15), col_w):
            d.text((x, ty), ln, font=font(SANS, 15), fill=DARK)
            ty += 19
        if i < 2:
            d.line([x + col_w + 12, y, x + col_w + 12, y + 230], fill=(180,175,160), width=2)
    # bottom ticker
    d.rectangle([0, 872, W, 1024], fill=BLACK)
    d.text((32, 884), "ALSO TODAY", font=font(SANS_B, 22), fill=(255, 210, 80))
    ticker = ("Senate unanimously votes to release more Epstein files  •  Nvidia CEO Jensen Huang questioned in Congress over chips to China  •  "
              "November is first month 2°C above pre-industrial levels  •  Nepal flood deaths double to 5,366  •  Record storm floods Southern California")
    ty = 916
    for ln in wrap(d, ticker, font(SANS, 17), 960):
        d.text((32, ty), ln, font=font(SANS, 17), fill=(255,255,255))
        ty += 23
    out = os.path.join(BASE, "entry.png")
    canvas.save(out, "PNG", optimize=True)
    if os.path.getsize(out) > 1024 * 1024:
        q = canvas.quantize(colors=256, method=Image.MEDIANCUT)
        q.save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
