# Model C Simulator: Selfish MAC Behavior in IEEE 802.11ah Networks

This repository provides the Python implementation and reproducibility data for **Model C Simulator**, developed to support the evolutionary game-theoretic analysis of selfish MAC behavior in IEEE 802.11ah networks.

## 1. Overview

Model C Simulator implements a stochastic contention-event sampling procedure using the converged class-specific probabilities obtained from the analytical formulation.

The simulator assesses numerical consistency between the analytical probability model and its stochastic event-generation and measurement procedures.

**Important:** This implementation is a model-consistency and implementation-compliance tool. 

## 2. Repository Structure

| Directory | Description |
|---|---|
| `simulator/` | Model C Simulator Python implementation |
| `analytical_model/` | Analytical reference data |
| `experiments/` | Raw Monte Carlo run data |
| `results/` | Archived simulation summaries and QA results |
| `results/reproduction/` | Independently reproduced campaign outputs |
| `validation/` | Analytical comparison and equation-level checks |
| `docs/` | Technical report and methodology documentation |

## 3. Simulation Campaign

The initial simulation campaign comprises:

- 9 configurations, covering three values of K and three selfish-population fractions.
- 15 independent random-seed runs per configuration.
- 135 simulation runs in total.
- 100,000 generic virtual contention events per run.
- 20,000 tagged renewal service cycles per class per run.

## 4. Analytical Consistency Results

The initial campaign produced the following mean absolute percentage errors (MAPE):

| Metric | MAPE |
|---|---:|
| Aggregate throughput | 0.0889% |
| Honest collision probability | 0.1251% |
| Selfish collision probability | 0.1338% |
| Honest access probability | 0.0917% |
| Selfish access probability | 0.0950% |

These small discrepancies are expected from stochastic sampling using the converged analytical probabilities. They demonstrate numerical implementation consistency under the adopted formulation, rather than independent predictive validation.

## 5. Running the Simulator

Install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the initial 135-run campaign using:

```bash
python simulator/modelc_simulator_v2.py --runs 15 --events 100000 --packets 20000 --outdir results/new_run
```

The explicit parameters reproduce the initial campaign settings. The script's built-in defaults use different event and service-cycle counts.

The output directory is specified separately to avoid overwriting archived campaign or reproduction results.

## 6. Reproducibility Verification

The simulator was independently executed in a separate local Windows environment using Python 3.12.10, NumPy 2.5.5, and pandas 3.1.2.

All nine configurations and 135 runs completed successfully. The five MAPE metrics were reproduced with a maximum absolute difference of approximately 6.36 × 10⁻¹⁵ compared with the archived campaign.

The reproduction outputs and execution report are available in [`results/reproduction/`](results/reproduction/).

This verification demonstrates software execution and numerical reproducibility under the adopted analytical formulation. It does not constitute independent validation of the analytical model.

## 7. Technical Documentation

Refer to [`docs/MODEL_C_SIMULATOR_V2_REPORT.md`](docs/MODEL_C_SIMULATOR_V2_REPORT.md) for implementation details, methodology, equations, QA procedures, results, and limitations.

## 8. Scope and Limitations

Model C Simulator samples generic contention events using probabilities supplied by the analytical formulation. 

The delay estimates are generated separately using a tagged finite-retry renewal-cycle Monte Carlo procedure. They are diagnostic outputs and are not covered by the five-metric MAPE reproduction comparison.

All results should be interpreted within the assumptions and limitations documented in the technical report.

## 9. Citation

If you use this implementation or its generated data, please cite the associated manuscript:

F. Hashim et al., “Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework,” manuscript submitted to *Engineering Science and Technology, an International Journal*.

A DOI or archival identifier will be added when available.

## License

This software is distributed under the MIT License.

Copyright (c) 2026 Universiti Putra Malaysia.

See the [LICENSE](LICENSE) file for details.
