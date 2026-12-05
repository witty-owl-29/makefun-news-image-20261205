#!/usr/bin/env python3
"""Renderer for the 5 December 2026 news-image front page (final stage).

Draws one 1024x1024 page from stories.json: masthead naming the day,
a six-number strip, thirteen story panels each carrying a large drawn
scene, a six-item timeline, a sixteen-story also-list and a detailed
world map with numbered pins. Two palettes share one layout:

  variant A  bright blue (Jecha's reference style)
  variant B  cream newspaper

Usage: render.py [A|B] [output.png]
Output is deterministic: same JSON and variant in, identical PNG out.
Every wrapped text block is checked to reconstruct its input words,
and every block asserts it fits its box, so nothing truncates.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
for cand in (HERE.parents[2] / "improvement" / "scene-library",
             HERE.parents[1] / "improvement" / "scene-library",
             HERE / "scene-library"):
    if (cand / "scenes.py").exists():
        sys.path.insert(0, str(cand))
        break
sys.path.insert(0, str(HERE))
from scenes import draw_scene, SCENES  # noqa: E402
import worldmap  # noqa: E402
from scenes_extra import draw_extra, EXTRA_SCENES  # noqa: E402

W = H = 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN

FONT_DIR = "/usr/share/fonts/truetype/liberation"
SERIF_BI = f"{FONT_DIR}/LiberationSerif-BoldItalic.ttf"
SERIF_B = f"{FONT_DIR}/LiberationSerif-Bold.ttf"
SERIF_I = f"{FONT_DIR}/LiberationSerif-Italic.ttf"
SANS_B = f"{FONT_DIR}/LiberationSans-Bold.ttf"
SANS = f"{FONT_DIR}/LiberationSans-Regular.ttf"

PALETTES = {
    "A": dict(
        page=(232, 243, 252), panel=(255, 255, 255), ink=(16, 28, 48),
        mast_top=(0, 74, 170), mast_bot=(0, 150, 240), mast_text=(255, 255, 255),
        mast_accent=(255, 214, 64), cat_bg=(0, 84, 168), cat_fg=(255, 255, 255),
        num_bg=(214, 236, 250), num_fg=(8, 60, 130), num_lab=(38, 66, 96),
        badge_bg=(205, 32, 40), badge_fg=(255, 255, 255),
        attr_bg=(232, 242, 250), attr_fg=(8, 60, 130),
        why_bg=(255, 244, 200), rule=(0, 110, 205), sub=(70, 90, 115),
        ocean=(205, 233, 248), land=(168, 208, 238), land_edge=(240, 248, 255),
        serif_mast=False,
    ),
    "B": dict(
        page=(246, 241, 227), panel=(251, 248, 239), ink=(20, 20, 20),
        mast_top=(246, 241, 227), mast_bot=(246, 241, 227),
        mast_text=(20, 38, 76), mast_accent=(180, 35, 42),
        cat_bg=(20, 38, 76), cat_fg=(255, 255, 255),
        num_bg=(20, 38, 76), num_fg=(255, 255, 255), num_lab=(255, 220, 130),
        badge_bg=(180, 35, 42), badge_fg=(255, 255, 255),
        attr_bg=(238, 230, 205), attr_fg=(20, 38, 76),
        why_bg=(238, 230, 205), rule=(20, 20, 20), sub=(90, 86, 76),
        ocean=(220, 238, 245), land=(201, 191, 168), land_edge=(240, 236, 226),
        serif_mast=True,
    ),
}
ATTR_WORD = {"CONFIRMED": "CONFIRMED", "OFFICIAL": "OFFICIAL",
             "REPORTED": "REPORTED"}


def font(path, px):
    return ImageFont.truetype(path, int(round(px)))


def tw(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if tw(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    assert " ".join(lines).split() == words, f"wrap lost words: {text!r}"
    return lines


def fit(draw, text, path, hi, lo, max_w, max_lines):
    px = hi
    while px >= lo:
        fnt = font(path, px)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines, px
        px -= 0.5
    raise AssertionError(f"does not fit {max_lines} lines: {text!r}")


def put_lines(draw, x, y, lines, fnt, fill, leading):
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
    return y + len(lines) * leading


def paint_scene(img, name, x, y, w, h, kw):
    if name in EXTRA_SCENES:
        draw_extra(img, name, x, y, w, h)
    elif name in SCENES:
        draw_scene(img, name, x, y, w, h, **kw)
    else:
        raise KeyError(f"unknown scene {name!r}")


def number_badge(draw, P, x, y, n, r=11):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=P["badge_bg"])
    fnt = font(SANS_B, 13)
    s = str(n)
    draw.text((x + r - tw(draw, s, fnt) / 2, y + r - 7), s, font=fnt,
              fill=P["badge_fg"])


def source_row(draw, P, x, y, w, story):
    """Source name left, attribution pill right, on one baseline row."""
    fnt = font(SANS, 11)
    draw.text((x, y + 1), story["source"], font=fnt, fill=P["sub"])
    label = ATTR_WORD[story["attr"]]
    pf = font(SANS_B, 10)
    pw = tw(draw, label, pf) + 12
    draw.rounded_rectangle([x + w - pw, y, x + w, y + 15], radius=7,
                           fill=P["attr_bg"], outline=P["cat_bg"], width=1)
    draw.text((x + w - pw + 6, y + 2.5), label, font=pf, fill=P["attr_fg"])


def panel(img, draw, P, s, x, y, w, h, scene_h, head_px, sum_px,
          head_lines, sum_lines, with_why=False):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=P["panel"],
                           outline=P["rule"], width=2)
    paint_scene(img, s["scene"], x + 3, y + 3, w - 6, scene_h,
                s.get("scene_kw", {}))
    if s.get("scene_label"):
        lf = font(SANS_B, 13)
        lw = tw(draw, s["scene_label"], lf) + 18
        draw.rectangle([x + (w - lw) / 2, y + scene_h - 16,
                        x + (w + lw) / 2, y + scene_h + 2], fill=P["cat_bg"])
        draw.text((x + (w - tw(draw, s["scene_label"], lf)) / 2,
                   y + scene_h - 13.5), s["scene_label"], font=lf,
                  fill=P["cat_fg"])
    number_badge(draw, P, x + 8, y + 8, s["n"])
    if s.get("badge"):
        bf = font(SANS_B, 17)
        bw = tw(draw, s["badge"], bf) + 16
        draw.rounded_rectangle([x + w - bw - 8, y + 8, x + w - 8, y + 34],
                               radius=6, fill=P["badge_bg"])
        draw.text((x + w - bw, y + 11), s["badge"], font=bf,
                  fill=P["badge_fg"])
    cy = y + 3 + scene_h
    draw.rectangle([x + 3, cy, x + w - 3, cy + 17], fill=P["cat_bg"])
    draw.text((x + 9, cy + 2.5), s["cat"], font=font(SANS_B, 10.5),
              fill=P["cat_fg"])
    tx, twd = x + 9, w - 18
    hf, hlines, hpx = fit(draw, s["headline"], SERIF_B, head_px,
                          head_px - 5, twd, head_lines)
    yy = put_lines(draw, tx, cy + 20, hlines, hf, P["ink"], hpx + 2)
    sf, slines, spx = fit(draw, s["summary"], SANS, sum_px, sum_px - 2,
                          twd, sum_lines)
    yy = put_lines(draw, tx, yy + 1, slines, sf, P["ink"], spx + 2.5)
    if with_why and s.get("why"):
        wy = yy + 4
        draw.rectangle([tx, wy, tx + twd, wy + 27], fill=P["why_bg"])
        wf, wlines, wpx = fit(draw, "WHY: " + s["why"], SANS_B, 10.5, 9,
                              twd - 10, 2)
        put_lines(draw, tx + 5, wy + 3, wlines, wf, P["ink"], wpx + 2)
        yy = wy + 27
    source_row(draw, P, tx, y + h - 18, twd, s)
    assert yy <= y + h - 20, f"panel {s['n']} text overflows"


def masthead(draw, P, data):
    top, bot = P["mast_top"], P["mast_bot"]
    for yy in range(0, 100):
        t = yy / 99
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        draw.line([(0, yy), (W, yy)], fill=col)
    fnt = font(SANS_B, 15)
    draw.text((MARGIN, 6), "THE WORLD IN A DAY", font=fnt,
              fill=P["mast_text"])
    right = "29 STORIES · SOURCES NAMED · ALL TIMES UTC"
    draw.text((W - MARGIN - tw(draw, right, fnt), 6), right, font=fnt,
              fill=P["mast_text"])
    if P["serif_mast"]:
        draw.line([(MARGIN, 28), (W - MARGIN, 28)], fill=P["ink"], width=2)
    date = data["date_label"]
    parts = date.split(" ", 1)
    big = font(SERIF_BI if P["serif_mast"] else SANS_B, 46)
    w1 = tw(draw, parts[0] + " ", big)
    w2 = tw(draw, parts[1], big)
    x0 = (W - w1 - w2) / 2
    draw.text((x0, 30), parts[0] + " ", font=big, fill=P["mast_text"])
    draw.text((x0 + w1, 30), parts[1], font=big, fill=P["mast_accent"])
    tf, tlines, tpx = fit(draw, data["tagline"], SERIF_I, 14.5, 12,
                          CONTENT_W, 1)
    draw.text(((W - tw(draw, tlines[0], tf)) / 2, 82), tlines[0], font=tf,
              fill=P["mast_text"])


def numbers_strip(draw, P, data):
    y, h = 102, 42
    items = data["numbers"]
    cw = CONTENT_W / len(items)
    draw.rounded_rectangle([MARGIN, y, W - MARGIN, y + h], radius=8,
                           fill=P["num_bg"], outline=P["rule"], width=1)
    for i, it in enumerate(items):
        x = MARGIN + i * cw
        if i:
            draw.line([(x, y + 5), (x, y + h - 5)], fill=P["rule"], width=1)
        vf = font(SANS_B, 19)
        val = f"{it['value']} "
        draw.text((x + 8, y + 3), val, font=vf, fill=P["num_fg"])
        rf = font(SANS_B, 10)
        draw.text((x + 8 + tw(draw, val, vf), y + 4), str(it["ref"]),
                  font=rf, fill=P["badge_bg"])
        lf, llines, lpx = fit(draw, it["label"], SANS, 8.6, 7.4, cw - 14, 2)
        put_lines(draw, x + 8, y + 23, llines, lf, P["num_lab"], lpx + 1)


def timeline(draw, P, data, y):
    draw.text((MARGIN, y), "SATURDAY IN SIX MOMENTS · UTC",
              font=font(SANS_B, 12), fill=P["cat_bg"])
    entries = data["timeline"]
    cw = CONTENT_W / len(entries)
    tf = font(SANS_B, 13)
    for i, e in enumerate(entries):
        x = MARGIN + i * cw
        draw.text((x, y + 15), e["utc"], font=tf, fill=P["badge_bg"])
        lf, llines, lpx = fit(draw, e["text"], SANS, 11, 9.5, cw - 8, 2)
        put_lines(draw, x, y + 31, llines, lf, P["ink"], lpx + 1.5)


def also_box(draw, P, data, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=P["panel"],
                           outline=P["rule"], width=2)
    draw.text((x + 10, y + 6), "ALSO ON SATURDAY · 16 MORE STORIES",
              font=font(SANS_B, 13), fill=P["cat_bg"])
    items = data["also"]
    cols, rows = 2, 8
    col_w = (w - 20) / cols
    row_h = (h - 34) / rows
    for i, it in enumerate(items):
        cx = x + 10 + (i // rows) * col_w
        cy = y + 28 + (i % rows) * row_h
        fnt, lines, px = fit(draw, "• " + it, SANS, 11, 9.5,
                             col_w - 6, 1)
        put_lines(draw, cx, cy, lines, fnt, P["ink"], px + 1.5)


def map_box(img, draw, P, panels, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=P["panel"],
                           outline=P["rule"], width=2)
    draw.text((x + 10, y + 6), "WHERE IT HAPPENED",
              font=font(SANS_B, 13), fill=P["cat_bg"])
    note = "salmon = story country"
    nf = font(SANS, 10)
    draw.text((x + w - 10 - tw(draw, note, nf), y + 8), note, font=nf,
              fill=P["sub"])
    worldmap.OCEAN = P["ocean"]
    worldmap.LAND = P["land"]
    worldmap.LAND_EDGE = P["land_edge"]
    highlights = sorted({p["country"] for p in panels})
    pins = [(p["n"], p["lonlat"][0], p["lonlat"][1],
             p.get("pin_off", [0, 0])[0], p.get("pin_off", [0, 0])[1])
            for p in panels]
    m = worldmap.render_world_map(width=w - 8, height=h - 58,
                                  highlights=highlights, pins=pins,
                                  caption="Pins match stories 1-13.")
    img.paste(m, (x + 4, y + 26))


def build(variant, out_path):
    P = PALETTES[variant]
    data = json.loads((HERE / "stories.json").read_text())
    panels = data["panels"]
    assert len(panels) == 13 and len(data["also"]) == 16
    img = Image.new("RGB", (W, H), P["page"])
    draw = ImageDraw.Draw(img)

    masthead(draw, P, data)
    numbers_strip(draw, P, data)

    lead_w = (CONTENT_W - 16) / 3
    for i in range(3):
        panel(img, draw, P, panels[i], MARGIN + i * (lead_w + 8), 148,
              lead_w, 210, scene_h=62, head_px=20, sum_px=12,
              head_lines=2, sum_lines=3, with_why=True)

    mid_w = (CONTENT_W - 32) / 5
    for row in range(2):
        for i in range(5):
            panel(img, draw, P, panels[3 + row * 5 + i],
                  MARGIN + i * (mid_w + 8), 364 + row * 182,
                  mid_w, 176, scene_h=56, head_px=15, sum_px=10.5,
                  head_lines=3, sum_lines=4)

    timeline(draw, P, data, 728)

    also_box(draw, P, data, MARGIN, 776, 516, 206)
    map_box(img, draw, P, panels, 548, 776, 452, 206)

    foot = ("DATE CHECK — every story is dated 5 Dec 2026. Left out as "
            "earlier days: " + data["exclusions"])
    ff, flines, fpx = fit(draw, foot, SANS_B, 10.5, 9, CONTENT_W, 1)
    draw.text((MARGIN, 990), flines[0], font=ff, fill=P["sub"])

    img.save(out_path, format="PNG")
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(Path(out_path).with_name(
        Path(out_path).stem + "_300.png"), format="PNG")
    print(f"wrote {out_path} ({Path(out_path).stat().st_size} bytes)")


if __name__ == "__main__":
    variant = sys.argv[1] if len(sys.argv) > 1 else "A"
    out = sys.argv[2] if len(sys.argv) > 2 else str(HERE / "entry.png")
    build(variant, out)
