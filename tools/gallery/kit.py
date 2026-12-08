"""Paper-cut design kit: compose one wedge with shapely, export as `cut` elements for 一剪团花."""
import json, math, os
import numpy as np
from shapely.geometry import Polygon, Point, LineString, MultiPolygon, GeometryCollection
from shapely.ops import unary_union
from shapely import affinity
from PIL import Image, ImageDraw, ImageFont

R = 100.0
pi = math.pi
HERE = os.path.dirname(os.path.abspath(__file__))
SIL = json.load(open(os.path.join(HERE, 'zod', 'sil.json')))
EYES = dict(rat=(.25, .27), ox=(.17, .22), tiger=(.14, .31), rabbit=(.21, .43), dragon=(.24, .2), snake=(.12, .33),
            horse=(.1, .25), goat=(.25, .38), monkey=(.2, .4), rooster=(.17, .3), dog2=(.13, .17), pig=(.15, .42))


def poly(pts):
    g = Polygon(pts).buffer(0)
    return g


# ---------- unit shapes (centred on 0, max extent about 1, "up" = -y = outward) ----------
def zoo(name):
    return poly([(x - .5, y - .5) for x, y in SIL[name]])


def circle(d=1.0):
    return Point(0, 0).buffer(d / 2, 32)


def polarshape(f, n=120):
    return poly([(f(t) * math.cos(t), f(t) * math.sin(t)) for t in np.linspace(0, 2 * pi, n, endpoint=False)])


def petal():
    return poly([(.3 * math.sin(t) * (1 - .45 * max(0, math.cos(t))), -.5 * math.cos(t)) for t in np.linspace(0, 2 * pi, 60, endpoint=False)])


def leaf(w=.17):
    return poly([(w * math.sin(pi * t), .5 - t) for t in np.linspace(0, 1, 24)] + [(-w * math.sin(pi * t), .5 - t) for t in np.linspace(1, 0, 24)][1:-1])


def drop():
    return poly([(.5 * math.sin(t) * abs(math.sin(t / 2)) ** 1.3, -.5 * math.cos(t)) for t in np.linspace(0, 2 * pi, 60, endpoint=False)])


def star(n=5, inner=.4):
    return poly([((.5 if i % 2 == 0 else .5 * inner) * math.cos(-pi / 2 + i * pi / n), (.5 if i % 2 == 0 else .5 * inner) * math.sin(-pi / 2 + i * pi / n)) for i in range(2 * n)])


def plum(n=5):
    return polarshape(lambda t: .34 + .16 * math.cos(n * (t + pi / 2)))


def crescent(th=.3):
    a = [(.5 * math.cos(t), -.5 * math.sin(t)) for t in np.linspace(0, pi, 30)]
    b = [(.47 * math.cos(t), -(.5 - th) * math.sin(t)) for t in np.linspace(pi, 0, 30)]
    return poly(a + b)


def diamond(w=.24):
    return poly([(0, -.5), (w, 0), (0, .5), (-w, 0)])


def tri(w=.13):
    return poly([(0, -.5), (w, .5), (-w, .5)])


def heart():
    return poly([(16 * math.sin(t) ** 3 / 34, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 34 - .02) for t in np.linspace(0, 2 * pi, 64, endpoint=False)])


def cloud():
    return unary_union([Point(-.21, .08).buffer(.2), Point(.21, .08).buffer(.2), Point(0, -.14).buffer(.25)])


def gourd():
    return unary_union([Point(0, -.24).buffer(.15), Point(0, .12).buffer(.26), poly([(-.03, -.5), (.03, -.5), (.03, -.3), (-.03, -.3)])])


def peach():
    return affinity.scale(heart(), 1, -1, origin=(0, 0))


def coin(off=.8):
    """铜钱纹: four lens cuts leaving a square-ish star of paper in a ring."""
    c = circle(1.0)
    out = []
    for k in range(4):
        t = k * pi / 2
        lens = c.intersection(Point(off * math.cos(t), off * math.sin(t)).buffer(.5))
        out.append(lens)
    return unary_union(out)


_GL = {}


def glyph(ch, font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', bridge=True):
    """Font glyph as unit shape (height 1). Holes get a stencil bridge so nothing falls out."""
    import cv2
    key = (ch, font, bridge)
    if key in _GL:
        return _GL[key]
    f = ImageFont.truetype(font, 400)
    im = Image.new('L', (700, 700), 0)
    ImageDraw.Draw(im).text((150, 100), ch, font=f, fill=255)
    m = (np.array(im) > 128).astype(np.uint8)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    ext, holes = [], []
    for c, hh in zip(cs, hier[0]):
        if len(c) < 8:
            continue
        p = poly(cv2.approxPolyDP(c, 1.2, True)[:, 0, :].astype(float))
        (ext if hh[3] < 0 else holes).append(p)
    g = unary_union(ext)
    for h in holes:
        g = g.difference(h)
    if bridge:
        for h in holes:
            cx, cy = h.centroid.x, h.centroid.y
            g = g.difference(poly([(cx - 9, cy), (cx + 9, cy), (cx + 9, cy + 400), (cx - 9, cy + 400)]))
    x0, y0, x1, y1 = g.bounds
    s = max(x1 - x0, y1 - y0)
    g = affinity.translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2)
    g = affinity.scale(g, 1 / s, 1 / s, origin=(0, 0))
    _GL[key] = g
    return g


# ---------- wedge ----------
class Wedge:
    def __init__(s, n):
        s.n = n
        s.h = pi / (2 * n)
        s.items = []  # (geom, note)

    def P(s, r, a):
        th = -pi / 2 + a * s.h
        return (r * R * math.cos(th), r * R * math.sin(th))

    def put(s, g, r, a, size, rot=0, flip=False):
        """Place unit shape g with centre at (r,a), `size` = extent as fraction of R, up pointing outward (+rot deg)."""
        if flip:
            g = affinity.scale(g, -1, 1, origin=(0, 0))
        th = -pi / 2 + a * s.h
        g = affinity.scale(g, size * R, size * R, origin=(0, 0))
        g = affinity.rotate(g, math.degrees(th + pi / 2) + rot, origin=(0, 0))
        x, y = s.P(r, a)
        return affinity.translate(g, x, y)

    def sector(s, r1, r2, a1, a2, k=40):
        pts = [s.P(r2, a1 + (a2 - a1) * i / k) for i in range(k + 1)] + [s.P(r1, a2 - (a2 - a1) * i / k) for i in range(k + 1)]
        return poly(pts)

    def wedge(s, ex=1.0, rmax=1.0):
        return poly([(0, 0)] + [s.P(rmax, -ex + 2 * ex * i / 60) for i in range(61)])

    def outside(s, f, k=160):
        """Everything beyond the outline r=f(a)."""
        A = np.linspace(-1.25, 1.25, k)
        return poly([s.P(f(a), a) for a in A] + [s.P(1.3, a) for a in A[::-1]])

    def outside_xy(s, pts):
        """Outline given as cartesian polyline from a=-1 side to a=+1 side."""
        A = np.linspace(1.25, -1.25, 40)
        return poly(list(pts) + [s.P(1.3, a) for a in A])

    def curve(s, pts, k=14):
        cp = [s.P(r, a) for r, a in pts]
        g = lambda i: cp[max(0, min(len(cp) - 1, i))]
        c = []
        for i in range(len(cp) - 1):
            for j in range(k):
                t = j / k
                p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
                c.append(tuple(.5 * (2 * p1[d] + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t ** 3) for d in (0, 1)))
        c.append(cp[-1])
        return c

    def ribbon(s, c, w, prof=None):
        """Variable-width band along cartesian polyline c. prof(t)->0..1 width factor."""
        n = len(c)
        L, Rr = [], []
        for i in range(n):
            a, b = c[max(0, i - 1)], c[min(n - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dy) or 1
            t = i / (n - 1)
            hw = w * R / 2 * (prof(t) if prof else 1)
            L.append((c[i][0] - dy / l * hw, c[i][1] + dx / l * hw))
            Rr.append((c[i][0] + dy / l * hw, c[i][1] - dx / l * hw))
        return poly(L + Rr[::-1])

    def stroke(s, pts, w=.02, curl=0, curlsize=.06, taper=(True, True), turns=1.3):
        c = s.curve(pts)
        if curl:
            x, y = c[-1]
            px, py = c[-2]
            hd = math.atan2(y - py, x - px)
            rc = curlsize * R
            T = pi * turns
            for i in range(1, 41):
                t = i / 40
                rad = rc * (1 - .65 * t)
                dh = T / 40 * curl
                hd += dh
                ds = abs(dh) * rad
                x += math.cos(hd) * ds
                y += math.sin(hd) * ds
                c.append((x, y))

        def prof(t):
            v = 1.0
            if taper[0]:
                v = min(v, min(1, t * 5) ** .7)
            if taper[1]:
                v = min(v, min(1, (1 - t) * (3 if curl else 5)) ** .7)
            return max(.14, v)
        return s.ribbon(c, w, prof)

    def arc(s, r, a1, a2, w=.014, taper=True):
        return s.stroke([(r, a1 + (a2 - a1) * i / 6) for i in range(7)], w, taper=(taper, taper))

    def add(s, g, note):
        if g is None or g.is_empty:
            return s
        s.items.append((g, note))
        return s

    # ---------- composite helpers ----------
    def yang(s, window, figure, eye=None, grow=.6):
        """阳刻: cut the window but leave the figure standing in it."""
        fig = figure.buffer(grow)
        g = window.difference(fig)
        if eye is not None:
            g = unary_union([g, eye])
        return g

    def figure(s, name, r, a, size, rot=0, flip=False, eye=True, eyesize=.045):
        g = s.put(zoo(name), r, a, size, rot, flip)
        e = None
        if eye and name in EYES:
            ex, ey = EYES[name]
            e = s.put(affinity.translate(circle(eyesize / size if size else .05), ex - .5, ey - .5), r, a, size, rot, flip)
        return g, e

    # ---------- export / preview ----------
    def cuts(s):
        return unary_union([g for g, _ in s.items])

    def export(s, title, meaning, cat, grp, turn=0, tol=.22):
        clip = poly([(0, 0)] + [s.P(1.19, -1.17 + 2.34 * i / 60) for i in range(61)])
        els = []
        for g, note in s.items:
            g = g.intersection(clip).simplify(tol)
            parts = [g] if isinstance(g, Polygon) else [p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon)]
            parts = [p for p in parts if p.area > .6]
            parts.sort(key=lambda p: -p.area)
            for p in parts:
                if p.interiors:
                    print('  ! hole inside cut (island):', title, note)
                pts = []
                for x, y in list(p.exterior.coords)[:-1]:
                    r = math.hypot(x, y) / R
                    a = (math.atan2(y, x) + pi / 2) / s.h if r > 1e-6 else 0
                    if a > pi / s.h:
                        a -= 2 * pi / s.h
                    pts.append([round(min(r, 1.2), 4), round(max(-1.2, min(1.2, a)), 4)])
                if len(pts) > 400:
                    print('  ! too many pts', title, note, len(pts))
                els.append({'type': 'cut', 'pts': pts, 'note': note})
        if len(els) > 70:
            print('  ! too many elements', title, len(els))
        d = {'title': title, 'meaning': meaning, 'petals': s.n, 'fixed': True, 'cat': cat, 'grp': grp, 'elements': els}
        if turn:
            d['turn'] = turn
        return d

    def paper(s):
        w = s.wedge()
        c = s.cuts().intersection(w)
        phi = -pi / 2 + s.h
        c2, s2 = math.cos(2 * phi), math.sin(2 * phi)
        m = affinity.affine_transform(c, [c2, s2, s2, -c2, 0, 0])
        pair = unary_union([c, m])
        allc = unary_union([affinity.rotate(pair, math.degrees(4 * s.h * k), origin=(0, 0)) for k in range(s.n)])
        return Point(0, 0).buffer(R, 128).difference(allc.buffer(.01))

    def check(s):
        p = s.paper()
        parts = [g for g in (p.geoms if hasattr(p, 'geoms') else [p]) if g.area > 2]
        er = p.buffer(-1.7)
        eparts = [g for g in (er.geoms if hasattr(er, 'geoms') else [er]) if g.area > 3]
        return len(parts) - 1, max(0, len(eparts) - len(parts)), p.area / (pi * R * R)

    def debug(s):
        p = s.paper()
        parts = sorted([g for g in (p.geoms if hasattr(p, 'geoms') else [p]) if g.area > 2], key=lambda g: -g.area)
        return [(round(g.area), round(math.hypot(g.centroid.x, g.centroid.y) / R, 2), round(math.degrees(math.atan2(g.centroid.y, g.centroid.x)))) for g in parts[1:]]

    def render(s, size=420, turn=0):
        p = s.paper()
        if turn:
            p = affinity.rotate(p, math.degrees(turn), origin=(0, 0))
        S = 3
        im = Image.new('RGB', (size * S, size * S), '#f3ece0')
        d = ImageDraw.Draw(im)
        k = size * S / (2 * R * 1.04)
        T = lambda x, y: (size * S / 2 + x * k, size * S / 2 + y * k)
        for g in (p.geoms if hasattr(p, 'geoms') else [p]):
            d.polygon([T(x, y) for x, y in g.exterior.coords], fill='#c3172b')
            for h in g.interiors:
                d.polygon([T(x, y) for x, y in h.coords], fill='#f3ece0')
        return im.resize((size, size), Image.LANCZOS)


def sheet(ws, path, cols=4, size=420):
    """ws: list of (title, Wedge, turn)."""
    rows = (len(ws) + cols - 1) // cols
    W = Image.new('RGB', (cols * size, rows * (size + 22)), '#f3ece0')
    D = ImageDraw.Draw(W)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    for i, (t, w, turn) in enumerate(ws):
        x, y = (i % cols) * size, (i // cols) * (size + 22)
        W.paste(w.render(size, turn), (x, y))
        isl, thin, pct = w.check()
        D.text((x + 8, y + size + 2), f'#{i} n={w.n} isl={isl} thin={thin} paper={pct:.0%} els={len(w.items)}', fill='black' if not isl and not thin else 'red', font=f)
    W.save(path)
