# Model and operational target

## The control problem

Consider a closed two-level system with Pauli matrices $`X,Y,Z`$ and no drift.
The controller chooses a measurable real field $`\mathbf h(t)`$. The actual
Hamiltonian differs from the chosen Hamiltonian by an unknown common
multiplicative gain parameter $`\epsilon`$, which is fixed throughout one
operation:

```math
H_\epsilon(t)=(1+\epsilon)H_0(t), \qquad
H_0(t)=h_x(t)X+h_y(t)Y+h_z(t)Z.
```

We set $`\hbar=1`$. The bound is on the **nominal** Hamiltonian, in the
operator (spectral) norm:

```math
\|H_0(t)\|=\|\mathbf h(t)\|_2\leq\Omega, \qquad \Omega>0.
```

The propagator is defined by the Schrödinger equation

```math
\dot U_\epsilon(t)=-iH_\epsilon(t)U_\epsilon(t), \qquad
U_\epsilon(0)=I_2.
```

We distinguish two control sets:

- **Isotropic (three-axis):** the controller can choose any real vector in
  the ball of radius $`\Omega`$. All three components are subject to the
  same unknown gain.
- **Equatorial (two-axis):** the controller is restricted to
  $`h_z(t)=0`$, with the same norm bound on the two remaining components.

There is no additional drift, free instantaneous $`Z`$ operation, extra
control channel, ancilla, measurement, state reset, or access to the unknown
gain. In particular, in the equatorial model a rotation about $`Z`$ must
be generated using the available transverse fields. No slew rate, waveform
bandwidth or separate rise/fall time is imposed. The duration is the total
elapsed time on which the chosen field acts.

## A phase-sensitive target and exact order of correction

Write the target $`V`$ in $`\mathrm{SU}(2)`$ as

```math
V=\exp(-i\theta\,\mathbf n\cdot\boldsymbol{\sigma}),
\qquad
\|\mathbf n\|_2=1, \qquad 0\leq\theta\leq\pi.
```

Here $`\boldsymbol{\sigma}=(X,Y,Z)`$ and $`\theta`$ is the **principal
eigenangle**, not the physical Bloch-sphere rotation angle, which is
$`2\theta`$. The direction $`\mathbf n`$ is immaterial for the central
elements $`I_2`$ and $`-I_2`$.

For a prescribed nonnegative integer correction order $`r`$, the task is to find
a field, independent of $`\epsilon`$, satisfying

```math
U_0(T)=V,\qquad
\|U_\epsilon(T)-V\|=O(|\epsilon|^{r+1})
\quad\text{as }\epsilon\to0.
```

The norm compares actual matrices: no gain-dependent or nominal global
phase is removed. This matters when the two-level dynamics is the active
sector of a larger coherent operation. For example, the difference between
$`I_2`$ and $`-I_2`$ is observable relative to another sector on which
the identity acts. The corresponding controlled phase operation inherits
the result only if that other sector indeed remains unaffected.

At fixed field and duration the propagator is analytic in the gain. This
follows from its time-ordered integral series: the $`k`$-th term has norm
bounded by $`(\lvert1+\epsilon\rvert\Omega T)^k/k!`$. Thus the correction
condition is equivalent to exact vanishing of all $`r`$ gain
derivatives at zero, in addition to the required nominal propagator.

The remainder convention is pointwise in the chosen waveform, target and
order: the limit $`\epsilon\to0`$ is taken for a fixed waveform. In the
small-target-angle speed laws, the correction order $`r`$ remains fixed
as $`\theta\to0`$. These are not uniform bounds for an unknown gain
drawn from a finite interval with order increasing at the same time.

## Resource accounting

For each control set let $`T_{\min}^{(r)}(V;\Omega)`$ denote the infimum
of durations over all admitted fields satisfying the order-$`r`$
condition. A simple time change removes the scale $`\Omega`$:

```math
\Omega T_{\min}^{(r)}(V;\Omega)=T_{\min}^{(r)}(V;1).
```

Indeed the unit-amplitude field $`\mathbf g(s)=\mathbf h(s/\Omega)/\Omega`$
on $`s\in[0,\Omega T]`$ produces exactly the same gain-dependent
propagator. We therefore work at unit bound in the proofs and restore
$`\Omega`$ in the stated laws.

The full-axis results are invariant under simultaneous rotation of the
control axes and the target. In particular, for principal angle zero
the empty operation is admissible and costs zero time. For nonzero angle
we keep the target as a genuine $`\mathrm{SU}(2)`$ matrix,
including the sign-sensitive case $`\theta=\pi`$.

This work studies minimum control duration in the specified gain model;
it does not model leakage into additional uncontrolled energy levels,
decoherence, a drive with independent calibration errors on each control
axis, or waveform distortions with time-dependent gain.
