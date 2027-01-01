"""The darker half of the village: ruined castle, dead trees, misty forest."""
from buildings import *

BARK = C('1b1d2a')
RIM = C('4d5870')


def bayer(h, w):
    return np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]


def _branches(d, r, x, y, ang, length, width, depth, spread=.62):
    """One crooked limb that keeps splitting until it is a twig."""
    steps = max(2, int(length / 5))
    for i in range(steps):
        ang += r.uniform(-.34, .34)
        nx, ny = x + np.cos(ang) * length / steps, y + np.sin(ang) * length / steps
        d.line([(x, y), (nx, ny)], fill=1, width=max(1, int(round(width * (1 - .45 * i / steps)))))
        if depth > 0 and i > 0 and r.random() < .5:
            _branches(d, r, nx, ny, ang + r.choice([-1, 1]) * r.uniform(.5, 1.0), length * r.uniform(.35, .55), width * .45, depth - 1, spread)
        x, y = nx, ny
    if depth > 0:
        for s in (-1, 1):
            _branches(d, r, x, y, ang + s * r.uniform(.25, spread), length * r.uniform(.55, .78), width * .6, depth - 1, spread)


def dead_tree(w, h, seed=0, side=1, col=BARK, rim=RIM, depth=4, lean=0.0, moon=.55):
    """Bare black tree with one moonlit edge. side: 1 when the moon is to the right."""
    b = Buf(w, h + 3)
    im = Image.new('1', (w, h + 3))
    d = ImageDraw.Draw(im)
    r = np.random.default_rng(seed)
    cx = w / 2 - lean * h * .3
    tw = max(2, h * .075)
    fork = h * r.uniform(.50, .60)
    d.polygon([(cx - tw * 1.5, h + 2), (cx - tw * .6, h * .86), (cx - tw * .45 + lean * h * .2, fork), (cx + tw * .45 + lean * h * .2, fork), (cx + tw * .6, h * .86), (cx + tw * 1.5, h + 2)], fill=1)
    for s in (-1, 1):
        d.line([(cx + s * tw * .4, h * .93), (cx + s * tw * 2.3, h + 2)], fill=1, width=max(1, int(tw * .4)))
    fx = cx + lean * h * .2
    for a in (-1.57 + lean, -2.25, -.9):
        _branches(d, r, fx, fork + r.uniform(0, h * .07), a + r.uniform(-.15, .15), h * .24, tw * .75, depth)
    m = np.array(im)
    m[h + 2:] = False
    t = hash2(b.X, b.Y // 4, seed)
    b.put(m, col * (.75 + .5 * t)[..., None], .12)
    edge_ = m & ~shift(m, -side, 0) & (hash2(b.X // 2, b.Y // 3, seed + 1) > .22)
    b.put(edge_, rim, moon)
    return b, h + 2


def canopy(w, h, seed=0):
    """Heavy black crown with leaves that only just catch the light."""
    b, yb = tree(w, h, seed, LEAF, True, .42)
    return b, yb


def forest(b, base, seed, rows, x0=0, x1=None, moon_x=None):
    """Rows of bare trunks fading into mist, palest at the back.

    rows: (rise, min height, max height, gap, colour, lit colour, share of pines)
    """
    r = np.random.default_rng(seed)
    x1 = b.w if x1 is None else x1
    for dy, lo, hi, gap, col, lit, pines in rows:
        x = x0 - 10
        while x < x1 + 10:
            h = int(r.integers(lo, hi))
            side = 1 if x < (moon_x or b.w / 2) else -1
            if r.random() < pines:
                p, yb = pine(max(9, int(h * .36)), h, int(r.integers(0, 9999)), C(col), .3)
                m = p.a
                flat = np.where((p.moon > .2)[..., None], C(lit), C(col))
            else:
                p, yb = dead_tree(int(h * .95), h, int(r.integers(0, 9999)), side, depth=3)
                m = p.a
                flat = np.where((p.moon > .3)[..., None], C(lit), C(col))
            p.emi[m] = flat[m]
            p.alb[:] = 0
            p.moon[:] = 0
            b.blit(p, x - p.w // 2, base + dy - yb + int(r.integers(-2, 4)), base)
            x += int(gap * r.uniform(.6, 1.5))
        # ground mist swallows the feet of every row
        my = base + dy
        f = np.clip((b.Y - my + lo * .8) / (lo * .8), 0, 1) * .8
        m = b.a & (b.Y <= my + 6) & (b.Y > my - lo * .8) & (b.X >= x0) & (b.X < x1) & (f > bayer(b.h, b.w) * .9 + .1)
        b.emi[m] = b.emi[m] * .5 + C(lit) * .42
        b.alb[m] *= .5


def branch_corner(w, h, seed, flip=False):
    """Black boughs reaching in from a top corner of the screen."""
    im = Image.new('1', (w, h))
    d = ImageDraw.Draw(im)
    r = np.random.default_rng(seed)
    for (x, y, a, l, wd) in ((-4, h * .16, .30, w * .46, 7), (-4, h * .02, .12, w * .5, 5), (-4, h * .44, .05, w * .24, 5), (w * .2, -4, .7, h * .5, 4)):
        _branches(d, r, x, y, a, l, wd, 2, .7)
    m = np.array(im)
    col = np.where((hash2(*np.mgrid[0:h, 0:w][::-1], seed) > .8)[..., None], C('0b0d17'), C('05060c'))
    under = m & ~shift(m, 0, -1) & (hash2(*np.mgrid[0:h, 0:w][::-1], seed + 3) > .8)
    col[under] = C('1a2030')
    im = to_img(col, m)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def brush_corner(w, h, seed, flip=False):
    """Dark undergrowth in front of the water."""
    b = Buf(w, h)
    r = np.random.default_rng(seed)
    blobs = []
    for i in range(16):
        t = r.random() ** 1.5
        top = h * (.28 + .62 * t)
        blobs.append((t * w * .92, top + r.uniform(0, h * .3), r.uniform(7, 13), r.uniform(4, 8)))
    blobs.sort(key=lambda q: q[1])
    foliage(b, blobs, [C('04050a'), C('090b14'), C('121725'), C('1e263a')], seed, .5)
    first = np.where(b.a.any(0), b.a.argmax(0), h)
    below = b.Y > first
    fill = below & ~b.a
    b.put(fill, C('04050a'), 0)
    for _ in range(int(w * .5)):                       # reeds
        x = int(r.random() ** 1.4 * w)
        y = int(first[min(x, w - 1)])
        if y >= h:
            continue
        l = int(r.integers(5, 13))
        b.put(b.line([(x, y + 3), (x + r.integers(-3, 4), y - l)], 1), C('0a0d16'), .1)
    rgb = b.alb * (AMBIENT * 1.6 + b.moon[..., None] * MOONLIGHT)
    im = to_img(np.where((rgb.sum(2) < .03)[..., None], C('04050a'), rgb), b.a)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def castle(mside=1):
    """Ruined keep: needle spires, broken towers, thorns on every edge."""
    W, H = 150, 112
    b = Buf(W, H)
    yb = H - 2
    st = C('5c6473')
    red = C('e0531c')
    by = bayer(H, W)

    def face(m, x0, w, top, back, seed):
        t = (b.X - x0) / max(1, w - 1)
        t = t if mside > 0 else 1 - t
        k = np.digitize(t + (by - .5) * .2, [.34, .70, .90])
        tone = np.array([.30, .46, .72, 1.25])[k] * (.62 if back else 1)
        b.put(m, bricks(b, st, 4, 6, seed, .5, .45) * tone[..., None], np.array([.08, .16, .34, .85])[k] * (.6 if back else 1))

    def spike(x, y, h, col=st):
        b.put(b.line([(x, y - h), (x, y)], 1), col, .8)

    def slit(x, y, h=6, lit=True):
        m = b.rect(x, y + 1, x + 2, y + h)
        b.put(dilate(m), INK, 0)
        b.put(m, INK, 0, 0, emi=red * .95 if lit else C('05060c'))
        if lit:
            b.put(b.rect(x, y + h - 2, x + 2, y + h), INK, 0, 0, emi=C('ffb052'))
            b.fx.append(('cwin', x, y + 3))

    def spire(cx, w, top, cone, back=False, base=yb, flag=False):
        """Round tower under a concave, needle-sharp roof."""
        x0 = cx - w // 2
        body = b.rect(x0, top, x0 + w, base)
        b.ink(body)
        face(body, x0, w, top, back, cx)
        col = b.rect(x0 - 2, top - 1, x0 + w + 2, top + 3) | b.rect(x0 - 1, top + 3, x0 + w + 1, top + 4)
        b.ink(col)
        face(col, x0 - 2, w + 4, top, back, cx + 5)
        b.shade(b.rect(x0 - 1, top + 4, x0 + w + 1, top + 6), .5)
        q = np.clip((top - 1 - b.Y) / cone, 0, 1)
        half = (w / 2 + 3) * (1 - q) ** 1.75
        c = (np.abs(b.X - cx) <= half) & (b.Y <= top - 1) & (b.Y >= top - 1 - cone)
        b.ink(c)
        rt = (b.X - cx) / np.maximum(half, .6) * mside
        sh_ = shingles(b, C('2b3149'), x0, top, top - cone, 0, 3, 4, cx)
        b.put(c, sh_ * np.where(rt > .45, 1.5, np.where(rt > -.2, .85, .5))[..., None] * (.7 if back else 1), np.where(rt > .45, .9, .15))
        spike(cx, top - cone, 7)
        for s in (-1, 1):                               # thorns on the collar
            spike(cx + s * (w // 2 + 2), top - 1, 4, st * .9)

    def broken(cx, w, top, seed, back=False, slope=1):
        """Tower with its head torn off."""
        x0 = cx - w // 2
        jag = np.cumsum(hash2(np.arange(W), np.zeros(W), seed) - .5) * 3
        edge_ = top + slope * (np.arange(W) - cx) * .9 + jag - jag[min(W - 1, cx)]
        edge_ = np.round(edge_ / 2) * 2
        m = (b.X >= x0) & (b.X < x0 + w) & (b.Y >= np.broadcast_to(edge_, (H, W))) & (b.Y < yb)
        b.ink(m)
        face(m, x0, w, top, back, seed)
        b.put(m & ~shift(m, 0, 1), st * 1.1, .8)
        return m

    # the far side, already falling down
    broken(33, 12, 66, 5, True, -1)
    spire(45, 9, 52, 27, True)
    broken(121, 13, 58, 9, True, 1)
    spire(108, 11, 56, 32, True)
    # flying buttresses lean on the keep
    for p, q in (((40, 84), (63, 58)), ((114, 86), (92, 60)), ((46, 92), (63, 74)), ((108, 94), (92, 76))):
        l = b.line([p, q], 3)
        b.ink(l)
        b.put(l, st * .5, .3)
    # the keep, with a torn crown
    k = b.rect(62, 42, 93, yb)
    for x, h in ((62, 7), (66, 3), (70, 8), (75, 4), (82, 5), (87, 3), (91, 8)):
        k |= b.poly([(x - 1, 43), (x + 2, 43), (x + 1, 42 - h), (x, 42 - h)])
    b.ink(k)
    face(k, 62, 31, 42, False, 77)
    b.shade(b.rect(62, 62, 93, 63), .5)
    spire(64, 7, 46, 27)
    spire(91, 7, 48, 25)
    spire(78, 11, 33, 25)
    # tall lancet, the one big light in the ruin
    lan = (b.rect(75, 58, 81, 76) | b.poly([(75, 58), (78, 51), (80, 58)]))
    b.ink(dilate(lan))
    b.put(dilate(lan), st * .9, .5)
    g = np.clip((b.Y - 50) / 26, 0, 1)
    gk = np.clip((g * 3 + by * .9), 0, 3).astype(int)
    b.put(lan, INK, 0, 0, emi=np.array([C('4a1510'), C('8c2a14'), C('d8561f'), C('ffae4e')])[gk])
    b.put(lan & ((b.X == 78) | (b.Y == 64) | (b.Y == 70)), INK, 0)
    b.fx.append(('cwin', 78, 66))
    slit(77, 38, 6)
    slit(66, 66, 6, False)
    slit(87, 66, 6)
    slit(90, 53, 5)
    # front towers
    spire(53, 13, 66, 32)
    slit(52, 73)
    spire(101, 13, 62, 27)
    slit(100, 70)
    slit(103, 84, 5, False)
    # wall with broken teeth, pointed gate
    top = 86 + (hash2(np.arange(W) // 5, np.zeros(W), 3) * 5).astype(int)
    w = (b.X >= 20) & (b.X < 134) & (b.Y >= np.broadcast_to(top, (H, W))) & (b.Y < yb)
    for x in range(21, 133, 7):
        if hash2(x, 1, 8) > .3:
            w |= b.poly([(x, 88), (x + 3, 88), (x + 2, 80), (x + 1, 80)])
    b.ink(w)
    b.put(w, bricks(b, st * .55, 4, 8, 5, .5, .45), .22)
    b.put(w & ~shift(w, 0, 1), st * .9, .6)
    spire(22, 11, 80, 23)
    spire(132, 11, 78, 28)
    slit(131, 85, 5)
    broken(120, 9, 82, 14, False, -1)
    gt = 77
    for cx in (gt - 11, gt + 11):
        tw = b.rect(cx - 4, 80, cx + 4, yb)
        b.ink(tw)
        face(tw, cx - 4, 8, 80, False, cx)
        for x in (cx - 4, cx, cx + 3):
            b.put(b.poly([(x - 1, 80), (x + 1, 80), (x, 73)]), st, .7)
    gate = b.rect(gt - 6, yb - 12, gt + 6, yb) | b.poly([(gt - 6, yb - 12), (gt, yb - 23), (gt + 5, yb - 12)])
    b.ink(dilate(gate))
    b.put(dilate(gate) & (b.Y < yb), st, .6)
    gg = np.clip((b.Y - yb + 22) / 22, 0, 1)
    gk = np.clip(gg * 3 + by * .9, 0, 3).astype(int)
    b.put(gate, INK, 0, 0, emi=np.array([C('0a0608'), C('3a1210'), C('7c2714'), C('c24f1e')])[gk])
    b.put(gate & ((b.X % 3 == 2) & (b.Y < yb - 4 + (b.X % 2) * 2) | (b.Y % 5 == 0) & (b.Y < yb - 5)), INK, 0)
    b.lights.append((gt, yb - 6, 30, .8))
    return b, yb, gt


def crag(b, pts, seed=0, mx=1):
    """Black rock under the castle, split into upright blades."""
    m = b.poly(pts)
    jag = (hash2(b.X // 2, np.zeros_like(b.X), seed) * 5).astype(int)
    for s in range(1, 6):
        m &= ~((~shift(m, 0, 1)) & (jag >= s))
    b.ink(m)
    col = C('4a5262')
    blade = noise(b.w, b.h, 5, 22, seed) * .7 + noise(b.w, b.h, 2.2, 8, seed + 1) * .3
    lit = blade - shift(blade, -mx, 0) * 1.0
    k = np.digitize(blade * .8 + lit * 2.2 + (hash2(b.X, b.Y, seed) - .5) * .12, [.34, .46, .58])
    tones = np.array([col * .22, col * .42, col * .7, col * 1.1])
    b.put(m, tones[k], np.array([.05, .12, .3, .65])[k])
    b.put(m & (hash2(b.X // 3, b.Y // 2, seed + 4) > .93) & (blade < .5), C('141a20'), .2)
    return m

