"""The six places you can enter, plus props. Each returns a Buf and its base line."""
from px import *

TIMBER = C('543a2c')
OAK = C('66462f')
STONE = C('666d7d')
WALL = C('8b7a6b')
BLUE = C('3a4468')
WINE = C('5c3140')
TEAL = C('34505a')
MOSS = C('434d3b')
PLUM = C('493d60')

LEAF = [C('080a12'), C('10141f'), C('1d2433'), C('36415a')]


def foliage(b, blobs, tones=LEAF, seed=0, moon=.55, rim=True):
    """Leaf clumps, back to front. Each blob is lit from above."""
    allm = np.zeros((b.h, b.w), bool)
    ms = []
    for i, (cx, cy, rx, ry) in enumerate(blobs):
        wob = (hash2(b.X // 2, b.Y // 2, seed + i) - .5) * .55
        d = ((b.X - cx) / rx) ** 2 + ((b.Y - cy) / ry) ** 2
        m = d + wob <= 1
        ms.append((m, cx, cy, rx, ry, i))
        allm |= m
    b.ink(allm)
    for m, cx, cy, rx, ry, i in ms:
        t = (cy - b.Y) / ry * .62 + (cx - b.X) / rx * .12 + (hash2(b.X, b.Y, seed + 31 + i) - .5) * .8 \
            + (hash2(b.X // 3, b.Y // 2, seed + 57 + i) - .5) * .7
        k = np.digitize(t, [-.45, .12, .72])
        b.put(m, np.array(tones)[k], np.clip(.15 + k * .18, 0, 1) * moon * 1.5)
    return allm


def flowerbox(b, x0, x1, y, hue=C('e8763a'), seed=0):
    beam(b, x0, y, x1, y + 5, OAK)
    for x in range(x0, x1, 5):
        b.shade(b.rect(x, y, x + 1, y + 5), .55)
    w = x1 - x0
    foliage(b, [(x0 + w * .25, y - 2, w * .3, 4), (x0 + w * .72, y - 2, w * .32, 4), (x0 + w * .5, y - 3, w * .3, 4)], seed=seed)
    r = np.random.default_rng(seed)
    for _ in range(max(4, w // 4)):
        fx, fy = r.integers(x0, x1), r.integers(y - 6, y)
        b.dot(fx, fy, hue, .7)
        b.dot(fx + 1, fy, hue * .7, .4)


def barrel(b, x, yb, w=11, h=14):
    m = b.rect(x, yb - h, x + w, yb) | b.rect(x - 1, yb - h + 3, x + w + 1, yb - 3)
    b.ink(m)
    t = np.abs((b.X - x - w / 2 + .5) / (w / 2))
    b.put(m, planks(b, OAK, 3, True, x) * (1.15 - .55 * t)[..., None], .35)
    for yy in (yb - h + 2, yb - 4):
        b.put(m & (b.Y == yy), C('6f7a90'), .6)
    b.put(b.rect(x + 1, yb - h, x + w - 1, yb - h + 1), OAK * 1.3, .7)


def crate(b, x, yb, w=13, h=11, seed=0):
    m = b.rect(x, yb - h, x + w, yb)
    b.ink(m)
    b.put(m, planks(b, OAK * 1.05, 3, False, seed), .3)
    for r in (b.rect(x, yb - h, x + 2, yb), b.rect(x + w - 2, yb - h, x + w, yb), b.rect(x, yb - h, x + w, yb - h + 2), b.rect(x, yb - 2, x + w, yb)):
        b.put(r, OAK * 1.25, .4)
    b.put(b.line([(x + 2, yb - 3), (x + w - 3, yb - h + 2)], 1), OAK * 1.3, .4)


def chimney(b, x, y0, y1, w=13):
    m = b.rect(x, y0, x + w, y1)
    b.ink(m)
    b.put(m, bricks(b, STONE * .95, 4, 6, x), .55)
    b.shade(b.rect(x + w - 4, y0, x + w, y1), .7)
    cap = b.rect(x - 2, y0 - 3, x + w + 2, y0 + 1)
    b.ink(cap)
    b.put(cap, STONE * 1.05, .9)
    b.shade(b.rect(x - 2, y0, x + w + 2, y0 + 1), .5)
    b.put(b.rect(x + 2, y0 - 5, x + w - 2, y0 - 3), C('41485a'), .5)
    b.fx.append(('smoke', x + w // 2, y0 - 6))


def house(fw, wh, rh, sh, roof, wall=WALL, timber=TIMBER, stone=0, upper=None, gable_win=True,
          pad=12, top=24, seed=1, chim=None, rw=8):
    """Front wall, leaning roof, gable end on the right. Returns buf + anchors."""
    dep = int(sh * 1.5)
    W = fw + pad * 2 + dep + 4
    H = wh + rh + top + 6
    b = Buf(W, H)
    x0, x1 = pad, pad + fw
    yb = H - 4
    ye = yb - wh
    yr = ye - rh
    # gable end
    g = b.poly([(x1, yb), (x1, ye), (x1 + sh, yr + 2), (x1 + dep, ye - 2), (x1 + dep, yb - 5)])
    b.ink(g)
    b.put(g, plaster(b, wall * .62, seed + 9), .12)
    lo = g & (b.Y > yb - max(stone, 7))
    b.put(lo, bricks(b, STONE * .7, 4, 6, seed), .12)
    for yy in (ye - 1, yb - max(stone, 7) - 2):
        b.put(g & ((b.Y >= yy) & (b.Y < yy + 3)), timber * .62, .1)
    for xx in (x1 + sh - 1, x1 + dep - 3):
        b.put(g & (b.X >= xx) & (b.X < xx + 3) & (b.Y > ye), timber * .6, .1)
    b.put(g & b.line([(x1 + 2, yb - 9), (x1 + sh - 2, ye + 3)], 2), timber * .6, .1)
    if gable_win:
        window(b, x1 + sh - 1, yr + int(rh * .46), 7, 9, timber, arch=False, sill=False, seed=seed, r=18, i=.3)
    if chim:
        chimney(b, x0 + chim, yr - 10, yr + int(rh * .35))
    # roof slope
    ov = 6
    r = b.poly([(x0 - ov, ye + 3), (x1 + 3, ye + 3), (x1 + sh + 2, yr), (x0 - ov + sh, yr)])
    b.ink(r)
    t = np.clip((ye + 3 - b.Y) / (rh + 3), 0, 1)
    b.put(r, shingles(b, roof, x0 - ov, ye + 3, yr, sh, 4, rw, seed), .22 + .62 * t)
    far = b.line([(x1 + sh + 1, yr), (x1 + dep + 3, ye + 1)], 3)
    b.ink(far)
    b.put(far, timber * .8, .25)
    for p, q, k in (((x1 + 3, ye + 3), (x1 + sh + 2, yr), 1.25), ((x0 - ov, ye + 3), (x0 - ov + sh, yr), 1.0)):
        m = b.line([p, q], 3)
        b.ink(m & ~r)
        b.put(m, bricks(b, timber * 1.35 * k, 4, 99, seed), .6)
    ridge = b.rect(x0 - ov + sh, yr - 1, x1 + sh + 2, yr + 2)
    b.ink(ridge & ~r)
    tone = np.where((b.X // 5) % 2 == 0, 1.5, 1.2)
    b.put(ridge, (roof * .5 + C('7c8699') * .36) * tone[..., None], 1.0)
    b.shade(b.rect(x0, yr + 1, x1 + sh, yr + 2), .6)
    # front wall
    f = b.rect(x0, ye + 3, x1, yb)
    b.ink(f & ~r)
    b.put(f, plaster(b, wall, seed), .2)
    if upper is not None:
        b.put(f & (b.Y < ye + upper), plaster(b, wall * .92, seed + 3), .2)
    if stone:
        sm = b.rect(x0, yb - stone, x1, yb)
        b.put(sm, bricks(b, STONE, 5, 9, seed), .25)
    b.put(b.rect(x0 - ov, ye + 3, x1 + 3, ye + 6), planks(b, timber * 1.1, 99, False, seed), .35)
    b.shade(b.rect(x0 - ov, ye + 5, x1 + 3, ye + 6), .5)
    b.shade(b.rect(x0, ye + 6, x1, ye + 9), .58)
    return b, dict(x0=x0, x1=x1, yb=yb, ye=ye, yr=yr, W=W, H=H, sh=sh, dep=dep)


def frame_wall(b, k, timber, mids=(), braces=True, floor=None, y0=None):
    x0, x1, yb, ye = k['x0'], k['x1'], k['yb'], k['ye']
    top = ye + 6
    for x in (x0, x1 - 4, *mids):
        beam(b, x, top, x + 4, yb, timber)
    if floor:
        beam(b, x0 - 1, floor, x1 + 1, floor + 4, timber * 1.1)
        for x in range(x0 + 7, x1 - 4, 13):
            b.put(b.rect(x, floor + 4, x + 4, floor + 6), timber * .7, .1)
            b.put(b.rect(x + 1, floor + 6, x + 3, floor + 7), timber * .5, .1)
        if braces:
            brace(b, (x0 + 4, top + 11), (x0 + 13, top + 1), timber)
            brace(b, (x1 - 5, top + 11), (x1 - 14, top + 1), timber)


def dormer(b, cx, yb, w, h, roof, wall, timber, seed=0):
    """Small window standing out of the roof."""
    x0, x1 = cx - w // 2, cx + w // 2 + 1
    ap = yb - h - int(w * .62)
    side = b.poly([(x1 - 1, yb - h + 2), (cx, ap), (cx + int(w * .9), ap), (x1 + int(w * .9), yb - h + 2)])
    b.ink(side)
    b.put(side, shingles(b, roof * .8, cx, yb - h, ap, -6, 3, 6, seed), .35)
    m = b.rect(x0, yb - h, x1, yb) | b.poly([(x0, yb - h), (cx, ap + 1), (x1 - 1, yb - h)])
    b.ink(m)
    b.put(m, plaster(b, wall, seed), .3)
    beam(b, x0, yb - h, x0 + 2, yb, timber)
    beam(b, x1 - 2, yb - h, x1, yb, timber)
    for p, q in (((x0 - 3, yb - h + 2), (cx, ap - 1)), ((cx, ap - 1), (x1 + 2, yb - h + 2))):
        l = b.line([p, q], 3)
        b.ink(l)
        b.put(l, timber * 1.5, .9)
    window(b, cx, yb - h + 1, 7, h - 5, timber, arch=False, sill=True, seed=seed, r=20, i=.35)


def steps(b, cx, yb, w, n=3):
    for i in range(n):
        ww = w + i * 6
        y = yb - (n - i) * 3 + 3
        m = b.rect(cx - ww // 2, y - 3, cx + ww // 2 + 1, y)
        b.put(m, bricks(b, STONE * (1.05 - i * .04), 3, 11, i), .35)
        b.shade(b.rect(cx - ww // 2, y - 3, cx + ww // 2 + 1, y - 2), 1.4)
        b.shade(b.rect(cx - ww // 2, y - 1, cx + ww // 2 + 1, y), .5)


def banner(b, x, y, w, h, col, mark=True):
    m = b.rect(x, y, x + w, y + h) & ~b.poly([(x + 1, y + h), (x + w // 2, y + h - 4), (x + w - 1, y + h)])
    b.ink(m)
    b.put(m, col, .35)
    b.shade(b.rect(x + w - 2, y, x + w, y + h), .65)
    b.put(b.rect(x - 2, y - 2, x + w + 2, y), C('9a6a3c'), .5)
    if mark:
        cx, cy = x + w // 2, y + h // 2 - 2
        st = b.rect(cx, cy - 3, cx + 1, cy + 4) | b.rect(cx - 2, cy, cx + 3, cy + 1) | b.rect(cx - 1, cy - 1, cx + 2, cy + 2)
        b.put(st, C('f0d48a'), .5)


# the six places --------------------------------------------------------------
def inn():
    """PROJECTS: the biggest, warmest house in the square."""
    b, k = house(98, 66, 46, 26, BLUE, upper=30, seed=4, chim=18, top=26)
    x0, x1, yb, ye = k['x0'], k['x1'], k['yb'], k['ye']
    b.put(b.rect(x0, yb - 8, x1, yb), bricks(b, STONE, 4, 8, 8), .25)
    frame_wall(b, k, TIMBER, floor=ye + 29)
    dormer(b, x0 + 32, ye - 5, 17, 17, BLUE, WALL, TIMBER, 3)
    dormer(b, x0 + 72, ye - 5, 17, 17, BLUE, WALL, TIMBER, 6)
    cx = x0 + fwc(98)
    window(b, x0 + 20, yb - 28, 11, 16, OAK, seed=1, r=40, i=.75)
    window(b, x1 - 21, yb - 28, 11, 16, OAK, seed=2, r=40, i=.75)
    door(b, cx, yb - 5, 16, 28, C('7a4a2c'), C('8d8a8c'), 3)
    steps(b, cx, yb, 20, 2)
    lantern(b, cx - 15, yb - 32, 62, 1.15)
    lantern(b, cx + 15, yb - 32, 62, 1.15)
    flowerbox(b, x0 + 9, x0 + 31, yb - 4, seed=3)
    flowerbox(b, x1 - 32, x1 - 10, yb - 4, seed=5)
    window(b, x1 + 25, yb - 34, 9, 13, TIMBER, arch=False, seed=12, r=26, i=.45)
    b.flip()
    c2 = b.w - 1 - cx
    sign(b, c2, ye + 11, 'PROJECTS')
    return b, k, c2


def fwc(w):
    return w // 2


def smithy():
    """SKILLS: stone walls, open forge, anvil outside."""
    b, k = house(88, 46, 40, 22, WINE, wall=C('a29180'), stone=46, seed=11, chim=52, top=26)
    x0, x1, yb, ye = k['x0'], k['x1'], k['yb'], k['ye']
    frame_wall(b, k, TIMBER, braces=False)
    # forge mouth
    fx0, fx1 = x0 + 48, x0 + 80
    m = b.rect(fx0, yb - 20, fx1, yb) | (b.ell((fx0 + fx1 - 1) / 2, yb - 20, (fx1 - fx0) / 2, 9) & (b.Y <= yb - 20))
    o = dilate(dilate(dilate(m, True))) & (b.Y < yb)
    b.ink(o & ~m)
    b.put(o, bricks(b, STONE * 1.15, 4, 5, 3), .3)
    b.put(m, bricks(b, C('3c2420'), 4, 7, 2), 0)
    heat = np.clip(1 - np.hypot((b.X - (fx0 + fx1) / 2) / 17, (b.Y - yb + 3) / 23), 0, 1)
    hb = np.floor(heat * 5 + np.tile(BAYER, (b.h // 4 + 1, b.w // 4 + 1))[:b.h, :b.w] * .7) / 5
    b.emi[m] = (hb[..., None] * C('e0641c') * .95)[m]
    coals = b.rect(fx0 + 4, yb - 6, fx1 - 4, yb - 1)
    kk = (hash2(b.X // 2, b.Y // 2, 9) * 4).astype(int)
    b.put(coals, INK, 0, 0, emi=np.array([C('7a2412'), C('d8501a'), C('ff9a34'), C('ffe08a')])[kk])
    flame = b.poly([(fx0 + 8, yb - 5), (fx0 + 10, yb - 13), (fx0 + 13, yb - 9), (fx0 + 16, yb - 18), (fx0 + 19, yb - 9), (fx0 + 22, yb - 13), (fx0 + 24, yb - 5)])
    b.put(flame, INK, 0, 0, emi=C('ffb03a'))
    b.put(b.poly([(fx0 + 12, yb - 5), (fx0 + 16, yb - 12), (fx0 + 20, yb - 5)]), INK, 0, 0, emi=C('fff0a8'))
    b.lights.append(((fx0 + fx1) // 2, yb - 8, 66, 1.35))
    b.fx.append(('forge', (fx0 + fx1) // 2, yb - 8))
    # anvil in front of the fire
    ax = fx0 + 15
    a = b.rect(ax - 6, yb - 11, ax + 6, yb - 8) | b.rect(ax - 9, yb - 11, ax - 5, yb - 9) | b.rect(ax - 2, yb - 8, ax + 3, yb - 5) | b.rect(ax - 5, yb - 5, ax + 6, yb)
    b.put(a, INK * 1.2, .1, .2)
    b.put(b.rect(ax - 9, yb - 11, ax + 6, yb - 10), C('93a5bd'), .7)
    # door and window
    door(b, x0 + 17, yb, 14, 26, C('6d4329'), C('7d8794'), 5)
    window(b, x0 + 36, yb - 24, 8, 12, TIMBER, arch=True, seed=7, r=26, i=.5)
    lantern(b, x0 + 2, yb - 30, 46, .9, hook=-4)
    # a shield leaning on the post
    sx, sy = x1 + 1, yb - 7
    for rr, cc in ((8, INK), (7, C('56657a')), (5, C('6a2a40'))):
        b.put(b.ell(sx, sy, rr * .82, rr), cc, .6)
    b.put((b.ell(sx, sy, 4.1, 5)) & ((b.X < sx) ^ (b.Y < sy)), C('7d8a96'), .5)
    b.put(b.ell(sx, sy, 1.3, 1.6), C('e2b04a'), .8)
    barrel(b, x1 + 11, yb + 1)
    c2 = x0 + 44
    # round plaque with crossed hammer and sword, over the roof edge
    px, py = x0 + 44, ye - 16
    for rr, cc in ((12, INK), (11, C('9a6a3c')), (9, C('3a2a2c'))):
        b.put(b.ell(px, py, rr, rr), cc, .5)
    b.put(b.line([(px - 5, py + 5), (px + 5, py - 5)], 2), C('b9cbd8'), .95, emi=C('b9cbd8') * .25)
    b.put(b.line([(px - 5, py + 1), (px - 1, py + 5)], 1), C('e2b04a'), .7)
    b.put(b.line([(px + 5, py + 5), (px - 4, py - 4)], 2), C('a87448'), .8, emi=C('a87448') * .2)
    b.put(b.rect(px - 7, py - 6, px - 1, py - 2), C('9a978c'), .8, emi=C('9a978c') * .2)
    sign(b, c2, ye + 2, 'SKILLS', C('3b2530'))
    return b, k, c2


def hall():
    """EXPERIENCE: the guild hall, tall with banners."""
    b, k = house(78, 60, 44, 22, TEAL, wall=C('a89c90'), stone=30, seed=21, chim=None, top=40)
    x0, x1, yb, ye, yr = k['x0'], k['x1'], k['yb'], k['ye'], k['yr']
    frame_wall(b, k, TIMBER * .95, floor=ye + 28)
    dormer(b, x0 + 39, ye - 4, 19, 19, TEAL, WALL, TIMBER, 9)
    cx = x0 + 39
    door(b, cx, yb - 3, 18, 27, C('5b3a2a'), C('8a93a0'), 8, peep=False)
    b.put(b.rect(cx, yb - 28, cx + 1, yb - 3), INK, 0)
    steps(b, cx, yb, 24, 1)
    window(b, x0 + 15, yb - 24, 9, 13, TIMBER, seed=4, r=32, i=.6)
    window(b, x1 - 15, yb - 24, 9, 13, TIMBER, seed=6, r=32, i=.6)
    lantern(b, cx - 15, yb - 28, 48, .85)
    lantern(b, cx + 15, yb - 28, 48, .85)
    # flags on the ridge
    for fx, d in ((x0 + 20, 1),):
        b.put(b.line([(fx, yr), (fx, yr - 20)], 1), C('8a93a0'), .9)
        f = b.poly([(fx + 1, yr - 20), (fx + 13, yr - 18), (fx + 9, yr - 15), (fx + 13, yr - 12), (fx + 1, yr - 12)])
        b.ink(f)
        b.put(f, C('3c67b8'), .7)
        b.shade(f & (b.Y > yr - 15), .7)
    sign(b, cx, ye + 10, 'EXPERIENCE', C('23394a'))
    return b, k, cx


def cottage():
    """ABOUT: small home with a garden."""
    b, k = house(54, 36, 34, 18, MOSS, wall=C('b5a48c'), seed=31, chim=34, top=26, rw=7)
    x0, x1, yb, ye = k['x0'], k['x1'], k['yb'], k['ye']
    b.put(b.rect(x0, yb - 6, x1, yb), bricks(b, STONE, 4, 7, 3), .25)
    frame_wall(b, k, TIMBER, braces=False)
    cx = x0 + 17
    door(b, cx, yb, 12, 20, C('3f5a4a'), C('8a7a6c'), 2)
    window(b, x0 + 38, yb - 18, 11, 11, OAK, arch=False, seed=8, r=36, i=.75)
    flowerbox(b, x0 + 29, x0 + 48, yb - 3, C('d9688c'), 7)
    lantern(b, x0 + 27, yb - 19, 40, .85)
    c2 = x0 + 27
    sign(b, c2, ye - 9, 'ABOUT', C('2c4034'))
    return b, k, c2


def post():
    """CONTACT: the post stall, with a raven waiting for a letter."""
    b, k = house(76, 50, 32, 18, PLUM, wall=C('a89a90'), seed=41, top=22, gable_win=True)
    x0, x1, yb, ye = k['x0'], k['x1'], k['yb'], k['ye']
    frame_wall(b, k, TIMBER, braces=False)
    # dark counter opening
    ox0, ox1 = x0 + 6, x1 - 6
    op = b.rect(ox0, yb - 28, ox1, yb - 11)
    b.ink(op)
    b.put(op, planks(b, C('4a3026'), 5, True, 4), 0)
    for yy in (yb - 21,):
        b.put(b.rect(ox0 + 2, yy, ox1 - 2, yy + 1), OAK * 1.1, .1)
    r = np.random.default_rng(3)
    for x in range(ox0 + 4, ox1 - 5, 5):          # pigeonholes with letters
        b.put(b.rect(x, yb - 21 - int(r.integers(3, 6)), x + 3, yb - 21), [C('d8c79c'), C('b58c5a'), C('93a5bd')][int(r.integers(0, 3))], .1)
    beam(b, ox0 - 3, yb - 12, ox1 + 3, yb - 8, OAK * 1.2)
    lo = b.rect(ox0 - 1, yb - 8, ox1 + 1, yb)
    b.put(lo, planks(b, OAK * .8, 6, True, 9), .2)
    for x in (ox0 + 6, ox0 + 15):                 # letters on the counter
        e = b.rect(x, yb - 16, x + 8, yb - 12)
        b.ink(e)
        b.put(e, C('e9dcb4'), .4)
        b.put(b.line([(x, yb - 16), (x + 4, yb - 14), (x + 7, yb - 16)], 1), C('a8875a'), .3)
    # striped awning
    ay0, ay1 = yb - 37, yb - 25
    aw = b.poly([(x0 + 4, ay0), (x1 - 4, ay0), (x1 + 4, ay1), (x0 - 4, ay1)])
    sc = ((b.X - x0 + 4) // 7) % 2 == 0
    low = np.zeros_like(aw)
    for i, x in enumerate(range(x0 - 4, x1 + 4, 7)):
        low |= b.rect(x, ay1, min(x + 7, x1 + 5), ay1 + 3) | b.rect(x + 1, ay1 + 3, min(x + 6, x1 + 4), ay1 + 4)
    b.ink(aw | low)
    lean = (b.X - (x0 + x1) / 2) * (1 + (b.Y - ay1) * .012)
    st = (np.floor((lean + 42) / 7) % 2 == 0)
    col = np.where(st[..., None], C('2f4a55'), C('a3957b'))
    b.put(aw, col * (1.1 - .25 * ((b.Y - ay0) / 12))[..., None], .5)
    b.put(low, col * .8, .25)
    b.shade(op & (b.Y < yb - 20), .7)
    lantern(b, x1 - 2, yb - 21, 50, 1.05)
    b.lights.append(((ox0 + ox1) // 2, yb - 17, 40, .7))
    crate(b, x0 - 9, yb + 1, 14, 11, 2)
    crate(b, x0 - 7, yb - 11, 10, 8, 4)
    # raven on the crates, waiting for a letter
    rx, ry = x0 - 3, yb - 19
    rv = b.ell(rx, ry - 4, 4.6, 3.2) | b.ell(rx + 4, ry - 8, 2.7, 2.5) | b.poly([(rx - 9, ry + 1), (rx - 2, ry - 6), (rx - 1, ry - 1)])
    b.put(dilate(rv) & ~rv, C('4d5870'), .5)
    b.put(rv, C('07080f'), .2)
    b.put(b.rect(rx + 7, ry - 8, rx + 10, ry - 7), C('e2b04a'), .8)
    b.dot(rx + 5, ry - 9, C('ffe08a'), .9, emi=C('ffe08a'))
    for q in (-1, 2):
        b.put(b.rect(rx + q, ry - 1, rx + q + 1, ry + 1), C('e2b04a'), .6)
    c2 = (x0 + x1) // 2
    sign(b, c2, ye - 2, 'CONTACT', C('2b2745'))
    return b, k, c2


def board():
    """CV: the notice board with one big sheet on it."""
    W, H = 64, 66
    b = Buf(W, H)
    yb = H - 4
    for x in (11, 49):
        beam(b, x, 18, x + 5, yb, TIMBER * 1.1, .4)
        b.ink(b.rect(x, 18, x + 5, yb))
    p = b.rect(13, 24, 52, yb - 10)
    b.ink(p)
    b.put(p, planks(b, OAK * .8, 6, False, 2), .2)
    sheet = b.rect(20, 25, 45, yb - 12) & ~(b.rect(20, yb - 14, 22, yb - 12) | b.rect(43, 25, 45, 26))
    b.ink(sheet)
    b.put(sheet, plaster(b, C('efe0b4'), 5), .55)
    b.shade(b.rect(43, 25, 45, yb - 12), .78)
    b.put(b.rect(23, 28, 29, 34), C('7a8aa4'), .4)          # little portrait
    b.put(b.rect(25, 29, 27, 31), C('efe0b4'), .4)
    for i, (xa, xb) in enumerate(((31, 42), (31, 39), (31, 41), (23, 42), (23, 40), (23, 42), (23, 36))):
        y = 28 + i * 2 if i < 3 else 31 + i * 2
        b.put(b.rect(xa, y, xb, y + 1), C('7a6244'), .4)
    b.put(b.ell(40, yb - 16, 2.6, 2.6), C('b03a3a'), .6)     # wax seal
    for x, y in ((21, 26), (43, 27)):
        b.dot(x, y, C('e2b04a'), .8)
    for x0, y0, x1, y1, c in ((14, 27, 19, 34, 'd8c79c'), (46, 30, 51, 38, 'b9a87c'), (14, 37, 19, 43, '93a5bd')):
        b.put(b.rect(x0, y0, x1, y1), C(c) * .8, .3)
    # small roof
    r = b.poly([(5, 21), (59, 21), (52, 8), (12, 8)])
    b.ink(r)
    b.put(r, shingles(b, BLUE * 1.05, 5, 21, 8, 0, 4, 7, 3), np.clip(.3 + (21 - b.Y) * .05, 0, 1))
    b.put(b.rect(12, 7, 53, 9), BLUE * .5 + C('7c8699') * .36, 1)
    b.put(b.rect(4, 20, 60, 23), TIMBER * 1.3, .5)
    b.shade(b.rect(4, 22, 60, 23), .5)
    lantern(b, 58, 26, 44, .95, hook=4)
    sign(b, 32, 7, 'CV', C('2a3350'))
    return b, dict(yb=yb), 32


# props -------------------------------------------------------------------------
def lamppost(h=46, r=64, i=1.15):
    b = Buf(22, h + 8)
    yb = h + 4
    iron = C('3d4358')
    for m in (b.rect(10, 10, 12, yb), b.rect(8, yb - 4, 14, yb), b.rect(9, yb - 7, 13, yb - 4), b.rect(9, 20, 13, 21)):
        b.ink(m)
    for m in (b.rect(10, 10, 12, yb), b.rect(8, yb - 4, 14, yb), b.rect(9, yb - 7, 13, yb - 4), b.rect(9, 20, 13, 21)):
        b.put(m, iron, .6)
    b.put(b.rect(10, 12, 11, yb), iron * 1.5, .7)
    g = b.poly([(7, 7), (14, 7), (13, 16), (8, 16)])
    b.ink(g)
    glow_glass(b, g, 4, 17, 3)
    b.put(b.rect(10, 9, 12, 14), INK * 0, 0, 0, emi=C('fffbe0'))
    for m in (b.rect(5, 5, 17, 7), b.rect(8, 3, 14, 5), b.rect(10, 1, 12, 3), b.rect(8, 16, 14, 18)):
        b.put(m, iron * 1.15, .9)
    b.lights.append((11, 11, r, i))
    b.fx.append(('lamp', 11, 11))
    return b, yb


def bush(w, h, seed=0, tones=LEAF, moon=.55):
    b = Buf(w + 6, h + 6)
    r = np.random.default_rng(seed)
    bl = []
    for i in range(6):
        t = (i + .5) / 6
        bl.append((3 + w * t, 3 + h * (.55 - .22 * np.sin(t * 3.14)) + r.uniform(-1, 1), w * .2 + r.uniform(0, 2), h * .36))
    for i in range(4):
        t = (i + .5) / 4
        bl.append((3 + w * t, 3 + h * .76, w * .2, h * .28))
    foliage(b, bl, tones, seed, moon)
    b.a &= b.Y < h + 2
    return b, h + 2


def tree(w, h, seed=0, tones=LEAF, trunk=True, moon=.6):
    b = Buf(w + 8, h + 6)
    r = np.random.default_rng(seed)
    cx = (w + 8) / 2
    if trunk:
        t = b.poly([(cx - 3, h * .5), (cx + 3, h * .5), (cx + 5, h + 2), (cx - 5, h + 2)])
        b.ink(t)
        b.put(t, planks(b, C('4b382f'), 3, True, seed), .25)
    for p, q in (((cx, h * .62), (cx - w * .26, h * .42)), ((cx, h * .66), (cx + w * .28, h * .46))):
        if trunk:
            b.put(b.line([p, q], 2), C('4b382f'), .2)
    bl = []
    for ring, n, rad, size in ((0, 8, .36, .17), (1, 6, .2, .2), (2, 3, .07, .2)):
        for i in range(n):
            an = (i + r.random() * .6) / n * 6.283
            bl.append((cx + np.cos(an) * w * rad * r.uniform(.8, 1.15), h * (.36 - ring * .03) + np.sin(an) * h * rad * .62,
                       w * size * r.uniform(.8, 1.2), h * size * .72 * r.uniform(.8, 1.15)))
    bl.sort(key=lambda q: q[1] + q[3])
    foliage(b, bl, tones, seed, moon)
    return b, h + 2


def pine(w, h, seed=0, col=C('1b3f3f'), moon=.5):
    b = Buf(w + 4, h + 3)
    cx = (w + 4) / 2
    r = np.random.default_rng(seed)
    n = max(4, h // 7)
    m = np.zeros((b.h, b.w), bool)
    for i in range(n):
        y0 = 1 + i * (h - 4) / n
        y1 = y0 + h / n * 1.7
        ww = (w / 2) * ((i + 1) / n) ** .85
        m |= b.poly([(cx, y0), (cx + ww + r.uniform(-1, 1), y1), (cx - ww + r.uniform(-1, 1), y1)]) & (b.Y < h)
    jag = hash2(b.X, b.Y, seed) > .25
    m &= jag | shift(m, 0, 1)
    b.put(m, col, .1)
    lit = m & ((b.X - cx) * 1.2 + (hash2(b.X // 2, b.Y // 2, seed) - .5) * w * .8 > w * .08)
    b.put(lit, col * 1.5, moon)
    b.put(m & ~shift(m, -1, 1), col * 2.0, moon)
    b.put(b.rect(int(cx) - 1, h - 2, int(cx) + 1, h + 1), C('33261f'), .1)
    return b, h
