# All-order robust small-angle speed limits

[Model and conventions](model.md) · [Exact isotropic first-order result](isotropic.md)

The control is a single open-loop waveform for every value of the unknown common gain. The robustness conditions are exact derivative conditions at the nominal gain, not a fit over a finite grid of error parameters.

## Statement

Let $`B_j=-i\sigma_j`$ for the Pauli matrices with $`j=x,y,z`$, and write a target near the identity uniquely as

```math
V=\exp(a_x B_x+a_y B_y+a_z B_z),\qquad
\theta=\sqrt{a_x^2+a_y^2+a_z^2}.
```

The angle vector is $`\mathbf a=\theta\mathbf n`$ in the notation of the [model](model.md). Use $`T_r^{(3)}(V)`$ and $`T_r^{(xy)}(V)`$ as shorthand for the model's $`T_{\min}^{(r)}(V;\Omega)`$ in the three-axis isotropic and laboratory-equatorial control sets, respectively. The integer $`r\ge 0`$ counts the vanishing derivatives: order $`r`$ means

```math
U_{\epsilon}(T)=V+O(\epsilon^{r+1}),\qquad \epsilon\to0 ,
```

in matrix operator norm. In particular, $`r=0`$ means exact nominal synthesis, without an error-derivative constraint. The bound on the magnitude of the nominal Hamiltonian vector is $`\Omega`$; the sign of each allowed component can be controlled.

**Theorem (fixed-order local laws).** For every fixed nonnegative integer $`r`$ there is a neighborhood of the identity in which

```math
\boxed{\Omega T_r^{(3)}(V)\asymp_r
\theta^{1/(r+1)}}
```

and

```math
\boxed{
\Omega T_r^{(xy)}(V)\asymp_r
\max\left\{
(a_x^2+a_y^2)^{1/(2(2r+1))},
|a_z|^{1/(2r+2)}
\right\}.}
```

Here $`\asymp_r`$ means both upper and lower multiplicative bounds with positive finite constants depending only on $`r`$ and the chosen control model. The bounds are uniform over directions in that neighborhood, including directions varying with $`\theta`$. A zero component contributes zero. In particular, an equatorial rotation has duration exponent $`1/(2r+1)`$, while an axial rotation has exponent $`1/(2r+2)`$. The mixed-axis formula is stronger than stating those two cases separately.

These are local estimates as the target tends to the identity **at fixed robustness order**. They neither identify all constants nor claim an estimate uniform in the robustness order. In the isotropic case $`r=1`$, the separate exact theorem gives $`\Omega T_1^{(3)}(V)=\sqrt{\theta^2+2\pi\theta}`$ on the entire principal-angle range.

## 1. Exact finite-dimensional control problem

Set $`s=1+\epsilon`$ and introduce the finite-dimensional real algebra

```math
A_r=\mathbb R[\epsilon]/(\epsilon^{r+1}).
```

A jet records the Taylor coefficients through degree $`r`$ at $`\epsilon=0`$. Let $`G_r`$ be the group of these jets of smooth $`SU(2)`$-valued curves in $`\epsilon`$, with multiplication obtained by multiplying the curves and truncating. This is a finite-dimensional Lie group. For instance, locally one can write a jet as a value in $`SU(2)`$ times the exponential of a polynomial in $`\epsilon`$ with zero constant coefficient and coefficients in $`\mathfrak{su}(2)`$. Its real Lie algebra is

```math
\mathfrak g_r=\mathfrak{su}(2)\otimes_{\mathbb R} A_r,
\qquad
[f B,g C]=fg[B,C].
```

The entire Lie algebra has dimension $`3(r+1)`$. Although the positive-degree ideal of $`A_r`$ is nilpotent, $`G_r`$ itself need not be a nilpotent group; no nilpotency of the whole group is assumed.

Scale time by $`\Omega`$, letting $`u_j=h_j/\Omega`$. The exact jet evolution is the right-invariant system with identity initial condition, velocity

```math
\frac{dU}{d(\Omega t)}
=s\sum_j u_j B_j U,
\qquad
\sum_j u_j^2\le 1,
```

and generators $`sB_x,sB_y,sB_z`$ or just $`sB_x,sB_y`$, depending on the model. All products here are in the jet algebra. In particular, the scalar controls are real functions of time, **not** functions of the unknown error parameter.

There is no approximate-cancellation step in this rewriting. The ordinary propagator depends analytically on $`s`$: its Dyson series converges on every bounded set of complex $`s`$ for an integrable bounded pulse. Taking its Taylor jet commutes with the integral evolution and gives the displayed finite system. Conversely, the solution of that finite system for any admissible waveform is the Taylor jet of the ordinary propagator, by uniqueness of the finite system. The desired final state is the constant jet equal to $`V`$. This condition is equivalent to exact nominal synthesis plus vanishing first through $`r`$-th derivatives. Taylor's theorem gives the required error order. A waveform reaching the constant jet is therefore an exact feasible solution of the original derivative-constrained problem.

With the Euclidean norm on the allowed generator coefficients, the minimum time of this normalized driftless system is its Carnot–Caratheodory distance from the identity to the target jet. Indeed, every unit-speed-bounded control has length at most its duration; conversely, a horizontal curve of finite length can be reparametrized by arclength to have unit-speed-bounded control for that duration. Care is taken to remove any zero-speed intervals in the reparametrization. The two infima agree. All control components share the same gain, including the longitudinal component when it is allowed.

## 2. The distance estimate used in both models

Let $`F_k`$ be the span at the identity of all brackets of the allowed generators of length at most $`k`$. These spaces form the increasing bracket filtration. Brackets of right-invariant vector fields can differ by a minus sign from brackets of their values in the Lie algebra; their spanned spaces are the same.

Choose an ordered basis $`E_1,\ldots,E_N`$ adapted to this filtration: the basis elements of weights $`w_j\le k`$ span $`F_k`$, and each basis element of weight $`w_j`$ belongs to $`F_{w_j}`$. Extend them to invariant vector fields. With a bracket-generating filtration, the invariance makes the system equiregular. The local coordinates given by

```math
q=\exp\left(\sum_{j=1}^{N}z_j E_j\right)
```

are canonical exponential coordinates of the first kind. They are privileged coordinates with weights $`w_j`$. The standard ball-box theorem gives

```math
d(I,q)\asymp \sum_{j=1}^{N}|z_j|^{1/w_j}
\asymp \max_{1\le j\le N}|z_j|^{1/w_j}
```

in a neighborhood of the identity. For these two standard geometric facts, see Jean, *Control of Nonholonomic Systems*, Sec. 2.1.2 and Appendix B.2 (canonical coordinates), and Theorem 2.1 / Corollary 2.1 (distance and ball-box estimates), linked below. In the present application the dimension is finite for fixed $`r`$; passing from the sum to the maximum changes only constants depending on the model and $`r`$.

The upper estimate means that the actual finite-dimensional driftless control system reaches the specified exact endpoint with the stated length scaling (or paths arbitrarily close to the distance infimum). It is not a statement that a formal commutator expansion has small residual. The lower estimate applies to every admissible horizontal waveform, without a switching-count or smoothness assumption. No specific optimal waveform for orders beyond the exact first-order case is implied by the theorem.

## 3. Three-axis filtration

The Pauli commutation relation in the anti-Hermitian convention is $`[B_j,B_k]=2\sum_\ell\varepsilon_{jk\ell}B_\ell`$. In particular the span of all brackets of two elements of $`\mathfrak{su}(2)`$ is all of $`\mathfrak{su}(2)`$.

Every bracket of length $`j`$ of the initial generators is $`s^j`$ times an element of $`\mathfrak{su}(2)`$. Conversely, such brackets span $`s^j\mathfrak{su}(2)`$ for every $`j\ge1`$: at length one all axes are present; at the next length take brackets with the length-one generators. Induction using the preceding commutation relation proves the claim. Hence

```math
F_k=\sum_{j=1}^{k}s^j\mathfrak{su}(2).
```

The elements $`s^1,\ldots,s^{r+1}`$ form a basis of $`A_r`$. To see independence, if a linear combination vanished modulo $`(s-1)^{r+1}`$, it would be a polynomial of degree at most $`r+1`$ divisible by $`(s-1)^{r+1}`$. Such a polynomial must be a constant multiple of $`(s-1)^{r+1}`$, but its value at $`s=0`$ vanishes. The multiple must be zero.

The generators $`s^jB_\ell`$ for $`1\le j\le r+1`$ and $`\ell=x,y,z`$ consequently form an adapted basis of the whole Lie algebra, with weights $`j`$. Its step is exactly $`r+1`$.

The logarithm of the constant target jet is $`a_xB_x+a_yB_y+a_zB_z`$, with scalar factor $`1`$ in the ring. In this basis

```math
1=1-(1-s)^{r+1}
=\sum_{j=1}^{r+1}(-1)^{j-1}\binom{r+1}{j}s^j
\quad\text{in }A_r.
```

Thus each coordinate of the logarithm of $`V`$ at weight $`j`$ is a component of its angle vector times the corresponding fixed binomial coefficient. The highest-weight coefficient is nonzero, with magnitude one. At least one component of the angle vector has magnitude at least $`\theta/\sqrt 3`$. The largest-weight contribution in the ball-box estimate is therefore bounded below by a fixed multiple of $`\theta^{1/(r+1)}`$. The contributions of all weights are bounded above by fixed multiples of the same expression for sufficiently small $`\theta`$. This proves the three-axis law, uniformly in the rotation axis.

## 4. Equatorial filtration and anisotropy

Now only $`sB_x,sB_y`$ are directly controllable. The parity of the bracket length determines which axes can occur:

- Odd lengths: brackets lie in $`s^j\mathrm{span}\{B_x,B_y\}`$.
- Even lengths: brackets lie in $`s^j\mathrm{span}\{B_z\}`$.

Indeed, an $`xy`$ bracket with another $`xy`$ element lies in the $`z`$ span, an $`xy`$ bracket with a $`z`$ element lies in the $`xy`$ span, and two $`z`$ elements commute. These three identities give the stated containment by induction on bracket length, including arbitrary bracket nestings. Conversely, for length two the bracket of $`sB_x,sB_y`$ gives $`2s^2 B_z`$; bracketing a nonzero $`z`$ generator with each length-one axis produces both equatorial directions at the next odd length. Bracketing these with length-one generators produces the next even $`z`$ direction. This yields all the indicated spans by induction.

Let $`w=s^2-1=2\epsilon+\epsilon^2`$. The change of formal variable from $`\epsilon`$ to $`w`$ is invertible to order $`r`$ since its linear term is nonzero. Thus the ring can equally be written as $`\mathbb R[w]/(w^{r+1})`$.

Each of the scalar lists

```math
s,s^3,\ldots,s^{2r+1},
\qquad
s^2,s^4,\ldots,s^{2r+2}
```

is a basis of $`A_r`$. For the first list divide by the invertible element $`s`$, and for the second divide by the invertible element $`s^2`$. The remaining powers of $`s^2=1+w`$ have a triangular change of basis to $`1,w,\ldots,w^r`$ and are independent.

The coordinate weights are therefore exactly

```math
\begin{array}{ll}
s^{2k+1}B_x,\ s^{2k+1}B_y & 2k+1,\quad 0\le k\le r,\\
s^{2k+2}B_z & 2k+2,\quad 0\le k\le r.
\end{array}
```

At each filtration level the span of the basis of weight at most that level equals the bracket span established above. The whole Lie algebra is reached at step $`2r+2`$.

The constant jet logarithm must be expressed in these adapted bases. For the equatorial directions use the truncated expansion of the inverse square root; for the axial direction use the truncated geometric series. They give the exact ring identities

```math
1=s\sum_{k=0}^{r}\binom{-1/2}{k}(s^2-1)^k,
\qquad
1=s^2\sum_{k=0}^{r}(-1)^k(s^2-1)^k.
```

The first has highest-power coefficient $`\binom{-1/2}{r}=(-1)^r\binom{2r}{r}/4^r`$ on $`s^{2r+1}`$; the second has coefficient $`(-1)^r`$ on $`s^{2r+2}`$. Both are nonzero. These highest-weight coordinates carry the equatorial angle components $`a_x,a_y`$ and the axial component $`a_z`$, respectively, multiplied by fixed nonzero numbers. Lower-weight coordinates carry the same respective components times other fixed numbers. For sufficiently small components, the ball-box estimate therefore reduces to

```math
\Omega T_r^{(xy)}(V)\asymp_r
\max\{|a_x|^{1/(2r+1)},|a_y|^{1/(2r+1)},
|a_z|^{1/(2r+2)}\}.
```

Replacing the first two terms by $`(a_x^2+a_y^2)^{1/(2(2r+1))}`$ changes only constants. This proves the mixed-axis law. It is uniform even when the orientation of the rotation varies with the angle, or when one component vanishes. For example, at $`r=1`$ a pure equatorial rotation has exponent $`1/3`$, a pure axial rotation exponent $`1/4`$, and a fixed mixed axis with nonzero axial projection has exponent $`1/4`$. Turning the axis toward the equator as the angle shrinks can cross over between the two rates; the maximum expression handles that case.

## 5. Independent lower-bound check using the ordinary propagator

The lower bounds can also be proved directly without logarithms or privileged coordinates. This check identifies why derivative cancellation forces small target rotations to arise at high pulse-action degree.

Let

```math
L=\int_0^T\|h(t)\|\,dt\le\Omega T ,
\qquad U(s,T)=I+\sum_{m=1}^{\infty}s^m D_m .
```

The Dyson coefficients satisfy $`\|D_m\|\le L^m/m!`$ in operator norm. For each anti-Hermitian Pauli generator define the scalar coefficient

```math
f_j(s)=\tfrac12\mathrm{Tr}\bigl(B_j^\dagger[U(s,T)-I]\bigr).
```

Its series coefficients have magnitude at most $`L^m/m!`$. At the nominal gain, exact synthesis gives

```math
f_j(1)=a_j\frac{\sin\theta}{\theta},
\qquad
f_j^{(k)}(1)=0\quad(1\le k\le r),
```

with the continuous value of the ratio at $`\theta=0`$.

Write $`E=s\,d/ds`$. Every positive power of $`E`$ up to order $`r`$ is a sum of positive-order ordinary derivatives up to that order with smooth coefficients, so it vanishes on $`f_j`$ at $`s=1`$. For distinct nonzero degrees $`b_1,\ldots,b_r`$, define the polynomial in $`E`$

```math
P(E)=\prod_{k=1}^{r}\left(1-\frac{E}{b_k}\right).
```

The empty product at $`r=0`$ is the identity. The operator satisfies $`(P(E)f_j)(1)=f_j(1)`$, while $`P(E)s^m=P(m)s^m`$; in particular it annihilates the listed degrees. The factorial bound justifies applying this finite-order differential operator termwise even at $`s=1`$.

In the three-axis case choose $`b_k=k`$. Terms of degrees $`1`$ through $`r`$ disappear and the tail bounds give, for $`0\le L\le1`$,

```math
|f_j(1)|\le \sum_{m=r+1}^{\infty}|P(m)|\frac{L^m}{m!}
\le C_r L^{r+1}.
```

With $`\sin\theta/\theta`$ bounded away from zero near the identity, this is a lower bound on the required action of order $`\theta^{1/(r+1)}`$.

In the equatorial case every factor in a Dyson integrand is off-diagonal in the $`Z`$ basis. Products of an odd number of these factors are off-diagonal, and products of an even number are diagonal. Hence $`f_x,f_y`$ have only odd-degree terms; $`f_z`$ has only positive even-degree terms. Choose $`b_k=2k-1`$ for $`f_x,f_y`$, and $`b_k=2k`$ for $`f_z`$. The same factorial-tail argument gives

```math
|f_x(1)|,|f_y(1)|\le C_r L^{2r+1},
\qquad
|f_z(1)|\le C'_r L^{2r+2}.
```

These are precisely the two equatorial-model lower exponents, simultaneously. If $`L`$ is greater than one the corresponding local lower bounds are automatic upon reducing their constants, since the target angle is small. This argument does not give the matching upper bound: that uses the exact finite-jet reachability geometry proved above.

## 6. Relation to prior methods and scope

J.-S. Li and N. Khaneja's work on inhomogeneous quantum ensembles already establishes the usefulness of noncommuting controls to generate polynomial powers of a dispersion parameter. That Lie-polynomial mechanism is inherited here. The calculation above uses the finite Taylor jet at a single nominal gain and its weighted local reachability metric to determine sharp fixed-order **duration exponents**, with a different growth filtration for planar versus isotropic control. It is not a new claim to have first demonstrated ensemble controllability or arbitrary-order error suppression.

Cao, Cui, Yung and Wu formulate robust time-optimal gate synthesis via Taylor-augmented dynamics and study robust quantum speed limits numerically. That is close in motivation and supplies prior augmented-system methodology. The present local bounds are two-sided analytic exponents for the explicitly defined common-gain control models. Low, Yoder and Chuang optimize the number of composite primitive pulses rather than the continuous waveform duration considered here. Results with independent calibration errors, a fixed detuning, unbounded virtual-axis controls, slew constraints, or a different norm budget must be compared under their own assumptions.

The constant-jet target refers to an actual $`SU(2)`$ matrix: we do not quotient its sign. When an isolated qubit gate is specified only up to overall phase, one can instead minimize over both $`V`$ and $`-V`$. For targets sufficiently near the identity the short branch gives the same local laws: the other branch requires a nonvanishing nominal synthesis time.

No gate-duration bound here covers independently fluctuating component gains or a time-varying gain. Nor does it give a uniform finite-error tolerance over a specified interval of gain values as $`r`$ grows. The constants in the all-order estimates may depend strongly on $`r`$. The exact first-order circular solution, covered separately, is a stronger finite-angle result for the three-axis model.

## References

- F. Jean, [*Control of Nonholonomic Systems: From Sub-Riemannian Geometry to Motion Planning*](https://perso.ensta-paris.fr/~fjean/F-Jean_Nonholonomic.pdf), Springer (2014), Secs. 2.1.2, 2.2.1 (Theorem 2.1, Corollary 2.1), and Appendix B.2.
- N. Khaneja and J.-S. Li, [*Noncommuting vector fields, polynomial approximations and control of inhomogeneous quantum ensembles*](https://arxiv.org/abs/quant-ph/0510012) (2005); J.-S. Li and N. Khaneja, [*Control of inhomogeneous quantum ensembles*](https://doi.org/10.1103/PhysRevA.73.030302), Phys. Rev. A **73**, 030302(R) (2006).
- X. Cao, J. Cui, M.-H. Yung and R.-B. Wu, [*Robust Control of Single-Qubit Gates at the Quantum Speed Limit*](https://arxiv.org/abs/2309.05360) (2023).
- G. H. Low, T. J. Yoder and I. L. Chuang, [*Optimal arbitrarily accurate composite pulse sequences*](https://doi.org/10.1103/PhysRevA.89.022341), Phys. Rev. A **89**, 022341 (2014).
