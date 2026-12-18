# Learning route

A bounded single-qubit control can be very fast when only the ideal gate matters. A common calibration error changes that problem: the waveform must reach the intended gate while canceling its response to an unknown, constant gain. This project quantifies the extra time required by that cancellation.

The learning route begins with the gate and error model, develops the control geometry needed to understand the proofs, and then connects the exact first-order result and the higher-order small-angle laws.

- [Thirty-milestone map](MILESTONES.md): the project-specific understanding targets and their dependencies.
- [Educational bridge](JEAN_BRIDGE.md): the relevant parts of Frédéric Jean's *Control of Nonholonomic Systems* and the additional steps that lead to this project's results.
- [Scientific account](../science/README.md): the definitions, theorems, proofs and interpretation.
- [Verification](../verification/README.md): runnable checks of the analytical constructions and finite examples.

The geometry of minimum-time robust control is the connecting thread. The exact time formula applies to the isotropic, first-order, phase-sensitive task. The higher-order estimates are sharp asymptotic orders at fixed robustness order, including a uniform mixed-axis law for equatorial controls, not exact finite-angle times for restricted controls.
