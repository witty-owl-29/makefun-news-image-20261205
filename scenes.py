"""Flat-vector scene illustrations for the 5 Dec 2026 front page.

Self-contained copy of the drawing behaviour this entry needs: a Box
helper that maps a 0-100 unit grid onto a pixel rectangle, plus the six
library scenes the page uses (stock chart, gavel, flag, explosion,
factory, parliament). Every scene fills its whole box with a saturated
ground and one dominant subject so it stays recognisable when the page
is viewed at ~300 px.

    from scenes import draw_scene, SCENES
    draw_scene(img, "stock_chart", x, y, w, h, direction="down")
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

# Palette (RGB) ------------------------------------------------------------
NAVY = (18, 35, 63)
NAVY2 = (31, 78, 121)
INK = (17, 17, 17)
RED = (193, 39, 45)
GOLD = (232, 163, 23)
YELLOW = (242, 183, 5)
BLUE = (31, 95, 168)
GREEN = (30, 122, 52)
CREAM = (247, 243, 232)
SAND = (216, 201, 163)
WHITE = (255, 255, 255)
ORANGE = (217, 108, 44)
BROWN = (139, 90, 43)
STEEL = (70, 80, 92)
LIGHT = (191, 227, 240)

_BOLD_PATHS = (
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
)
_font_cache = {}


def bold_font(px):
    """Bold sans at the given pixel size (Liberation, DejaVu fallback)."""
    px = max(6, int(px))
    if px not in _font_cache:
        for path in _BOLD_PATHS:
            try:
                _font_cache[px] = ImageFont.truetype(path, px)
                break
            except Exception:
                continue
        else:
            _font_cache[px] = ImageFont.truetype(_BOLD_PATHS[-1], px)
    return _font_cache[px]


class Box:
    """A drawing box addressed in 0-100 units on both axes."""

    def __init__(self, draw, x, y, w, h):
        self.d = draw
        self.x = int(x)
        self.y = int(y)
        self.w = int(w)
        self.h = int(h)

    def px(self, u):
        return self.x + u * self.w / 100.0

    def py(self, v):
        return self.y + v * self.h / 100.0

    def unit(self):
        return min(self.w, self.h) / 100.0

    def lw(self, f=2.0):
        return max(2, int(self.unit() * f))

    def rect(self, u0, v0, u1, v1, fill=None, outline=None, width=1):
        self.d.rectangle([self.px(u0), self.py(v0), self.px(u1), self.py(v1)],
                         fill=fill, outline=outline, width=int(width))

    def poly(self, pts, fill=None, outline=None, width=1):
        self.d.polygon([(self.px(u), self.py(v)) for u, v in pts],
                       fill=fill, outline=outline, width=int(width))

    def ell(self, u0, v0, u1, v1, fill=None, outline=None, width=1):
        self.d.ellipse([self.px(u0), self.py(v0), self.px(u1), self.py(v1)],
                       fill=fill, outline=outline, width=int(width))

    def circle(self, u, v, r, fill=None, outline=None, width=1):
        """True circle: radius r measured in units of the shorter side."""
        rr = r * self.unit()
        cx, cy = self.px(u), self.py(v)
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                       fill=fill, outline=outline, width=int(width))

    def line(self, pts, fill, width=None):
        self.d.line([(self.px(u), self.py(v)) for u, v in pts],
                    fill=fill, width=width or self.lw(2), joint="curve")

    def rrect(self, u0, v0, u1, v1, rad, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(
            [self.px(u0), self.py(v0), self.px(u1), self.py(v1)],
            radius=max(1, int(rad * self.unit())),
            fill=fill, outline=outline, width=int(width))

    def text(self, u, v, s, size, fill, anchor="mm"):
        f = bold_font(size * self.unit())
        self.d.text((self.px(u), self.py(v)), s, font=f, fill=fill,
                    anchor=anchor)

    def sky_ground(self, sky, ground, horizon=62):
        self.rect(0, 0, 100, horizon, fill=sky)
        self.rect(0, horizon, 100, 100, fill=ground)

    def sun(self, u=84, v=16, r=9, color=YELLOW):
        self.circle(u, v, r, fill=color)
        self.circle(u, v, r + 3, outline=color, width=self.lw(1.2))

    def waves(self, y=70, color=WHITE, n=4):
        """Thick white wave arcs on a water surface."""
        for i in range(n):
            u0 = 6 + i * (88 / n)
            self.d.arc([self.px(u0), self.py(y), self.px(u0 + 16),
                        self.py(y + 12)],
                       start=180, end=360, fill=color, width=self.lw(1.6))

    def stars(self, n=14, seed=7):
        rnd = random.Random(seed)
        for _ in range(n):
            u = rnd.uniform(4, 96)
            v = rnd.uniform(4, 45)
            r = rnd.choice([0.9, 1.2, 1.6])
            self.circle(u, v, r, fill=WHITE if rnd.random() < 0.7 else YELLOW)


# Scenes -------------------------------------------------------------------

def _stock_chart(b, direction="up"):
    """Thick bars plus one big trend arrow. direction: "up" or "down"."""
    b.rect(0, 0, 100, 100, fill=NAVY)
    for v in (25, 50, 75):
        b.line([(4, v), (96, v)], fill=(60, 80, 110), width=b.lw(0.7))
    if direction == "up":
        heights = [22, 30, 26, 38, 48]
        bar_cols = [GREEN if h >= 30 else RED for h in heights]
        arrow = [(10, 74), (32, 56), (52, 62), (88, 26)]
        head = [(88, 26), (70, 26), (88, 44)]
        ac, label = GREEN, "▲ +4.2%"
    else:
        heights = [48, 38, 42, 28, 18]
        bar_cols = [RED if h >= 30 else GREEN for h in heights]
        arrow = [(10, 26), (32, 44), (52, 38), (88, 74)]
        head = [(88, 74), (70, 74), (88, 56)]
        ac, label = RED, "▼ -3.8%"
    for i, h in enumerate(heights):
        u0 = 12 + i * 16
        b.rect(u0, 82 - h, u0 + 11, 82, fill=bar_cols[i], outline=WHITE,
               width=b.lw(0.6))
    b.line(arrow, fill=ac, width=b.lw(4))
    b.poly(head, fill=ac)
    b.text(50, 93, label, 10, WHITE)


def _gavel(b):
    """Judge's gavel: fat head, thick diagonal handle, big sounding block."""
    b.rect(0, 0, 100, 100, fill=NAVY2)
    b.rrect(28, 22, 72, 48, 6, fill=BROWN, outline=INK, width=b.lw(1.2))
    for u0 in (37, 58):
        b.rect(u0, 22, u0 + 5, 48, fill=GOLD)
    b.line([(50, 48), (72, 80)], fill=BROWN, width=b.lw(6))
    b.ell(54, 78, 94, 94, fill=(120, 80, 40), outline=INK, width=b.lw(1.0))
    b.ell(59, 80, 89, 90, fill=(150, 105, 55))
    b.rect(10, 72, 36, 92, fill=RED, outline=INK, width=b.lw(1.0))
    b.rect(10, 72, 15, 92, fill=WHITE)
    for v in (78, 84):
        b.line([(19, v), (31, v)], fill=WHITE, width=b.lw(1.2))
    b.circle(18, 34, 4, fill=GOLD)
    b.circle(84, 52, 3, fill=GOLD)


_FLAG_STRIPES = {
    "generic": [RED, WHITE, BLUE],
    "ukraine": [BLUE, YELLOW],
    "italy": [GREEN, WHITE, RED],
    "spain": [RED, YELLOW, RED],
    "india": [(255, 153, 51), WHITE, GREEN],
}


def _flag(b, palette="generic"):
    """A waving flag on a pole. palette: generic/eu/ukraine/italy/spain/india."""
    b.sky_ground(LIGHT, (120, 170, 120), horizon=78)
    b.sun(85, 14, 7)
    b.rect(16, 8, 20, 96, fill=NAVY)
    b.circle(18, 7, 2.5, fill=GOLD)
    if palette == "eu":
        b.poly([(20, 12), (92, 18), (86, 52), (20, 46)], fill=BLUE)
        for i in range(8):
            a = math.pi * 2 * i / 8 - math.pi / 2
            b.circle(55 + 13 * math.cos(a), 31 + 11 * math.sin(a), 1.6,
                     fill=YELLOW)
    else:
        stripes = _FLAG_STRIPES.get(palette, _FLAG_STRIPES["generic"])
        n = len(stripes)
        for i, c in enumerate(stripes):
            v0 = 12 + i * (34 / n)
            v1 = 12 + (i + 1) * (34 / n)
            b.poly([(20, v0), (92, v0 + 6), (86, v1 + 6), (20, v1)], fill=c)
        if palette == "india":
            b.circle(56, 31, 4, outline=NAVY2, width=b.lw(1.0))
    b.ell(30, 88, 70, 96, fill=(90, 130, 90))


def _explosion(b):
    """Layered fireball with smoke above and flying debris."""
    b.rect(0, 0, 100, 100, fill=(30, 18, 8))
    for u, v, r in [(30, 22, 12), (52, 14, 14), (72, 24, 11), (42, 30, 9)]:
        b.circle(u, v, r, fill=(70, 66, 60))
    for r, c in [(34, RED), (25, ORANGE), (16, YELLOW), (8, WHITE)]:
        b.circle(50, 62, r, fill=c)
    for u, v in [(14, 44), (86, 40), (22, 78), (80, 80), (92, 60)]:
        b.poly([(u, v), (u + 4, v + 2), (u + 1, v + 5)], fill=GOLD)
    b.rect(0, 86, 100, 100, fill=(20, 12, 6))
    b.line([(0, 86), (100, 86)], fill=ORANGE, width=b.lw(1.6))


def _factory(b):
    """Factory with twin chimneys, saw-tooth roof and a gold gear."""
    b.sky_ground(ORANGE, (60, 60, 66), horizon=72)
    b.sun(82, 14, 8, color=(255, 240, 180))
    for u0 in (12, 26):
        b.rect(u0, 26, u0 + 9, 74, fill=STEEL, outline=INK, width=b.lw(0.8))
        b.rect(u0 - 1, 22, u0 + 10, 27, fill=INK)
    for u, v, r in [(16, 16, 5), (21, 10, 6), (30, 14, 5), (35, 8, 6)]:
        b.circle(u, v, r, fill=(200, 200, 200))
    body = (52, 58, 66)
    b.rect(42, 52, 92, 86, fill=body, outline=INK, width=b.lw(1.0))
    b.poly([(42, 52), (52, 40), (62, 52), (72, 40), (82, 52), (92, 40),
            (92, 52)], fill=body)
    for i in range(4):
        b.rect(48 + i * 11, 60, 54 + i * 11, 70, fill=YELLOW)
    b.rect(48, 74, 66, 86, fill=INK)
    b.circle(76, 74, 9, fill=GOLD, outline=INK, width=b.lw(1.0))
    for i in range(8):
        a = math.pi * 2 * i / 8
        cu = 76 + 9 * math.cos(a)
        cv = 74 + 9 * math.sin(a)
        b.rect(cu - 2, cv - 2, cu + 2, cv + 2, fill=GOLD)
    b.circle(76, 74, 3.5, fill=INK)


def _parliament(b):
    """Parliament house: gold dome, columns and steps on deep blue."""
    b.rect(0, 0, 100, 100, fill=NAVY2)
    b.sun(85, 13, 7)
    b.rect(12, 42, 88, 84, fill=CREAM, outline=NAVY, width=b.lw(1.0))
    b.ell(36, 12, 64, 46, fill=GOLD, outline=NAVY, width=b.lw(1.0))
    b.rect(48, 4, 52, 14, fill=NAVY)
    b.circle(50, 4, 2.5, fill=GOLD)
    for i in range(5):
        u0 = 20 + i * 13
        b.rect(u0, 48, u0 + 7, 78, fill=WHITE, outline=NAVY, width=b.lw(0.7))
    b.rect(45, 62, 55, 84, fill=NAVY)
    for i, v in enumerate([84, 89, 94]):
        b.rect(8 - i * 2, v, 92 + i * 2, v + 4, fill=SAND, outline=NAVY,
               width=b.lw(0.5))
    b.rect(16, 30, 18, 42, fill=NAVY)
    b.poly([(18, 30), (30, 33), (18, 36)], fill=RED)


SCENES = {
    "stock_chart": _stock_chart,
    "gavel": _gavel,
    "flag": _flag,
    "explosion": _explosion,
    "factory": _factory,
    "parliament": _parliament,
}


def draw_scene(target, name, x, y, w, h, **kw):
    """Draw scene `name` into box (x, y, w, h).

    With a PIL Image target the scene is rendered on a temporary layer
    and pasted, so it can never spill outside its box; with an
    ImageDraw target it is drawn directly.
    """
    if name not in SCENES:
        raise KeyError(f"unknown scene {name!r}")
    fn = SCENES[name]
    if isinstance(target, Image.Image):
        tmp = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
        b = Box(ImageDraw.Draw(tmp), 0, 0, w, h)
        fn(b, **kw)
        target.paste(tmp, (int(x), int(y)), tmp)
        return b
    b = Box(target, x, y, w, h)
    fn(b, **kw)
    return b
