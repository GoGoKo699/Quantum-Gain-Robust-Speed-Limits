# Reproducible finite verification

These scripts check selected consequences of the mathematical account. They are
not a proof of the arbitrary-order theorem, the ball-box estimate, or the global
minimum-time result. The proofs and hypotheses are in the scientific account.

## Run

From the repository root, with Python 3.10 or later:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The runner exits with a nonzero code if an assertion fails. All tests use fixed
inputs and do not need quantum hardware, network access, or recorded data.

- `verify_jets.py` checks nested-bracket axis generation, exact integer/rational
  binomial Vandermonde determinants, adapted-basis coefficients, and the Euler
  polynomial filter at orders zero through eight. An independent rational
  quaternion power-series calculation checks the gain homogeneity and
  equatorial parity of logarithms of three representative pulse sequences
  through time degree ten and gain degree five.
- `verify_pulses.py` integrates the laboratory Schrödinger equation directly at
  selected target eigenangles and positive/negative gain errors, checks its
  agreement with the rotating-frame solution, and tests the exact
  phase-sensitive operator-error law, including a constant target-axis
  conjugation. It also checks the exact error of the four equatorial pulses
  preparing the phase-sensitive target minus identity. These checks use
  dimensionless time with Hamiltonian norm cap equal to one.

Floating-point agreement is asserted to fixed tolerances. Small numerical
errors at the nominal target are integration/roundoff errors, not physical
noise estimates. The exact polynomial checks use symbolic and rational
arithmetic.
