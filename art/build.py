"""Builds every picture the site uses. Run from the project root:

    python3 art/build.py            (needs numpy and Pillow)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from scene import *  # noqa: E402
import extras  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'public' / 'art'
GROUND = -1
IDS = {'projects': 1, 'skills': 2, 'experience': 3, 'about': 4, 'contact': 5, 'cv': 6}
MAKE = {'projects': inn, 'skills': smithy, 'experience': hall, 'about': cottage, 'contact': post, 'cv': board}
DOOR = {'projects': 0, 'skills': -27, 'experience': 0, 'about': -10, 'contact': 0, 'cv': 0}


class Village:
    def __init__(v, W, H, ox, oy, horizon, moon):
        v.W, v.H, v.ox, v.oy = W, H, ox, oy
        v.b = Buf(W, H)
        v.b.z[:] = v.b.Y
        v.horizon = horizon
        v.moon = (ox + moon[0], oy + moon[1], moon[2])
        v.places = {}

    def put(v, made, x, base, id=0):
        b, yb = made
        v.b.blit(b, v.ox + x, v.oy + base - yb, v.oy + base, id)

    def place(v, name, facade_x, base):
        b, k, c = MAKE[name]()
        fx = facade_x - (k.get('x0', 11))
        if name == 'projects':                    # drawn mirrored
            fx = facade_x - (b.w - 1 - k['x1'])
        if name == 'cv':
            fx = facade_x
        v.b.blit(b, v.ox + fx, v.oy + base - k['yb'], v.oy + base, IDS[name])
        v.places[name] = dict(door=[v.ox + fx + c + DOOR[name], v.oy + base + 5], sign=v.ox + fx + c)

    def ground(v, m, col, moon=.3):
        v.b.put(m, col, moon)
        v.b.id[m] = GROUND
        v.b.z[m] = v.b.Y[m]

    def backdrop(v, seed, foot, scale=1.0):
        """One range of dead hills, then three rows of bare forest in the mist."""
        W, b, hz, mx = v.W, v.b, v.horizon, v.moon[0]
        r1 = ridge(W, 0, 1, seed, .52)
        r1 = (r1 - r1.min()) / (r1.max() - r1.min())
        mountains(b, hz - (50 + 66 * (.5 - r1)) * scale, C('161b2a'), C('262f45'), foot, .55, seed, mx)
        forest(b, hz, seed, (
            (-2, 46, 78, 15, '232b3e', '333d54', .25),
            (10, 42, 74, 17, '151a28', '252d41', .35),
            (22, 34, 60, 15, '0b0e18', '1b2132', .45)), moon_x=mx)

    def finish(v, name, n=112):
        b = v.b
        sk, stars = sky(v.W, v.H, v.horizon, *v.moon)
        g = b.id == GROUND
        rgb = b.render(ground=g)
        full = np.where(b.a[..., None], rgb, sk)
        if v.quay:
            yq = v.quay + 10
            wet = np.zeros((v.H, v.W), bool)
            wet[yq:] = True
            full[yq:] = water(full, yq, v.W, v.H, v.moon[0], 24, v.mirror)[yq:]
            b.a |= wet
            b.id[yq:] = 0
        world = reduce_colours(full, n, b.a)
        sk = reduce_colours(sk, 24)
        save(to_img(sk).crop((0, 0, v.W, min(v.H, v.horizon + 40))), f'{name}-sky')
        save(to_img(world, b.a), f'{name}-world')
        meta = dict(w=v.W, h=v.H, core=v.core, moon=v.moon, water=v.quay + 10 if v.quay else None, stars=stars,
                    hero=v.hero, fx=[[k, int(x), int(y)] for k, x, y in b.fx if 0 <= x < v.W and 0 <= y < v.H], places={})
        for key, i in IDS.items():
            m = b.id == i
            o = dilate(m, True) & ~m
            ys, xs = np.nonzero(m | o)
            x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            lit = np.clip(full * 1.18 + C('ffb45a') * .05, 0, 1)
            lit[o] = C('ffe9a8')
            crop = (slice(y0, y1), slice(x0, x1))
            save(to_img(reduce_colours(lit[crop], 64, (m | o)[crop]), (m | o)[crop]), f'{name}-{key}')
            meta['places'][key] = dict(x=int(x0), y=int(y0), w=int(x1 - x0), h=int(y1 - y0), **{k: ([int(q) for q in d] if isinstance(d, list) else int(d)) for k, d in v.places[key].items()})
        return meta, np.where(b.a[..., None], world, sk)


def save(im, name):
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / f'{name}.webp', lossless=True, quality=70, method=4)


def edge(b, seed, amp=5):
    return ((noise(b.w, b.h, 9, 5, seed) - .5) * 2 * amp).astype(int)


def path(v, pts, seed=3):
    """Paving along a polyline of (x, y, half width)."""
    b = v.b
    m = np.zeros((v.H, v.W), bool)
    e = edge(b, seed, 2)
    for (xa, ya, wa), (xb, yb_, wb) in zip(pts, pts[1:]):
        t = (b.Y - v.oy - ya) / max(1, yb_ - ya)
        cx = v.ox + xa + (xb - xa) * (t * t * (3 - 2 * t))
        hw = wa + (wb - wa) * t
        m |= (t >= 0) & (t <= 1) & (np.abs(b.X - cx + e) < hw)
    return m


def wood(v, seed, spans, tall, gap):
    """Rows of dark pines, moonlit on one side."""
    r = np.random.default_rng(seed)
    for x0, x1, base in spans:
        x = x0
        while x < x1:
            h = int(tall * r.uniform(.62, 1.12))
            v.put(pine(int(h * .42), h, int(r.integers(0, 999)), C(['141a28', '171f2e', '111724'][int(r.integers(0, 3))]), .6), x, base + int(r.integers(-3, 5)))
            x += int(gap * r.uniform(.7, 1.5))


def landscape():
    v = Village(1120, 420, 320, 110, 110 + 138, (276, 45, 33))
    b, ox, oy = v.b, v.ox, v.oy
    G0, Q = oy + 140, oy + 244
    v.mirror = oy + 208
    v.quay, v.core, v.hero = Q, [ox, oy, 480, 268], [ox + 244, oy + 226]
    v.backdrop(27, G0 + 30)
    # castle rock
    hm = crag(b, [(ox + 64, G0 + 46), (ox + 112, oy + 146), (ox + 132, oy + 118), (ox + 145, oy + 110), (ox + 295, oy + 110),
                  (ox + 306, oy + 124), (ox + 340, oy + 150), (ox + 400, G0 + 46)], 4)
    b.id[hm] = GROUND
    b.z[hm] = b.Y[hm]
    c, cy, gate = castle()
    gx = 220
    v.put((c, cy), gx - gate, 116)
    gr = grass(v.W, v.H)
    top = G0 + 14 + ((noise(v.W, v.H, 30, 30, 3)[0] - .5) * 10).astype(int)
    v.ground((b.Y >= top) & (b.Y < Q), gr, .35)
    cob, _ = cobbles(v.W, v.H, ox + 230, G0, Q)
    wind = path(v, [(gx, 114, 3), (gx + 8, 126, 4), (gx - 6, 142, 5), (gx - 3, 158, 8), (gx + 4, 176, 22)])
    v.ground(wind, cob * 1.1, .5)
    e = edge(b, 21, 7)
    t = np.clip((b.Y - oy - 172) / 26.0, 0, 1)
    left, right = ox + 196 - 330 * t ** 1.3, ox + 238 + 420 * t ** 1.3
    plaza = (b.Y > oy + 172) & (b.Y < Q) & (b.X + e > left) & (b.X + e < right) & (b.X > ox - 190 + e * 2) & (b.X < ox + 690 + e * 2)
    v.ground(plaza, cob, .42)
    # things on the slope
    for s, x, y, f in ((1, 166, 132, 0), (4, 272, 146, 1)):
        h, hy = tiny_house(s, 15, bool(f))
        v.put((h, hy), x, y)
    for i, (x, y, h) in enumerate(((128, 134, 40), (184, 142, 34), (238, 148, 34), (288, 142, 46))):
        v.put(dead_tree(int(h * .9), h, i + 40, 1 if x < 304 else -1, C('0c0e17'), C('2c3549')), x - 12, y)
    # the forest closes in on both sides, darkest in front
    wood(v, 31, ((-320, 96, 168), (446, 800, 172)), 78, 9)
    for i, (x, y, h) in enumerate(((-14, 166, 104), (52, 162, 92), (-74, 176, 128), (-150, 180, 138), (-236, 184, 144), (-310, 188, 140),
                                   (436, 164, 100), (486, 178, 126), (548, 184, 140), (626, 186, 134), (706, 190, 148), (770, 190, 130))):
        v.put(dead_tree(int(h * .95), h, i + 7, 1 if x < 304 else -1, C('0b0d16'), C('343e55')), x - int(h * .47), y)
    for i, (x, y, w, h) in enumerate(((-46, 178, 66, 78), (-196, 190, 82, 96), (-286, 194, 78, 92), (514, 190, 72, 84), (660, 194, 84, 96), (754, 196, 80, 92))):
        v.put(canopy(w, h, i + 3), x, y)
    wood(v, 32, ((-320, -60, 190), (560, 800, 194)), 50, 15)
    for i, (x, base, hue, flip) in enumerate(((-112, 208, WINE, 0), (560, 212, TEAL, 1))):
        q, k = house(62, 40, 36, 20, hue, seed=60 + i, chim=20, stone=12)
        frame_wall(q, k, TIMBER)
        window(q, k['x0'] + 18, k['yb'] - 24, 9, 12, TIMBER, seed=i, r=30, i=.55)
        door(q, k['x0'] + 42, k['yb'], 13, 22, C('5b3a2a'), seed=i, peep=False)
        v.put((q.flip() if flip else q, k['yb']), x, base)
    v.place('about', 226, 174)
    v.place('experience', 101, 186)
    for x, y, w, h, s in ((196, 188, 26, 12, 3), (78, 190, 22, 12, 9), (288, 190, 20, 12, 5)):
        v.put(bush(w, h, s), x, y)
    v.place('projects', 318, 206)
    v.place('skills', -5, 228)
    barrelb = Buf(40, 26)
    barrel(barrelb, 4, 22)
    crate(barrelb, 17, 23, 13, 11, 3)
    v.put((barrelb, 22), 288, 216)
    for x, y, w, h, s in ((-46, 226, 40, 18, 4), (300, 214, 24, 11, 8), (-30, 236, 30, 13, 12)):
        v.put(bush(w, h, s), x, y)
    v.place('contact', 398, 236)
    v.place('cv', 146, 236)
    for x, y in ((112, 240), (286, 240), (-60, 240), (516, 240), (640, 240), (-180, 240)):
        v.put(lamppost(), x, y)
    for x, y, w, h, s in ((500, 240, 44, 20, 6), (586, 240, 50, 22, 7), (-110, 240, 54, 22, 2), (-240, 242, 60, 26, 1), (670, 242, 66, 26, 11)):
        v.put(bush(w, h, s), x, y)
    quay(b, Q)
    b.id[Q - 4:Q + 1] = GROUND
    b.z[Q - 4:Q + 10] = Q
    return v


def portrait():
    """The same village as a street you scroll down, for phones."""
    v = Village(340, 760, 70, 60, 60 + 196, (152, 90, 29))
    b, ox, oy = v.b, v.ox, v.oy
    G0, Q = oy + 200, oy + 580
    v.mirror = Q - 34
    v.quay, v.core, v.hero = Q, [ox, oy, 200, 610], [ox + 152, oy + 474]
    v.backdrop(5, G0 + 30)
    hm = crag(b, [(ox - 30, G0 + 62), (ox + 2, oy + 214), (ox + 24, oy + 188), (ox + 178, oy + 188), (ox + 200, oy + 216), (ox + 240, G0 + 62)], 9)
    b.id[hm] = GROUND
    b.z[hm] = b.Y[hm]
    c, cy, gate = castle()
    gx = 102
    v.put((c, cy), gx - gate, 194)
    gr = grass(v.W, v.H)
    top = G0 + 32 + ((noise(v.W, v.H, 30, 30, 3)[0] - .5) * 10).astype(int)
    v.ground((b.Y >= top) & (b.Y < Q), gr, .35)
    cob, _ = cobbles(v.W, v.H, ox + 100, G0, Q, 12.0, 5, .9)
    wind = path(v, [(gx, 192, 4), (gx + 8, 210, 5), (gx + 16, 238, 9), (gx + 20, 290, 26), (64, 320, 62), (76, 400, 90), (120, 450, 84), (110, 500, 92), (96, 582, 150)])
    v.ground(wind, cob, .45)
    for i, (x, y, h) in enumerate(((16, 216, 46), (70, 222, 36), (134, 218, 40), (176, 224, 52))):
        v.put(dead_tree(int(h * .9), h, i + 40, 1 if x < 150 else -1, C('0c0e17'), C('2c3549')), x - 14, y)
    wood(v, 7, ((-72, -4, 262), (204, 266, 266)), 62, 9)
    for i, (x, y, h) in enumerate(((-4, 250, 108), (-46, 258, 132), (212, 256, 122), (252, 262, 138), (-34, 352, 120), (230, 366, 128), (-52, 470, 130), (248, 474, 124))):
        v.put(dead_tree(int(h * .95), h, i + 7, 1 if x < 150 else -1, C('0b0d16'), C('343e55')), x - int(h * .47), y)
    wood(v, 8, ((-72, -20, 360), (214, 262, 372)), 62, 12)
    v.place('about', 134, 280)
    v.place('experience', 4, 292)
    v.put(bush(24, 12, 5), 112, 288)
    v.put(canopy(52, 72, 4), 212, 302)
    v.place('projects', 97, 396)
    v.place('cv', -6, 392)
    v.put(canopy(54, 78, 6), -66, 400)
    v.put(bush(26, 12, 8), 38, 402)
    for x, y, s in ((206, 404, 3),):
        v.put(bush(34, 16, s), x, y)
    v.place('skills', 3, 488)
    v.put(lamppost(), 178, 462)
    v.put(canopy(54, 80, 9), 212, 486)
    v.put(bush(30, 14, 2), -38, 494)
    v.place('contact', 102, 570)
    bb = Buf(40, 26)
    barrel(bb, 4, 22)
    crate(bb, 17, 23, 13, 11, 3)
    v.put((bb, 22), 6, 546)
    v.put(lamppost(), 58, 574)
    v.put(bush(36, 16, 7), -4, 574)
    v.put(bush(44, 18, 12), -60, 574)
    v.put(bush(40, 18, 13), 204, 574)
    quay(b, Q)
    b.id[Q - 4:Q + 1] = GROUND
    b.z[Q - 4:Q + 10] = Q
    return v


def one(a):
    name, debug = a
    meta, full = {'wide': landscape, 'tall': portrait}[name]().finish(name)
    if debug:
        to_img(full).save(Path(debug) / f'{name}.png')
    return name, meta


if __name__ == '__main__':
    from multiprocessing import Pool
    debug = sys.argv[1] if len(sys.argv) > 1 else None
    with Pool(2) as pool:
        meta = dict(pool.map(one, [('wide', debug), ('tall', debug)]))
    (ROOT / 'src').mkdir(exist_ok=True)
    (ROOT / 'src' / 'village.json').write_text(json.dumps(meta, separators=(',', ':')))
    extras.build(save)
    print({p.stem: f'{p.stat().st_size / 1024:.0f}k' for p in sorted(OUT.glob('*.webp'))})
