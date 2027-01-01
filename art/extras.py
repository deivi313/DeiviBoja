"""Everything that is not the village itself: the reaper, his raven, project covers,
the portrait in About, window frame and favicon."""
from scene import *

BONES = {
    'k': '04050a', 'c': '0d0f19', 'C': '191d2b', 'R': '4a556e', 'r': '2a3246', 's': 'a59f8c', 'S': 'dcd5bb', 't': '6b675c',
    'e': 'e8641f', 'w': '2e2422', 'W': '55433a', 'i': '55617a', 'I': '8490a6', 'o': 'ffd684', 'O': 'e07a22', 'B': '0b0d16',
}
BODY = '''
.................iIi....
......RRRR......i...i...
.....RkkkkRR....W...i...
....RkcCckkkR...W...i...
...RkcCckkkkkR..W..iii..
...RkcckSSSSkk..W..oOo..
..RkcCkSSSSSSk..W..oOo..
..RkcCkSSSSSSk..W..OOO..
..RkcckSkkSkkk..W..iii..
..RkcckSkeSkek..W.......
..RkccksSSkSSk..W.......
...RkcckSSSSk...W.......
...RkcCktSkSk...W.......
....RkccktStk...W.......
...RRkcCckkkkRr.W.......
..RkccCCcckkkcck W.......
..RkcCCcctStkccksSk.....
.RkccCcckkkkkkcSsSk.....
.RkccCcctSStkkkksWk.....
.RkcCCckkkkkkk..W.......
.RkcCcccktStkc..W.......
'''.strip('\n').split('\n')
HEM = ['''
.RkcCccckkkkkck.W.......
.RkccCccckkkccck W.......
RkccCCcccckkkcckW.......
RkccCccCccckkcckW.......
RkccCccCcccckcckW.......
RkcCcckCcckcckkkW.......
RkckcckCckkcckckW.......
.kk.kckkck.kckk.W.......
.....k..k...k...k.......
''', '''
.RkcCccckkkkkck.W.......
RkccCcccckkkccckW.......
RkccCCcccckkkcckW.......
RkcCccCccccckcckW.......
RkcCccCccccckcckW.......
RkcCcckCcckccckkW.......
.kckcckCckkcckckW.......
.k.kkckkckkkck..W.......
....k...k...k...k.......
''', '''
.RkcCccckkkkkcck W.......
RkccCcccckkkkcccW.......
RkccCccccckkkkcckW......
kccCCccCcccckkccckW.....
kcCcccCccckkkkcccckW....
kcCcckCcckk.kkccckkW....
kckcckcckk...kcckckW....
.k.kktkk......ktSkk.W....
...tSSt.......kSSt..k...
''', '''
.RkcCccckkkkkck.W.......
.RkccCccckkkccckW.......
.RkccCCccckkkcckW.......
.RkccCccCcckkcckW.......
RkccCcccCccckcckW.......
RkccCcckCccccckkW.......
.kkcckkCcckcckk.W.......
...kckkcktkck...W.......
.....k.tSSt.k...k.......
''']


def reaper_frames():
    """A skeleton in a black robe. 0-1 idle, 2-3 walking. 24 x 30 each."""
    out = []
    for hem in HEM:
        rows = BODY + hem.strip('\n').split('\n')
        a = np.zeros((30, 24, 4), np.uint8)
        for y, r in enumerate(rows):
            r = r.replace(' ', '')
            for x, c in enumerate(r[:24]):
                if c != '.':
                    a[y, x, :3] = (C(BONES[c]) * 255).astype(int)
                    a[y, x, 3] = 255
        out.append(a)
    return out


RAVEN = ['''
....................
....................
...........RRR......
..........RkkkR.....
..........kkekkIi...
.........Rkkkkk.....
.......RRkkkkk......
......RkkCkkkk......
.....RkkCkkkkk......
....RkkCkkkkk.......
...RkkCkkkk.........
..Rkkk..i.i.........
..kk....i.i.........
.......ii.ii........
''', '''
....................
....................
....................
....................
....................
.......RRRRR........
......RkkkkkRRR.....
.....RkkCkkkkkkR....
....RkkCkkkkkkekR...
...RkkCkkkkk..kkk...
..Rkkkkkkk.....Ii...
..kk..i.i.......i...
......i.i...........
.....ii.ii..........
''', '''
......R.....R.......
......kR....kR......
......kkR...kkR.....
.......kkR..kkkR....
.......kCkR.kCkkR...
........kCkkkkCkR...
........kkkkkkkkRRR.
...RRRRRkkkkkkkkkekI
.RRkkkkkkkkkkkkkkk.i
Rkkkkkkkkkkkkkk.....
kk..kkkkkkkk........
....................
....................
....................
''', '''
....................
....................
....................
....................
.....RRRRRRRR..RRR..
....RkkkkkkkkRRkkkR.
...RkkCkCkCkkkkkkekI
RRRkkkkkkkkkkkkkkk.i
kkkkkkkkkkkkkkk.....
kk..RkkkkkkR........
....................
....................
....................
....................
''', '''
....................
....................
....................
....................
....................
...............RRR..
.RRRRRRRRRRRRRRkkkR.
RkkkkkkkkkkkkkkkkekI
kkkkkkkkkkkkkkkkkk.i
kk.RkCkkkkCkkR......
....RkCkk.RkCkR.....
....RkkkR..RkkkR....
.....RkkR...RkkR....
......RkR....RkR....
''']


def raven_frames():
    """0 standing, 1 pecking, 2-4 wings up, level, down. 20 x 14 each."""
    ink = {**BONES, 'R': '71809e', 'C': '2a3246', 'I': 'a4afc4'}      # brighter rim: he is small
    out = []
    for f in RAVEN:
        a = np.zeros((14, 20, 4), np.uint8)
        for y, r in enumerate(f.strip('\n').split('\n')):
            for x, c in enumerate(r):
                if c != '.':
                    a[y, x, :3] = (C(ink[c]) * 255).astype(int)
                    a[y, x, 3] = 255
        out.append(a)
    return out


def strip(frames):
    return Image.fromarray(np.concatenate(frames, 1), 'RGBA')


# project covers ----------------------------------------------------------------
def bottle(b, x, yb, w, h, col, kind=0, label=C('e9dcb4')):
    nk = max(3, w // 2 - 1)
    sh = int(h * (.62 if kind == 0 else .74))
    cx = x + w // 2
    m = b.rect(x, yb - sh, x + w, yb) | b.rect(cx - nk // 2, yb - h, cx - nk // 2 + nk, yb) | b.rect(x + 1, yb - sh - 1, x + w - 1, yb - sh)
    b.ink(m)
    t = (b.X - x) / max(1, w - 1)
    b.put(m, col * np.where(t < .3, 1.35, np.where(t > .75, .6, 1.0))[..., None], .5, emi=col * .16)
    b.put(m & (b.X == x + 1) & (b.Y > yb - sh + 1), np.clip(col * 1.3 + .22, 0, 1), .8, emi=col * .3)
    b.put(b.rect(cx - nk // 2, yb - h, cx - nk // 2 + nk, yb - h + 2), C('d9a441') if kind == 0 else C('b0bcc8'), .5)
    lab = b.rect(x, yb - int(sh * .7), x + w, yb - int(sh * .28))
    b.put(lab, label * np.where(t > .75, .7, 1.0)[..., None], .4)
    b.put(b.rect(x + 1, yb - int(sh * .5), x + w - 1, yb - int(sh * .5) + 1), col * .6, .2)


def cover_checko(W=168, H=96):
    b = Buf(W, H)
    b.z[:] = 50
    allm = b.rect(0, 0, W, H)
    b.put(allm, planks(b, C('3b3552'), 9, True, 3), .22)
    cols = [C(x) for x in ('3f8f5a', 'b5562c', '3f6fb8', 'c9a23f', 'a83a48', '5fa8a8', '7d4a2c', '86a83f')]
    r = np.random.default_rng(6)
    for shelf, hh in ((36, 24), (70, 26)):
        x = 6
        while x < W - 12:
            w = int(r.integers(6, 10))
            bottle(b, x, shelf, w, int(r.integers(hh - 8, hh + 1)), cols[int(r.integers(0, 8))], int(r.integers(0, 2)),
                   [C('e9dcb4'), C('d8c79c'), C('c9d6dc')][int(r.integers(0, 3))])
            x += w + int(r.integers(2, 5))
        beam(b, 0, shelf, W, shelf + 4, OAK * 1.1, .3)
        b.shade(b.rect(0, shelf + 4, W, shelf + 7), .5)
    beam(b, 0, 86, W, H, OAK * 1.25, .35)
    for x, sd in ((12, 1), (36, 4), (74, 6), (112, 7), (136, 3)):
        crate(b, x, 87, 21, 12, sd)
    for x in (42, 126):
        lantern(b, x, 2, 92, .95)
    for L in range(len(b.lights)):
        b.lights[L] = (*b.lights[L], 50)
    return to_img(reduce_colours(b.render(), 72))


HEART = ['..###...###..', '.#####.#####.', '#############', '#############', '#############', '.###########.', '..#########..', '...#######...', '....#####....', '.....###.....', '......#......']


def cover_vitalsync(W=168, H=96):
    b = Buf(W, H)
    b.z[:] = 50
    Y, X = b.Y, b.X
    d = np.hypot((X - 62) / 1.3, Y - 42)
    k = np.clip(np.floor(4.4 - d / 17 + bayer(H, W) * .9), 0, 4).astype(int)
    b.put(b.rect(0, 0, W, H), C('000000'), 0, 0, emi=np.array([C('0a1324'), C('0e2030'), C('13303f'), C('1a4450'), C('225a62')])[k])
    grid = (X % 12 == 0) | (Y % 12 == 0)
    b.emi[grid] = b.emi[grid] * .7 + C('2b6a70') * .22
    # heart, four pixels to a block
    hx, hy, s = 36, 16, 4
    hm = np.zeros((H, W), bool)
    for j, row in enumerate(HEART):
        for i, c in enumerate(row):
            if c == '#':
                hm |= b.rect(hx + i * s, hy + j * s, hx + i * s + s, hy + j * s + s)
    o = dilate(dilate(hm, True), True) & ~hm
    b.put(o, INK, 0)
    lx, ly = (X - hx) / (13 * s), (Y - hy) / (11 * s)
    tone = np.digitize(1.15 - lx * .55 - ly * .75 + bayer(H, W) * .12, [.25, .5, .78, 1.02])
    b.put(hm, INK, 0, 0, emi=np.array([C('5a1730'), C('8c1f3a'), C('c23349'), C('e5575a'), C('ff9a86')])[tone])
    b.put(b.rect(hx + 8, hy + 8, hx + 16, hy + 12) | b.rect(hx + 8, hy + 12, hx + 12, hy + 16), INK, 0, 0, emi=C('ffe3d0'))
    pts = [(0, 42), (30, 42), (38, 42), (43, 34), (49, 50), (57, 20), (66, 66), (73, 36), (78, 42), (104, 42), (168, 42)]
    l = b.line(pts, 2)
    b.put(dilate(l) & ~l, INK, 0)
    b.put(l, INK, 0, 0, emi=C('aef5e2'))
    # three sample tubes: in range, slightly out, out of range
    for i, c in enumerate(('3fbf6a', 'f0b93a', 'e0484e')):
        x = 114 + i * 16
        col = C(c)
        g = b.rect(x, 26, x + 9, 74) | b.ell(x + 4, 74, 4.6, 5)
        b.ink(dilate(g))
        b.put(dilate(g), C('6f97a5'), .7)
        b.put(g, C('15283a'), .3)
        top = 44 + [4, 0, -6][i]
        f = g & (Y > top)
        b.put(f, INK, 0, 0, emi=col * np.where(X < x + 3, 1.0, np.where(X > x + 6, .55, .78))[..., None])
        b.put(g & (Y == top + 1), INK, 0, 0, emi=np.clip(col * 1.25 + .15, 0, 1))
        b.put(b.rect(x + 1, 30, x + 2, 70), C('dff5f2'), .9, emi=C('8fb8c0') * .6)
        cap = b.rect(x - 2, 20, x + 11, 27)
        b.ink(cap)
        b.put(cap, INK, 0, 0, emi=col * .62)
        b.put(b.rect(x - 2, 20, x + 11, 22), INK, 0, 0, emi=col * .95)
    rack = b.rect(106, 60, 162, 65) | b.rect(106, 82, 162, 87) | b.rect(106, 60, 109, 92) | b.rect(159, 60, 162, 92)
    b.ink(rack)
    b.put(rack, planks(b, C('8a6a4c'), 4, False, 3), .8, emi=C('8a6a4c') * .15)
    b.put(b.rect(0, 91, W, H), INK, 0, 0, emi=C('0a1a28'))
    return to_img(reduce_colours(b.render(), 64))


def container(b, x, y, w, h, col, seed=0, far=False):
    m = b.rect(x, y, x + w, y + h)
    b.ink(m)
    rib = np.where(b.X % 3 == 0, .68, np.where(b.X % 3 == 1, 1.12, .95))
    b.put(m, col * rib[..., None], .25 if far else .5)
    b.put(b.rect(x, y, x + w, y + 1), col * 1.5, .8)
    b.shade(b.rect(x, y + h - 2, x + w, y + h), .6)


def cover_freight(W=168, H=96):
    sk, _ = sky(W, H, 62, 128, 20, 12, 9)
    b = Buf(W, H)
    b.z[:] = b.Y
    mountains(b, 48 - np.abs(((np.arange(W) + 30) % 84) - 42) * .42 + noise(W, H, 6, 6, 2)[0] * 7, C('1d3a4c'), C('3a6677'), 64, .7, 3, 128)
    ry = 66
    b.put(b.rect(0, 62, W, ry), C('1f3b46'), .3)
    pal = [C(x) for x in ('a8482c', '2f6a72', '34519c', 'b98b3c', '6a3550', '5d6b7c')]
    r = np.random.default_rng(4)
    for x in range(-4, W, 19):
        if 66 < x < 96:
            continue
        for j in range(int(r.integers(1, 4))):
            container(b, x, 56 - j * 8, 18, 8, pal[int(r.integers(0, 6))] * .7, far=True)
    for x in (70, 20):                                       # gantry cranes
        c = C('b9562c') * .9
        for m in (b.rect(x, 18, x + 3, 64), b.rect(x + 20, 18, x + 23, 64), b.rect(x - 12, 16, x + 36, 20), b.rect(x + 6, 10, x + 9, 16)):
            b.ink(m)
            b.put(m, c, .5)
        b.put(b.line([(x + 7, 10), (x - 11, 16)], 1), c, .6)
        b.put(b.line([(x + 7, 10), (x + 35, 16)], 1), c, .6)
        b.put(b.rect(x + 11, 20, x + 12, 32), C('8a93a0'), .5)
        container(b, x + 4, 32, 15, 6, pal[x % 6], far=True)
        b.dot(x + 7, 9, C('ff6a4a'), 0, emi=C('ff6a4a'))
    road = b.rect(0, ry, W, H)
    g = noise(W, H, 12, 3, 5)
    b.put(road, C('464f62') * (.8 + .35 * g)[..., None], .35)
    b.put(b.rect(0, ry, W, ry + 1), C('7d8aa0'), .7)
    for x in range(-6, W, 24):
        b.put(b.rect(x, 89, x + 13, 91), C('d8c79c'), .45)
    # truck
    tx, ty = 14, 84
    fr = b.rect(tx, ty - 10, tx + 116, ty - 6)
    b.ink(fr)
    b.put(fr, C('3a4052'), .3)
    container(b, tx + 1, ty - 41, 84, 31, C('c2552c'))
    tm = text_mask(b, 'FREIGHT', tx + 22, ty - 30)
    b.put(tm, C('f4e3bd'), .8, emi=C('f4e3bd') * .3)
    cab = b.poly([(tx + 89, ty - 8), (tx + 89, ty - 37), (tx + 106, ty - 37), (tx + 112, ty - 23), (tx + 120, ty - 20), (tx + 120, ty - 8)])
    b.ink(cab)
    b.put(cab, C('33496f') * np.where(b.Y > ty - 15, .7, 1.0)[..., None], .6)
    b.put(b.rect(tx + 89, ty - 37, tx + 106, ty - 35), C('8fb0d8'), .9)
    wn = b.poly([(tx + 97, ty - 33), (tx + 105, ty - 33), (tx + 109, ty - 23), (tx + 97, ty - 23)])
    b.ink(wn)
    glow_glass(b, wn, ty - 36, ty - 20, 3, .9)
    b.put(b.rect(tx + 95, ty - 20, tx + 96, ty - 10), INK, 0)
    b.put(b.rect(tx + 86, ty - 44, tx + 88, ty - 12), C('9aa7b8'), .9)
    for x in (tx + 12, tx + 25, tx + 38, tx + 76, tx + 108):
        for rr, cc in ((7.2, INK), (6.2, C('20242f')), (3.2, C('7d8aa0')), (1.3, C('20242f'))):
            b.put(b.ell(x, ty - 4, rr, rr), cc, .5)
    hl = b.rect(tx + 117, ty - 15, tx + 121, ty - 11)
    b.put(hl, INK, 0, 0, emi=C('fff6cf'))
    beamm = b.poly([(tx + 121, ty - 14), (W, ty - 19), (W, ty + 7), (tx + 121, ty - 11)])
    b.lights += [(tx + 130, ty - 4, 46, 1.2, ty - 2), (tx + 103, ty - 26, 16, .5, ty - 2)]
    rgb = b.render(ground=road)
    fade = np.clip(1 - (b.X - tx - 121) / 40, 0, 1) * .36
    fade = np.floor(fade * 9 + bayer(H, W) * .8) / 9
    rgb = np.where(beamm[..., None], rgb + C('ffdf9a') * fade[..., None], rgb)
    return to_img(reduce_colours(np.where(b.a[..., None], np.clip(rgb, 0, 1), sk), 80))


def portrait_card(W=72, H=90):
    """The skeleton and his raven in the dead forest, moon behind them."""
    sk, _ = sky(W, H, 70, 38, 36, 23, 14)
    b = Buf(W, H)
    b.z[:] = b.Y
    forest(b, 72, 5, ((-6, 40, 56, 12, '232b3e', '3a4560', .2), (2, 34, 48, 16, '121624', '252d41', .3)), moon_x=38)
    clear = (np.abs(b.X - 38) < 15 - (b.Y - 60) * .2) & (b.Y < 62)
    b.a &= ~clear
    for x, h, sd, side in ((-2, 92, 4, 1), (72, 96, 12, -1)):
        p, y = dead_tree(110, h, sd, side, C('07080f'), C('39435c'))
        b.blit(p, x - 55, 84 - y, 84)
    fl = b.rect(0, 73, W, H)
    cob, _ = cobbles(W, H, 36, 60, 90, 12, 8)
    b.put(fl, cob, .4)
    b.lights.append((46, 62, 34, 1.0, 80))
    rgb = b.render(ground=fl)
    full = np.where(b.a[..., None], rgb, sk)
    full[84, 24:44] *= .4
    for k, x0, y0 in ((reaper_frames()[0], 25, 55), (raven_frames()[0], 3, 72)):
        k = k.astype(float) / 255
        h, w = k.shape[:2]
        m = k[..., 3] > 0
        full[y0:y0 + h, x0:x0 + w][m] = k[..., :3][m]
    return to_img(reduce_colours(full, 64))


def frame():
    """Nine-slice window frame: dark timber, iron corners. 48 x 48, slice 16."""
    b = Buf(48, 48)
    a = b.rect(0, 0, 48, 48) & ~(b.rect(0, 0, 2, 2) | b.rect(46, 0, 48, 2) | b.rect(0, 46, 2, 48) | b.rect(46, 46, 48, 48))
    b.put(a, INK, 0, 0, emi=INK)
    w = b.rect(1, 1, 47, 47) & a & ~(b.rect(1, 1, 3, 3) | b.rect(45, 1, 47, 3) | b.rect(1, 45, 3, 47) | b.rect(45, 45, 47, 47))
    tim = [C('120c0c'), C('2e211d'), C('433028'), C('6a4b3a')]
    ring = np.minimum(np.minimum(b.X, 47 - b.X), np.minimum(b.Y, 47 - b.Y))
    for r, c in ((1, 3), (2, 2), (3, 2), (4, 1), (5, 0)):
        b.put(w & (ring == r), INK, 0, 0, emi=tim[c])
    grain = (hash2(b.X // 4, b.Y // 4, 4) > .8) & w & ((ring == 2) | (ring == 3))
    b.emi[grain] = tim[1]
    b.put(a & (ring == 6), INK, 0, 0, emi=C('05070f'))
    b.put(a & (ring > 6), INK, 0, 0, emi=C('0a0c15'))
    b.put(a & (ring == 7), INK, 0, 0, emi=C('171b2a'))
    for cx, cy in ((0, 0), (36, 0), (0, 36), (36, 36)):       # iron corners
        m = b.rect(cx, cy, cx + 12, cy + 12) & a & (ring < 7)
        b.put(m, INK, 0, 0, emi=C('2b3243'))
        b.put(m & (ring == 1), INK, 0, 0, emi=C('66718a'))
        b.put(m & ((ring == 0) | (ring == 6)), INK, 0, 0, emi=INK)
        for q in (cx, cx + 11):
            b.put(m & (b.X == q) & (ring > 0) & (q not in (0, 47)), INK, 0, 0, emi=C('11141e'))
        for q in (cy, cy + 11):
            b.put(m & (b.Y == q) & (ring > 0) & (q not in (0, 47)), INK, 0, 0, emi=C('11141e'))
        rx, ry = (4 if cx == 0 else 42), (4 if cy == 0 else 42)
        b.put(b.rect(rx, ry, rx + 2, ry + 2), INK, 0, 0, emi=C('b06a2a'))
    return to_img(b.emi, a)


def room(W=400, H=250):
    """Behind every window: a stone room lit by two lanterns."""
    b = Buf(W, H)
    b.z[:] = 50
    b.put(b.rect(0, 0, W, H), bricks(b, C('5c6573'), 9, 19, 8, .5, .4), .06)
    for x in (0, 62, W - 72, W - 10):
        beam(b, x, 0, x + 10, H - 34, TIMBER * .9, .1)
    beam(b, 0, 12, W, 22, TIMBER, .1)
    b.shade(b.rect(0, 22, W, 27), .5)
    fl = b.rect(0, H - 36, W, H)
    b.put(fl, planks(b, C('5d4634'), 9, False, 6), .15)
    b.shade(b.rect(0, H - 36, W, H - 33), .4)
    for x in (34, W - 36):
        b.put(b.rect(x, 22, x + 1, 76), C('3a3f52'), .3)
        lamp, _ = lamppost()
        lamp.a &= lamp.Y < 18
        lamp.lights = [(11, 11, 120, .8)]
        b.blit(lamp, x - 11, 74, 50)
    for x, sd in ((14, 2), (W - 34, 5)):
        crate(b, x, H - 20, 24, 19, sd)
    barrel(b, 42, H - 18, 14, 19)
    barrel(b, W - 60, H - 18, 14, 19)
    b.lights = [(*q[:4], 50) for q in b.lights]
    return to_img(reduce_colours(b.render() * .78, 64))


def favicon():
    b = Buf(32, 32)
    bg = b.rect(1, 1, 31, 31) & ~(b.rect(1, 1, 3, 3) | b.rect(29, 1, 31, 3) | b.rect(1, 29, 3, 31) | b.rect(29, 29, 31, 31))
    b.put(bg, INK, 0, 0, emi=C('0c0f1b'))
    b.put(b.ell(19, 12, 8, 8), INK, 0, 0, emi=C('e0d7b6'))
    m = b.rect(4, 25, 28, 31)
    for cx, top, w in ((8, 17, 3), (15, 12, 4), (23, 19, 3)):      # needle spires
        m |= b.rect(cx - w, top, cx + w, 31) | b.poly([(cx - w - 1, top), (cx + w, top), (cx, top - 11), (cx - 1, top - 11)])
    b.put(m & bg, INK, 0, 0, emi=C('04050a'))
    for x, y in ((7, 20), (22, 22), (14, 17)):
        b.put(b.rect(x, y, x + 2, y + 3), INK, 0, 0, emi=C('e0531c'))
    return to_img(b.emi, bg)


def clouds():
    return [cloud(150, 20, 5), cloud(110, 15, 11), cloud(190, 24, 23)]


def build(save):
    save(strip(reaper_frames()), 'reaper')
    save(strip(raven_frames()), 'raven')
    save(branch_corner(150, 84, 11), 'bough-left')
    save(branch_corner(170, 74, 31, True), 'bough-right')
    save(brush_corner(120, 30, 5), 'brush-left')
    save(brush_corner(140, 32, 9, True), 'brush-right')
    save(cover_checko(), 'cover-checko')
    save(cover_vitalsync(), 'cover-vitalsync')
    save(cover_freight(), 'cover-freight')
    save(portrait_card(), 'portrait')
    save(frame(), 'frame')
    save(room(), 'room')
    for i, c in enumerate(clouds()):
        save(c, f'cloud-{i}')
    from pathlib import Path
    favicon().resize((64, 64), Image.NEAREST).save(Path(__file__).resolve().parent.parent / 'public' / 'favicon.png')
