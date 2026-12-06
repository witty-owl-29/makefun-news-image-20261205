"""Detailed world-map renderer for the 5 Dec 2026 front page.

Draws real country polygons (Natural Earth data in countries_min.json
next to this file) at 4x supersampling so coastlines stay crisp when
zoomed: pale-blue ocean, story countries in salmon, thin borders, red
numbered pins with leader lines, and a caption under the map.

    img = render_world_map(
        width=444, height=148,
        highlights=["Ukraine", "India"],
        pins=[(1, 127.0, 37.5, 10, -12)],
        caption="Pins match stories 1-13.",
    )

A pin is (number, lon, lat) or (number, lon, lat, dx, dy); dx/dy move
the badge away from the target point (output pixels) and a leader line
connects badge to point. The caller may recolour the map by assigning
to the OCEAN / LAND / LAND_EDGE module attributes before rendering.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

_HERE = Path(__file__).resolve().parent
_GEO = None

OCEAN = (220, 238, 245)
LAND = (201, 191, 168)
LAND_EDGE = (240, 236, 226)
HIGHLIGHT = (242, 164, 155)
GRATICULE = (196, 222, 233)
PIN_RED = (203, 40, 40)
INK = (30, 30, 30)

LON_MIN, LON_MAX = -168.0, 192.0
LAT_MIN, LAT_MAX = -58.0, 84.0
SS = 4  # supersampling factor: crisp edges under zoom

_FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
)


def _load_geo():
    global _GEO
    if _GEO is None:
        with open(_HERE / "countries_min.json") as f:
            _GEO = json.load(f)["features"]
    return _GEO


def _project(lon, lat, w, h):
    x = (lon - LON_MIN) / (LON_MAX - LON_MIN) * w
    y = (LAT_MAX - lat) / (LAT_MAX - LAT_MIN) * h
    return x, y


def _rings(geom):
    if geom["type"] == "Polygon":
        return geom["coordinates"]
    if geom["type"] == "MultiPolygon":
        out = []
        for poly in geom["coordinates"]:
            out.extend(poly)
        return out
    return []


def _font(size):
    for path in _FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _draw_ring(d, ring, w, h, fill):
    """Draw one ring, splitting it where it jumps the antimeridian so
    Russia/Fiji do not smear a band across the map."""
    seg = []
    prev_lon = None
    for lon, lat in ring:
        if prev_lon is not None and abs(lon - prev_lon) > 180:
            if len(seg) >= 3:
                d.polygon(seg, fill=fill, outline=LAND_EDGE, width=SS)
            seg = []
        seg.append(_project(lon, lat, w, h))
        prev_lon = lon
    if len(seg) >= 3:
        d.polygon(seg, fill=fill, outline=LAND_EDGE, width=SS)


def render_world_map(width, height, highlights=(), pins=(), caption=None,
                     caption_h=26):
    """Return a PIL Image of size (width, height + caption_h if caption)."""
    hl = set(highlights)
    W, H = width * SS, height * SS
    img = Image.new("RGB", (W, H), OCEAN)
    d = ImageDraw.Draw(img)

    # graticule every 30 degrees
    for lon in range(-150, 181, 30):
        x, _ = _project(lon, 0, W, H)
        d.line([(x, 0), (x, H)], fill=GRATICULE, width=SS)
    for lat in range(-30, 76, 30):
        _, y = _project(0, lat, W, H)
        d.line([(0, y), (W, y)], fill=GRATICULE, width=SS)

    # base land first, highlights on top
    feats = _load_geo()
    for want_hl in (False, True):
        for feat in feats:
            is_hl = feat["properties"].get("name") in hl
            if is_hl != want_hl:
                continue
            fill = HIGHLIGHT if is_hl else LAND
            for ring in _rings(feat["geometry"]):
                _draw_ring(d, ring, W, H, fill)

    # pins with leader lines
    r = 13 * SS
    font = _font(int(15 * SS))
    for pin in pins:
        num, lon, lat = pin[0], pin[1], pin[2]
        dx, dy = (pin[3], pin[4]) if len(pin) > 4 else (0, 0)
        tx, ty = _project(lon, lat, W, H)
        bx, by = tx + dx * SS, ty + dy * SS
        if dx or dy:
            d.line([(bx, by), (tx, ty)], fill=INK, width=2 * SS)
            d.ellipse([tx - 3 * SS, ty - 3 * SS, tx + 3 * SS, ty + 3 * SS],
                      fill=INK)
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=PIN_RED,
                  outline=(255, 255, 255), width=2 * SS)
        label = str(num)
        tb = d.textbbox((0, 0), label, font=font)
        d.text((bx - (tb[2] - tb[0]) / 2 - tb[0],
                by - (tb[3] - tb[1]) / 2 - tb[1]),
               label, font=font, fill=(255, 255, 255))

    img = img.resize((width, height), Image.LANCZOS)

    if caption:
        out = Image.new("RGB", (width, height + caption_h), (255, 255, 255))
        out.paste(img, (0, 0))
        d2 = ImageDraw.Draw(out)
        cf = _font(max(11, caption_h - 9))
        d2.text((8, height + 5), caption, font=cf, fill=(60, 60, 60))
        return out
    return img
