"""World map from real country polygons (Natural Earth shapes in
countries_min.json beside this file), rendered at 4x and downscaled so
coastlines stay sharp when zoomed. Story countries are salmon; numbered
red pins with leader lines mark each pictured story.
"""
import json
import os

from PIL import Image, ImageDraw

_HERE = os.path.dirname(os.path.abspath(__file__))
_GEO = None

OCEAN = (168, 205, 235)
LAND = (222, 228, 218)
BORDER = (140, 150, 140)
SALMON = (250, 150, 128)
PIN = (210, 30, 40)


def _load():
    global _GEO
    if _GEO is None:
        with open(os.path.join(_HERE, "countries_min.json")) as f:
            _GEO = json.load(f)
    return _GEO


def _rings(geom):
    if geom["type"] == "Polygon":
        return geom["coordinates"]
    if geom["type"] == "MultiPolygon":
        out = []
        for poly in geom["coordinates"]:
            out.extend(poly)
        return out
    return []


LAT_TOP = 84.0
LAT_BOT = -58.0


def project(lon, lat, w, h):
    x = (lon + 180.0) / 360.0 * w
    y = (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * h
    return x, y


def render_world_map(w, h, story_countries, pins):
    """pins: list of (n, lon, lat, offx, offy) in display pixels."""
    SS = 4
    W, H = w * SS, h * SS
    img = Image.new("RGB", (W, H), OCEAN)
    d = ImageDraw.Draw(img)

    def proj(lon, lat):
        return project(lon, lat, W, H)

    for feat in _load():
        fill = SALMON if feat["name"] in story_countries else LAND
        for ring in _rings(feat["geom"]):
            pts = [proj(lon, lat) for lon, lat in ring]
            if len(pts) >= 3:
                d.polygon(pts, fill=fill, outline=BORDER, width=SS)
    # graticule hint
    for lon in range(-150, 181, 30):
        x, _ = proj(lon, 0)
        d.line([(x, 0), (x, H)], fill=(190, 215, 240), width=SS)
    img = img.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    for n, lon, lat, ox, oy in pins:
        x, y = project(lon, lat, w, h)
        px, py = x + ox, y + oy
        px = max(11, min(w - 11, px))
        py = max(11, min(h - 11, py))
        d.line([(x, y), (px, py)], fill=PIN, width=2)
        d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=PIN)
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=PIN, outline=(255, 255, 255), width=2)
    return img
