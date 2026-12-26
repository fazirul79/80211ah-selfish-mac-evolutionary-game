# Model C Simulator v2 — Initial Compliance Campaign

## Purpose and boundary

This is a Monte Carlo sampler of the frozen Model C generic-virtual-slot probability model. It verifies that the event-generation and measurement code reproduce the Model C equations. It is **not** an independent validation of Model C and is **not** a full IEEE 802.11ah MAC simulator. It replaces the previous explicit per-station countdown process with the independent class-specific Bernoulli attempt process assumed by Model C.

## Campaign protocol

- 9 configurations: K={1,2,4}, epsilon={0.1,0.2,0.3}.
- 15 independent runs per configuration (135 runs).
- 100,000 generic virtual contention events per run.
- 20,000 tagged renewal service cycles per class/run for delay diagnostics.
- Fresh seed namespace: 920,000,000.
- Frozen Model C fixed-point solver: damping 0.5; tolerance 1e-12.
- Event durations frozen to the values reproducing original Model C Table 7 goodput: T_success=2424 us; T_collision=2276 us; idle slot=52 us.
- Exp73 ACK=720 us remains a separate historical timing experiment and is not substituted into the frozen Model C baseline.

## Equation-to-code implementation

1. Class-specific collision probabilities use the tagged-station finite-population equations.
2. Per-station attempts are generated independently each generic virtual slot using converged class-specific tau values.
3. P_idle, P_success, and P_collision follow the Model C slot-event equations.
4. Collision probability is failed attempts divided by attempts, separately by class.
5. Access probability is class attempts divided by class station count times generic virtual events.
6. Throughput is delivered payload bits divided by accumulated Model C event durations.
7. Delay is estimated separately by tagged finite-retry renewal-cycle Monte Carlo using p_i^q stage reachability, uniform backoff at each W_iq, Model C mean virtual-slot duration, and successful-only averaging. Delay remains diagnostic until the manuscript’s exact delay equation is separately mapped.

## Compliance results

Average absolute percentage error across nine configurations (15-run means versus Model C references):

- access_h: 0.0917%
- access_s: 0.0950%
- collision_h: 0.1251%
- collision_s: 0.1338%
- throughput: 0.0889%
- P_idle: 0.1139%
- P_success: 0.1181%
- P_collision: 0.1595%

The low discrepancies for access, collision, event fractions and goodput are expected by construction: these quantities are sampled directly from Model C probabilities. This confirms code-to-equation compliance and measurement accounting, not predictive validity of Model C.

## Delay boundary

The delay routine is a separate Monte Carlo realization of the finite-retry renewal assumptions. It produces successful-packet delay estimates and run-to-run variability, but the manuscript does not present a complete pointwise Model C delay equation alongside Table 7. These delay values must not yet be used to claim analytical-versus-simulation validation. A final delay mapping requires the exact delay recurrence used in the manuscript/source derivation.

## QA

- Maximum fixed-point residual: 8.799e-13.
- Maximum event-probability normalization error: 2.220e-16.
- Maximum p_h equation residual: 1.332e-15.
- Maximum p_s equation residual: 1.443e-15.
- Maximum aggregate-success equation residual: 1.166e-15.
- Raw run records: 135; unique seeds: 135; configurations: 9.
- No parameters were fitted to Exp71 or Exp73. No analytical Model C equation was modified.

## Files

- `modelc_simulator_v2.py`: source code.
- `modelc_v2_analytical_reference.csv`: frozen Model C solutions.
- `modelc_v2_raw_runs.csv`: 135 independent raw run records.
- `modelc_v2_summary_by_config.csv`: per-configuration means, SDs and CVs.
- `modelc_v2_config_comparison.csv`: analytical-to-Monte Carlo comparison.
- `modelc_v2_equation_qa.csv`: equation and probability normalization checks.
- `modelc_v2_mape.csv`: summary numerical errors.
