# Thirty milestones

## Phase I — Background and preliminaries (12 milestones)

The background progresses from a single rotation and a calibration error to the geometry of admissible motion. Twelve milestones are needed to connect the quantum control model to the weighted-coordinate theorem without presupposing that either field alone supplies the robust speed limit.

### M01 — A gate is an endpoint

- **Central question:** What is specified by a desired single-qubit gate, and what remains free?
- **Understanding target:** Distinguish the desired unitary matrix, the control Hamiltonian as a function of time, and the intermediate propagators. Many trajectories can share the same endpoint.
- **Dependencies and story role:** None. Establishes the controlled object and its endpoint condition.
- **Conceptual connection:** Time minimization chooses a trajectory, not a different target gate.
- **Source pointers:** [Model](../science/model.md).

### M02 — Bounded Hamiltonian strength

- **Central question:** What physically prevents the ideal gate from being instantaneous?
- **Understanding target:** Explain the cap on the Euclidean norm of the commanded real Pauli coefficients and why a larger permitted norm rescales the duration. Distinguish a norm cap from independent per-axis caps and a slew-rate cap.
- **Dependencies and story role:** M01. Introduces the charged resource and allowed velocities.
- **Conceptual connection:** The norm cap defines the geometry in which the shortest robust route is to be measured.
- **Source pointers:** [Model](../science/model.md); Jean §1.2 via the [bridge](JEAN_BRIDGE.md).

### M03 — Principal eigenangle and physical phase

- **Central question:** How large is an SU(2) gate?
- **Understanding target:** Relate eigenvalues of the target matrix to its principal eigenangle, recognize that a Bloch-sphere rotation has twice that angle, and distinguish a matrix from the same channel with a global sign.
- **Dependencies and story role:** M01–M02. Specifies the target size before defining robustness.
- **Conceptual connection:** The time formula uses the SU(2) eigenangle, not the Bloch angle; a phase-sensitive target of minus the identity is not assigned zero cost.
- **Source pointers:** [Model](../science/model.md); [interpretation](../science/interpretation.md).

### M04 — One unknown common gain

- **Central question:** What changes when every commanded Hamiltonian coefficient has the same unknown fractional error?
- **Understanding target:** Distinguish one static multiplier shared throughout a waveform from independent pulse errors, time-dependent noise, and axis misalignment. Explain why the waveform must not depend on the unknown multiplier.
- **Dependencies and story role:** M01–M03. Introduces the uncertainty that changes the endpoint problem.
- **Conceptual connection:** A fixed uncertain scalar creates a curve of propagators, not just one nominal propagator.
- **Source pointers:** [Model](../science/model.md).

### M05 — Exact Taylor-order robustness

- **Central question:** What does cancellation through a specified order actually require?
- **Understanding target:** Explain why the nominal propagator must equal the target and its first through r-th derivatives with respect to the common gain must vanish. Distinguish this exact local condition from a guarantee over a finite gain interval or a fit to sampled values.
- **Dependencies and story role:** M04. States the error criterion.
- **Conceptual connection:** A robust endpoint constrains both the gate and its local response to error.
- **Source pointers:** [Model](../science/model.md); [jet scaling](../science/jet-scaling.md).

### M06 — Why the frame matters

- **Central question:** How can the same perturbation have different error directions at different times?
- **Understanding target:** Distinguish the laboratory Hamiltonian from the Hamiltonian conjugated by the nominal propagator. Explain how conjugation rotates Pauli coefficients and preserves their Euclidean norm.
- **Dependencies and story role:** M01–M05. Introduces the body-frame representation needed for the first-order error.
- **Conceptual connection:** Integrating the laboratory coefficients is generally not the same as integrating the transported error.
- **Source pointers:** [Model](../science/model.md); [isotropic proof](../science/isotropic.md).

### M07 — Noncommuting rotations

- **Central question:** Why can a loop of rotations with zero vector sum still produce a gate?
- **Understanding target:** Explain the group-commutator mechanism and how a new direction arises at the second order in the segment duration. Distinguish vector addition from multiplication of finite rotations.
- **Dependencies and story role:** M03, M06. Establishes why error cancellation and nontrivial gate motion can coexist.
- **Conceptual connection:** Loops can remove linear uncertainty while preserving a higher-order nominal action.
- **Source pointers:** Worked example in the [bridge](JEAN_BRIDGE.md); Jean §1.2.

### M08 — Motion with constrained directions

- **Central question:** If the controller cannot move instantaneously in every desired direction, can it still reach those directions?
- **Understanding target:** Distinguish directly available control vector fields from directions generated by compositions of flows. Explain why control distance need not coincide with Euclidean coordinate distance.
- **Dependencies and story role:** M02, M07. Connects quantum rotations to nonholonomic control.
- **Conceptual connection:** Restricting the laboratory control axes changes the geometry, even when the target gate remains reachable.
- **Source pointers:** Jean §1.2 and §2.1.2 via the [bridge](JEAN_BRIDGE.md); [jet scaling](../science/jet-scaling.md).

### M09 — Necessary conditions for a shortest route

- **Central question:** How does a geometric optimal-control proof avoid assuming that a convenient pulse is globally optimal?
- **Understanding target:** Recognize the role of a costate and a maximizing control in Pontryagin's maximum principle; distinguish normal and abnormal candidate minimizers.
- **Dependencies and story role:** M02, M08. Prepares the exact first-order converse.
- **Conceptual connection:** A pulse construction is an upper bound; a complete optimality proof must consider all possible minimizing extremals.
- **Source pointers:** [Isotropic proof](../science/isotropic.md). Jean does not supply this project's Pontryagin calculation.

### M10 — Bracket filtration and weights

- **Central question:** What does it mean for a direction to become accessible only after several nested brackets?
- **Understanding target:** Explain the successive spans of brackets of increasing length and the weight of a basis direction that first appears in a given span.
- **Dependencies and story role:** M07–M08. Introduces a systematic ordering of constrained motion.
- **Conceptual connection:** Higher-weight error-canceling directions become slower to reach at small times.
- **Source pointers:** Jean §2.1.2; [bridge](JEAN_BRIDGE.md); [jet scaling](../science/jet-scaling.md).

### M11 — Privileged coordinates and the ball-box law

- **Central question:** How do geometric weights become estimates of minimum control time?
- **Understanding target:** Interpret an adapted coordinate basis and the local comparison between control distance and the maximum of coordinate magnitudes raised to inverse weights. Recognize that the comparison has fixed-geometry constants and is local.
- **Dependencies and story role:** M08, M10. Supplies the general mathematical distance theorem.
- **Conceptual connection:** If every target coordinate scales linearly with its small angle but one has the highest nonzero weight, that coordinate determines the distance exponent.
- **Source pointers:** Jean §2.2.1, Theorem 2.1, and Appendix B.2, Lemma B.2; [bridge](JEAN_BRIDGE.md).

### M12 — The complete robust-control question

- **Central question:** What exactly must be minimized across allowed waveforms?
- **Understanding target:** Assemble the fixed gain uncertainty, chosen phase-sensitive matrix, requested robustness order, aggregate norm cap, and laboratory axis restrictions into one endpoint problem. Separate the ideal speed, robust finite-angle optimum, and robust small-angle order.
- **Dependencies and story role:** M01–M11. Completes the preliminary framework.
- **Conceptual connection:** The remaining milestones solve this defined problem in different parameter regimes rather than changing its resources or target.
- **Source pointers:** [Scientific account](../science/README.md); [model](../science/model.md).

## Phase II — Narrative and innovation (18 milestones)

The narrative develops two related contributions: an exact minimum-time result for isotropic first-order robustness, and an all-fixed-orders scaling classification for isotropic and equatorial controls. It concludes by integrating their distinct guarantees, common geometry, and limits.

### M13 — First-order cancellation becomes closure

- **Central question:** What simple condition represents the first derivative of the propagator when all axes are available?
- **Understanding target:** Derive the first-order variation in nominal body coordinates and explain why zero integrated body-frame vector is necessary and sufficient for first-order cancellation.
- **Dependencies and story role:** M04–M07, M12. Converts the original robust endpoint into a closure constraint.
- **Conceptual connection:** The gate trajectory can be nontrivial even when its accumulated vector ends at zero.
- **Source pointers:** [Isotropic proof](../science/isotropic.md); [model](../science/model.md).

### M14 — A product geometry with an attained minimum

- **Central question:** How can a gate endpoint and its error closure be tracked simultaneously?
- **Understanding target:** Describe the extended state as a gate plus a three-component integral, the base and endpoint of that integral being zero. Explain the reversible nominal-frame description and why a time minimizer exists under the bounded measurable control model.
- **Dependencies and story role:** M02, M08–M09, M13. Makes the optimal-control proof applicable to the enlarged system.
- **Conceptual connection:** Compactness and the extended dynamics justify studying minimizers rather than only trial pulses.
- **Source pointers:** [Isotropic proof](../science/isotropic.md).

### M15 — Normal extremals rotate

- **Central question:** What shape must a nontrivial normal minimizing body-frame control take?
- **Understanding target:** Interpret the constant translation costate and the evolving rotational costate. Explain why maximization over the Euclidean ball gives a unit-speed rotating vector around a fixed axis.
- **Dependencies and story role:** M09, M14. Identifies the candidate family from necessary conditions.
- **Conceptual connection:** The circular geometry follows from the time-optimal equations; it is not an ansatz chosen before the converse.
- **Source pointers:** [Isotropic proof](../science/isotropic.md).

### M16 — Abnormal extremals cannot realize the task

- **Central question:** Why is it not enough to analyze normal extremals?
- **Understanding target:** Explain the separate zero-maximized-Hamiltonian case, why its body control lies in one fixed direction, and why closure forces its gate endpoint to be the identity.
- **Dependencies and story role:** M09, M13–M15. Excludes the alternative optimality branch for nonidentity targets.
- **Conceptual connection:** This step protects the global lower bound against minimizers omitted by a normal-only calculation.
- **Source pointers:** [Isotropic proof](../science/isotropic.md).

### M17 — Closure quantizes the winding

- **Central question:** Which rotating normal extremals can have zero body-frame integral?
- **Understanding target:** Explain why the parallel component must vanish and the transverse vector must complete an integer number of revolutions. Distinguish the winding from the target eigenangle.
- **Dependencies and story role:** M13, M15–M16. Reduces all candidate minimizers to a family indexed by positive integers.
- **Conceptual connection:** Exact error closure produces a discrete condition on a continuous time-optimal trajectory.
- **Source pointers:** [Isotropic proof](../science/isotropic.md).

### M18 — Converting winding into a lower bound

- **Central question:** How does the gate endpoint constrain the duration of each possible winding?
- **Understanding target:** Use a rotating frame to relate the gate trace to the accumulated angular quantities; explain why the principal eigenangle cannot exceed the smallest nonnegative unfolded angle and why the least winding gives the sharpest universal time lower bound.
- **Dependencies and story role:** M03, M17. Turns the normal extremal classification into a quantitative converse.
- **Conceptual connection:** The lower bound includes arbitrary admissible waveforms because every nonidentity minimizer must be among the classified extremals.
- **Source pointers:** [Isotropic proof](../science/isotropic.md).

### M19 — A waveform that attains the bound

- **Central question:** Can a single-revolution trajectory actually reach the chosen target at the lower-bound time?
- **Understanding target:** Follow the explicit rotating laboratory-control construction, including how one fixed conjugation selects the target axis without implementing extra physical gates.
- **Dependencies and story role:** M06, M17–M18. Supplies the constructive upper bound matching the converse.
- **Conceptual connection:** The matching duration establishes the exact isotropic first-order minimum, rather than only a necessary time scale.
- **Source pointers:** [Isotropic proof and construction](../science/isotropic.md); [verification](../verification/README.md).

### M20 — Exact gain response of the optimal pulse

- **Central question:** Does the attaining waveform cancel the error exactly through first order, or just approximately?
- **Understanding target:** Explain how the error-dependent rotating-frame evolution gives a quadratic leading operator error and an exact response formula at arbitrary gain. Distinguish the exact formula from its small-error expansion.
- **Dependencies and story role:** M04–M05, M19. Checks that the construction satisfies the original operational robustness criterion.
- **Conceptual connection:** Robustness is a property of the predetermined waveform under error, not an adjustment performed once the gain is learned.
- **Source pointers:** [Isotropic proof](../science/isotropic.md); [verification](../verification/README.md).

### M21 — The first-order speed law and its phase convention

- **Central question:** Why does first-order robustness cost a square-root-in-angle duration at small angles?
- **Understanding target:** Interpret the exact isotropic law, its continuous limit at identity, and its nonzero cost at the phase-sensitive target minus identity. Contrast the projective/channel variant, which can choose the cheaper of the two matrix representatives. Explain why an isotropic optimal cone cannot be implemented in a fixed equatorial plane, and distinguish the strict lower bound for the cyclic gate from the four-pulse equatorial upper bound.
- **Dependencies and story role:** M03, M18–M20. Synthesizes the exact result and its practical meaning.
- **Conceptual connection:** Nominal gate size and exact error cancellation can impose different orders of time cost; the target's phase convention matters.
- **Source pointers:** [Isotropic proof](../science/isotropic.md); [interpretation](../science/interpretation.md).

### M22 — A jet is the gate together with its derivatives

- **Central question:** How can every fixed Taylor robustness order be represented as a single finite-dimensional endpoint?
- **Understanding target:** Explain multiplication of truncated Taylor jets at gain one, why a constant target jet encodes the exact derivative conditions, and why the lifted control has one gain factor.
- **Dependencies and story role:** M05, M10–M12. Replaces the first-order integral with a general-order construction.
- **Conceptual connection:** The robustness requirement becomes exact reachability in a larger Lie group, not merely approximation of the nominal matrix.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); [model](../science/model.md).

### M23 — Isotropic brackets generate successive powers

- **Central question:** When all three axes are available, which independent gain powers can be generated at each bracket length?
- **Understanding target:** Explain how the Pauli commutator and multiplication of gain factors generate one copy of every axis at each positive degree; identify why the first r+1 powers form a basis of the truncated polynomial algebra.
- **Dependencies and story role:** M07, M10, M22. Computes the isotropic filtration and its weights.
- **Conceptual connection:** The gain powers describe different error derivatives even when they multiply the same physical axis.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); Jean §2.1.2.

### M24 — Isotropic target interpolation

- **Central question:** Which weighted coordinate of a constant isotropic target jet is unavoidable?
- **Understanding target:** Explain the representation of the constant polynomial in the first r+1 positive gain powers and why its highest coefficient is nonzero. Apply the ball-box comparison to obtain the angle exponent 1/(r+1).
- **Dependencies and story role:** M11, M22–M23. Establishes the fixed-order isotropic scaling law.
- **Conceptual connection:** The time is set by the deepest required bracket layer, not by the number of gate parameters.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); Jean §2.2.1 and Appendix B.2.

### M25 — Equatorial brackets alternate parity

- **Central question:** Why does eliminating the laboratory Z control reorganize the entire higher-order geometry?
- **Understanding target:** Explain why brackets of the X and Y directions first create Z, why further brackets return to the equatorial plane, and why odd and even gain powers are assigned to distinct axis subspaces.
- **Dependencies and story role:** M07–M08, M10, M22. Derives the anisotropic bracket filtration.
- **Conceptual connection:** The hardware restriction creates different weights for the plane and its perpendicular axis, rather than simply changing a constant prefactor.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); Jean §2.1.2.

### M26 — A constant equatorial jet

- **Central question:** How deep into the odd-power basis must one go to reach a robust rotation about an equatorial axis?
- **Understanding target:** Explain how truncated interpolation by the odd powers produces the constant gain polynomial with a nonzero final coefficient, and why the last required weight is 2r+1.
- **Dependencies and story role:** M11, M22, M25. Establishes the equatorial-target small-angle exponent 1/(2r+1).
- **Conceptual connection:** The target is directly available in the ideal system but exact cancellation imposes a deeper path in the lifted system.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); Jean §2.2.1 and Appendix B.2.

### M27 — A constant vertical jet

- **Central question:** What additional constraint is imposed by a Z-axis target when the controller only has X and Y?
- **Understanding target:** Explain the even-power interpolation, its nonzero highest coefficient at weight 2r+2, and the resulting exponent 1/(2r+2). Explain how a mixed-axis target is governed by the maximum of the weighted equatorial and axial component magnitudes, even when its orientation varies with target size.
- **Dependencies and story role:** M22, M25–M26. Completes the equatorial-control classification together with the preceding plane case.
- **Conceptual connection:** The target that is absent from the instantaneous controls must be created and made robust via the bracket geometry.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); Jean §2.2.1 and Appendix B.2.

### M28 — Exact endpoint versus asymptotic control cost

- **Central question:** Does an asymptotic theorem mean the gate and Taylor derivatives are only approximately correct?
- **Understanding target:** Distinguish the sharp asymptotic comparison of the minimum duration from the exact finite-jet endpoint condition. Explain the role of the ball-box upper and lower bounds, why the direct Dyson-series polynomial-filter argument independently proves the lower exponents, and why constants need not be uniform in the robustness order.
- **Dependencies and story role:** M11, M22–M27. Consolidates the proof meaning and the limiting order.
- **Conceptual connection:** There exist exactly order-r robust waveforms of the stated small-angle time order, although the geometry theorem does not give every optimal waveform explicitly.
- **Source pointers:** [Jet scaling](../science/jet-scaling.md); [interpretation](../science/interpretation.md).

### M29 — What a numerical and analytical check can establish

- **Central question:** How can one check the gain law and its predicted time dependence without mistaking finite examples for a converse?
- **Understanding target:** Distinguish direct evolution under the commanded waveform, checks of its nominal gate and gain-error response, exact rational polynomial checks, and the analytical optimality and scaling proofs. Identify the appropriate model for each example, particularly isotropic versus equatorial controls.
- **Dependencies and story role:** M19–M20, M24, M26–M28. Connects the proof mechanisms to reproducible evidence.
- **Conceptual connection:** Finite calculations test construction and conventions; global optimality and exact asymptotic exponents are proven by the corresponding geometric arguments.
- **Source pointers:** [Verification](../verification/README.md); [isotropic proof](../science/isotropic.md); [jet scaling](../science/jet-scaling.md).

### M30 — The robust speed-limit story as a whole

**Application.** Lift a transverse trajectory to the unit sphere. Use its vector area and endpoints to test whether a proposed pulse is robust. [Check the argument](../science/robust-selectivity.md).

- **Central question:** What do the exact and scaling laws tell us about the price of error cancellation?
- **Understanding target:** Integrate the exact isotropic first-order law with the fixed-order isotropic and uniform mixed-axis equatorial laws; explain why common static gain, charged norm-bounded time, phase-sensitive gates, and control-axis restrictions enter each claim. Identify the difference between established exponents and remaining finite-angle or explicit-synthesis problems.
- **Dependencies and story role:** M12–M29. Synthesizes both the exact extremal argument and the local bracket-weight argument.
- **Conceptual connection:** Robust control is a reachability problem with extra endpoint constraints; the geometry of those constraints determines the speed. The exact first-order theorem and the general-order distance laws answer distinct aspects of the same operational question.
- **Source pointers:** [Scientific account](../science/README.md); [interpretation](../science/interpretation.md); [verification](../verification/README.md).
