# Exact isotropic first-order speed limit

## Theorem

In the [isotropic control model](model.md), for every target with
principal eigenangle $`0\leq\theta\leq\pi`$ the shortest duration for
first-order common-gain correction is

```math
\boxed{\Omega T_{\min}^{(1)}(V;\Omega)
=\sqrt{\theta^2+2\pi\theta}.}
```

The norm condition is $`U_\epsilon(T)=V+O(\epsilon^2)`$. The result is
phase sensitive. For the extremal cyclic phase gate $`V=-I_2`$,
the answer is $`\pi\sqrt{3}/\Omega`$, whereas the nominal gate with
no gain correction requires only $`\pi/\Omega`$. More generally,
the nominal minimum is $`\theta/\Omega`$: identify
$`\mathrm{SU}(2)`$ with the unit three-sphere through
$`U=a_0I_2-i\mathbf b\cdot\boldsymbol{\sigma}`$,
where $`a_0^2+\|\mathbf b\|_2^2=1`$. Schrödinger evolution has
three-sphere speed equal to the Hamiltonian norm. The spherical distance
from the identity to the target is its principal eigenangle, attained
by the constant field along the target axis.

We prove the theorem by constructing a pulse and then proving a matching
global lower bound over **all measurable admissible fields**. The
bound is not restricted to a pulse ansatz or a fixed number of segments.

## Explicit attaining waveform

Normalize to $`\Omega=1`$. For a nonzero angle define

```math
T=\sqrt{\theta^2+2\pi\theta}, \qquad
a=\frac{\pi}{T}, \qquad
W(t)=\exp[-it(X+aZ)].
```

Choose the laboratory field

```math
H_0(t)=W(t)XW(t)^\dagger.
```

This is traceless Hermitian and its spectral norm is exactly one. To
solve the actual gain-dependent dynamics, substitute
$`U_\epsilon(t)=W(t)Q_\epsilon(t)`$ into the Schrödinger equation. The
new propagator obeys

```math
\dot Q_\epsilon(t)=-i(\epsilon X-aZ)Q_\epsilon(t),
\qquad Q_\epsilon(0)=I_2,
```

so the exact result is

```math
U_\epsilon(t)=W(t)\exp[-it(\epsilon X-aZ)].
```

At the chosen time, the second factor at zero gain error is
$`\exp(i\pi Z)=-I_2`$. Therefore the target attained at zero gain
error is $`V_0=-W(T)`$. Its eigenangle is determined by

```math
\sqrt{T^2+\pi^2}=\theta+\pi,
\qquad
\frac{1}{2}\mathrm{Tr}(V_0)=\cos\theta.
```

Every target with the same eigenangle is a conjugate of $`V_0`$.
Pick a constant $`S\in\mathrm{SU}(2)`$ such that
$`V=SV_0S^\dagger`$ and choose the field
$`SH_0(t)S^\dagger`$. This is a change of the programmed field
direction, not an extra gate or a free basis-change operation.
The gain-dependent dynamics and its error transform by the same
conjugation. For $`\theta=0`$, use the empty operation instead.

### Exact gain error

Define $`b=\sqrt{\pi^2+\epsilon^2T^2}`$. The eigenvalues of
$`Q_\epsilon(T)`$ are $`e^{\pm ib}`$. As
$`Q_0(T)=-I_2`$, unitarity gives the exact norm difference

```math
\|U_\epsilon(T)-U_0(T)\|
=2\left|\sin\!\left(\frac{\sqrt{\pi^2+\epsilon^2T^2}-\pi}{2}\right)\right|.
```

Consequently,

```math
\|U_\epsilon(T)-U_0(T)\|
=\frac{T^2}{2\pi}\epsilon^2+O(\epsilon^4)
\quad\text{as }\epsilon\to0.
```

This verifies exact first-order correction. On restoring dimensions the
formula holds with $`T`$ in both expressions on the right replaced by
$`\Omega T`$. In particular the leading error coefficient for
the cyclic target is $`3\pi/2`$.

## Interaction-frame reformulation

Let $`U(t)=U_0(t)`$ be the nominal propagator of any admissible field,
and define the body-frame Hamiltonian

```math
B(t)=U(t)^\dagger H_0(t)U(t)
=\mathbf v(t)\cdot\boldsymbol{\sigma}.
```

Writing $`U_\epsilon(t)=U(t)E_\epsilon(t)`$ yields
$`\dot E_\epsilon=-i\epsilon B(t)E_\epsilon`$ with identity initial
condition. Its first-order integral is

```math
E_\epsilon(T)
=I_2-i\epsilon\int_0^TB(t)\,dt+O(\epsilon^2).
```

The remainder is controlled for every bounded measurable field by the
time-ordered series. Thus first-order correction is exactly the
vector closure constraint

```math
\int_0^T\mathbf v(t)\,dt=0.
```

Unitary conjugation preserves the isotropic norm constraint. Conversely,
given any admissible body-frame field, the equation
$`\dot U=-iUB`$ determines the nominal evolution, and the laboratory
waveform is $`H_0=UBU^\dagger`$. This is admissible and reproduces
the given field. Hence there is no loss in using the following
minimum-time problem on the product Lie group
$`\mathrm{SU}(2)\times\mathbb R^3`$:

```math
\begin{aligned}
\dot U(t)&=-iU(t)\,\mathbf v(t)\cdot\boldsymbol{\sigma},
& U(0)&=I_2,& U(T)&=V,\\
\dot{\mathbf x}(t)&=\mathbf v(t),
& \mathbf x(0)&=0,&\mathbf x(T)&=0,\\
\|\mathbf v(t)\|_2&\leq1.
\end{aligned}
```

### Existence of a time minimizer

The explicit pulse proves that the specified endpoint is reachable.
For a nonidentity target the infimum time is positive: the norm
distance from the identity is at most the integral of the Hamiltonian
norm.

To see that the infimum is attained, choose trajectories with durations
$`T_j`$ converging to the infimum $`T_*`$. Reparameterize them onto
$`[0,1]`$ by replacing the body-frame field with
$`\mathbf w_j(s)=T_j\mathbf v_j(sT_j)`$. These fields are uniformly
bounded, and a subsequence converges in the weak-star topology of
$`L^\infty`$ to a field of norm at most $`T_*`$ almost everywhere.
The corresponding state trajectories are uniformly Lipschitz, and
subsequences converge uniformly. Their integral equations pass to the
limit: the product of a uniformly converging state and a weak-star
converging bounded field converges against each integration interval.
The initial and terminal conditions are unchanged. Rescaling time back
to $`[0,T_*]`$ yields an admissible minimizer.

This ensures a global minimum is among the extremals analyzed below.

## Matching global lower bound

Use the anti-Hermitian basis $`-iX,-iY,-iZ`$ for
$`\mathfrak{su}(2)`$. In corresponding vector coordinates the
Lie bracket is twice the cross product.

Apply the Pontryagin maximum principle to the fixed endpoint, free
final-time problem above. Trivialize the costate in the body frame.
Denote its two momentum vectors by $`\mathbf p,\mathbf q`$ and
the cost multiplier by $`\lambda_0\leq0`$. The control
Hamiltonian and the costate equations are

```math
\begin{aligned}
\mathcal H&=(\mathbf p+\mathbf q)\cdot\mathbf v+\lambda_0,\\
\dot{\mathbf p}&=2\mathbf p\times\mathbf v,\\
\dot{\mathbf q}&=0.
\end{aligned}
```

For the middle equation, a body-frame state variation $`\boldsymbol\eta`$
satisfies
$`\dot{\boldsymbol\eta}=2\boldsymbol\eta\times\mathbf v+\delta\mathbf v`$. Differentiating its pairing with the costate
yields the stated sign. The momentum equations are understood almost
everywhere, and the momenta are absolutely continuous.

The multiplier and costate are not jointly zero. Almost everywhere
the maximizing control maximizes $`\mathcal H`$ over the unit ball.
The maximized Hamiltonian is zero along the minimizer because final
time is free and the problem is autonomous.

### Abnormal extremals cannot reach the target

If $`\lambda_0=0`$, maximization and zero maximized Hamiltonian
give $`\|\mathbf p+\mathbf q\|_2=0`$. Thus
$`\mathbf p=-\mathbf q`$, a constant nonzero vector by
nontriviality of the costate. The equation for
$`\dot{\mathbf p}`$ forces $`\mathbf v`$ to be parallel to
$`\mathbf p`$ almost everywhere. All the body-frame Hamiltonians
then commute. Since the field has zero integral, its resulting
unitary is exactly $`I_2`$.

This contradicts a nonidentity target. Every minimizing extremal for
such a target is therefore normal.

### Normal extremals are complete circular revolutions

Normalize $`\lambda_0=-1`$. The maximum principle gives

```math
\|\mathbf p(t)+\mathbf q\|_2=1,
\qquad \mathbf v(t)=\mathbf p(t)+\mathbf q.
```

The continuous costate provides this representative for the control.
Differentiating gives

```math
\dot{\mathbf v}=-2\mathbf q\times\mathbf v.
```

If $`\mathbf q=0`$, the field is a constant unit vector and
cannot have zero integral for positive duration. If
$`\mathbf q\ne0`$, the component of $`\mathbf v`$ parallel
to $`\mathbf q`$ is constant, so closure forces that component
to vanish. The field is therefore a unit-magnitude circularly
rotating vector in the plane perpendicular to $`\mathbf q`$, with
angular frequency $`2\|\mathbf q\|_2`$.

The integral of a unit vector rotating at constant nonzero angular
frequency vanishes exactly when it completes a positive integer
number $`m`$ of periods:

```math
\|\mathbf q\|_2\,T=m\pi,\qquad m=1,2,3,\ldots.
```

A fixed spatial rotation of the axes lets us represent this optimal
body-frame Hamiltonian as

```math
B(t)=\cos(2at)X+\sin(2at)Y,
\qquad a=\frac{m\pi}{T}.
```

The sign of the rotational axis can be incorporated in the choice of
axes. Define $`R(t)=\exp(-iatZ)`$. Since
$`B(t)=R(t)XR(t)^\dagger`$, the product $`U(t)R(t)`$
satisfies the constant-Hamiltonian right-multiplication equation and
has the explicit solution

```math
U(t)=\exp[-it(X+aZ)]\exp(iatZ).
```

At time $`T`$ its second factor is $`(-1)^mI_2`$. Taking
the trace gives

```math
\frac12\mathrm{Tr}(U(T))
=\cos\left(\sqrt{T^2+m^2\pi^2}-m\pi\right).
```

Let

```math
\alpha=\sqrt{T^2+m^2\pi^2}-m\pi.
```

This is nonnegative, with $`\cos\alpha=\cos\theta`$ at the
target endpoint. Since $`\theta\in(0,\pi]`$ is the smallest
nonnegative real number with that cosine, it follows that
$`\alpha\geq\theta`$, and hence

```math
\begin{aligned}
T^2&=\alpha^2+2m\pi\alpha\\
&\geq\theta^2+2m\pi\theta\\
&\geq\theta^2+2\pi\theta.
\end{aligned}
```

The explicit pulse attains this bound with one revolution.
The existence argument and exclusion of abnormal minimizers make
this a global optimum, rather than a candidate extremal.

## Effect of losing the third control axis

The isotropic minimum is a universal lower bound on any equatorial
implementation. It is moreover **strict** for a nonidentity target
whenever an equatorial solution exists at finite time. To attain
the isotropic bound, the preceding proof requires exactly one
full body-frame revolution. In the axes used there the attaining
laboratory field must be of the form

```math
H_0(t)=W(t)XW(t)^\dagger,
\qquad W(t)=\exp[-it(X+aZ)],\qquad a=\pi/T.
```

The corresponding field vector rotates through angle $`2\sqrt{1+a^2}T`$ about the axis proportional
to $`(1,0,a)`$. Its component along this axis is
$`1/\sqrt{1+a^2}`$ and its orthogonal component has magnitude
$`a/\sqrt{1+a^2}`$. Both are nonzero. That angle equals $`2(\theta+\pi)`$, exceeding one full period. The
rotation of the orthogonal component, together with the fixed
nonzero parallel component, spans three-dimensional space over the
pulse. A fixed global conjugation does not change that span.
No such waveform can lie in a fixed equatorial plane.

For the strict inequality, the compactness argument can also be
applied in the laboratory frame with controls in the equatorial disk.
In that argument one keeps the state $`U_0`$ together with the
gain-derivative accumulator
$`\int_0^t U_0(s)^\dagger H_0(s)U_0(s)\,ds`$.
Weak-star convergence of the controls and uniform convergence of
the nominal propagators preserve this accumulator and its zero
endpoint as well as the fixed admissible disk. A finite equatorial
infimum is therefore attained, and equality with the isotropic bound
would give an impossible equatorial isotropic minimizer.

For the cyclic target there is a simple finite upper bound. Use
four equatorial rectangular pulses with laboratory axes

```math
X,\quad -Y,\quad X,\quad -Y
```

in that chronological order, each of duration $`\pi/(2\Omega)`$.
Their nominal product is $`(YX)^2=-I_2`$. Their successive
body-frame axes are $`X,Y,-X,-Y`$, and therefore their integrated
body-frame field is zero. This verifies exact first-order correction.
Combining the strict lower bound and the explicit sequence gives

```math
\boxed{\pi\sqrt{3}\lt\Omega T_{\min,\mathrm{XY}}^{(1)}(-I_2;\Omega)
\leq2\pi.}
```

This is a bounded interval, not a claim of exact finite-angle
equatorial optimality.
