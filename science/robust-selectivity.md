# Exact area of a gain-corrected transverse flip

With $`H=(u_xX+u_yY)/2`$, minimize $`\int |u|\,dt`$ for the **matrix** endpoint $`-iX`$ and zero first propagator derivative when u is scaled by $`1+g`$ at zero gain error. The minimum is

```math
\ell=3P(m_{*})\simeq 8.0934956856,
\qquad D(m_{*})=-\pi/3 .
```

The two scalar functions and the unique root are derived below. Thus in the [norm convention](model.md) of this project the minimum duration is $`\ell/(2\Omega)`$. This solves a fixed equatorial half-turn. The phase-sensitive minus identity and general finite angles remain separate problems. The [three-axis bound](isotropic.md) gives a strict lower bound $`\pi\sqrt{5}`$ on this area.

## From a pulse to a sphere

Identify traceless Hermitian matrices with Pauli vectors. Put $`x=U^\dagger ZU`$ and $`v=U^\dagger (u_x X+u_y Y)U`$. The [interaction-frame constraint](isotropic.md) is $`\int v\,dt=0`$. Also $`x'=x\times v`$, $`x\cdot v=0`$, so $`v=x'\times x`$ and speed is $`|u|`$. The problem becomes shortest length on the unit sphere with

```math
x(T)=-x(0),\qquad I=\int x\times x'\,dt=0 .
```

Indeed rotate a feasible curve to start at the north pole and solve $`U'=-iU(v\cdot\sigma)/2`$ from identity. Uniqueness gives the stated x and the laboratory field is transverse. The endpoint anticommutes with Z, so is a transverse half-turn. A fixed change of the programmed drive phase conjugates it to exactly $`-iX`$, including the sign.

The admissible set is nonempty. Take three consecutive great semicircles between the poles whose oriented normals in the equator sum to zero. Minimize the Dirichlet energy on a fixed interval with the above constraints. Weak compactness in one-dimensional Sobolev space and uniform convergence of a bounded subsequence preserve both constraints. Reparametrization gives constant speed and equivalence to length minimization. Use unit arclength s henceforth.

The differential of I on tangent variations has full rank. Otherwise a fixed nonzero vector a would annihilate even the interior variations, forcing $`a\cdot x=0`$ almost everywhere since the speed is one and the variation of I in direction y with compact support is $`2\int y\times x'\,ds`$. A great circle traversal between antipodes has net angle an odd multiple of π, contradicting zero I even with reversals. Thus the ordinary multiplier rule applies. Varying energy minus $`a\cdot I/2`$ gives

```math
x''=-x+f x\times x',\quad f=a\cdot x,
\qquad x'(T)=-x'(0).
```

Here the boundary term from I cancels for antipodal variations. The equation first holds weakly, then smoothly by the equation itself. A zero multiplier or identically zero f would give an excluded great circle. The solution extends antiperiodically by uniqueness.

## Reduce every extremal to one parameter

Write $`h=|a|`$ and $`b=a\cdot(x\times x')`$. The moving orthonormal frame gives

```math
b=c-f^2/2,\qquad
h^2=f^2+(f')^2+b^2,\qquad
f''=(c-1)f-f^3/2,
```

since $`b'=-ff'`$. The nonzero oscillation crosses zero with nonzero slope. Its successive opposite turning values are separated by a half-period P. The endpoint condition on f and its derivative forces $`T=qP`$ for a positive odd integer q.

For clarity write $`f=2w\sqrt m\cos t`$ with $`dt/ds=w\sqrt{1-m\sin^2 t}`$. This parametrizes every such oscillation. If F is its positive maximum, take $`w^2=1-c+F^2/2`$ and $`m=F^2/(4w^2)`$. The squared slope at a zero is $`F^2(1-c+F^2/4)\gt0`$, giving $`0\lt m\lt1`$. Substitution verifies the differential equation and turning data.

Let K and E denote integrals over $`[0,\pi/2]`$ of $`(1-m\sin^2 t)^{-1/2}`$ and $`(1-m\sin^2 t)^{1/2}`$ respectively. Put $`d=1-E/K`$, $`G=m(1-2d)+d^2`$. Since the integral of b vanishes and b is P-periodic, averaging $`f^2/2`$ over a half-period gives

```math
c=2w^2(m-d),\quad
w=(1-2d)^{-1/2},\quad
h=2w^2\sqrt G,\quad
P=2K/w.
```

In particular m ranges from zero to the unique point where d reaches one half, both endpoints excluded. K increases from π/2 to infinity and E decreases from π/2 to one.

Use the direction of a as polar axis. Since $`h^2-\max f^2=4w^4 d^2\gt0`$, no pole is hit. The longitude advances in each half-period by

```math
D(m)=\int_0^P \frac{h(c-f^2/2)}{h^2-f^2}\,ds ,
```

independent of the initial phase. The required antipode forces qD to be an odd multiple of π. Conversely these scalar formulas generate actual extremal arcs for each m. With $`a=h e_z`$ take $`x(0)=e_x`$, $`x'(0)=(0,c/h,2w^2\sqrt{m(1-m)}/h)`$ in the sphere equation. The initial speed is one, and integration to P returns to the equator with longitude D and zero axial area.

## Exclude longer windings

The half-period decreases strictly, since $`P^2=4K(2E-K)`$ has derivative $`8[(E-K)K'+KE']\lt0`$ in m. To differentiate D, vary the equator-to-equator arcs just constructed, parametrized on a common interval. At unit speed the first variation of length in the interior agrees with that of $`a\cdot I/2`$ with a held fixed at the reference arc. The latter functional has zero variation along the family because axial area is always zero. The only contribution to the derivative of length is therefore the endpoint term of length minus $`a\cdot I/2`$. At the final equator the unit tangent's longitudinal component is $`c/h`$ and the area boundary contribution per radian is $`h/2`$. Thus

```math
P'=-\kappa D',\qquad
\kappa=h/2-c/h=\frac{d(1-d)}{(1-2d)\sqrt G}\gt0 .
```

Hence D increases strictly. At the upper end $`w\to\infty`$, h is of order $`w^2`$ and f is of order at most w, so the longitude integrand is bounded and D tends to zero with P. At the lower end write

```math
D=hP/2-h(h^2/2-c)\int_0^P\frac{ds}{h^2-f^2}.
```

As m tends to zero the integral is asymptotic to $`\pi/(2w^3 d h)`$. Indeed use t from zero to π, replace $`ds/dt`$ uniformly by $`(1+o(1))/w`$, and integrate the reciprocal of $`4w^4d^2+4w^2 m\sin^2 t`$ by the tangent substitution. Since $`h^2/2-c=2w^4 d(1-d)`$, D tends to minus π.

Finally κ increases strictly with m. Differentiating the defining integrals gives $`d'=G/[2m(1-m)]`$ (use $`E'=(E-K)/(2m)`$ and $`K'=[E/(1-m)-K]/(2m)`$, the latter by integration by parts). Because d is a weighted mean of $`m\sin^2 t`$, we have $`d\lt m`$, so $`G\ge d(1-d)`$ and $`G\ge m(1-m)`$. Hence

```math
\frac{dG}{dd}=
\frac{2m(1-m)}G(1-2d)-2(m-d)\le 2(1-2d).
```

The logarithmic derivative of κ in d is at least $`2/(1-2d)\gt0`$ by substitution. Viewed as a function of $`y=-D\in(0,\pi)`$, P therefore increases strictly and is strictly concave with value zero at y=0. In particular P divided by y decreases.

An odd q must be at least three because $`0\lt y\lt\pi`$. For fixed q the least candidate length is bounded below by q times P at $`y=\pi/q`$. The ratio just proved makes this bound smallest for q=3. At the unique root $`D=-\pi/3`$, three consecutive arcs indeed attain it. Translation through one half-period reflects the polar coordinate and rotates longitude by D. On the transverse part of the area vector this acts by minus the planar rotation through D, whose first three powers sum to zero. The axial part already vanishes. The endpoint is antipodal. The smooth lift above completes the construction.

## Recover the laboratory pulse

The body field satisfies $`v'=f x'`$. Conjugation into the laboratory frame adds no commutator contribution to its own derivative, so the unit transverse drive has phase derivative f. Start at $`t=-\pi/2`$ in the oscillation parametrization and evolve through three half-periods. One may use phase $`2\arcsin(\sqrt m\sin t)`$ plus a constant, since its arclength derivative is f. The constant aligns the final half-turn to the prescribed signed axis.

## Consequence for a common drive

With spectator spacing Δ and fixed joint half-diamond tolerance ε, the [selective gate problem](https://github.com/GoGoKo699/Frequency-Selective-Gate-Time/blob/ee9b03ab443f60a6417468f6f28459a4c8358d10/science/robust-selectivity.md) charges the squared area. The resulting coefficient of $`\ln N`$ is $`\ell^2/(4\Delta\arcsin\epsilon)`$. Only the resonant derivative is constrained. The smooth curve permits a speed taper at the endpoints to suppress first-order spectator leakage while keeping its gain response unchanged.

[Cao et al.](https://arxiv.org/abs/2309.05360) use numerical optimization for robust gate times. [Low, Yoder and Chuang](https://arxiv.org/abs/1307.2211) count prescribed pulse primitives. The length proof here optimizes over arbitrary transverse controls at this particular endpoint and order.

[Return to the project](../README.md)

[Companion analysis in Frequency-Selective-Gate-Time](https://github.com/GoGoKo699/Frequency-Selective-Gate-Time/blob/ee9b03ab443f60a6417468f6f28459a4c8358d10/science/robust-selectivity.md). Compare the sum of spectator eigenangles with the energy of a smooth stretched pulse.
