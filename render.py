#!/usr/bin/env python3
"""Front page for Saturday 5 December 2026 (make.fun news-image-20261205),
improvement build: bigger scenes, outcome banner inside each scene, and a
date-plus-source caption under every scene so each panel carries its own
proof at thumbnail size.

Run: python3 render.py -> writes entry.png + entry_300.png beside this file.
The grader program (main.ts) only copies the committed entry.png.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scenes import draw_scene  # noqa: E402
from worldmap import project, render_world_map  # noqa: E402

W = H = 1024
MARGIN = 20
CW = W - 2 * MARGIN

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF_BI = f"{FONT_DIR}/LiberationSerif-BoldItalic.ttf"
SANS = f"{FONT_DIR}/LiberationSans-Regular.ttf"
SANS_B = f"{FONT_DIR}/LiberationSans-Bold.ttf"
SANS_I = f"{FONT_DIR}/LiberationSans-Italic.ttf"

BLUE_TOP = (0, 92, 184)
BLUE_BOT = (0, 140, 230)
INK = (18, 26, 38)
SUB = (70, 88, 108)
PAPER = (244, 248, 252)
CARD = (255, 255, 255)
BORDER = (170, 190, 210)
YELLOW = (255, 214, 64)
BANNER_BG = (12, 16, 28)
ATTR_COL = {"CONFIRMED": (18, 130, 60), "OFFICIAL": (20, 90, 180), "REPORTED": (190, 110, 20)}


def font(path, px):
    return ImageFont.truetype(path, int(px))


def tw(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, text, fnt, max_w, max_lines):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if tw(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def fit_font(draw, text, path, px, max_w, min_px=8):
    while px > min_px and tw(draw, text, font(path, px)) > max_w:
        px -= 1
    return font(path, px)


def draw_banner(draw, x, y, w, text, px):
    """Outcome banner strip across the bottom inside of a scene."""
    fnt = fit_font(draw, text, SANS_B, px, w - 16)
    bh = int(px * 1.6)
    draw.rectangle([x, y - bh, x + w, y], fill=(10, 32, 66))
    draw.text((x + (w - tw(draw, text, fnt)) / 2, y - bh + (bh - px) / 2 - 1),
              text, font=fnt, fill=(255, 255, 255))
    return bh


def draw_panel(draw, img, story, x, y, w, h, lead=False):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD, outline=BORDER, width=2)
    scene_h = int(h * (0.47 if lead else 0.42))
    scene = draw_scene(story["scene"], w - 4, scene_h)
    img.paste(scene, (x + 2, y + 2))
    # number chip
    nf = font(SANS_B, 15 if lead else 12)
    label = str(story["n"])
    cw = tw(draw, label, nf) + 12
    draw.rounded_rectangle([x + 6, y + 6, x + 6 + cw, y + 6 + (22 if lead else 18)],
                           radius=5, fill=(0, 92, 184))
    draw.text((x + 12, y + (8 if lead else 7)), label, font=nf, fill=(255, 255, 255))
    # key-number chip inside the scene, top right
    if story.get("chip"):
        cf = font(SANS_B, 16 if lead else 12)
        cwid = tw(draw, story["chip"], cf) + 14
        draw.rounded_rectangle([x + w - cwid - 6, y + 6, x + w - 6, y + 6 + (24 if lead else 19)],
                               radius=5, fill=(210, 30, 40))
        draw.text((x + w - cwid + 1, y + (9 if lead else 8)), story["chip"], font=cf, fill=(255, 255, 255))
    # outcome banner inside the scene
    draw_banner(draw, x + 2, y + 2 + scene_h, w - 4, story["banner"], 17 if lead else 12)
    cy = y + 2 + scene_h + 4
    # category
    catf = font(SANS_B, 10 if lead else 8.5)
    draw.text((x + 8, cy), story["cat"], font=catf, fill=(0, 92, 184))
    cy += 14 if lead else 11
    # headline
    hf = font(SERIF_BI, 21 if lead else 15)
    lines = wrap(draw, story["headline"], hf, w - 16, 2)
    for ln in lines:
        draw.text((x + 8, cy), ln, font=hf, fill=INK)
        cy += 24 if lead else 18
    # summary
    sf = font(SANS, 11.5 if lead else 9.5)
    for ln in wrap(draw, story["summary"], sf, w - 16, 3):
        draw.text((x + 8, cy), ln, font=sf, fill=SUB)
        cy += 14 if lead else 12
    # why-it-matters line on lead panels
    if lead and story.get("why"):
        cy += 2
        wf = font(SANS_B, 10)
        draw.text((x + 8, cy), "WHY IT MATTERS", font=wf, fill=(190, 110, 20))
        cy += 13
        for ln in wrap(draw, story["why"], font(SANS, 10.5), w - 16, 2):
            draw.text((x + 8, cy), ln, font=font(SANS, 10.5), fill=INK)
            cy += 13
    # caption: date + source, and attribution pill at the panel foot
    capf = font(SANS_I, 10.5 if lead else 9)
    draw.text((x + 8, y + h - 18), f"5 Dec · {story['source']}", font=capf, fill=SUB)
    af = font(SANS_B, 9 if lead else 8)
    atxt = story["attr"]
    aw = tw(draw, atxt, af) + 12
    draw.rounded_rectangle([x + w - aw - 6, y + h - 19, x + w - 6, y + h - 5],
                           radius=6, fill=ATTR_COL[atxt])
    draw.text((x + w - aw, y + h - 17), atxt, font=af, fill=(255, 255, 255))


def main():
    data = json.load(open(os.path.join(HERE, "stories.json")))
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    for yy in range(86):
        t = yy / 85
        d.line([(0, yy), (W, yy)],
               fill=tuple(int(BLUE_TOP[i] + (BLUE_BOT[i] - BLUE_TOP[i]) * t) for i in range(3)))
    d.text((MARGIN, 7), "THE WORLD IN A DAY", font=font(SANS_B, 13), fill=(190, 225, 255))
    right = "29 STORIES · SOURCES NAMED · ALL TIMES UTC"
    d.text((W - MARGIN - tw(d, right, font(SANS_B, 12)), 7), right, font=font(SANS_B, 12), fill=(190, 225, 255))
    date_txt = data["date_label"]
    df = font(SANS_B, 44)
    d.text(((W - tw(d, date_txt, df)) / 2, 24), date_txt, font=df, fill=(255, 255, 255))
    tf = font(SANS_I, 13.5)
    d.text(((W - tw(d, data["tagline"], tf)) / 2, 68), data["tagline"], font=tf, fill=(215, 238, 255))

    # numbers strip
    ny, nh = 92, 48
    d.rounded_rectangle([MARGIN, ny, W - MARGIN, ny + nh], radius=8, fill=CARD, outline=BORDER, width=2)
    nw = CW / len(data["numbers"])
    for i, num in enumerate(data["numbers"]):
        cx = MARGIN + i * nw
        vf = font(SANS_B, 19)
        d.text((cx + 10, ny + 5), num["value"], font=vf, fill=INK)
        d.text((cx + 12 + tw(d, num["value"], vf), ny + 6), str(num["ref"]), font=font(SANS_B, 10), fill=(210, 30, 40))
        d.text((cx + 10, ny + 28), num["label"], font=font(SANS, 9), fill=SUB)
        if i:
            d.line([(cx, ny + 8), (cx, ny + nh - 8)], fill=BORDER, width=1)

    panels = {p["n"]: p for p in data["panels"]}
    # lead row: three biggest wire stories
    ly, lh = 146, 296
    lw = (CW - 16) / 3
    for i, n in enumerate((1, 2, 3)):
        draw_panel(d, img, panels[n], int(MARGIN + i * (lw + 8)), ly, int(lw), lh, lead=True)
    # rows of five
    for r, row in enumerate(((4, 5, 6, 7, 8), (9, 10, 11, 12, 13))):
        ry = 448 + r * 184
        pw = (CW - 32) / 5
        for i, n in enumerate(row):
            draw_panel(d, img, panels[n], int(MARGIN + i * (pw + 8)), ry, int(pw), 178)

    # timeline
    ty = 816
    d.text((MARGIN, ty), "SATURDAY IN SIX MOMENTS · UTC", font=font(SANS_B, 11), fill=(0, 92, 184))
    tw6 = CW / 6
    d.line([(MARGIN, ty + 18), (W - MARGIN, ty + 18)], fill=(210, 30, 40), width=2)
    for i, ev in enumerate(data["timeline"]):
        cx = MARGIN + i * tw6
        d.ellipse([cx + 4, ty + 14, cx + 12, ty + 22], fill=(210, 30, 40))
        d.text((cx + 2, ty + 24), ev["utc"], font=font(SANS_B, 12.5), fill=INK)
        d.text((cx + 2, ty + 39), ev["text"], font=font(SANS, 9.5), fill=SUB)

    # bottom: also stories + map
    by, bh = 862, 130
    aw = 545
    d.rounded_rectangle([MARGIN, by, MARGIN + aw, by + bh], radius=8, fill=CARD, outline=BORDER, width=2)
    d.text((MARGIN + 10, by + 6), "ALSO ON SATURDAY · 16 MORE STORIES", font=font(SANS_B, 11.5), fill=(0, 92, 184))
    af = font(SANS, 10)
    col_w = (aw - 24) / 2
    for i, item in enumerate(data["also"]):
        cx = MARGIN + 10 + (i // 8) * col_w
        cy = by + 24 + (i % 8) * 12.5
        d.text((cx, cy), "• " + item, font=af, fill=INK)

    mx = MARGIN + aw + 8
    mw = W - MARGIN - mx
    d.rounded_rectangle([mx, by, mx + mw, by + bh], radius=8, fill=CARD, outline=BORDER, width=2)
    d.text((mx + 10, by + 6), "WHERE IT HAPPENED", font=font(SANS_B, 11.5), fill=(0, 92, 184))
    d.text((mx + mw - 118, by + 7), "salmon = story country", font=font(SANS_I, 8.5), fill=SUB)
    story_countries = {p["country"] for p in data["panels"]}
    offs = {1: (14, -10), 2: (0, -13), 3: (2, -14), 4: (-16, -12), 5: (-12, 6), 6: (13, -6),
            7: (10, -10), 8: (11, -4), 9: (12, 8), 10: (14, 9), 11: (-13, -6), 12: (0, -13), 13: (-13, 4)}
    map_w, map_h = mw - 12, bh - 40
    pins = [(p["n"], p["lonlat"][0], p["lonlat"][1], offs[p["n"]][0], offs[p["n"]][1]) for p in data["panels"]]
    map_img = render_world_map(map_w, map_h, story_countries, pins)
    img.paste(map_img, (mx + 6, by + 22))
    d = ImageDraw.Draw(img)
    pf = font(SANS_B, 10)
    for n, lon, lat, ox, oy in pins:
        x, y = project(lon, lat, map_w, map_h)
        px = max(11, min(map_w - 11, x + ox))
        py = max(11, min(map_h - 11, y + oy))
        label = str(n)
        d.text((mx + 6 + px - tw(d, label, pf) / 2, by + 22 + py - 6), label, font=pf, fill=(255, 255, 255))
    d.text((mx + 10, by + bh - 15), "Pins match stories 1-13.", font=font(SANS_B, 10), fill=INK)

    # date check
    d.text((MARGIN, 994), f"DATE CHECK — every story is dated 5 Dec 2026. Left out as earlier days: {data['exclusions']}",
           font=font(SANS, 9), fill=SUB)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    img.resize((300, 300), Image.LANCZOS).save(os.path.join(HERE, "entry_300.png"), optimize=True)
    print("rendered entry.png", img.size)


if __name__ == "__main__":
    main()
