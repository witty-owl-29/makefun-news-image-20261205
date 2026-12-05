"""Extra bold scenes for the 5 Dec 2026 front page.

Each function paints ONE dominant, instantly recognisable subject on a
saturated full-bleed ground, using the scene-library Box coordinate
system (0-100 on both axes). Written for subjects the library does
not cover: an F1 car, a marble ballot drum, a heatwave thermometer,
a two-flag handshake, a warning bottle, a seismograph and a podium.
"""
from scenes import Box  # noqa: F401  (re-exported for callers)

WHITE = (255, 255, 255)
INK = (18, 22, 30)
RED = (205, 32, 40)
YELLOW = (250, 200, 40)
ORANGE = (245, 130, 30)
GREEN = (28, 140, 70)
BLUE = (30, 110, 200)
SKY = (120, 200, 245)
NAVY = (16, 36, 84)
TEAL = (16, 150, 150)
SAND = (238, 205, 150)
GREY = (110, 118, 128)
DARK = (24, 30, 48)


def race_car(b):
    """Red F1 car in profile under a chequered flag."""
    b.sky_ground(SKY, (52, 56, 64), horizon=74)
    b.sun(88, 13, 7)
    # chequered flag, top-left
    for r in range(3):
        for c in range(5):
            col = INK if (r + c) % 2 == 0 else WHITE
            b.rect(4 + c * 5.2, 6 + r * 5.2, 9.2 + c * 5.2, 11.2 + r * 5.2,
                   fill=col)
    b.line([(4, 6), (4, 30)], INK, width=b.lw(2.2))
    # track stripe
    b.rect(0, 74, 100, 78, fill=WHITE)
    # rear wing
    b.rect(8, 34, 16, 52, fill=NAVY)
    b.rect(5, 30, 20, 36, fill=RED)
    # body: long nose to the right, engine cover hump
    b.poly([(12, 62), (30, 50), (52, 46), (64, 52), (96, 58), (97, 66),
            (12, 66)], fill=RED)
    b.poly([(38, 50), (48, 40), (58, 40), (62, 50)], fill=(160, 20, 28))
    # driver helmet
    b.circle(53, 44, 4.6, fill=YELLOW)
    b.rect(53, 42.5, 58, 45.5, fill=INK)
    # front wing
    b.rect(88, 64, 99, 70, fill=NAVY)
    # wheels
    for u in (26, 82):
        b.circle(u, 70, 9.5, fill=INK)
        b.circle(u, 70, 4.2, fill=GREY)
        b.circle(u, 70, 1.6, fill=WHITE)


def ballot_drum(b):
    """Gambia's marble voting: a steel drum and a falling marble."""
    b.sky_ground((255, 214, 120), (150, 96, 44), horizon=78)
    b.sun(12, 14, 8)
    # drum body
    b.rrect(26, 36, 74, 88, 4, fill=(70, 120, 180), outline=INK,
            width=b.lw(2))
    b.ell(26, 29, 74, 43, fill=(120, 170, 220), outline=INK, width=b.lw(2))
    # slot
    b.rrect(42, 33, 58, 38, 2, fill=INK)
    # bands
    b.rect(26, 54, 74, 60, fill=WHITE)
    b.rect(26, 72, 74, 78, fill=WHITE)
    # marble dropping in
    b.circle(50, 19, 7, fill=RED, outline=INK, width=b.lw(1.6))
    b.circle(47.4, 16.4, 2, fill=WHITE)
    b.line([(50, 27), (50, 32)], INK, width=b.lw(1.8))
    # queue silhouettes either side
    for u in (12, 84):
        b.circle(u, 58, 5, fill=INK)
        b.rrect(u - 6, 64, u + 6, 88, 4, fill=INK)


def heatwave(b):
    """Blazing sun over a giant thermometer and cracked earth."""
    b.sky_ground((255, 150, 60), (196, 120, 52), horizon=80)
    # sun with rays
    b.circle(30, 28, 13, fill=YELLOW)
    for (u0, v0, u1, v1) in [(30, 6, 30, 12), (8, 28, 14, 28),
                             (46, 28, 52, 28), (14, 12, 19, 17),
                             (41, 39, 46, 44), (14, 44, 19, 39),
                             (41, 17, 46, 12)]:
        b.line([(u0, v0), (u1, v1)], YELLOW, width=b.lw(2.6))
    # thermometer
    b.rrect(66, 16, 78, 72, 6, fill=WHITE, outline=INK, width=b.lw(2))
    b.circle(72, 78, 9, fill=RED, outline=INK, width=b.lw(2))
    b.rrect(69.5, 30, 74.5, 78, 2.5, fill=RED)
    for i, v in enumerate((26, 38, 50, 62)):
        b.line([(78, v), (84, v)], INK, width=b.lw(1.8))
    # cracked ground
    b.line([(6, 88), (20, 84), (30, 90), (44, 85)], INK, width=b.lw(1.8))
    b.line([(52, 92), (64, 87), (78, 92), (94, 88)], INK, width=b.lw(1.8))


def handshake(b):
    """Two flags over a strait bridge, hands meeting in the middle."""
    b.sky_ground(SKY, (20, 110, 170), horizon=70)
    b.sun(50, 12, 6)
    # left flag: red-white stripes, blue canton (Malaysia, simplified)
    b.line([(16, 12), (16, 62)], INK, width=b.lw(2.2))
    for i in range(6):
        col = RED if i % 2 == 0 else WHITE
        b.rect(16, 12 + i * 3.4, 42, 15.4 + i * 3.4, fill=col)
    b.rect(16, 12, 29, 22.2, fill=NAVY)
    b.circle(22.5, 17, 2.6, fill=YELLOW)
    # right flag: red over white (Singapore, simplified)
    b.line([(84, 12), (84, 62)], INK, width=b.lw(2.2))
    b.rect(58, 12, 84, 22.2, fill=RED)
    b.rect(58, 22.2, 84, 32.4, fill=WHITE)
    b.circle(64, 17, 2.6, fill=WHITE)
    # bridge arc across the strait
    b.line([(6, 66), (30, 56), (50, 52), (70, 56), (94, 66)], WHITE,
           width=b.lw(3))
    b.line([(30, 56), (30, 66)], WHITE, width=b.lw(1.6))
    b.line([(70, 56), (70, 66)], WHITE, width=b.lw(1.6))
    # handshake: two cuffs meeting centre
    b.poly([(28, 78), (46, 72), (50, 78), (38, 86), (28, 84)], fill=SAND)
    b.poly([(72, 78), (54, 72), (50, 78), (62, 86), (72, 84)], fill=(190, 130, 80))
    b.rrect(22, 74, 30, 86, 2, fill=NAVY)
    b.rrect(70, 74, 78, 86, 2, fill=TEAL)
    b.waves(y=90, color=WHITE, n=4)


def bottle(b):
    """A green bottle under a red warning triangle."""
    b.rect(0, 0, 100, 100, fill=DARK)
    b.rect(0, 84, 100, 100, fill=(40, 48, 66))
    # bottle
    b.rrect(32, 30, 58, 88, 5, fill=(24, 120, 60), outline=INK,
            width=b.lw(2))
    b.rect(40, 14, 50, 32, fill=(24, 120, 60), outline=INK, width=b.lw(2))
    b.rect(38.5, 8, 51.5, 15, fill=RED, outline=INK, width=b.lw(1.4))
    # label
    b.rrect(36, 50, 54, 74, 2, fill=WHITE)
    b.line([(38.5, 57), (51.5, 57)], RED, width=b.lw(2.2))
    b.line([(38.5, 63), (51.5, 63)], INK, width=b.lw(1.6))
    b.line([(38.5, 69), (47, 69)], INK, width=b.lw(1.6))
    # warning triangle
    b.poly([(80, 16), (96, 46), (64, 46)], fill=YELLOW, outline=INK,
           width=b.lw(2))
    b.rect(78.2, 28, 81.8, 39, fill=INK)
    b.circle(80, 42.5, 2, fill=INK)
    # spilled drops
    b.circle(30, 88, 2.4, fill=(24, 160, 80))
    b.circle(66, 90, 1.8, fill=(24, 160, 80))


def quake(b):
    """Seismograph trace over cracked ground."""
    b.rect(0, 0, 100, 100, fill=(30, 36, 58))
    # paper roll
    b.rrect(10, 18, 90, 62, 3, fill=WHITE, outline=INK, width=b.lw(2))
    b.ell(6, 18, 16, 62, fill=GREY, outline=INK, width=b.lw(1.6))
    # trace: calm, then violent zigzag, then calm
    pts = [(18, 40), (30, 40), (36, 40), (39, 26), (42, 54), (45, 20),
           (48, 58), (51, 24), (54, 50), (57, 32), (60, 44), (64, 40),
           (78, 40), (86, 40)]
    b.line(pts, RED, width=b.lw(2.4))
    b.line([(18, 40), (86, 40)], (200, 200, 200), width=b.lw(1))
    # cracked ground with tilted house
    b.rect(0, 78, 100, 100, fill=(120, 84, 48))
    b.line([(8, 84), (24, 90), (38, 84), (52, 92), (68, 85), (86, 91)],
           INK, width=b.lw(2))
    b.poly([(66, 78), (66, 66), (74, 60), (82, 67), (81, 78)], fill=SAND)
    b.poly([(64, 67), (74, 58), (84, 68)], fill=RED)


def podium(b):
    """Globe and microphone over a speaker's podium."""
    b.sky_ground((16, 60, 130), (10, 40, 90), horizon=100)
    b.stars(n=10, seed=11)
    # globe
    b.circle(50, 34, 17, fill=(90, 180, 240), outline=WHITE, width=b.lw(2))
    b.ell(41, 17, 59, 51, outline=WHITE, width=b.lw(1.4))
    b.line([(33, 34), (67, 34)], WHITE, width=b.lw(1.4))
    b.poly([(38, 26), (46, 22), (50, 28), (44, 32), (38, 30)], fill=GREEN)
    b.poly([(54, 36), (62, 34), (64, 42), (56, 44)], fill=GREEN)
    # podium
    b.poly([(34, 58), (66, 58), (62, 92), (38, 92)], fill=(120, 74, 36),
           outline=INK, width=b.lw(2))
    b.rect(30, 54, 70, 60, fill=(160, 104, 52), outline=INK, width=b.lw(2))
    b.circle(50, 72, 6, fill=WHITE)
    b.circle(50, 72, 3.4, fill=BLUE)
    # microphones
    b.line([(42, 58), (38, 46)], INK, width=b.lw(2))
    b.circle(37.5, 44, 3, fill=INK)
    b.line([(58, 58), (62, 46)], INK, width=b.lw(2))
    b.circle(62.5, 44, 3, fill=INK)


EXTRA_SCENES = {
    "race_car": race_car,
    "ballot_drum": ballot_drum,
    "heatwave": heatwave,
    "handshake": handshake,
    "bottle": bottle,
    "quake": quake,
    "podium": podium,
}


def draw_extra(target, name, x, y, w, h):
    """Render an extra scene into box (x, y, w, h) of a PIL Image."""
    from PIL import Image, ImageDraw
    tmp = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    b = Box(td, 0, 0, w, h)
    EXTRA_SCENES[name](b)
    target.paste(tmp, (int(x), int(y)), tmp)
