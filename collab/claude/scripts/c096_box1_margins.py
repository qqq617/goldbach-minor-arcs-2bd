# Claude 096: independent margin checks for astra 530, 531, 534, 548 (linear forms, grid incl. vertices)
import itertools
import numpy as np
def rng2(a, b, n=5):
    return list(np.linspace(a, b, n))
X = rng2(.14995, .15005); Yv = rng2(.25995, .26005); Zv = rng2(.28995, .29005); T = rng2(.29995, .30005)
PI = rng2(.49995, .5); ETA = rng2(.06245, .0625)
# 530: box I type 036, o in [.0581,.0603]
O = rng2(.0581, .0603)
mx = {}
def upd(k, v):
    mx[k] = (min(mx[k][0], v), max(mx[k][1], v)) if k in mx else (v, v)
for x, t, o, p, e in itertools.product(X, T, O, PI, ETA):
    q = p + e; s = x + o; f = x + t + o - p; h = x + t + o + p + 2 * e - 1
    upd('530 sigma', s); upd('530 f', f); upd('530 h', h); upd('530 q+f', q + f)
    upd('530 x-2f', x - 2 * f); upd('530 o-f', o - f); upd('530 7s-25h', 7 * s - 25 * h)
    upd('530 e1 2f+h-s', 2 * f + h - s); upd('530 e2 2h-q', 2 * h - q)
    upd('530 e3', q + f + 1.5 * s - 1 + h / 2); upd('530 e4', q + 1.25 * f + s / 2 - .75 + h / 2)
# 531 sec 2: type 445, u in [.1497,.1527], nu=y, sigma=pi-u
for y, u, p, e in itertools.product(Yv, rng2(.1497, .1527), PI, ETA):
    q = p + e
    upd('531 445 f', y - u - e); upd('531 445 2h-s', 2 * y + p - u + 2 * q - 2); upd('531 445 3h-2y', y + 3 * (p - u) + 3 * q - 3)
eps = .00001
# 531 sec 3 left end: d in [.1972, 1-x-5y/2-eps]
for x, y, p, e in itertools.product(X, Yv, PI, ETA):
    q = p + e
    for d in rng2(.1972, 1 - x - 2.5 * y - eps):
        f = x + y + d - q; h = 2 * q + f - 1; a = .018
        upd('L f', f); upd('L h', h); upd('L 2f+h-y-a', 2 * f + h - y - a); upd('L 2h+a-q', 2 * h + a - q)
        upd('L 5f/4+2h-q+1/4-y/2-a/4', 1.25 * f + 2 * h - q + .25 - y / 2 - a / 4); upd('L 4q+5f+2y-3-a', 4 * q + 5 * f + 2 * y - 3 - a)
# right end: d in [pi-t+eps, .2003]
for t, p, e in itertools.product(T, PI, ETA):
    q = p + e; b = t + e
    for d in rng2(p - t + eps, .2003):
        upd('R b+d-q', b + d - q); upd('R t+q', t + q); upd('R 2b+d', 2 * b + d); upd('R 2b+q+2d', 2 * b + q + 2 * d)
        upd('R last', b + q + 4 * d + 7 / 96 + 4 * (.25 - d) / 3)
for y, p, e in itertools.product(Yv, PI, ETA):
    q = p + e; va = .3057
    upd('J 2y+va+2q-2', 2 * y + va + 2 * q - 2); upd('J y+3va+3q-3', y + 3 * va + 3 * q - 3)
# 531 (1) consequences
upd('531 d low', 1 - max(X) - 2.5 * max(Yv) - eps); upd('531 d high', max(PI) - min(T) + eps)
upd('531 a high', max(ETA) + eps - min(Yv) + (max(PI) - min(T) + eps) - max(PI) + max(PI))
# 534 (1): z, sigma=pi-d, q
for z, p, e in itertools.product(Zv, PI, ETA):
    q = p + e
    for d in rng2(.199815, .20006):
        s = p - d; f = z + s - q; h = z + s + q - 1
        upd('534 sigma', s); upd('534 f', f); upd('534 h', h); upd('534 v', s - h); upd('534 2h-s', 2 * h - s); upd('534 3h-2z', 3 * h - 2 * z)
for k in mx:
    print(k, round(mx[k][0], 6), round(mx[k][1], 6))
c = dict(x=.15, y=.26, z=.29, t=.30, p=.5, e=.0625)
q = c['p'] + c['e']
print('center: left end 1-x-5y/2', round(1 - c['x'] - 2.5 * c['y'], 6), ' right end pi-t', round(c['p'] - c['t'], 6))
print('center: Y row f', round(c['y'] + .3 - q, 6), ' Z row 2h-v', round(2 * c['z'] + .3 + 2 * q - 2, 6))
z, s, q2 = .29, .30, .5625
f = z + s - q2; h = z + s + q2 - 1
print('548: discardable frequency exponent bound', round(2 * (s - h) - f, 6), ' top of range q-z', round(q2 - z, 6))
print('538 (3) two-sided shortfall exponent h+(f-s)/2', round(h + (f - s) / 2, 6))
