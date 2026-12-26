# Model C Simulator V2 — Reproducibility Verification Report

## 1. Purpose

This report documents the independent execution and numerical reproduction of the initial 135-run Monte Carlo campaign using the publicly maintained source code of Model C Simulator V2.

The verification was conducted to establish that the released Python implementation can be executed in a separate computing environment and can reproduce the archived numerical results.

This verification assesses software execution and numerical consistency with the archived campaign. It does not constitute independent validation of the underlying analytical model.

## 2. Verification Environment

The reproduction test was performed on a Windows-based desktop environment.

| Component | Verified version |
|---|---|
| Operating system | Microsoft Windows |
| Python | 3.12.10 |
| NumPy | 2.5.5 |
| pandas | 3.1.2 |

The required Python dependencies were installed using:

```bash
python -m pip install numpy pandas
```

The environment was verified by importing both packages and checking their installed versions.

## 3. Execution Procedure

The repository was downloaded from GitHub and extracted into a local working directory.

The simulator was first checked using its command-line help option:

```bash
python simulator/modelc_simulator_v2.py --help
```

The initial Monte Carlo campaign was subsequently executed using the following command:

```bash
python simulator/modelc_simulator_v2.py --runs 15 --events 100000 --packets 20000 --outdir results/v2_reproduction
```

The execution completed successfully without reported runtime errors.

## 4. Reproduction Configuration

The reproduced campaign used the following settings:

| Parameter | Setting |
|---|---:|
| Number of configurations | 9 |
| K values | 1, 2, 4 |
| Selfish population fractions (epsilon) | 0.1, 0.2, 0.3 |
| Independent runs per configuration | 15 |
| Total simulation runs | 135 |
| Generic virtual contention events per run | 100,000 |
| Tagged renewal service cycles per class per run | 20,000 |

All nine configurations completed successfully.

## 5. Generated Output Files

The execution generated the following six output files:

1. `modelc_v2_analytical_reference.csv`
2. `modelc_v2_raw_runs.csv`
3. `modelc_v2_summary_by_config.csv`
4. `modelc_v2_config_comparison.csv`
5. `modelc_v2_mape.csv`
6. `MODEL_C_SIMULATOR_V2_REPORT.md`

The generated files were stored in:

`results/v2_reproduction/`

## 6. Numerical Reproduction Results

The archived MAPE results were compared directly with the MAPE values generated during the reproduction test.

| Metric | Archived MAPE (%) | Reproduced MAPE (%) | Absolute Difference |
|---|---:|---:|---:|
| Honest access | 0.091650 | 0.091650 | 4.22 × 10⁻¹⁵ |
| Selfish access | 0.094980 | 0.094980 | 1.35 × 10⁻¹⁵ |
| Honest collision | 0.125052 | 0.125052 | 3.28 × 10⁻¹⁵ |
| Selfish collision | 0.133801 | 0.133801 | 6.36 × 10⁻¹⁵ |
| Aggregate throughput | 0.088935 | 0.088935 | 1.86 × 10⁻¹⁵ |

The maximum absolute difference across the five MAPE metrics was:

**6.356026815979021 × 10⁻¹⁵**

These differences are at the level of floating-point numerical precision and are effectively zero for the reported results.

## 7. Verification Outcome

The reproduction test established the following:

- The published Python source code executed successfully in a separate local environment.
- All nine experimental configurations completed.
- Fifteen runs were completed for each configuration, giving 135 runs in total.
- All six expected output files were generated.
- All five archived MAPE values were reproduced to numerical precision.
- No material discrepancy was observed between the archived and reproduced MAPE results.

Accordingly, the initial Model C Simulator V2 campaign passed the execution and MAPE reproduction checks.

## 8. Interpretation and Scope

The close numerical agreement is expected because the stochastic contention-event sampler generates class-specific attempt indicators directly from the converged probabilities supplied by the analytical formulation.

Therefore, this reproduction exercise demonstrates the reproducibility of the software implementation, the stochastic event-generation procedure, and the associated measurement calculations under the adopted formulation.

It should not be interpreted as independent predictive validation of the analytical model, nor as validation of a complete IEEE 802.11ah MAC protocol implementation.

The tagged renewal-cycle delay estimates remain a separate stochastic diagnostic and are not covered by the five-metric MAPE comparison reported above.

## 9. Conclusion

The Model C Simulator V2 source code and its initial 135-run Monte Carlo campaign were successfully reproduced using Python 3.12.10, NumPy 2.5.5, and pandas 3.1.2.

The maximum absolute difference between the archived and reproduced MAPE values was approximately 6.36 × 10⁻¹⁵, confirming numerical agreement to floating-point precision.

This report provides a reproducibility record for the released Model C Simulator V2 implementation.
