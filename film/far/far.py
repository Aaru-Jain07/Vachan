# The far city behind the street, built as real buildings: old RCC blocks, newer towers, a site with a crane.
# Every building gets its own plaster, window rhythm, balconies, grilles, water tanks and a few lit flats.
FQ = random.Random(2027)

def plaster(name, col, age=1.0, streak=1.0, clean=False):
    if name in MM: return MM[name]
    g = N(name); P = g.n('NewGeometry').outputs['Position']; xyz = g.n('SeparateXYZ', i={0: P}).outputs
    base = lin(col)
    big = g.noise(P, .09, 4, .6)                                                   # patches of repaint
    c = g.mix(g.ramp(big, .3, .75), base, tuple(min(1, x*1.18) for x in base[:3]) + (1,))
    fine = g.noise(P, 2.2, 6, .65)
    c = g.mix(g.math('MULTIPLY', g.ramp(fine, .35, .8), .35), c, tuple(x*.72 for x in base[:3]) + (1,))
    st = g.noise(g.n('Mapping', i={'Vector': P, 'Scale': (3.1, 3.1, .16)}).outputs[0], 1.3, 5, .6)   # monsoon streaks
    s1 = g.math('MULTIPLY', g.ramp(st, .48 if not clean else .58, .78), .62*age*streak)
    fr = g.math('FRACT', g.math('DIVIDE', xyz[2], 3.0)); under = g.math('MULTIPLY', g.ramp(fr, .55, 0.0), .5*age)  # darker just below each slab
    c = g.mix(g.math('MAXIMUM', s1, under), c, lin('#2d2924'))
    foot = g.math('MULTIPLY', g.ramp(xyz[2], 4.0, .2), .55*age); c = g.mix(foot, c, lin('#38322a'))
    moss = g.math('MULTIPLY', g.ramp(g.noise(P, .7, 5), .58, .74), .45*age*(0 if clean else 1)); c = g.mix(moss, c, lin('#3a3b28'))
    g.l(c, g.b.inputs['Base Color']); g.l(g.math('ADD', .78, g.math('MULTIPLY', fine, .2)), g.b.inputs['Roughness'])
    B = g.n('Bump', i={'Height': fine, 'Distance': .02, 'Strength': .25}); g.l(B.outputs[0], g.b.inputs['Normal'])
    MM[name] = g.m; return g.m

def darkglass(name='fglass'):
    if name in MM: return MM[name]
    g = N(name); P = g.n('NewGeometry').outputs['Position']
    g.l(g.mix(g.noise(P, .6, 3), lin('#0b0d0f'), lin('#23272a')), g.b.inputs['Base Color']); g.b.inputs['Roughness'].default_value = .12; g.b.inputs['Metallic'].default_value = .2
    MM[name] = g.m; return g.m

def roomlight(name, col, e, curtain=None):
    """A lit room seen from far away: light falls off from the ceiling, a curtain tints part of it."""
    if name in MM: return MM[name]
    g = N(name); P = g.n('NewGeometry').outputs['Position']; xyz = g.n('SeparateXYZ', i={0: P}).outputs
    fz = g.math('FRACT', g.math('DIVIDE', xyz[2], 3.0)); fall = g.ramp(fz, .1, .95)
    tint = lin(col)
    if curtain:
        cn = g.ramp(g.noise(g.n('Mapping', i={'Vector': P, 'Scale': (1.0, 1.0, .05)}).outputs[0], 1.6, 2), .42, .58)
        tint = g.mix(cn, lin(col), tuple(a*b*1.4 for a, b in zip(lin(col)[:3], lin(curtain)[:3])) + (1,))
    s = g.math('MULTIPLY', g.math('ADD', .35, g.math('MULTIPLY', fall, .9)), e)
    em = g.n('Emission', i={'Color': tint, 'Strength': s}); g.l(em.outputs[0], g.o.inputs[0])
    MM[name] = g.m; return g.m

LIGHTS = [('#ffc684', 5.5, None), ('#ffc684', 4.5, '#c9623a'), ('#f4f1e4', 6.5, None), ('#eef2ff', 7.5, None), ('#ffd8a0', 3.8, '#e4cf9a'),
          ('#ffb36a', 3.0, '#a33a2a'), ('#f4f1e4', 5.0, '#6f8f6a'), ('#a9c0ff', 2.2, None), ('#ffe2b5', 4.0, '#e9e1cf')]
def lit_mat(q):
    k = q.randrange(len(LIGHTS)); c, e, cu = LIGHTS[k]; return roomlight('rl%d' % k, c, e, cu)

class Bd:                                                    # a building's own frame: front face on local y=0, facing -y
    def __init__(s, x, y, yaw): s.x, s.y, s.yaw, s.c, s.s = x, y, yaw, math.cos(yaw), math.sin(yaw)
    def P(s, lx, ly): return s.x + lx*s.c - ly*s.s, s.y + lx*s.s + ly*s.c
    def box(s, m, lx, ly, lz, w, d, h): X, Y = s.P(lx, ly); box(m, X, Y, lz, w, d, h, s.yaw)
    def cyl(s, m, lx, ly, lz, r, h, seg=12): X, Y = s.P(lx, ly); lathe(m, [(0, 0), (r, 0), (r, h), (r*.85, h+r*.25), (0, h+r*.3)], X, Y, lz, seg)
    def tube(s, m, pts, r, seg=4): tube(m, [(*s.P(a, b), c) for a, b, c in pts], r, seg, 0)

def holes_wall(b, m, x0, x1, z0, z1, holes, t=.25):         # holes: (x, z, w, h) in the building's frame
    xs = sorted({x0, x1, *[h[0]-h[2]/2 for h in holes], *[h[0]+h[2]/2 for h in holes]}); zs = sorted({z0, z1, *[h[1] for h in holes], *[h[1]+h[3] for h in holes]})
    for a, c in zip(xs, xs[1:]):
        for lo, hi in zip(zs, zs[1:]):
            mx, mz = (a+c)/2, (lo+hi)/2
            if not any(abs(mx-h[0]) < h[2]/2 and h[1] < mz < h[1]+h[3] for h in holes): b.box(m, mx, t/2, lo, c-a, t, hi-lo)

def opening(b, x, z, w, h, q, litp, grille=True, deep=.55, mat=None):
    """Glass or a lit room behind a hole, with frames, sometimes a box grille and a sunshade."""
    L = mat if mat is not None else (lit_mat(q) if q.random() < litp else None)
    b.box(L or darkglass(), x, deep, z, w, .04, h)
    fr = P_['iron'] if q.random() < .5 else P_['white']; n = 1 if w < 1.2 else 2 if w < 2.2 else 3
    for k in range(n): b.box(fr, x - w/2 + (k+1)*w/(n+1), .12, z, .05, .05, h)
    b.box(fr, x, .12, z + h*.62, w, .05, .05)
    if grille and q.random() < .6:
        D = q.choice([.12, .35, .45]); m = P_['iron'] if q.random() < .7 else P_['rust']
        for k in range(7): b.box(m, x - w/2 + k*w/6, -D, z - .05, .025, .025, h + .1)
        for k in range(4): b.box(m, x, -D, z - .05 + k*(h+.1)/3, w + .05, .025, .025)
        if D > .3:
            b.box(m, x, -D/2, z - .06, w + .05, D, .03)
            if q.random() < .4: b.box(flat('fpot', '#7a3d28', .9), x + q.uniform(-.3, .3)*w, -D*.6, z, .25, .2, .22)
    if q.random() < .75: b.box(P_['slab'], x, -.25, z + h + .05, w + .4, .55, .07)          # chajja
    if q.random() < .1 and L: b.box(cloth('fcl%d' % q.randrange(4), q.choice(['#8c3531', '#cfc8b6', '#3f5a52', '#b08a4c']), .5), x, -.3, z + h*.55, w*.9, .02, h*.5)
    return L

CLC = ['#8c3531', '#cfc8b6', '#3f5a52', '#b08a4c', '#5f4458', '#ddd6c8']
def old_block(x, y, yaw, w, d, nf, seed, col):
    q = random.Random(seed); b = Bd(x, y, yaw); FH2 = 3.0; base = 3.4
    m = plaster('fp%d' % seed, col, age=q.uniform(.7, 1.15)); bay = q.choice([2.9, 3.2, 3.6]); nb = max(2, int(w/bay)); w = nb*bay; x0 = -w/2
    litp = q.uniform(.12, .38); stair = q.randrange(nb) if nb > 2 else -1; style = q.random()
    for i in range(nb):                                            # ground floor: shops with shutters, a few lit
        cx = x0 + bay*(i+.5); s = q.random()
        b.box(P_['shut'] if s < .4 else P_['shut2'] if s < .7 else (lit_mat(q) if q.random() < .5 else darkglass()), cx, .3, .1, bay - .5, .05, 2.7)
        b.box(m, cx - bay/2 + .12, .12, 0, .24, .24, base)
        if q.random() < .55: b.box(flat('fsg%d' % (seed % 5), q.choice(['#b8362c', '#e2c23a', '#2f5d8a', '#dcd6c5', '#2f6b4a']), .5, em=.25 if q.random() < .5 else 0), cx, -.32, 2.75, bay - .7, .06, .55)
    b.box(m, w/2 - .12, .12, 0, .24, .24, base); b.box(P_['slab'], 0, -.3, base - .25, w + .3, .75, .14); b.box(m, 0, .32, 2.8, w, .1, base - 2.8)
    for f in range(nf):
        z = base + f*FH2; holes = []
        for i in range(nb):
            cx = x0 + bay*(i+.5)
            if i == stair:                                         # staircase: small window, tube light on every landing
                holes.append((cx, z + 1.3, .9, 1.1)); opening(b, cx, z + 1.3, .9, 1.1, q, 0, False, mat=roomlight('stairl', '#eef2ff', 4.5) if q.random() < .8 else None); continue
            kind = 'bal' if (style < .5 and (i + f) % 2 == 0) or (style >= .5 and i % 3 == 1) else 'win'
            if kind == 'bal':
                bw = bay - .5; holes.append((cx, z + .05, bw - .4, 2.35)); opening(b, cx, z + .05, bw - .4, 2.35, q, litp, False, deep=1.6)
                D = q.uniform(.9, 1.3); b.box(P_['slab'], cx, -D/2, z - .14, bw + .1, D, .14)
                if q.random() < .45:                               # enclosed with a grille
                    mm = P_['iron'] if q.random() < .6 else P_['rust']
                    for k in range(9): b.box(mm, cx - bw/2 + k*bw/8, -D, z, .025, .025, 2.4)
                    for k in range(5): b.box(mm, cx, -D, z + k*.6, bw, .025, .025)
                else:
                    b.box(m if q.random() < .6 else P_['slab'], cx, -D + .06, z, bw + .1, .12, 1.0)
                for k in range(q.randrange(0, 4)): b.box(cloth('fcl%d' % q.randrange(4), q.choice(CLC), .4), cx - bw*.35 + k*.45, -D*.6, z + 1.25 + q.uniform(0, .3), .35, .02, q.uniform(.5, .9))
                if q.random() < .5: b.box(flat('fpot', '#7a3d28', .9), cx + q.uniform(-.4, .4)*bw, -D + .2, z + 1.0, .22, .18, .2)
            else:
                ww = bay - 1.3 if bay > 3 else bay - 1.0; holes.append((cx, z + .9, ww, 1.4)); opening(b, cx, z + .9, ww, 1.4, q, litp)
                if q.random() < .45: b.box(P_['white'], cx + q.choice((-1, 1))*(ww/2 + .35), -.18, z + .35, .8, .3, .55)
        holes_wall(b, m, x0, -x0, z, z + FH2, holes); b.box(P_['slab'], 0, .02, z - .14, w + .1, .3, .14)
    H = base + nf*FH2
    for s in (-1, 1): b.box(m, s*(w/2 - .12), d/2, 0, .25, d, H)
    b.box(m, 0, d - .12, 0, w, .25, H); b.box(P_['slab'], 0, d/2, H, w + .3, d + .3, .16); b.box(m, 0, .1, H + .16, w + .2, .2, .9); b.box(m, 0, d - .1, H + .16, w + .2, .2, .9)
    for s in (-1, 1): b.box(m, s*(w/2 - .05), d/2, H + .16, .2, d, .9)
    for f in range(nf):                                            # side wall: a few small windows and pipes
        for k in range(q.randrange(0, 3)):
            X, Y = b.P(w/2 + .02, q.uniform(1.5, d - 1.5)); box(lit_mat(q) if q.random() < litp*.6 else darkglass(), X, Y, base + f*FH2 + 1.2, .04, .8, .9, yaw)
    for k in range(q.randrange(2, 5)): b.box(P_['pvcb'] if q.random() < .5 else P_['pvc'], x0 + q.uniform(.2, .95)*w, -.08, 0, .1, .1, H)
    sx = x0 + bay*(stair + .5) if stair >= 0 else 0               # roof: stair head, black tanks, a tin shed, a dish
    b.box(m, sx, 2.5, H, 3.2, 4.5, 2.7); b.box(P_['slab'], sx, 2.5, H + 2.7, 3.6, 4.9, .12)
    for k in range(q.randrange(1, 5)):
        tx = sx + q.uniform(-1.2, 1.2) if k == 0 else x0 + q.uniform(.1, .9)*w; ty = q.uniform(1.5, d - 1.5); zt = H + 2.82 if k == 0 else H + .16
        if k:
            for a in (-1, 1):
                for c2 in (-1, 1): b.box(P_['iron'], tx + a*.6, ty + c2*.6, zt, .06, .06, 1.4)
            zt += 1.4
        b.cyl(P_['tank'], tx, ty, zt, q.uniform(.55, .8), q.uniform(1.0, 1.5), 14)
    if q.random() < .6: tx = x0 + q.uniform(.1, .7)*w; b.box(m, tx, d*.6, H + .16, 3.5, 3.0, 2.2); b.box(P_['rust'], tx, d*.6, H + 2.36, 3.9, 3.4, .06)
    if q.random() < .5: X, Y = b.P(x0 + q.uniform(.2, .8)*w, 1.0); lathe(P_['white'], [(0, 0), (.1, .01), (.25, .05), (.38, .12)], X, Y, H + 1.1, 14)
    if q.random() < .4:
        for k in range(3): X = x0 + q.uniform(.2, .9)*w; b.tube(P_['iron'], [(X, 1, H), (X, 1, H + 3.2)], .02); b.tube(P_['iron'], [(X - .5, 1, H + 2.8), (X + .5, 1, H + 2.8)], .01)
    return H

def tower_b(x, y, yaw, w, d, nf, seed, col, accent):
    q = random.Random(seed); b = Bd(x, y, yaw); FH2 = 3.0; base = 6.0
    m = plaster('ft%d' % seed, col, age=q.uniform(.25, .6), streak=.8, clean=True); ac = plaster('fa%d' % seed, accent, age=.35, streak=.7, clean=True)
    gl = P_['glass']; al = flat('fal', '#3b3936', .4, .5)
    bay = q.choice([3.4, 3.8, 4.2]); nb = max(3, int(w/bay)); w = nb*bay; x0 = -w/2; litp = q.uniform(.1, .3); fins = q.random() < .5
    b.box(m, 0, d/2, 0, w + .4, d, base)                                                 # podium: parking and lobby
    for i in range(nb): b.box(darkglass() if i % 2 else flat('fpk', '#141312', .9), x0 + bay*(i+.5), -.02, 3.2, bay - .6, .05, 2.2)
    b.box(lit_mat(q), 0, -.03, .2, bay*1.2, .05, 2.6)
    for f in range(nf):
        z = base + f*FH2; holes = []; flat_lit = [q.random() < litp for _ in range(nb)]
        for i in range(nb):
            cx = x0 + bay*(i+.5); ww = bay - .7
            holes.append((cx, z + .1, ww, 2.5)); opening(b, cx, z + .1, ww, 2.5, q, 0, False, deep=.9, mat=lit_mat(q) if flat_lit[i] else None)
            if (i + (f % 2)) % 2 == 0 or not fins:
                D = 1.3; b.box(m, cx, -D/2, z - .15, bay - .2, D, .17)
                if q.random() < .7: b.box(gl, cx, -D + .05, z + .02, bay - .3, .02, 1.05); b.box(al, cx, -D + .05, z + 1.05, bay - .3, .05, .05)
                else: b.box(ac, cx, -D + .06, z + .02, bay - .3, .12, 1.0)
                if q.random() < .25: b.box(cloth('fcl%d' % q.randrange(4), q.choice(CLC[:3]), .4), cx + q.uniform(-.8, .8), -D*.5, z + 1.6, q.uniform(.6, 1.4), .02, .6)
                if q.random() < .3: b.box(P_['white'], cx + bay*.32, -D + .5, z + .02, .8, .3, .55)
        holes_wall(b, m, x0, -x0, z, z + FH2, holes)
        if fins:
            for k in range(0, nb + 1, 2): b.box(ac, x0 + bay*k, -.4, z, .35, .8, FH2)
    H = base + nf*FH2
    for s in (-1, 1): b.box(m, s*(w/2 - .12), d/2, base, .25, d, H - base)
    b.box(m, 0, d - .12, base, w, .25, H - base); b.box(m, 0, d/2, H, w + .2, d + .2, .25)
    b.box(ac, 0, .2, H + .25, w + .3, .3, 1.3); b.box(m, w*.15, d/2, H + .25, w*.35, d*.5, 4.2); b.box(ac, w*.15, d/2 - d*.25 - .1, H + 3.0, w*.36, .25, 1.4)
    for s in (-1, 1):
        for f in range(nf):                                                           # side windows
            if q.random() < .55:
                X, Y = b.P(s*(w/2 + .02), q.uniform(2, d - 2)); box(lit_mat(q) if q.random() < litp*.7 else darkglass(), X, Y, base + f*FH2 + .9, .04, 1.4, 1.5, yaw)
    X, Y = b.P(w*.15, d/2); box(glow('avi', '#ff2a1a', 60), X, Y, H + 4.45, .35, .35, .3)
    return H

def site_b(x, y, yaw, w, d, nf, built, seed, crane=True):
    q = random.Random(seed); b = Bd(x, y, yaw); FH2 = 3.0; cc = plaster('fcc', '#9a958b', age=.35, streak=.5, clean=True)
    net = cloth('fnet', '#2f5a3a', .55); ply = flat('fply', '#8a6a44', .9); nx, ny = int(w/4.5), int(d/4.5)
    for f in range(nf):
        z = f*FH2
        if f >= built + 1: break
        for i in range(nx + 1):
            for j in range(ny + 1): b.box(cc, -w/2 + i*w/nx, j*d/ny, z, .45, .45, FH2 if f < built else 1.4)
        if f < built: b.box(cc, 0, d/2, z + FH2 - .2, w + .3, d + .3, .2)
        if 2 < f < built - 1 and q.random() < .8: b.box(net, 0, -.4, z, w + .6, .03, FH2)
        if f == built - 1:
            for _ in range(6): b.box(ply, -w/2 + q.uniform(0, w), q.uniform(0, d), z + FH2, 1.2, 2.4, .05)
    b.box(glow('fsw', '#eef2ff', 25), 0, d/2, built*FH2 - .6, 1, .1, .1)
    if not crane: return
    H = built*FH2 + 16; cx, cy = w/2 + 3, d/2; mast = flat('fcr', '#c7a22c', .5, .3)
    for a in (-1, 1):
        for c2 in (-1, 1): b.box(mast, cx + a*.8, cy + c2*.8, 0, .12, .12, H)
    for k in range(int(H/2)):
        b.box(mast, cx, cy - .8, k*2, 1.7, .06, .06); b.box(mast, cx, cy + .8, k*2, 1.7, .06, .06); b.box(mast, cx - .8, cy, k*2 + 1, .06, 1.7, .06); b.box(mast, cx + .8, cy, k*2 + 1, .06, 1.7, .06)
    rot = q.uniform(-.6, .6); J = Bd(*b.P(cx, cy), yaw + rot)
    J.box(mast, -14, 0, H, 34, .9, .12); J.box(mast, -14, 0, H + 1.6, 34, .25, .12)
    for k in range(17): J.box(mast, -30 + k*2, 0, H, .08, .08, 1.6)
    J.box(flat('fcw', '#5d5b57', .8), 9, 0, H - 1.0, 3, 1.6, 1.6); J.box(mast, 0, 0, H, 1.5, 1.5, 3.2); J.box(darkglass(), -1.3, 0, H - 1.2, 1.4, 1.4, 1.2)
    J.tube(P_['wire'], [(-22, 0, H), (-22, 0, H - 10)], .02); J.box(P_['iron'], -22, 0, H - 11, .5, .5, .8)
    X, Y = J.P(0, 0); box(glow('avi', '#ff2a1a', 60), X, Y, H + 3.3, .3, .3, .3); X, Y = J.P(-30.5, 0); box(glow('avi', '#ff2a1a', 60), X, Y, H + .1, .25, .25, .25)

def palm(x, y, h, seed):
    q = random.Random(seed); lean = q.uniform(-.25, .25)
    pts = [(x + lean*h*(t/6)**2, y, h*t/6) for t in range(7)]; tube(P_['bark'], pts, [.22, .2, .18, .17, .16, .15, .14], 8)
    tx, ty, tz = pts[-1]; fr = flat('ffr', '#3f5528', .8, var=.4)
    for k in range(13):
        a = k/13*tau + q.uniform(-.2, .2); L = q.uniform(3.2, 4.3); V = []; F = []
        for j in range(7):
            t = j/6; r = L*t; dz = .9*t - 2.6*t*t; wdt = .55*math.sin(math.pi*t) + .05
            cxp, cyp = tx + math.cos(a)*r, ty + math.sin(a)*r; nxp, nyp = -math.sin(a)*wdt, math.cos(a)*wdt
            V += [Vector((cxp + nxp, cyp + nyp, tz + dz - .1*t)), Vector((cxp - nxp, cyp - nyp, tz + dz - .1*t)), Vector((cxp, cyp, tz + dz + .15*math.sin(math.pi*t)))]
        for j in range(6): o = j*3; F += [(o, o + 3, o + 5, o + 2), (o + 2, o + 5, o + 4, o + 1)]
        add(fr, V, F, smooth=True)

def mast_tower(x, y, z0, h):
    m = flat('fmt', '#8d8a84', .4, .7)
    for a in (-1, 1):
        for c2 in (-1, 1): tube(m, [(x + a*.9, y + c2*.9, z0), (x + a*.3, y + c2*.3, z0 + h)], .05, 4, 0)
    for k in range(int(h/2.5)):
        s = .9 - .6*k*2.5/h; zz = z0 + k*2.5
        tube(m, [(x - s, y - s, zz), (x + s, y - s, zz), (x + s, y + s, zz), (x - s, y + s, zz), (x - s, y - s, zz)], .025, 4, 0)
    for k in range(3): box(flat('fant', '#cfcac0', .5), x + .35, y - .35, z0 + h - 2 - k*1.6, .35, .1, 1.2, k*2.1)
    box(glow('avi', '#ff2a1a', 60), x, y, z0 + h, .3, .3, .3)

def far2(stage):
    GR[0] = 'far'; q = FQ
    box(plaster('fgnd', '#5d564c', .6, .2), -150, 60, -.6, 900, 900, .25)
    oldc = ['#b09a7c', '#9f8f78', '#b8a487', '#8f8a80', '#a8927a', '#9c9b8f', '#b5a68e', '#a8846c', '#8d958c', '#b09a74', '#878e93', '#a08e7e']
    towc = [('#c9c2b4', '#7a746b'), ('#bdb7ab', '#4f5a63'), ('#cfc5b2', '#93623f'), ('#b4b6b2', '#434f57'), ('#c8bea9', '#86765f'), ('#bfb8ae', '#5e5b57')]
    sd = 100
    x = -130.                                   # first row behind the street: older 4 to 7 floor blocks, at slight angles
    while x < 140:
        w = q.uniform(11, 22); y = q.uniform(22, 38); nf = q.randrange(4, 8); sd += 1
        old_block(x + w/2, y, math.radians(q.uniform(-6, 6)), w, q.uniform(10, 14), nf, sd, q.choice(oldc)); x += w + q.uniform(2, 7)
    x = -140.                                   # second row: mixed
    while x < 160:
        w = q.uniform(13, 24); y = q.uniform(48, 80); sd += 1
        if q.random() < .4: tower_b(x + w/2, y, math.radians(q.uniform(-10, 10)), w, q.uniform(14, 18), q.randrange(11, 19), sd, *q.choice(towc))
        else: old_block(x + w/2, y, math.radians(q.uniform(-12, 12)), w, q.uniform(10, 14), q.randrange(5, 9), sd, q.choice(oldc))
        x += w + q.uniform(4, 12)
    x = -170.; built = False                     # far towers, taller and sparser, one still being built
    while x < 200:
        w = q.uniform(16, 28); y = q.uniform(100, 190); sd += 1
        if not built and x > -40: site_b(x + w/2, y, math.radians(q.uniform(-8, 8)), w, 16, 26, 17, sd); built = True
        else: tower_b(x + w/2, y, math.radians(q.uniform(-14, 14)), w, q.uniform(15, 20), q.randrange(18, 40), sd, *q.choice(towc))
        x += w + q.uniform(8, 26)
    yy = -38.                                    # down the street to the left: buildings turned to face the road
    while yy < 90:
        d = q.uniform(11, 20); sd += 1
        if q.random() < .7: old_block(-62 - q.uniform(0, 8), yy + d/2, math.radians(90 + q.uniform(-6, 6)), d, 11, q.randrange(4, 8), sd, q.choice(oldc))
        else: tower_b(-66 - q.uniform(0, 10), yy + d/2, math.radians(90 + q.uniform(-6, 6)), d, 15, q.randrange(12, 22), sd, *q.choice(towc))
        yy += d + q.uniform(2, 6)
    for xx in range(-120, -60, 14):              # the far side of the street, seen at the left edge
        w = q.uniform(11, 16); sd += 1; old_block(xx, -34, math.radians(180 + q.uniform(-5, 5)), w, 11, q.randrange(4, 7), sd, q.choice(oldc))
    for k in range(9): palm(q.uniform(-90, 60), q.uniform(40, 46) if k % 2 else q.uniform(84, 96), q.uniform(11, 16), 500 + k)
    mast_tower(-28, 58, 0, 36)
