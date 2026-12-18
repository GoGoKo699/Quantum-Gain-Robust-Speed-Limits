# Interpretation and scope

## The cost of robust identity in gain space

A small target is inexpensive without gain correction. At first order an isotropic gate uses time proportional to its eigenangle if correction is absent, and proportional to the square root of its eigenangle if gain sensitivity must vanish. The latter law arises because closing the integrated body-frame control removes the linear response; noncommutativity still permits a nontrivial endpoint.

At higher orders, the task is simultaneous control of the nominal gate and its gain derivatives. The weights of the constant gain jet depend not just on the correction order, but also on which directions the hardware can generate by brackets. The equatorial architecture needs extra brackets even without correction for a small longitudinal rotation. An unknown gain couples to each occurrence of a control, so the extra bracket depth changes the exponent.

| First-order task | Sharp small-angle power |
|---|---|
| Isotropic control | One half |
| Equatorial, transverse gate | One third |
| Equatorial, longitudinal gate | One fourth |

A smaller exponent means a greater time cost at a sufficiently small fixed angle, up to the order-dependent constants. This comparison concerns duration, not the number of square pulses.

## A sign-sensitive example

For a coherent operation in which one two-level sector evolves and another sector is untouched, nominal minus identity on the active sector creates a relative sign. The [exact theorem](isotropic.md) gives the isotropic minimum dimensionless time $`\pi\sqrt{3}`$ for this target at first order. The equatorial problem has a strictly greater minimum and an explicit four-pulse upper bound of $`2\pi`$.

If the entire physical system is just the isolated qubit and overall phase is irrelevant, minus identity and identity describe the same gate. The exact isotropic first-order formula then uses the smaller principal eigenangle of the two representatives. No time is needed for that projective identity. This is a different task from the phase-sensitive one proved here.

## What is established, and what is not

- Exact duration and an attaining smooth waveform for first-order full-axis control.
- Sharp asymptotic exponents for fixed correction order, for both control sets. The upper estimates are existence results from local control geometry.
- A strict equatorial finite-angle separation at minus identity, with an explicit upper construction.

The assumptions exclude independent control-axis calibration errors, unknown additive drift, finite bandwidth or slew-rate constraints, noisy dynamics and finite-interval minimax guarantees. No conclusion about those models follows merely by relabeling the gain parameter.

## Open questions

1. Determine the exact finite-angle equatorial first-order minimum, starting with the phase-sensitive minus-identity target.
2. Determine leading small-angle constants at higher order and construct controls that attain or approximate those constants with explicit timings.
3. Quantify the dependence on correction order when both order and target angle vary.
4. Extend the resource comparison to independent gain errors on different axes, or simultaneous additive detuning and gain error, with a stated shared control norm.

These questions are distinct from the proven exponents. In particular, a local numerical optimum in a pulse family is not a global duration certificate.
