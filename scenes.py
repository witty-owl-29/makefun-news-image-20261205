"""Big, instantly readable scene drawings for the 5 December 2026 front page.

Each scene fills its box with one dominant subject drawn from bold shapes,
so it stays recognisable at thumbnail size. Scenes are drawn on a 3x canvas
and downscaled for crisp edges.
"""
from PIL import Image, ImageDraw

SS = 3  # supersampling factor


def _canvas(w, h, top, bottom):
    img = Image.new("RGB", (w * SS, h * SS), top)
    d = ImageDraw.Draw(img)
    for y in range(h * SS):
        t = y / max(1, h * SS - 1)
        d.line([(0, y), (w * SS, y)],
               fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img, d


def _done(img, w, h):
    return img.resize((w, h), Image.LANCZOS)


def _s(v):
    return int(v * SS)


def crash(w, h):
    img, d = _canvas(w, h, (10, 18, 48), (26, 10, 40))
    pts = [(0.04, 0.18), (0.22, 0.26), (0.38, 0.22), (0.52, 0.44), (0.64, 0.40),
           (0.76, 0.66), (0.88, 0.82), (0.97, 0.88)]
    xy = [(_s(x * w), _s(y * h)) for x, y in pts]
    d.line(xy, fill=(255, 90, 90), width=_s(5))
    for x, y in xy:
        d.ellipse([x - _s(4), y - _s(4), x + _s(4), y + _s(4)], fill=(255, 200, 120))
    # falling arrow head
    ax, ay = xy[-1]
    d.polygon([(ax, ay + _s(2)), (ax - _s(16), ay - _s(6)), (ax - _s(4), ay - _s(16))],
              fill=(255, 90, 90))
    # coin
    cx, cy, r = _s(w * 0.16), _s(h * 0.62), _s(min(w, h) * 0.17)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 168, 24), outline=(255, 220, 130), width=_s(3))
    d.line([(cx, cy - r * 0.55), (cx, cy + r * 0.55)], fill=(120, 70, 0), width=_s(4))
    d.arc([cx - r * 0.45, cy - r * 0.55, cx + r * 0.45, cy], 270, 90, fill=(120, 70, 0), width=_s(4))
    d.arc([cx - r * 0.45, cy, cx + r * 0.45, cy + r * 0.55], 270, 90, fill=(120, 70, 0), width=_s(4))
    return _done(img, w, h)


def rifles(w, h):
    img, d = _canvas(w, h, (24, 26, 34), (52, 48, 44))
    # wall
    d.rectangle([_s(w * 0.72), _s(h * 0.10), _s(w * 0.94), _s(h * 0.90)], fill=(96, 92, 86))
    d.rectangle([_s(w * 0.72), _s(h * 0.10), _s(w * 0.94), _s(h * 0.20)], fill=(120, 116, 108))
    # seated figure silhouette on a chair, blindfold line
    fx, fy = _s(w * 0.82), _s(h * 0.52)
    d.rectangle([fx - _s(13), fy + _s(18), fx + _s(13), fy + _s(24)], fill=(52, 48, 44))
    d.line([(fx - _s(10), fy + _s(24)), (fx - _s(10), fy + _s(38))], fill=(52, 48, 44), width=_s(4))
    d.line([(fx + _s(10), fy + _s(24)), (fx + _s(10), fy + _s(38))], fill=(52, 48, 44), width=_s(4))
    d.ellipse([fx - _s(10), fy - _s(34), fx + _s(10), fy - _s(14)], fill=(30, 30, 34))
    d.rectangle([fx - _s(10), fy - _s(26), fx + _s(10), fy - _s(22)], fill=(230, 230, 230))
    d.polygon([(fx - _s(13), fy + _s(20)), (fx - _s(9), fy - _s(14)), (fx + _s(9), fy - _s(14)),
               (fx + _s(13), fy + _s(20))], fill=(30, 30, 34))
    # rifle row
    for i in range(5):
        ry = _s(h * (0.24 + i * 0.13))
        d.line([(_s(w * 0.06), ry), (_s(w * 0.52), ry - _s(4))], fill=(16, 16, 18), width=_s(6))
        d.rectangle([_s(w * 0.06), ry - _s(7), _s(w * 0.20), ry + _s(7)], fill=(70, 50, 30))
        d.line([(_s(w * 0.52), ry - _s(4)), (_s(w * 0.68), ry - _s(6))], fill=(255, 214, 120), width=_s(2))
    return _done(img, w, h)


def explosion(w, h):
    img, d = _canvas(w, h, (12, 16, 34), (30, 34, 52))
    base = _s(h * 0.98)
    # missile streaks
    for mx, my in [(0.08, 0.06), (0.30, 0.02)]:
        d.line([(_s(w * mx), _s(h * my)), (_s(w * (mx + 0.20)), _s(h * (my + 0.20)))],
               fill=(255, 200, 120), width=_s(3))
        d.polygon([(_s(w * (mx + 0.20)), _s(h * (my + 0.20))), (_s(w * (mx + 0.16)), _s(h * (my + 0.17))),
                   (_s(w * (mx + 0.17)), _s(h * (my + 0.22)))], fill=(255, 160, 80))
    # power plant with cooling towers, one hit
    for tx in (0.32, 0.54):
        d.polygon([(_s(w * tx), base), (_s(w * (tx + 0.035)), _s(h * 0.30)),
                   (_s(w * (tx + 0.115)), _s(h * 0.30)), (_s(w * (tx + 0.15)), base)], fill=(78, 80, 94))
        d.rectangle([_s(w * (tx + 0.025)), _s(h * 0.28), _s(w * (tx + 0.125)), _s(h * 0.325)], fill=(100, 102, 116))
    d.rectangle([_s(w * 0.22), _s(h * 0.72), _s(w * 0.80), base], fill=(52, 54, 66))
    # blast on the left tower
    cx, cy = _s(w * 0.395), _s(h * 0.34)
    for r, col in [(0.13, (255, 120, 40)), (0.09, (255, 175, 65)), (0.055, (255, 225, 140))]:
        rr = _s(min(w, h) * r)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    for dx, dy in [(-0.13, -0.12), (0.12, -0.14), (-0.10, 0.08), (0.13, 0.06)]:
        d.line([(cx, cy), (cx + _s(w * dx), cy + _s(h * dy))], fill=(255, 190, 90), width=_s(3))
    # crack down the hit tower
    d.line([(cx, cy), (_s(w * 0.36), _s(h * 0.55)), (_s(w * 0.40), _s(h * 0.72))], fill=(20, 20, 26), width=_s(3))
    # smoke from the hit tower
    for sx, sy, sr in [(0.42, 0.24, 0.07), (0.48, 0.16, 0.055), (0.36, 0.12, 0.045)]:
        x, y, r = _s(w * sx), _s(h * sy), _s(min(w, h) * sr)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(105, 108, 118))
    # dark apartment blocks, windows out
    for bx, bw, bh in [(0.03, 0.12, 0.34), (0.82, 0.12, 0.40)]:
        d.rectangle([_s(w * bx), base - _s(h * bh), _s(w * (bx + bw)), base], fill=(16, 18, 28))
        for wy in (0.08, 0.16, 0.24):
            d.rectangle([_s(w * (bx + 0.03)), base - _s(h * (bh - wy)), _s(w * (bx + 0.06)),
                         base - _s(h * (bh - wy - 0.045))], fill=(60, 66, 84))
    # snow
    for sx, sy in [(0.12, 0.12), (0.24, 0.06), (0.62, 0.10), (0.78, 0.06), (0.90, 0.14), (0.70, 0.20)]:
        x, y = _s(w * sx), _s(h * sy)
        d.ellipse([x - _s(3), y - _s(3), x + _s(3), y + _s(3)], fill=(235, 244, 255))
    return _done(img, w, h)


def flag_india(w, h):
    img, d = _canvas(w, h, (120, 190, 235), (210, 235, 250))
    d.rectangle([_s(w * 0.10), _s(h * 0.08), _s(w * 0.13), _s(h * 0.94)], fill=(90, 90, 96))
    fx0, fy0, fx1, fy1 = _s(w * 0.13), _s(h * 0.10), _s(w * 0.72), _s(h * 0.58)
    third = (fy1 - fy0) // 3
    d.rectangle([fx0, fy0, fx1, fy0 + third], fill=(255, 140, 40))
    d.rectangle([fx0, fy0 + third, fx1, fy0 + 2 * third], fill=(250, 250, 250))
    d.rectangle([fx0, fy0 + 2 * third, fx1, fy1], fill=(30, 140, 60))
    cx, cy, r = (fx0 + fx1) // 2, fy0 + third + third // 2, third // 2 - _s(2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(30, 60, 160), width=_s(3))
    # oil drop
    dx, dy = _s(w * 0.84), _s(h * 0.52)
    d.polygon([(dx, dy - _s(h * 0.20)), (dx - _s(w * 0.07), dy + _s(h * 0.06)),
               (dx + _s(w * 0.07), dy + _s(h * 0.06))], fill=(30, 30, 36))
    d.ellipse([dx - _s(w * 0.07), dy - _s(h * 0.02), dx + _s(w * 0.07), dy + _s(h * 0.16)], fill=(30, 30, 36))
    d.rectangle([0, _s(h * 0.88), _s(w), _s(h)], fill=(70, 130, 70))
    return _done(img, w, h)


def marbles(w, h):
    img, d = _canvas(w, h, (250, 220, 160), (240, 190, 110))
    # ballot drum
    x0, y0, x1, y1 = _s(w * 0.18), _s(h * 0.30), _s(w * 0.82), _s(h * 0.92)
    d.rounded_rectangle([x0, y0, x1, y1], radius=_s(10), fill=(150, 60, 40), outline=(90, 40, 24), width=_s(3))
    d.ellipse([x0, y0 - _s(h * 0.07), x1, y0 + _s(h * 0.07)], fill=(190, 90, 55), outline=(90, 40, 24), width=_s(3))
    # marble dropping in
    mx, my, r = _s(w * 0.50), _s(h * 0.16), _s(min(w, h) * 0.09)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=(240, 240, 245), outline=(120, 120, 130), width=_s(2))
    d.line([(mx, my + r), (mx, y0 - _s(h * 0.04))], fill=(120, 90, 40), width=_s(2))
    # candidate marbles row
    for i, col in enumerate([(220, 60, 60), (60, 120, 220), (60, 180, 90), (250, 200, 60), (160, 80, 200)]):
        cx = _s(w * (0.30 + i * 0.10)); cy = _s(h * 0.62); rr = _s(min(w, h) * 0.045)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    return _done(img, w, h)


def f1car(w, h):
    img, d = _canvas(w, h, (30, 60, 110), (90, 140, 200))
    # grandstand
    d.rectangle([_s(w * 0.55), _s(h * 0.16), _s(w * 0.98), _s(h * 0.44)], fill=(200, 205, 215))
    for i in range(6):
        for j in range(3):
            d.ellipse([_s(w * (0.58 + i * 0.065)), _s(h * (0.20 + j * 0.07)),
                       _s(w * (0.60 + i * 0.065)), _s(h * (0.24 + j * 0.07))],
                      fill=(240, 180, 90) if (i + j) % 2 else (90, 140, 220))
    d.polygon([(_s(w * 0.53), _s(h * 0.16)), (_s(w * 0.76), _s(h * 0.06)), (_s(w * 1.0), _s(h * 0.16))],
              fill=(160, 165, 178))
    gy = _s(h * 0.78)
    d.rectangle([0, gy, _s(w), _s(h)], fill=(40, 40, 46))
    d.rectangle([0, gy, _s(w), gy + _s(3)], fill=(240, 240, 240))
    # car body
    d.polygon([(_s(w * 0.08), gy - _s(h * 0.10)), (_s(w * 0.30), gy - _s(h * 0.16)),
               (_s(w * 0.44), gy - _s(h * 0.30)), (_s(w * 0.60), gy - _s(h * 0.30)),
               (_s(w * 0.70), gy - _s(h * 0.18)), (_s(w * 0.92), gy - _s(h * 0.12)),
               (_s(w * 0.94), gy - _s(h * 0.04)), (_s(w * 0.08), gy - _s(h * 0.04))], fill=(215, 30, 40))
    d.rectangle([_s(w * 0.46), gy - _s(h * 0.42), _s(w * 0.62), gy - _s(h * 0.30)], fill=(30, 30, 36))  # airbox
    d.rectangle([_s(w * 0.86), gy - _s(h * 0.34), _s(w * 0.95), gy - _s(h * 0.12)], fill=(30, 30, 36))  # rear wing
    for wx in (0.24, 0.78):
        cx, cy, r = _s(w * wx), gy - _s(h * 0.07), _s(min(w, h) * 0.085)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(18, 18, 20), outline=(200, 200, 200), width=_s(2))
    # chequer flag strip
    for i in range(8):
        for j in range(2):
            col = (240, 240, 240) if (i + j) % 2 == 0 else (20, 20, 20)
            d.rectangle([_s(w * (0.04 + i * 0.045)), _s(h * (0.06 + j * 0.09)),
                         _s(w * (0.085 + i * 0.045)), _s(h * (0.15 + j * 0.09))], fill=col)
    return _done(img, w, h)


def factory(w, h):
    img, d = _canvas(w, h, (70, 60, 70), (140, 90, 70))
    base = _s(h * 0.94)
    # main hall with sawtooth roof
    d.rectangle([_s(w * 0.08), _s(h * 0.52), _s(w * 0.92), base], fill=(60, 56, 60))
    for i in range(4):
        rx = _s(w * (0.08 + i * 0.21))
        d.polygon([(rx, _s(h * 0.52)), (rx + _s(w * 0.10), _s(h * 0.40)), (rx + _s(w * 0.21), _s(h * 0.52))],
                  fill=(84, 78, 82))
    for i in range(6):
        wx = _s(w * (0.13 + i * 0.13))
        d.rectangle([wx, _s(h * 0.62), wx + _s(w * 0.07), _s(h * 0.76)], fill=(255, 190, 90))
    for cx in (0.22, 0.44, 0.66):
        d.rectangle([_s(w * cx), _s(h * 0.18), _s(w * (cx + 0.07)), _s(h * 0.52)], fill=(80, 74, 78))
        d.rectangle([_s(w * cx), _s(h * 0.18), _s(w * (cx + 0.07)), _s(h * 0.24)], fill=(200, 70, 60))
    # flames
    for fx, fh in [(0.30, 0.30), (0.50, 0.40), (0.70, 0.26)]:
        cx, top = _s(w * fx), _s(h * (0.52 - fh))
        d.polygon([(cx - _s(w * 0.06), _s(h * 0.52)), (cx, top), (cx + _s(w * 0.06), _s(h * 0.52))], fill=(255, 130, 40))
        d.polygon([(cx - _s(w * 0.03), _s(h * 0.52)), (cx, top + _s(h * 0.08)), (cx + _s(w * 0.03), _s(h * 0.52))], fill=(255, 210, 110))
    # smoke
    for sx, sy, sr in [(0.50, 0.10, 0.09), (0.62, 0.06, 0.07), (0.38, 0.05, 0.06)]:
        cx, cy, r = _s(w * sx), _s(h * sy), _s(min(w, h) * sr)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 120))
    return _done(img, w, h)


def heatwave(w, h):
    img, d = _canvas(w, h, (250, 170, 60), (250, 220, 150))
    cx, cy, r = _s(w * 0.50), _s(h * 0.42), _s(min(w, h) * 0.20)
    for ang in range(0, 360, 30):
        import math
        x2 = cx + int(math.cos(math.radians(ang)) * r * 1.5)
        y2 = cy + int(math.sin(math.radians(ang)) * r * 1.5)
        d.line([(cx, cy), (x2, y2)], fill=(255, 140, 30), width=_s(4))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 190, 40), outline=(255, 140, 30), width=_s(3))
    # cracked ground
    gy = _s(h * 0.82)
    d.rectangle([0, gy, _s(w), _s(h)], fill=(190, 130, 70))
    d.line([(_s(w * 0.2), gy + _s(4)), (_s(w * 0.35), _s(h * 0.92)), (_s(w * 0.5), gy + _s(6))], fill=(120, 80, 40), width=_s(3))
    d.line([(_s(w * 0.6), gy + _s(5)), (_s(w * 0.72), _s(h * 0.93)), (_s(w * 0.85), gy + _s(4))], fill=(120, 80, 40), width=_s(3))
    # thermometer
    tx = _s(w * 0.86)
    d.rounded_rectangle([tx - _s(6), _s(h * 0.18), tx + _s(6), _s(h * 0.66)], radius=_s(6), fill=(250, 250, 250), outline=(160, 60, 40), width=_s(2))
    d.rectangle([tx - _s(3), _s(h * 0.24), tx + _s(3), _s(h * 0.66)], fill=(220, 50, 40))
    d.ellipse([tx - _s(10), _s(h * 0.60), tx + _s(10), _s(h * 0.78)], fill=(220, 50, 40))
    return _done(img, w, h)


def flags2(w, h):
    img, d = _canvas(w, h, (140, 200, 240), (220, 240, 252))
    # strait water
    d.rectangle([0, _s(h * 0.66), _s(w), _s(h)], fill=(60, 140, 200))
    # malaysia flag (simplified stripes + canton)
    x0, y0, x1, y1 = _s(w * 0.06), _s(h * 0.12), _s(w * 0.46), _s(h * 0.46)
    for i in range(6):
        col = (210, 40, 50) if i % 2 == 0 else (250, 250, 250)
        d.rectangle([x0, y0 + i * (y1 - y0) // 6, x1, y0 + (i + 1) * (y1 - y0) // 6], fill=col)
    d.rectangle([x0, y0, x0 + (x1 - x0) // 2, y0 + (y1 - y0) // 2], fill=(20, 40, 120))
    # singapore flag
    x0, y0, x1, y1 = _s(w * 0.54), _s(h * 0.12), _s(w * 0.94), _s(h * 0.46)
    d.rectangle([x0, y0, x1, (y0 + y1) // 2], fill=(220, 40, 50))
    d.rectangle([x0, (y0 + y1) // 2, x1, y1], fill=(250, 250, 250))
    cx, cy, r = x0 + (x1 - x0) // 4, y0 + (y1 - y0) // 4, _s(min(w, h) * 0.05)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 250))
    d.ellipse([cx - r // 2, cy - r, cx + r, cy + r], fill=(220, 40, 50))
    # bridge line between
    d.line([(_s(w * 0.08), _s(h * 0.80)), (_s(w * 0.92), _s(h * 0.80))], fill=(250, 250, 250), width=_s(3))
    return _done(img, w, h)


def bottle(w, h):
    img, d = _canvas(w, h, (40, 44, 60), (90, 80, 90))
    # bottle
    cx = _s(w * 0.42)
    d.rectangle([cx - _s(w * 0.05), _s(h * 0.10), cx + _s(w * 0.05), _s(h * 0.30)], fill=(60, 110, 70))
    d.polygon([(cx - _s(w * 0.05), _s(h * 0.30)), (cx - _s(w * 0.14), _s(h * 0.48)),
               (cx - _s(w * 0.14), _s(h * 0.92)), (cx + _s(w * 0.14), _s(h * 0.92)),
               (cx + _s(w * 0.14), _s(h * 0.48)), (cx + _s(w * 0.05), _s(h * 0.30))], fill=(60, 110, 70))
    d.rectangle([cx - _s(w * 0.14), _s(h * 0.58), cx + _s(w * 0.14), _s(h * 0.76)], fill=(240, 230, 200))
    # skull mark on label
    sx, sy, r = cx, _s(h * 0.67), _s(min(w, h) * 0.05)
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(40, 40, 44))
    d.ellipse([sx - r // 2, sy - r // 3, sx - _s(1), sy + _s(1)], fill=(240, 230, 200))
    d.ellipse([sx + _s(1), sy - r // 3, sx + r // 2, sy + _s(1)], fill=(240, 230, 200))
    # fallen glass
    gx, gy = _s(w * 0.74), _s(h * 0.84)
    d.polygon([(gx - _s(w * 0.08), gy - _s(h * 0.10)), (gx + _s(w * 0.08), gy - _s(h * 0.10)),
               (gx + _s(w * 0.05), gy + _s(h * 0.08)), (gx - _s(w * 0.05), gy + _s(h * 0.08))], outline=(220, 230, 240), width=_s(3))
    d.ellipse([gx - _s(w * 0.10), gy + _s(h * 0.06), gx + _s(w * 0.10), gy + _s(h * 0.13)], fill=(150, 190, 150))
    return _done(img, w, h)


def parliament(w, h):
    img, d = _canvas(w, h, (90, 120, 170), (180, 200, 225))
    base = _s(h * 0.92)
    d.rectangle([_s(w * 0.10), _s(h * 0.44), _s(w * 0.90), base], fill=(210, 200, 180))
    d.polygon([(_s(w * 0.06), _s(h * 0.44)), (_s(w * 0.50), _s(h * 0.22)), (_s(w * 0.94), _s(h * 0.44))], fill=(170, 158, 135))
    for i in range(6):
        cx = _s(w * (0.16 + i * 0.135))
        d.rectangle([cx - _s(4), _s(h * 0.50), cx + _s(4), _s(h * 0.88)], fill=(240, 235, 220))
    # euro coin
    cx, cy, r = _s(w * 0.50), _s(h * 0.70), _s(min(w, h) * 0.13)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 205, 70), outline=(190, 150, 40), width=_s(3))
    d.arc([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], 60, 300, fill=(150, 110, 20), width=_s(4))
    d.line([(cx - r * 0.5, cy - r * 0.12), (cx + r * 0.2, cy - r * 0.12)], fill=(150, 110, 20), width=_s(3))
    d.line([(cx - r * 0.5, cy + r * 0.12), (cx + r * 0.2, cy + r * 0.12)], fill=(150, 110, 20), width=_s(3))
    # snowflake (frozen)
    fx, fy = _s(w * 0.84), _s(h * 0.20)
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0), (-0.7, -0.7), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7)]:
        d.line([(fx, fy), (fx + int(dx * _s(12)), fy + int(dy * _s(12)))], fill=(240, 250, 255), width=_s(3))
    return _done(img, w, h)


def quake(w, h):
    img, d = _canvas(w, h, (20, 30, 60), (30, 70, 110))
    # island with sandy rim
    d.ellipse([_s(w * 0.28), _s(h * 0.28), _s(w * 0.74), _s(h * 0.54)], fill=(235, 210, 150))
    d.ellipse([_s(w * 0.33), _s(h * 0.31), _s(w * 0.69), _s(h * 0.51)], fill=(90, 170, 90))
    # wave rings around the island
    for rr in (0.30, 0.38):
        d.arc([_s(w * (0.51 - rr)), _s(h * (0.41 - rr * 0.5)), _s(w * (0.51 + rr)), _s(h * (0.41 + rr * 0.5))],
              15, 165, fill=(150, 200, 240), width=_s(3))
    # palm
    px, py = _s(w * 0.52), _s(h * 0.34)
    d.line([(px, py + _s(h * 0.10)), (px + _s(4), py - _s(h * 0.06))], fill=(120, 85, 50), width=_s(4))
    for dx, dy in [(-14, -6), (-8, -11), (0, -13), (8, -11), (14, -6)]:
        d.line([(px + _s(4), py - _s(h * 0.06)), (px + _s(4 + dx), py - _s(h * 0.06) + _s(dy))], fill=(60, 160, 80), width=_s(3))
    # seismograph line
    pts = [(0.04, 0.78), (0.16, 0.78), (0.22, 0.62), (0.28, 0.90), (0.34, 0.68),
           (0.40, 0.86), (0.46, 0.78), (0.60, 0.78), (0.66, 0.66), (0.72, 0.88), (0.78, 0.78), (0.96, 0.78)]
    d.line([(_s(x * w), _s(y * h)) for x, y in pts], fill=(255, 90, 90), width=_s(4))
    # depth arrow
    ax = _s(w * 0.88)
    d.line([(ax, _s(h * 0.20)), (ax, _s(h * 0.66))], fill=(255, 220, 130), width=_s(3))
    d.polygon([(ax, _s(h * 0.72)), (ax - _s(7), _s(h * 0.62)), (ax + _s(7), _s(h * 0.62))], fill=(255, 220, 130))
    return _done(img, w, h)


def dome(w, h):
    img, d = _canvas(w, h, (250, 190, 120), (250, 225, 180))
    base = _s(h * 0.94)
    # Doha skyline towers
    for bx, bw, bh in [(0.03, 0.07, 0.46), (0.12, 0.06, 0.34), (0.80, 0.06, 0.52), (0.88, 0.07, 0.38), (0.20, 0.05, 0.26)]:
        d.rectangle([_s(w * bx), base - _s(h * bh), _s(w * (bx + bw)), base], fill=(120, 140, 165))
        d.polygon([(_s(w * bx), base - _s(h * bh)), (_s(w * (bx + bw / 2)), base - _s(h * (bh + 0.07))),
                   (_s(w * (bx + bw)), base - _s(h * bh))], fill=(100, 120, 148))
        for wy in (0.10, 0.20, 0.30):
            if wy < bh:
                d.rectangle([_s(w * (bx + 0.015)), base - _s(h * (bh - wy)), _s(w * (bx + bw - 0.015)),
                             base - _s(h * (bh - wy - 0.04))], fill=(250, 225, 160))
    # dome building
    cx = _s(w * 0.50)
    d.rectangle([_s(w * 0.28), _s(h * 0.56), _s(w * 0.72), base], fill=(235, 225, 205))
    d.pieslice([cx - _s(w * 0.20), _s(h * 0.18), cx + _s(w * 0.20), _s(h * 0.60)], 180, 360, fill=(40, 140, 160))
    d.line([(cx, _s(h * 0.18)), (cx, _s(h * 0.08))], fill=(120, 100, 60), width=_s(3))
    d.ellipse([cx - _s(4), _s(h * 0.05), cx + _s(4), _s(h * 0.10)], fill=(200, 160, 60))
    for i in range(4):
        wx = _s(w * (0.34 + i * 0.09))
        d.rectangle([wx, _s(h * 0.66), wx + _s(w * 0.045), _s(h * 0.86)], fill=(90, 110, 140))
    # speech bubble
    bx, by = _s(w * 0.80), _s(h * 0.16)
    d.rounded_rectangle([bx - _s(w * 0.13), by - _s(h * 0.09), bx + _s(w * 0.13), by + _s(h * 0.09)], radius=_s(8), fill=(255, 255, 255), outline=(150, 130, 110), width=_s(2))
    for i in range(3):
        d.ellipse([bx - _s(14) + i * _s(14), by - _s(3), bx - _s(8) + i * _s(14), by + _s(3)], fill=(90, 90, 100))
    return _done(img, w, h)


SCENES = {
    "crash": crash, "rifles": rifles, "explosion": explosion, "flag_india": flag_india,
    "marbles": marbles, "f1car": f1car, "factory": factory, "heatwave": heatwave,
    "flags2": flags2, "bottle": bottle, "parliament": parliament, "quake": quake, "dome": dome,
}


def draw_scene(name, w, h):
    return SCENES[name](w, h)
