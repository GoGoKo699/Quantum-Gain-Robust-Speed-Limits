"""Finite direct-integration checks of the one-gain pulse formulas.

Normalized Hamiltonian cap Omega=1 and phase-sensitive SU(2) norm.
The time-optimality statement needs the analytical proof.
"""
import math

import numpy as np
from scipy.integrate import solve_ivp

X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
I = np.eye(2, dtype=complex)
pi = np.pi


def exp_pauli(a, t):
    """exp(-i*t*A) for a traceless Hermitian two-by-two A."""
    norm = np.linalg.norm(a, 2)
    if norm == 0:
        return I.copy()
    return np.cos(norm * t) * I - 1j * np.sin(norm * t) * a / norm


def pulse(theta):
    """The smooth isotropic saturating pulse in dimensionless time."""
    duration = np.sqrt(theta**2 + 2 * pi * theta)
    a = pi / duration
    k = X + a * Z

    def w(t):
        return exp_pauli(k, t)

    def h(t):
        wt = w(t)
        return wt @ X @ wt.conj().T

    return duration, a, w, h


def direct(theta, eps, g=I):
    """Integrate the specified laboratory waveform, independently of its
    rotating-frame solution. g conjugates the whole waveform and target.
    """
    duration, a, w, h = pulse(theta)

    def rhs(t, u):
        lab = g @ h(t) @ g.conj().T
        return (-1j * (1 + eps) * lab @ u.reshape(2, 2)).ravel()

    result = solve_ivp(rhs, (0, duration), I.ravel(), rtol=1e-11, atol=1e-13)
    assert result.success, result.message
    u = result.y[:, -1].reshape(2, 2)
    exact = g @ w(duration) @ exp_pauli(eps * X - a * Z, duration) @ g.conj().T
    target = -g @ w(duration) @ g.conj().T
    # Rationalized difference avoids cancellation at very small eps.
    delta = (eps * duration)**2 / (np.hypot(pi, eps * duration) + pi)
    error_formula = 2 * abs(np.sin(delta / 2))
    assert np.linalg.norm(u - exact, 2) < 3e-10
    assert np.linalg.norm(u.conj().T @ u - I, 2) < 3e-10
    assert abs(np.linalg.det(u) - 1) < 3e-10
    assert abs(np.trace(target).real / 2 - np.cos(theta)) < 3e-14
    assert abs(np.linalg.norm(u - target, 2) - error_formula) < 3e-10
    return float(np.linalg.norm(u - exact, 2))


def check_isotropic():
    discrepancies = []
    angles = [0.01, 0.1, pi / 2, pi]
    errors = [-0.02, -0.005, 0, 0.005, 0.01, 0.02]
    for theta in angles:
        duration, _, _, h = pulse(theta)
        for t in np.linspace(0, duration, 17):
            ht = h(t)
            assert np.linalg.norm(ht - ht.conj().T, 2) < 2e-14
            assert abs(np.trace(ht)) < 2e-14
            assert abs(np.linalg.norm(ht, 2) - 1) < 2e-14
        for eps in errors:
            discrepancies.append(direct(theta, eps))

        # The exact error is quadratic with leading coefficient T^2/(2*pi).
        eps = 1e-5
        delta = (eps * duration)**2 / (np.hypot(pi, eps * duration) + pi)
        coefficient = 2 * abs(np.sin(delta / 2)) / eps**2
        assert math.isclose(coefficient, duration**2 / (2 * pi), rel_tol=1e-8)
    # Arbitrary constant conjugation changes the target axis, not the leading error.
    g = exp_pauli((X + 2 * Y + 3 * Z) / np.sqrt(14), 0.371)
    for eps in [-0.013, 0, 0.013]:
        discrepancies.append(direct(0.71, eps, g))
    print(f"Isotropic: {len(discrepancies)} direct ODE trials; "
          f"max closed-form discrepancy {max(discrepancies):.3e}")


def equatorial(eps):
    """Chronological X,-Y,X,-Y pulses of commanded area pi/2 each."""
    u = I.copy()
    for axis in [X, -Y, X, -Y]:
        u = exp_pauli(axis, (1 + eps) * pi / 2) @ u
    return u


def check_equatorial():
    # P=e^{+i alpha Y}e^{-i alpha X} is SU(2), trace=2*cos(alpha)^2;
    # by Cayley-Hamilton, P^2+I=tr(P) P.
    errors = [-0.2, -0.05, -0.01, -0.005, 0, 0.005, 0.01, 0.05, 0.2]
    discrepancies = []
    for eps in errors:
        u = equatorial(eps)
        expected = 2 * np.sin(pi * eps / 2)**2
        observed = np.linalg.norm(u + I, 2)
        discrepancies.append(abs(observed - expected))
        assert abs(observed - expected) < 3e-14
        assert np.linalg.norm(u.conj().T @ u - I, 2) < 3e-14
    assert np.linalg.norm(equatorial(0) + I, 2) < 3e-14
    assert math.isclose(
        2 * np.sin(pi * 1e-5 / 2)**2 / (1e-5)**2, pi**2 / 2, rel_tol=1e-8
    )
    print(f"Equatorial: {len(errors)} four-pulse trials; "
          f"max exact-error discrepancy {max(discrepancies):.3e}")


if __name__ == "__main__":
    check_isotropic()
    check_equatorial()
