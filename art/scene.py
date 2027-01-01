"""Sky, moon, castle, ground and water, plus the two village layouts."""
from gothic import *

SKY = [C('05060c'), C('080a13'), C('0c0f1b'), C('111525'), C('181d30'), C('212840'), C('2d364f'), C('3d475f')]
MOON = [C('f1ead0'), C('e0d7b6'), C('bdb597'), C('8f8b7b')]
MIST = C('56617a')


def sky(W, H, horizon, mx, my, mr, seed=3):
    """Opaque layer: night gradient, halo, stars, moon."""
    Y, X = np.mgrid[0:H, 0:W]
    by = bayer(H, W)
    t = np.clip(Y / horizon, 0, 1) ** 1.25 * 6.0
    d = np.hypot(X - mx, Y - my)
    t = t + 2.3 * np.clip(1 - d / (mr * 4.4), 0, 1) ** 1.7
    streak = noise(W, H, 46, 7, seed)
    t = t + (streak - .5) * 1.5 * np.clip(Y / horizon, .15, 1)
    k = np.clip(np.floor(t + by * .8), 0, len(SKY) - 1).astype(int)
    rgb = np.array(SKY)[k]
    r = np.random.default_rng(seed)
    stars = []
    for _ in range(int(W * H / 900)):
        x, y = int(r.integers(1, W - 1)), int(r.integers(1, max(2, int(horizon * .8))))
        if d[y, x] < mr * 1.9 or r.random() < y / horizon * .8:
            continue
        c = [C('3c455c'), C('66718a'), C('c9c8b8')][int(r.choice(3, p=[.55, .3, .15]))]
        rgb[y, x] = c
        if r.random() < .05:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                rgb[y + dy, x + dx] = C('333c54')
            rgb[y, x] = C('e0d7b6')
            stars.append((x, y))
    m = d <= mr
    cr = noise(W, H, 9, 8, seed + 4) * .7 + noise(W, H, 4, 4, seed + 5) * .3
    edge = (X - mx) * .55 + (Y - my) * .8
    q = np.zeros((H, W), int)
    q[cr > .60] = 1
    q[cr > .71] = 2
    q = np.clip(q + (edge > mr * .62 + by * 5) + (edge > mr * .86 + by * 4), 0, 3)
    rgb[m] = np.array(MOON)[q][m]
    ring = (d > mr) & (d <= mr + 1.3)
    rgb[ring] = C('7f7f76')
    return rgb, stars


def cloud(w, h, seed, tones=('0b0e19', '151a2a', '232b40', '4a546b')):
    """Thin night cloud, pale on the edge that faces the moon."""
    b = Buf(w, h)
    n = noise(w, h, 26, 4, seed) * .6 + noise(w, h, 9, 2.5, seed + 1) * .4
    fall = np.sin(np.clip(b.X / w, 0, 1) * np.pi) ** .6 * np.sin(np.clip(b.Y / h, 0, 1) * np.pi) ** .8
    v = n * fall
    m = v > .30
    t = [C(x) for x in tones]
    k = np.digitize(v, [.36, .46])
    col = np.array(t[:3])[2 - k]
    col[m & ~shift(m, 0, 1)] = t[3]
    return to_img(col, m)


def ridge(W, base, amp, seed, rough=.55):
    """1-D skyline by midpoint displacement."""
    r = np.random.default_rng(seed)
    n = 1
    while n < W:
        n *= 2
    h = np.zeros(n + 1)
    step, a = min(n, 128), 1.0          # a new peak roughly every 128 pixels
    h[::step] = r.uniform(-.55, .55, n // step + 1)
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            h[i] = (h[i - half] + h[i + half]) / 2 + r.uniform(-a, a) * .5
        step, a = half, a * rough
    return base - h[:W] * amp


def mountains(b, line, col, lit, foot, mist=.8, seed=0, moon_x=None):
    top = np.broadcast_to(line, (b.h, b.w))
    m = (b.Y >= top) & (b.Y < foot)
    slope = np.gradient(np.convolve(line, np.ones(5) / 5, 'same'))
    dep = b.Y - top
    side = np.where(b.X < (moon_x or b.w / 2), 1, -1)
    # a slope keeps facing the same way along the diagonal below its ridge
    src = np.clip(b.X - side * (dep * .62).astype(int), 0, b.w - 1).astype(int)
    fac = np.take(slope, src) * side
    rib = noise(b.w, b.h, 7, 5, seed)
    l = (fac > .10) & (dep < 9 + 30 * rib) & (rib + bayer(b.h, b.w) * .12 > .34)
    c = np.where(l[..., None], lit, col)
    c = np.where(((dep < 1) & (fac > 0))[..., None], lit * 1.25, c)
    f = np.clip((b.Y - foot + 46) / 46, 0, 1) * mist
    by = bayer(b.h, b.w)
    f = np.floor(f * 6 + by) / 6
    c = c * (1 - f[..., None]) + MIST * .62 * f[..., None]
    b.put(m, c * 0, 0, 0, emi=np.clip(c, 0, 1))


def cobbles(W, H, cx, y0, y1, size=12.0, seed=5, flat=0):
    """Irregular paving in perspective: jittered cells, dark joints."""
    Y, X = np.mgrid[0:H, 0:W].astype(float)
    s = flat or .50 + .62 * np.clip((Y - y0) / (y1 - y0), 0, 1.5)
    col = .50 + .62 * np.clip((np.arange(H) - y0) / (y1 - y0), 0, 1.5) if not flat else np.full(H, flat)
    v = np.cumsum(1 / (size * .52 * col))
    v = np.broadcast_to(v[:, None], (H, W))
    u = (X - cx) / (size * s)
    iu, iv = np.floor(u).astype(int), np.floor(v).astype(int)
    f1 = np.full((H, W), 9.)
    f2 = np.full((H, W), 9.)
    cid = np.zeros((H, W))
    for dv in (-1, 0, 1):
        for du in (-2, -1, 0, 1, 2):
            a, c = iu + du, iv + dv
            px = a + .5 + (hash2(a, c, seed) - .5) * .7 + (c % 2) * .5
            py = c + .5 + (hash2(a, c, seed + 1) - .5) * .5
            d = np.hypot(u - px, v - py)
            near = d < f1
            f2 = np.where(near, f1, np.minimum(f2, d))
            cid = np.where(near, hash2(a, c, seed + 2), cid)
            f1 = np.where(near, d, f1)
    joint = (f2 - f1) < .17 / np.clip(s, .6, 2)
    tone = .68 + .5 * cid
    top = ~joint & shift(joint, 0, 1)
    bot = ~joint & shift(joint, 0, -1)
    tone = np.where(top, tone * 1.28, tone)
    tone = np.where(bot, tone * .78, tone)
    tone = np.where(joint, .30, tone)
    tone = np.where(hash2(X, Y, seed + 3) > .95, tone * .82, tone)
    base = np.where((cid > .66)[..., None], C('4c5465'), np.where((cid < .22)[..., None], C('3f4356'), C('444c5d')))
    return base * tone[..., None], joint


def grass(W, H, seed=8):
    n = noise(W, H, 14, 6, seed) * .55 + noise(W, H, 4, 3, seed + 1) * .45
    Y, X = np.mgrid[0:H, 0:W]
    k = np.digitize(n + (hash2(X, Y, seed) - .5) * .2, [.40, .54, .68])
    t = np.array([C('0d1118'), C('131923'), C('1b232e'), C('28323e')])
    c = t[k]
    blade = (hash2(X, Y // 2, seed + 4) > .93)
    return np.where(blade[..., None], c * 1.45, c)


def water(rgb, yq, W, H, mx, wid, top, seed=2):
    """Mirror everything above the quay, darken it, lay the moon on top."""
    by = bayer(H, W)
    out = rgb.copy()
    r = np.random.default_rng(seed)
    for y in range(yq, H):
        d = y - yq
        src = top - int(d * 2.1)          # start above the paving: roofs, windows, lamps
        src = max(0, src)
        off = int(round(np.sin(d * 1.1) * (1 + d * .05) + r.uniform(-1, 1)))
        row = np.roll(rgb[src], off, 0)
        out[y] = row * np.array([.42, .42, .48]) + C('080b15') * .7
        band = hash2(np.arange(W) // 9 + d * 3, np.full(W, y), 4)
        out[y][band > .87] *= 1.5
        out[y][band < .16] *= .68
    Y, X = np.mgrid[0:H, 0:W]
    d = Y - yq
    w = wid * (.55 + d / 46)
    dash = hash2((X + d * 7) // 5, Y, 9) + (1 - np.abs(X - mx) / np.maximum(w, 1)) * .55
    m = (d > 1) & (np.abs(X - mx) < w) & (dash > .98) & (Y % 2 == 0)
    out[m] = np.where((dash > 1.25)[..., None], C('bdb597'), C('56617a'))[m]
    return out


def quay(b, y, depth=10):
    m = b.rect(0, y, b.w, y + depth)
    b.put(m, bricks(b, C('464d5c'), 5, 12, 77), .2)
    lip = b.rect(0, y - 3, b.w, y + 1)
    b.put(lip, bricks(b, C('596173'), 4, 15, 78), .35)
    b.put(b.rect(0, y - 4, b.w, y - 3), C('6b7488'), .5)
    b.put(b.rect(0, y + 1, b.w, y + 2), INK, 0)
    b.put(b.rect(0, y + depth - 2, b.w, y + depth) & (hash2(b.X // 3, b.Y, 3) > .3), C('10161d'), .1)


def tiny_house(seed, w=17, flip=False):
    """Far houses on the slope: a roof, a wall, one lit window."""
    b = Buf(w + 8, 24)
    roof = [BLUE, WINE, TEAL][seed % 3] * .9
    x0, yb, ye = 2, 21, 13
    m = b.rect(x0 + 1, ye, x0 + w - 3, yb)
    b.ink(m)
    b.put(m, WALL * .62, .25)
    b.put(b.rect(x0 + w - 3, ye, x0 + w + 2, yb - 1), WALL * .4, .1)
    r = b.poly([(x0 - 1, ye), (x0 + w - 2, ye), (x0 + w + 1, ye - 8), (x0 + 3, ye - 8)])
    b.ink(r)
    b.put(r, shingles(b, roof, x0, ye, ye - 8, 4, 3, 5, seed), .55)
    b.put(b.rect(x0 + 3, ye - 9, x0 + w + 1, ye - 8), C('5c6578'), .6)
    for wx in (x0 + 4, x0 + w - 8):
        q = b.rect(wx, ye + 3, wx + 2, ye + 6)
        b.put(dilate(q), INK, 0)
        b.put(q, INK, 0, 0, emi=C('ffb84a'))
    b.lights.append((x0 + w // 2, yb - 3, 16, .4))
    return (b.flip() if flip else b), yb
