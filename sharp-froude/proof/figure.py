"""Print the two coordinate arrays used to illustrate the central row in Figure 1."""
import json
import math
from pathlib import Path

from flint import arb, arb_poly, ctx

ctx.prec = 144
DATA = Path(__file__).resolve().parent / "data" / "center.json"
coefficients = json.loads(DATA.read_text(encoding="ascii"))
c = arb_poly(list(map(arb, coefficients["cosine"])))
t_peak = arb("-.000134471175115734")


def speed_square(t):
    k = c(t).acos()
    return k.tan()/k


frequency = float(c(t_peak).acos())
maximum = float(speed_square(t_peak))
poles = list(map(float, coefficients["poles"]))
residues = [float(arb_poly(list(map(arb, row)))(t_peak))
            for row in zip(*coefficients["residues"])]


def surface(x):
    """Return dX/dx and the height from the complex reciprocal derivative."""
    z = complex(math.cosh(frequency*x)*math.cos(frequency)-math.cos(frequency),
                math.sinh(frequency*x)*math.sin(frequency))
    value = 1 + sum(a*d/(a+z) for a, d in zip(poles, residues))
    return (1/value).real, 1+maximum/2*(1-abs(value)**2)


def profile():
    horizontal = 0
    step = .0005
    points = []
    for i in range(20000):
        dx, height = surface(i*step)
        if i:
            horizontal += step*(previous+dx)/2
        previous = dx
        if horizontal >= 5:
            points.append((5, height))
            break
        stride = 5 if horizontal < .25 else 32 if horizontal < 1.25 else 100
        if i % stride == 0:
            points.append((horizontal, height))
    return [(-x,y) for x,y in reversed(points[1:])] + points


def coordinates(name, points):
    print("\\def\\"+name+"{%")
    for i, (x, y) in enumerate(points):
        print("(%.5f,%.6f)" % (x, y), end="\n" if i % 4 == 3 else " ")
    print("}")


if __name__ == "__main__":
    coordinates("surfacepoints", profile())
    coordinates("speedpoints", [(i/40, float((speed_square(arb(i)/40)-speed_square(t_peak))*10**6))
                                for i in range(-40, 41)])
