"""Reproduce the model checks using Python 3.9+ and no third-party packages."""
from fractions import Fraction as F
from math import cos, exp, fsum, log, pi, sin, sqrt


def check_uniform():
    # Normalized initial density (1+0.8 cos(2k))/(2 pi), k in radians.
    # Its cosine moment is 0.4. Compare with a junction of amplitude 0.4.
    grid = [2*pi*j/256 for j in range(256)]
    errors = []
    for j in range(241):
        u = (j-120)/21
        current = -fsum((1+0.8*cos(2*k))*sin(2*(k-u)) for k in grid)/len(grid)
        errors.append(abs(current - 0.4*sin(2*u)))
    assert max(errors) < 1e-13
    print("Uniform current: 241 phases, absolute error below 1e-13")


def projection(width, displacement):
    # Direct overlap on one Cartesian axis. The other axis factorizes.
    step = 0.01
    coords = [i*step for i in range(-1200, 1201)]
    def g(x):
        return exp(-0.5*(x/width)**2)
    return fsum(g(x)*g(x-displacement) for x in coords) / fsum(g(x)**2 for x in coords)


def check_mixture(masses, target):
    assert sum(masses.values()) == 1 and min(masses.values()) >= 0
    exact = tuple(sum(p*x**n for x, p in masses.items()) for n in (1, 2))
    assert exact == target
    for n, value in enumerate(target, 1):
        signal = 0
        for x, p in masses.items():
            r = 2*sqrt(-log(float(x)))
            signal += float(p)*projection(1/sqrt(n), 0.6*r)*projection(1/sqrt(n), 0.8*r)
        assert abs(signal - float(value)) < 1e-12
    print("Moments:", *exact, "local fraction:", masses.get(F(1), 0))


def bounds(m, s, b, a, error=0, outliers=0):
    scale = (1-a)*(1-b)
    penalty = (1+a+b)*error + outliers*max(a*b, scale)
    lower = max(0, (s-(a+b)*m+a*b-penalty)/scale)
    return lower, (s-m*m)/(1-2*m+s)  # upper for exact inputs only


if __name__ == "__main__":
    check_uniform()
    a, b = F(1, 2), F(1, 10)
    m, s = F(3, 5), F(9, 20)
    low, high = bounds(m, s, b, a)
    assert (low, high) == (F(14, 45), F(9, 25))
    check_mixture({b: F(5, 36), a: F(11, 20), 1: low}, (m, s))
    check_mixture({F(3, 8): 1-high, 1: high}, (m, s))
    check_mixture({F(3, 10): F(1, 2), F(9, 10): F(1, 2)}, (m, s))
    robust, _ = bounds(m, s, b, a, F(1, 100), F(1, 10))
    assert robust == F(79, 450)
    print("One-width lower bound:", (m-a)/(1-a))
    print("Lower bound with errors and outliers:", robust)
    print("Speed limits (km/s):", *(round(2*100e-9/2e-12*sqrt(-log(x))/1e3, 2) for x in (a, b)))
