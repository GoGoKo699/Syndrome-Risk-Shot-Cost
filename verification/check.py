"""Finite rational identities for syndrome inversion and risk propagation."""
from fractions import Fraction as F
from itertools import product
from math import prod

def law(bits, ps):
    return prod(p if b else 1-p for b, p in zip(bits, ps))

def check(d):
    ps = [F(i+1, 200) for i in range(d)]
    words = list(product([0, 1], repeat=d))
    signs = list(product([0, 1], repeat=d-1))
    syndrome = lambda x: [a ^ b for a, b in zip(x, x[1:])]
    character = lambda a, b: (-1)**sum(i*j for i, j in zip(a, b))
    phi = [sum(law(x, ps)*character(u, syndrome(x)) for x in words)
           for u in signs]
    # Remove fractional exponents by raising to 2^(d-2).
    for i in range(d):
        col = syndrome([int(j == i) for j in range(d)])
        recovered = prod(y**(-character(u, col)) for y, u in zip(phi, signs))
        assert recovered == (1-2*ps[i])**(2**(d-2))

    failures = [x for x in words if sum(x) > d//2]
    risk = sum(law(x, ps) for x in failures)
    # Independent two-point signed perturbations. Deliberately allow
    # a negative estimate to test the full multilinear polynomial.
    amplitudes = [p*F(3, 2) for p in ps]
    est = []
    for z in product([-1, 1], repeat=d):
        phat = [p+a*t for p, a, t in zip(ps, amplitudes, z)]
        est.append(sum(law(x, phat) for x in failures))
    assert sum(est)/2**d == risk
    rho = [a*a/(p*(1-p)) for a, p in zip(amplitudes, ps)]
    paired = 0
    for x in failures:
        conditional = [r*b+(1-r)*p for b, p, r in zip(x, ps, rho)]
        paired += law(x, ps)*sum(law(y, conditional) for y in failures)
    assert sum(e*e for e in est)/2**d == paired
    assert paired > risk*risk
    print("d=%d exact risk %s" % (d, risk))

if __name__ == '__main__':
    for d in (3, 5, 7):
        check(d)
    print("Fourier inversion and coupled second moments passed")
