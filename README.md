# Quantum Gain-Robust Speed Limits

**How much control time must a quantum gate pay to cancel an unknown, constant multiplicative calibration error?**

A drift-free qubit has an adjustable Hamiltonian with nominal operator norm at most $`\Omega`$. The actual Hamiltonian is multiplied by an unknown common factor $`1+\epsilon`$. The same waveform must produce the prescribed gate exactly at zero error and cancel its first $`r`$ gain derivatives.

For full three-axis control, the first-order minimum time is exactly

```math
\Omega T_{\min}^{(1)}(V;\Omega)=\sqrt{\theta^2+2\pi\theta}.
```

Here $`\theta\in[0,\pi]`$ is the principal eigenangle of the phase-sensitive target in $`\mathrm{SU}(2)`$, not the Bloch rotation angle. A continuously rotating bounded Hamiltonian attains this time. The proof excludes abnormal time-optimal paths for nonidentity targets and reduces the normal paths to closed circles in the nominal body's control coordinates.

For every fixed nonnegative order $`r`$, the small-angle minimum times satisfy the following sharp orders.

| Available controls | Target axis | Dimensionless time as the angle tends to zero |
|---|---|---|
| Three axes | Any axis | $`\Theta_r(\theta^{1/(r+1)})`$ |
| Two equatorial axes | Transverse | $`\Theta_r(\theta^{1/(2r+1)})`$ |
| Two equatorial axes | Longitudinal | $`\Theta_r(\theta^{1/(2r+2)})`$ |

First-order cancellation changes the three-axis linear time law into a square-root law. Restricting controls to two axes yields cube-root and fourth-root laws for transverse and longitudinal gates. These powers follow from the bracket depths needed to generate a constant finite gain jet, rather than just a gate at nominal gain.

## The operation and resource

Choose a bounded measurable, gain-independent control waveform; run it once, with no extra drift, ancilla, measurement, free virtual rotation or feedback. The resource is elapsed duration under a nominal spectral-norm cap. The cancellation requirement is local at zero gain error, in matrix operator norm. A sign-sensitive target is appropriate for a coherent active sector with an untouched reference sector.

## Read the science

- [Model and resource convention](science/model.md)
- [Exact first-order isotropic theorem and attaining control](science/isotropic.md)
- [Finite gain jets and sharp higher-order scaling laws](science/jet-scaling.md)
- [Interpretation, scope and open questions](science/interpretation.md)
- [Scientific overview](science/README.md)
- [Related work and distinctions](references/RELATED_WORK.md)

## Learn the mathematics

The [learning route](learning/README.md) includes thirty milestones and an [educational bridge](learning/JEAN_BRIDGE.md) to Frédéric Jean's text on nonholonomic control and the ball-box theorem.

## Verify the results

The [runnable checks](verification/README.md) independently verify finite polynomial identities and selected pulse trajectories. They complement, rather than replace, the analytical proofs. The higher-order results fix the correction order before taking the small-target-angle limit; they do not give optimal finite-angle timings for two-axis control, or uniform costs as the order grows.

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

## Selective control with gain correction

The leading logarithmic time coefficient for a gain-corrected resonant flip is the squared minimum robust area divided by 4Δ arcsin ε. The gain constraint applies to the resonant propagator.

[Derivation](science/robust-selectivity.md) · [Frequency-Selective-Gate-Time](https://github.com/GoGoKo699/Frequency-Selective-Gate-Time)
