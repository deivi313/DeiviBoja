"""Small pixel-art engine: paint surfaces (albedo), then light them once.

Every drawing call writes flat material colours plus how much moonlight the
surface catches. `Buf.render` adds the night ambience, the moon and the warm
lamps in hard dithered bands, which is what gives the picture one consistent
light instead of a pile of separate sprites.
"""
import numpy as np
from PIL import Image, ImageDraw

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def C(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255.0


INK = C('04050a')
AMBIENT = np.array([0.150, 0.168, 0.240])
MOONLIGHT = np.array([0.40, 0.45, 0.56])
LAMP = np.array([0.98, 0.46, 0.15])


def hash2(a, b, seed=0):
    a = np.asarray(a).astype(np.int64)
    b = np.asarray(b).astype(np.int64)
    n = (a * 374761393 + b * 668265263 + seed * 982451653) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65536.0


def noise(w, h, sx, sy, seed=0):
    """Smooth value noise, 0..1, feature size sx by sy pixels."""
    r = np.random.default_rng(seed)
    g = r.random((int(h / sy) + 4, int(w / sx) + 4)).astype(np.float32)
    im = Image.fromarray(g, mode='F').resize((int(g.shape[1] * sx), int(g.shape[0] * sy)), Image.BICUBIC)
    return np.clip(np.asarray(im)[:h, :w], 0, 1)


def dilate(m, diag=False):
    o = m.copy()
    o[1:] |= m[:-1]
    o[:-1] |= m[1:]
    o[:, 1:] |= m[:, :-1]
    o[:, :-1] |= m[:, 1:]
    if diag:
        o[1:, 1:] |= m[:-1, :-1]
        o[:-1, :-1] |= m[1:, 1:]
        o[1:, :-1] |= m[:-1, 1:]
        o[:-1, 1:] |= m[1:, :-1]
    return o


def shift(m, dx, dy):
    o = np.zeros_like(m)
    h, w = m.shape[:2]
    o[max(0, dy):min(h, h + dy), max(0, dx):min(w, w + dx)] = \
        m[max(0, -dy):min(h, h - dy), max(0, -dx):min(w, w - dx)]
    return o


class Buf:
    def __init__(s, w, h):
        s.w, s.h = w, h
        s.alb = np.zeros((h, w, 3))
        s.emi = np.zeros((h, w, 3))
        s.a = np.zeros((h, w), bool)
        s.moon = np.zeros((h, w))
        s.warm = np.ones((h, w))
        s.z = np.zeros((h, w))
        s.id = np.zeros((h, w), int)
        s.Y, s.X = np.mgrid[0:h, 0:w]
        s.lights = []   # x, y, radius, intensity
        s.fx = []       # kind, x, y for the runtime (flames, smoke)

    # masks ---------------------------------------------------------------
    def poly(s, pts):
        im = Image.new('1', (s.w, s.h))
        ImageDraw.Draw(im).polygon([(round(x), round(y)) for x, y in pts], fill=1)
        return np.array(im)

    def rect(s, x0, y0, x1, y1):
        m = np.zeros((s.h, s.w), bool)
        m[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = True
        return m

    def ell(s, cx, cy, rx, ry):
        return ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2 <= 1

    def line(s, pts, w=1):
        im = Image.new('1', (s.w, s.h))
        ImageDraw.Draw(im).line([(round(x), round(y)) for x, y in pts], fill=1, width=w)
        return np.array(im)

    # paint ---------------------------------------------------------------
    def put(s, m, col, moon=0.3, warm=1.0, emi=None):
        col = np.asarray(col)
        s.alb[m] = col[m] if col.ndim == 3 else col
        s.emi[m] = 0 if emi is None else (emi[m] if np.ndim(emi) == 3 else emi)
        s.moon[m] = moon[m] if np.ndim(moon) == 2 else moon
        s.warm[m] = warm
        s.a |= m

    def ink(s, m, diag=False):
        """Dark one-pixel outline around a mask, drawn before the mask."""
        s.put(dilate(m, diag) & ~m, INK, 0, .2)

    def shade(s, m, f):
        s.alb[m] *= f

    def dot(s, x, y, col, moon=.3, emi=None):
        if 0 <= x < s.w and 0 <= y < s.h:
            m = np.zeros((s.h, s.w), bool)
            m[int(y), int(x)] = True
            s.put(m, col, moon, emi=emi)

    def flip(s):
        for k in ('alb', 'emi', 'a', 'moon', 'warm', 'z', 'id', ):
            setattr(s, k, getattr(s, k)[:, ::-1].copy())
        s.lights = [(s.w - 1 - x, y, r, i) for x, y, r, i in s.lights]
        s.fx = [(k, s.w - 1 - x, y) for k, x, y in s.fx]
        return s

    def blit(s, o, x, y, z=None, id=0):
        """Place buffer `o` with its top-left corner at x, y."""
        x, y = int(x), int(y)
        sx0, sy0 = max(0, -x), max(0, -y)
        sx1, sy1 = min(o.w, s.w - x), min(o.h, s.h - y)
        if sx1 <= sx0 or sy1 <= sy0:
            return
        src = (slice(sy0, sy1), slice(sx0, sx1))
        dst = (slice(y + sy0, y + sy1), slice(x + sx0, x + sx1))
        m = o.a[src]
        for k in ('alb', 'emi', 'moon', 'warm'):
            getattr(s, k)[dst][m] = getattr(o, k)[src][m]
        s.a[dst] |= m
        s.z[dst][m] = z if z is not None else 0
        s.id[dst][m] = id
        base = z if z is not None else 0
        s.lights += [(lx + x, ly + y, r, i, base) for lx, ly, r, i, *_ in o.lights]
        s.fx += [(k, fx + x, fy + y) for k, fx, fy in o.fx]

    # light ---------------------------------------------------------------
    def render(s, ambient=AMBIENT, moon=MOONLIGHT, lamp=LAMP, ground=None, bands=7):
        L = np.zeros((s.h, s.w))
        g = ground if ground is not None else np.zeros((s.h, s.w), bool)
        for x, y, r, i, *z in s.lights:
            z = z[0] if z else y
            x0, x1 = max(0, int(x - r * 1.3)), min(s.w, int(x + r * 1.3) + 1)
            y0, y1 = max(0, int(y - r * 1.3)), min(s.h, int(max(y, z) + r * 1.3) + 1)
            if x1 <= x0 or y1 <= y0:
                continue
            sl = (slice(y0, y1), slice(x0, x1))
            X, Y, G, Z = s.X[sl], s.Y[sl], g[sl], s.z[sl]
            dw = np.hypot(X - x, Y - y) / r                       # on walls
            dg = np.hypot((X - x) / 1.25, (Y - (z + 2)) * 1.9) / r  # pooled on the ground
            d = np.where(G, dg, dw)
            dz = np.where(G, 0, Z - z)
            k = np.exp(-(dz / np.where(dz > 0, 13, 24)) ** 2)
            L[sl] += i * np.clip(1 - d, 0, 1) ** 1.35 * k
        L = np.clip(L, 0, 1.45) * s.warm
        by = np.tile(BAYER, (s.h // 4 + 1, s.w // 4 + 1))[:s.h, :s.w]
        L = np.floor(L * bands + .25 + by * .55) / bands
        M = np.floor(s.moon * 6 + .3 + by * .4) / 6
        rgb = s.alb * (ambient + M[..., None] * moon + L[..., None] * lamp) + s.emi
        return np.clip(rgb, 0, 1)


def to_img(rgb, a=None):
    arr = (np.clip(rgb, 0, 1) * 255 + .5).astype(np.uint8)
    if a is None:
        return Image.fromarray(arr, 'RGB')
    return Image.fromarray(np.dstack([arr, a.astype(np.uint8) * 255]), 'RGBA')


def reduce_colours(rgb, n=96, a=None):
    """One shared palette for the whole picture, no dithering of its own."""
    im = to_img(rgb)
    if a is not None:
        px = np.asarray(im)[a]
        side = int(np.ceil(np.sqrt(len(px))))
        pad = np.resize(px, (side, side, 3))
        pal = Image.fromarray(pad, 'RGB').quantize(n, method=Image.MEDIANCUT, kmeans=2)
    else:
        pal = im.quantize(n, method=Image.MEDIANCUT, kmeans=2)
    out = im.quantize(palette=pal, dither=Image.Dither.NONE).convert('RGB')
    return np.asarray(out) / 255.0


# materials -----------------------------------------------------------------
def shingles(b, base, x0, yb, yt, sh, rh=4, rw=8, seed=0):
    """Roof tiles on a sheared plane: yb eaves, yt ridge, sh sideways lean."""
    t = (yb - b.Y) / max(1, (yb - yt))
    u = b.X - x0 - sh * t
    v = b.Y - yt
    row = v // rh
    ly = v % rh
    off = (row % 2) * (rw / 2) + (hash2(row, row * 0, seed) * 2).astype(int)
    col = np.floor((u + off) / rw)
    lx = np.floor((u + off) % rw)
    tone = .78 + .42 * hash2(row, col, seed + 1)
    tone = np.where(hash2(row, col, seed + 2) > .93, tone * 1.28, tone)
    tone = np.where(ly == 0, tone * 1.22, tone)
    tone = np.where(ly == rh - 1, tone * .50, tone)
    tone = np.where(lx == 0, tone * .58, tone)
    tone = np.where((ly == rh - 2) & ((lx == 1) | (lx == rw - 1)), tone * .7, tone)
    return base * tone[..., None]


def bricks(b, base, bh=5, bw=9, seed=0, mortar=.45, vary=.45):
    row = b.Y // bh
    off = (hash2(row, row * 0, seed) * bw).astype(int)
    col = (b.X + off) // bw
    lx, ly = (b.X + off) % bw, b.Y % bh
    # some stones span two cells, so the wall does not read as a grid
    wide = hash2(row, col // 2, seed + 5) > .55
    seam = (lx == 0) & ~(wide & (col % 2 == 1))
    cid = np.where(wide, col // 2 * 2, col)
    tone = (1 - vary / 2) + vary * hash2(row, cid, seed + 1)
    tone = np.where(ly == 1, tone * 1.16, tone)
    tone = np.where(ly == bh - 1, tone * .86, tone)
    tone = np.where((ly == 0) | seam, mortar, tone)
    grit = hash2(b.X, b.Y, seed + 3)
    tone = np.where(grit > .93, tone * .8, tone)
    out = base * tone[..., None]
    cool = (hash2(row, cid, seed + 4) > .72)[..., None]
    return np.where(cool, out * np.array([.92, 1.02, 1.10]), out)


def plaster(b, base, seed=0):
    n = noise(b.w, b.h, 9, 7, seed)
    g = hash2(b.X, b.Y, seed)
    tone = np.where(n > .62, 1.06, np.where(n < .33, .86, 1.0))
    tone = np.where(g > .955, tone * .78, tone)
    return base * tone[..., None]


def planks(b, base, pw=5, vertical=True, seed=0):
    p, q = (b.X, b.Y) if vertical else (b.Y, b.X)
    k = p // pw
    tone = .84 + .3 * hash2(k, k * 0, seed)
    tone = np.where(p % pw == 0, tone * .5, tone)
    tone = np.where(p % pw == 1, tone * 1.15, tone)
    grain = hash2(p, q // 6, seed + 1)
    tone = np.where(grain > .84, tone * .82, tone)
    return base * tone[..., None]


def beam(b, x0, y0, x1, y1, col, moon=.25):
    """Timber: outline, lit top/left edge, dark underside."""
    m = b.rect(x0, y0, x1, y1)
    b.put(m, planks(b, col, 99, x1 - x0 < y1 - y0, int(x0 * 7 + y0)), moon)
    b.shade(b.rect(x0, y0, x1, y0 + 1), 1.35)
    if x1 - x0 >= y1 - y0:
        b.shade(b.rect(x0, y1 - 1, x1, y1), .48)
    else:
        b.shade(b.rect(x1 - 1, y0, x1, y1), .5)


def brace(b, p, q, col, w=3):
    b.put(b.line([p, q], w + 1), col * .42, .1)
    b.put(b.line([(p[0], p[1] - 1), (q[0], q[1] - 1)], w - 1), col, .22)


GLASS = [C('ffd684'), C('fba843'), C('d9701f'), C('8f3c12')]


def glow_glass(b, m, y0, y1, seed=0, power=1.0):
    t = np.clip((b.Y - y0) / max(1, y1 - y0), 0, 1)
    k = np.clip((t * 3.1 + hash2(b.X // 2, b.Y // 2, seed) * 1.3 - .35), 0, 3).astype(int)
    col = np.array(GLASS)[k] * power
    b.put(m, col * .0, 0, 0, emi=col)


def window(b, cx, y0, w, h, frame, arch=True, light=True, seed=0, sill=True, mullion=True, r=26, i=.5):
    x0 = cx - w // 2
    x1 = x0 + w
    if arch:
        m = b.rect(x0, y0 + w // 2, x1, y0 + h) | (b.ell(x0 + (w - 1) / 2, y0 + w / 2, w / 2, w / 2) & (b.Y <= y0 + w // 2))
    else:
        m = b.rect(x0, y0, x1, y0 + h)
    outer = dilate(dilate(m, True))
    b.ink(outer)
    b.put(outer, frame, .3)
    b.shade(outer & ~shift(outer, 0, 1), 1.35)
    b.put(dilate(m), frame * .45, .1)
    if light:
        glow_glass(b, m, y0, y0 + h, seed)
        b.lights.append((cx, y0 + h // 2, r, i))
        b.fx.append(('win', cx, y0 + h // 2))
    else:
        b.put(m, C('1a2744'), .5)
    if mullion:
        b.put(m & (b.X == x0 + w // 2), frame * .55, .1)
        b.put(m & (b.Y == y0 + int(h * .52)), frame * .55, .1)
    if sill:
        beam(b, x0 - 3, y0 + h + 1, x1 + 3, y0 + h + 4, frame * .95)


def door(b, cx, yb, w, h, col, ring=C('7d8794'), seed=0, peep=True):
    x0 = cx - w // 2
    top = yb - h
    m = b.rect(x0, top + w // 2, x0 + w, yb) | (b.ell(x0 + (w - 1) / 2, top + w / 2, w / 2, w / 2) & (b.Y <= top + w // 2))
    o = dilate(dilate(dilate(m, True)))
    o &= b.Y < yb
    b.ink(o)
    b.put(o, bricks(b, ring, 4, 4, seed), .35)
    b.put(dilate(m) & (b.Y < yb), INK, 0, .2)
    b.put(m, planks(b, col, 4, True, seed), .15)
    for y in (top + w // 2 + 1, yb - 6):
        b.put(m & (b.Y == y), C('3c4254'), .3)
    if peep:
        p = b.rect(cx - 2, top + w // 2 + 4, cx + 2, top + w // 2 + 8)
        b.put(dilate(p), INK, 0, .2)
        glow_glass(b, p, top + w // 2 + 2, top + w // 2 + 9, seed)
    b.dot(x0 + w - 3, yb - h // 2 + 3, C('e2b04a'), .6)


def lantern(b, x, y, r=46, i=1.0, hook=0):
    """Hanging lantern, top at y. hook: arm length to the left/right."""
    iron = C('3a3f52')
    if hook:
        b.put(b.line([(x, y - 2), (x - hook, y - 2)], 1), iron, .5)
        b.put(b.line([(x - hook, y + 2), (x - hook + int(np.sign(hook)) * 3, y - 1)], 1), iron, .5)
    b.put(b.rect(x, y - 2, x + 1, y), iron, .5)
    cap = b.rect(x - 1, y, x + 2, y + 1) | b.rect(x - 3, y + 1, x + 4, y + 2)
    b.put(cap, iron * 1.2, .6)
    body = b.rect(x - 2, y + 2, x + 3, y + 8)
    b.put(dilate(body) & ~cap, INK, .1, .3)
    glow_glass(b, body, y, y + 9, x)
    b.put(b.rect(x, y + 4, x + 1, y + 7), INK * 0, 0, 0, emi=C('ffeab0'))
    b.put(b.rect(x - 3, y + 8, x + 4, y + 9), iron, .4)
    b.lights.append((x, y + 5, r, i))
    b.fx.append(('lamp', x, y + 5))


FONT = {
    'A': '00100 01010 01010 10001 11111 10001 10001',
    'B': '11110 01001 01001 01110 01001 01001 11110',
    'C': '01111 10001 10000 10000 10000 10001 01110',
    'E': '11111 01001 01000 01110 01000 01001 11111',
    'F': '11111 01001 01000 01110 01000 01000 11100',
    'G': '01111 10001 10000 10011 10001 10001 01110',
    'H': '11011 10001 10001 11111 10001 10001 11011',
    'I': '111 010 010 010 010 010 111',
    'J': '00111 00010 00010 00010 10010 10010 01100',
    'K': '11011 01010 01100 01100 01010 01010 11011',
    'L': '11100 01000 01000 01000 01000 01001 11111',
    'N': '11001 11001 10101 10101 10011 10011 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110',
    'P': '11110 01001 01001 01110 01000 01000 11100',
    'R': '11110 01001 01001 01110 01010 01001 11101',
    'S': '01111 10001 10000 01110 00001 10001 11110',
    'T': '11111 10101 00100 00100 00100 00100 01110',
    'U': '11011 10001 10001 10001 10001 10001 01110',
    'V': '11011 10001 10001 01010 01010 00100 00100',
    'X': '11011 01010 01010 00100 01010 01010 11011',
}


def text_mask(b, s, x, y):
    m = np.zeros((b.h, b.w), bool)
    for ch in s:
        rows = FONT[ch].split()
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c == '1' and 0 <= y + j < b.h and 0 <= x + i < b.w:
                    m[y + j, x + i] = True
        x += len(rows[0]) + 1
    return m


def text_width(s):
    return sum(len(FONT[c].split()[0]) + 1 for c in s) - 1


def sign(b, cx, y, text, face=C('4a2f22'), rim=C('9a6a3c'), ink=C('f2d49a')):
    """Name board. Letters glow a little so they stay readable in the dark."""
    tw = text_width(text)
    x0 = cx - tw // 2 - 5
    x1 = x0 + tw + 10
    m = b.rect(x0, y, x1, y + 15)
    m &= ~(b.rect(x0, y, x0 + 1, y + 1) | b.rect(x1 - 1, y, x1, y + 1) | b.rect(x0, y + 14, x0 + 1, y + 15) | b.rect(x1 - 1, y + 14, x1, y + 15))
    b.ink(m)
    b.put(m, rim, .5)
    b.shade(b.rect(x0, y + 14, x1, y + 15), .55)
    inner = b.rect(x0 + 2, y + 2, x1 - 2, y + 13)
    b.put(inner, planks(b, face, 4, False, int(cx)), .2)
    b.shade(b.rect(x0 + 2, y + 2, x1 - 2, y + 3), .55)
    t = text_mask(b, text, x0 + 5, y + 4)
    b.put(shift(t, 0, 1) & ~t, face * .3, 0)
    b.put(t, ink * .30, .2, emi=ink * .70)
    for xx in (x0 + 1, x1 - 2):
        b.dot(xx, y + 1, C('ffd98a'), .6)
    return x0, x1
