"""Check the scalar estimates used in Sections 3, 4, 6, 7 and 8."""
from flint import arb as R, ctx

ctx.prec = 180
pi = R.pi()


def check(test, step):
    if not test:
        raise ArithmeticError(step)


def comparison():
    a, s, u, c = R(22)/7, R("1.001"), R(2)/3, R(".21")
    b = R(1)/33
    check(pi < a and R(".999")*2/(3*pi) > c, "lower envelope")
    check((pi/4)/(1-(pi/4).sin()) < 5, "capped weight")
    check(1/(3*R(".999")) < R(".34"), "pressure term")
    z = R(22).log()
    check(z > R("3.09") and z < R("3.10"), "logarithm")
    check(21-z-R(".34")*(22*z-21)-z*z/10 > 0, "entropy at log 22")
    check(a*b/(c-b) < (u-b)/s, "order of transitions")
    check(1+s*a/(c-b) < 22 and u/c*(1+s*a/(u-b)) < 22, "common start")
    check((u+R("1.051")*a)/c < 22, "unequal start")
    check(c/(a+R("3e-10")) > R(".06"), "small interval")
    check(pi/2*(1+R(18).log()) < 7 and 5*R("1.06")*z < 17, "initial cost")
    check(5/R(".999")*(22*u).sqrt() < 20, "change of measure")
    check(24*2000 < 300**2, "comparison coefficient")
    q = R("1.1")/3
    check((1+q)/(1-q)**2 < 8, "Chebyshev derivative tail")


def inverse():
    check((pi/2).sqrt() < R("1.26"), "primitive")
    check(2*R(".53").tan() < R("1.18"), "real multiplier")
    check(R("1.07")*R(".575").tan()/R(".575") < R("1.25"), "complex multiplier")
    check(1/R(4).tanh() < R("1.01"), "large frequency")
    check(R("1.25")**2+R(".002")*R("1.25")*R("1.01") < R("1.3")**2,
          "odd multiplier")
    check(R("1.3") < 3*R("1.05")*R(".558"), "constant inverse")
    check(25*R(".02").sinh() < 26*R(".02"), "sine near zero")
    check(26**2*R(".02")**2/2+R(50).log()/4+pi/8 < 2, "sine norm")
    check((R(2)/3-R(".001"))/R("1.06") > R(".6"), "derivative of weight")
    check(20*R(2).sqrt()/R(".6") < 50, "primitive energy")
    check(R(".001")*(R(".001").cosh()/2).sqrt()/R(".006") < R(".12"),
          "near-origin estimate")
    for z, low in [(".02",".012"), ("3.2",".19")]:
        check(R(z).cosh()**2/R(low) < 30**2, "interior estimate")
    v = R("1.18")
    check((R(".12")+v/R(".47"))/3 < R(".88"), "cutoff coefficient of H")
    check((30+v*(1/R(".47")+30))/3 < 23, "cutoff coefficient of E")
    check((1+23*50)/R(".12") < 10000, "weighted norm of input")
    check(R(".88")*10000+23*50 < 10000, "weighted norm of output")
    check((10000+50)/(3*R(".006")) < 600000, "derivative norm")
    check(1+(10**8+R(".002")*10000*600000).sqrt() < 12000, "inverse norm")


def construction():
    delta, r, e = R("1e-8"), R("1e-24"), R("3e-29")
    check(2+2*(delta+R(".001")) < R("1.1")+1/R("1.1"), "Cauchy disk")
    check(R("4e-6")/R(".75").sqrt() < R("1e-5"), "frequency variation")
    check(R(".0001")+3*R(".025")/2+3*R(".001") < R(".05"), "mass variation")
    check(R(".05")*(R(".05")*delta).exp() < R(".06"), "relative variation")
    check((1+e)/(2*R("1.05")) < R(".5"), "weighted density")
    check(1/R(".006") < 167 and R("1.26")**2/(6*R(".006")**3) < 1300**2,
          "quotient derivative")
    a = R(".06")
    check(a/(1-a*delta) < R(".07"), "reciprocal variation")
    check((R(".07")+2*a+a*a*delta)/(1-a*delta)**2 < R(".21"),
          "density quotient variation")
    check(167*R(".07")+1300*R(".21") < 400, "derivative variation")
    check(167+1300+400*delta < 1500, "derivative norm")
    check(R("1.3e-5")/(R(".01")-R("1e-5")*delta) < R(".002"),
          "multiplier variation")
    check((R(".1")*R("1.3")*1500+2*R(".002")*1500+2*R("1.3")*400)/3 < 2000,
          "linearization variation")
    check(200+2*R("1.26")*200**2 < 110000, "first derivative")
    check(2*R("1.26")*200**2+4*R("1.26")**2*200**3 < 60000000, "second derivative")
    check(3*(110000**2+60000000) < 10**12, "nonlinear remainder")
    check(12000*(2000*delta+10**12*r) < R(".25"), "Lipschitz constant")
    check(12000*R("4e-29") < r/2, "Newton correction")
    err = 3*R("1.26")*r
    check(err < R("4e-24") and err/delta < R("4e-16") and
          2*err/delta**2 < R("8e-8"), "speed and derivatives")
    check(R(".00016")*R("4e-16")/R("7e-6") < R("1e-14"), "crest parameter")


if __name__ == "__main__":
    comparison()
    inverse()
    construction()
    print("Scalar inequalities verified.")
