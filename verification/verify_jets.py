"""Exact finite polynomial checks for the finite-jet control algebra.

No floating point is used. These test finite orders, not the general
ball-box theorem or global optimality.
"""
from fractions import Fraction as F
from math import comb, factorial

import sympy as sp

s, x, e = sp.symbols("s x e")
AXES = (0, 1, 2)  # X,Y,Z


def bracket_indices(a, b):
    """Axis of [A_a, A_b] up to nonzero scalar, A=-i sigma."""
    if a == b:
        return None
    return 3 - a - b


def possible_axes(generators, max_weight):
    """All homogeneous nonzero nested-bracket axes by exact length."""
    present = {1: set(generators)}
    for w in range(2, max_weight + 1):
        current = set()
        for i in range(1, w):
            for a in present[i]:
                for b in present[w - i]:
                    c = bracket_indices(a, b)
                    if c is not None:
                        current.add(c)
        present[w] = current
    return present


def jet_column(exponent, r):
    return sp.Matrix([comb(exponent, j) if j <= exponent else 0 for j in range(r + 1)])


def jet(poly, r):
    p = sp.Poly(sp.expand(poly.subs(s, 1 + e)), e)
    return sp.Matrix([p.nth(j) for j in range(r + 1)])


def binomial_general(a, j):
    product = sp.S(1)
    for k in range(j):
        product *= (a - k) / (k + 1)
    return product


def expected_polynomial(model, axis, r):
    if model == "isotropic":
        return sum((-1)**(k + 1) * comb(r + 1, k) * s**k for k in range(1, r + 2))
    if axis in [0, 1]:
        return s * sum(binomial_general(sp.Rational(-1, 2), j) * (s**2 - 1)**j
                       for j in range(r + 1))
    return s**2 * sum((-1)**j * (s**2 - 1)**j for j in range(r + 1))


def check_basis_and_filters():
    """Independence and the full bracket filtration for 0 <= r <= 8."""
    tested = 0
    for r in range(9):
        for model, generators, step in [("isotropic", AXES, r + 1),
                                        ("equatorial", AXES[:2], 2 * r + 2)]:
            # Include two extra degrees to check stabilization and parity.
            present = possible_axes(generators, step + 2)
            for axis in AXES:
                degrees = [k for k in range(1, step + 1) if axis in present[k]]
                if model == "isotropic":
                    wanted = list(range(1, r + 2))
                else:
                    wanted = list(range(1 if axis < 2 else 2,
                                        2 * r + (2 if axis < 2 else 3), 2))
                    for k in range(1, step + 3):
                        assert (axis in present[k]) == (k % 2 == (1 if axis < 2 else 0))
                assert degrees == wanted, (r, model, axis, degrees, wanted)
                A = sp.Matrix.hstack(*(jet_column(k, r) for k in degrees))
                # Binomial-polynomial Vandermonde determinant.
                det_expected = sp.Integer(sp.prod(
                    degrees[j] - degrees[i]
                    for j in range(len(degrees)) for i in range(j)
                )) / sp.prod(factorial(j) for j in range(r + 1))
                assert A.det() == det_expected != 0
                assert all(
                    A[:, :k].rank() == k
                    for k in range(1, r + 2)
                )
                target = jet(sp.S(1), r)
                coeffs = A.inv() * target
                poly = expected_polynomial(model, axis, r)
                actual_coeffs = sp.Matrix([sp.Poly(poly, s).nth(k) for k in degrees])
                assert coeffs == actual_coeffs
                assert jet(poly, r) == target
                # Nonzero final coefficient determines the maximal adapted weight.
                expected_last = (
                    (-1)**r
                    if model == "isotropic" or axis == 2
                    else binomial_general(sp.Rational(-1, 2), r)
                )
                assert coeffs[-1] == expected_last != 0
                # The Euler polynomial filter kills exactly the first r allowed degrees.
                f = sp.prod(1 - x / sp.Integer(k) for k in degrees[:-1])
                f = sp.expand(f)
                assert f.subs(x, 0) == 1
                assert all(f.subs(x, k) == 0 for k in degrees[:-1])
                assert f.subs(x, degrees[-1]) != 0
                # Check direct correspondence f(s d/ds) evaluated at s=1.
                def filter_polynomial(p):
                    p = sp.Poly(p, s)
                    acc = sp.Poly(0, s)
                    filter_coeffs = sp.Poly(f, x)
                    for i in range(r + 1):
                        acc += filter_coeffs.nth(i) * p
                        p = sp.Poly(s, s) * p.diff()
                    return acc.eval(1)
                for k in [0] + degrees:
                    assert filter_polynomial(s**k) == f.subs(x, k)
                assert filter_polynomial(poly) == 1
                tested += 1
    print(f"Jet basis/coefficients/filters: {tested} exact cases (orders 0..8)")


# Quaternion coordinates q=(scalar, X, Y, Z) in the real algebra generated
# by A_j=-i sigma_j. Their multiplication is independent of a matrix backend.
ZERO = (F(0),) * 4
ONE = (F(1), F(0), F(0), F(0))


def qadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def qscale(a, c):
    return tuple(c * x for x in a)


def qmul(a, b):
    w, x, y, z = a
    v, p, q, r = b
    return (
        w*v - x*p - y*q - z*r,
        w*p + x*v + y*r - z*q,
        w*q - x*r + y*v + z*p,
        w*r + x*q - y*p + z*v,
    )


def add(p, q):
    out = p.copy()
    for k, val in q.items():
        out[k] = qadd(out.get(k, ZERO), val)
    return {k: v for k, v in out.items() if v != ZERO}


def scale(p, c):
    return {k: qscale(v, c) for k, v in p.items() if c != 0 and v != ZERO}


def multiply(p, q, n, r):
    """Truncated series in independent variables t and eps."""
    out = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            if i + k <= n and j + l <= r:
                index = i+k, j+l
                out[index] = qadd(out.get(index, ZERO), qmul(a, b))
    return {k: v for k, v in out.items() if v != ZERO}


def pulse_series(h, n, r):
    """Exact expansion of exp(t*(1+eps)*sum h_j A_j)."""
    generator = (F(0), *map(F, h))
    out = {(0, 0): ONE}
    power = ONE
    for k in range(1, n + 1):
        power = qmul(power, generator)
        for j in range(min(k, r) + 1):
            value = qscale(power, F(comb(k, j), factorial(k)))
            if value != ZERO:
                out[k, j] = value
    return out


def log_series(sequence, n, r):
    u = {(0, 0): ONE}
    for h in sequence:
        u = multiply(pulse_series(h, n, r), u, n, r)
    w = add(u, {(0, 0): qscale(ONE, -1)})
    result = {}
    power = {(0, 0): ONE}
    for k in range(1, n + 1):
        power = multiply(power, w, n, r)
        result = add(result, scale(power, F((-1)**(k + 1), k)))
    return result


def check_formal_logs():
    """Check exact formal logarithms of representative piecewise pulses.

    Every degree k in time carries the factor (1+eps)^k; for equatorial
    pulses, odd degrees have only X,Y and even degrees only Z.
    """
    sequences = [
        ("equatorial", [(F(1, 3), 0, 0), (0, F(-2, 5), 0), (F(3, 7), F(1, 5), 0)]),
        ("equatorial", [(0, 1, 0), (1, 0, 0), (0, -1, 0), (-1, 0, 0)]),
        ("isotropic", [(F(1, 3), F(2, 3), F(1, 7)), (F(-2, 5), 0, 1), (0, 1, 0)]),
    ]
    n, r = 10, 5
    for model, seq in sequences:
        log = log_series(seq, n, r)
        assert log.get((0, 0), ZERO) == ZERO
        for k in range(1, n + 1):
            base = log.get((k, 0), ZERO)
            for j in range(r + 1):
                q = log.get((k, j), ZERO)
                assert q[0] == 0  # log is su(2), not an identity phase.
                factor = comb(k, j) if j <= k else 0
                assert q == qscale(base, factor)
                if model == "equatorial":
                    if k % 2:
                        assert q[3] == 0
                    else:
                        assert q[1] == q[2] == 0
        # Explicitly avoid vacuous parity checks.
        assert any(log.get((k, 0), ZERO)[3] != 0 for k in range(2, n + 1, 2))
    print("Formal logs: 3 rational pulse sequences, time degree 10, gain degree 5")


if __name__ == "__main__":
    check_basis_and_filters()
    check_formal_logs()
