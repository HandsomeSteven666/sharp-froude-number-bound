"""Interval checks for the sharp Froude number.  Requires python-flint 0.9.0."""
import argparse
import csv
import json
import sys
from functools import partial
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from flint import (arb as R, acb as C, arb_poly as P, acb_poly as CP,
                   arb_mat as Matrix, arb_series as Series, ctx)

ctx.prec = 180
ctx.cap = 3
ROOT = Path(__file__).resolve().parent
TARGET = R("1.67498205")
NAMES = ["B%02d" % i for i in range(1, 31)] + ["center", "B31", "B32", "B33", "B34"]


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def read(name):
    raw = json.loads((ROOT / "data" / (name + ".json")).read_text())
    poles = list(map(R, raw["poles"]))
    rows = raw["residues"]
    require(all(type(v) is str for group in [raw["poles"], raw["cosine"], *rows]
                for v in group), name + " decimal strings")
    require(len(rows) == len(raw["cosine"]) and
            all(len(row) == len(poles) for row in rows), name + " shape")
    require(len(poles) > 0 and all(a > 0 for a in poles), name + " poles")
    return poles, P(list(map(R, raw["cosine"]))), [P(list(map(R, d))) for d in zip(*rows)]


def polynomials(poles, c, d, outer, central):
    """Combine partial fractions by a binary product tree in y = cosh(z) - 1."""
    poly = CP if outer else P
    y = poly([0, 1])
    t = y*(y+2)
    s2 = 1-c*c
    work = [(y*y+2*(c*a+s2)*y+a*a, (a+c*y)*(a*e), poly([-a*e]))
            for a, e in zip(poles, d)]
    while len(work) > 1:
        pairs = zip(work[::2], work[1::2])
        work = [(b*l, v*l+b*m, w*l+b*n) for (b,v,w),(l,m,n) in pairs] + (
            work[-1:] if len(work) % 2 else [])
    b,v,w = work[0]
    v += b
    q = v*v + s2*t*w*w
    x = 2*c*w*(b**4)
    defect = q*(q.derivative()*b-2*q*b.derivative()) - x
    h = v*((y+1)*w+t*w.derivative())-t*w*v.derivative()
    pressure = c*v*(b**3) - s2*q*h
    slope = v*v - s2*t*w*w
    out = dict(V=v, W=w, X=x, D=defect, G=pressure, A=slope)
    if central:
        out.update(B=b, Q=q)
    return out


def disk(f, radius):
    """Rectangular enclosure on the parameter disk of the given radius."""
    change = sum(abs(a)*radius**j for j,a in enumerate(f) if j)
    return C(f[0]+R(0, change), R(0, change))


def continuous_bounds(name, poles, c, d, n):
    central = name == "center"
    rho = R("1.1") if central else R(1)
    radius = R(5)/3
    caps = polynomials(poles, disk(c, radius), [disk(e, radius) for e in d], True, central)
    angles = [R(2*j+1)/(2*n) for j in range(n)]
    nodes = [angle.cos_pi() for angle in angles]
    samples = [polynomials(poles, c(t), [e(t) for e in d], False, central) for t in nodes]
    tr = Matrix([[(angle*j).cos_pi()*(2 if j else 1)/n for angle in angles]
                 for j in range(n)])
    factor = 4*(rho/3)**n/(1-rho/3)
    limits = {}
    for key, cap in caps.items():
        length = len(cap)
        require(length > 0 and all(len(row[key]) <= length for row in samples),
                name + " degree " + key)
        z = Matrix([[row[key][i] for i in range(length)] for row in samples])
        a = tr*z
        tail = [factor*abs(v) for v in cap]
        base = [a[0,i] for i in range(length)]
        dev = [sum(rho**j*abs(a[j,i]) for j in range(1,n))+tail[i] for i in range(length)]
        if key == "D":
            defect = [abs(x)+y for x,y in zip(base,dev)]
            continue
        lo = [(x-y).lower() for x,y in zip(base,dev)]
        hi = [(x+y).upper() for x,y in zip(base,dev)]
        if not central and not all(x > 0 for x in lo):
            # Linear interpolation, with even reflection at both ends of [0,pi].
            step = R.pi()/n
            lo = [(min(z[j,i].lower() for j in range(n))-tail[i] -
                   step**2/8*sum(j*j*abs(a[j,i]) for j in range(1,n))).lower()
                  for i in range(length)]
        require(all(x > 0 for x in lo), name + " positivity " + key)
        if central and key in ("B","Q","V","W"):
            rate = [sum(j*j*rho**j*abs(a[j,i]) for j in range(1,n)) +
                    8*n*n*tail[i] for i in range(length)]
            threshold = R(".001") if key == "B" else R(".025")
            require(all(h < threshold*x for h,x in zip(rate,lo)), "variation " + key)
        limits[key] = (lo,hi)
    bottom = limits["X"][0]
    require(len(defect) <= len(bottom), name + " defect degree")
    eps = max((x/y).upper() for x,y in zip(defect,bottom))
    return limits, eps


def center_geometry(limits):
    """Half-line bounds for the linear inverse. Polynomial inequalities are coefficientwise."""
    y = P([0,1])
    t = y*(y+2)
    w,W = map(P, limits["W"])
    q,Q = map(P, limits["Q"])
    B = P(limits["B"][1])
    smin, smax = R(".756"), R(".76")

    def positive(label, f):
        require(len(f) > 0 and all(v > 0 for v in f), label)

    positive("decay", q*R(".25")-smax*t*(y+1)**2*W*W)
    positive("crest upper", 625*q-smax*W*W)
    for z0, level in [(R(".001"),R(".012")), (R(".02"),R(".19"))]:
        f = smin*t*(y+1)**2*w*w-Q*level**2
        positive("angle lower", f(y+z0**2/2))
    require(R(".001").cosh()-1 < R(".00000051"), "crest cutoff")
    require(smin*w[0]**2 > 144*Q(R(".00000051")), "crest lower")
    y0 = R("2.2").cosh()-1
    require(R(".558")*(q(y0).sqrt()/B(y0))**3 > R(".47"), "tail mass")


def speed(c):
    k = c.acos()
    return k.tan()/k


def center_scalars(c, u):
    cc = disk(c, R("1.01"))
    require(abs(cc-R(".492012")) < R(".000003") and
            abs(disk(c.derivative(), R("1.01"))) < R(".000004"), "cosine disk")
    t = R(0,1)
    require(1-c(t)**2 > R(".756") and 1-c(t)**2 < R(".76"), "sine range")
    require(c(t).acos() > R("1.05") and c(t).acos() < R("1.06"), "frequency")
    require(speed(c(t))/3 > R(".558") and speed(c(t)) < 2, "center mass")
    for j in range(32):
        z = R(2*j+1-32,1)/32
        jet = Series([c(z), c.derivative()(z), c.derivative().derivative()(z)/2])
        lam = speed(jet)
        require(2*lam[2] < -R("7e-6") and 2*lam[2] > -R("8e-6"), "curvature")
        db = lam[1]*u(z)**3/3 + lam[0]*u(z)**2*u.derivative()(z)
        require(db > R(".00014") and db < R(".00016"), "parameter derivative")
        require(lam[0]*u(z)**3/3 > R(".006"), "crest value")
    for j in [-1,1]:
        lam = speed(Series([c(j), c.derivative()(j)]))
        require(j*lam[1] < -R("7e-6"), "tangent sign")

    # Enclose the maximum of the comparison speed by a short bracket on c'.
    left, right = R("-.000134471175116"), R("-.000134471175115")
    require(c.derivative()(left) < 0 and c.derivative()(right) > 0, "critical point")
    peak = speed(c(left.union(right)))
    err = R("4e-24")
    require(peak-err > R("1.67498205506055528378260") and
            peak+err < R("1.67498205506055528378263"), "peak square")
    require((peak-err).sqrt() > R("1.29421097780097479892609") and
            (peak+err).sqrt() < R("1.29421097780097479892611"), "peak speed")
    require(peak-err > TARGET, "target")
    b = peak*u(left.union(right))**3/3
    require(b-R("1e-14") > R(".00617710638848") and
            b+R("1e-14") < R(".00617710638852"), "peak parameter")


def rounded(x, scale, up):
    return int(((x*scale).ceil() if up else (x*scale).floor()).unique_fmpz())


def one(name, cross=False):
    ctx.prec = 256 if cross else 180
    central = name == "center"
    k = 0 if central else int(name[1:])
    n = 132 if central else (60 if k <= 26 else 96)
    poles,c,d = read(name)
    if cross:
        n += 13
        poles.reverse()
        d.reverse()
    u = sum(d, P([1]))
    require(c(R(0,1)) > 0 and c(R(0,1)) < 1 and u(R(0,1)) > 0, name + " domain")
    b = lambda t: speed(c(t))*u(t)**3/3
    start = rounded(b(-1).upper(), 10**16, True)
    stop = rounded(b(1).lower(), 10**16, False)
    require(0 < start < stop, name + " interval")
    if central:
        center_scalars(c,u)
    else:
        parts = 2048 if k in (30,31) else 256
        slabs = [speed(c(R(2*j+1-parts,1)/parts)) for j in range(parts)]
        require(all(v > R("1.5") and v < 2 for v in slabs), name + " masses")
        top = rounded(max(v.upper() for v in slabs),10**10,True)
    limits, eps = continuous_bounds(name, poles, c, d, n)
    if central:
        center_geometry(limits)
        require(eps < R("3e-29"), "center error")
        return name,len(poles),n,start,stop,"3e-29",""
    allowed = "5e-8" if k <= 28 else "2e-9"
    require(eps < R(allowed), name + " error")
    require(R(top)/10**10 + 300*R(allowed) < TARGET, name + " strict inequality")
    if k == 1:
        require(b(-1) < R("1.5e-11") and R(top)/10**10 < R("1.66641"), "lower end")
    return name,len(poles),n,start,stop,allowed,top


def combine(rows):
    require([r[0] for r in rows] == NAMES, "row order")
    for old,new in zip(rows,rows[1:]):
        require(old[3] < new[3] <= old[4] < new[4], "intersection " + new[0])
    require(rows[0][3] < 150000 < rows[0][4], "lower cover")
    require(rows[-1][4] > 48*10**13, "upper cover")
    require((2-TARGET)**3 < 9*TARGET*R(".048")**2, "high endpoint")
    require((R("1.66641")+R(".001")) < R("1.2923")**2, "extreme comparison")
    require(24*(R(60)*R("3e-10")+2000*R("5e-8")**2) < R(".001")**2, "low endpoint")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1, help="parallel processes")
    parser.add_argument("--row", choices=NAMES, help="check one row only")
    parser.add_argument("--cross-check", action="store_true",
                        help="use 256 bits, 13 more nodes and the opposite pole order")
    args = parser.parse_args()
    ctx.prec = 256 if args.cross_check else 180
    evaluate = partial(one, cross=args.cross_check)
    names = [args.row] if args.row else NAMES
    if args.jobs == 1:
        rows = list(map(evaluate, names))
    else:
        with ProcessPoolExecutor(args.jobs) as pool:
            rows = list(pool.map(evaluate, names))
    if not args.row:
        combine(rows)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["row","poles","nodes","left_times_1e16","right_times_1e16",
                     "relative_error_bound","square_speed_upper_times_1e10"])
    writer.writerows(rows)


if __name__ == "__main__":
    main()
