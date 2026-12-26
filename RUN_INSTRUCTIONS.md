# Run Instructions — Model C Simulator V2

## 1. Overview

This document describes how to install, execute, and reproduce the initial Monte Carlo compliance campaign using Model C Simulator V2.

The simulator implements stochastic generic virtual contention-event sampling using the converged class-specific attempt probabilities obtained from the frozen analytical formulation.

It is intended to assess numerical consistency between the analytical probability model and the stochastic event-generation and measurement procedures.

**Scope:** Model C Simulator V2 is a model-compliance sampler. It is a MAC-level validation of the analytical model our work on "Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework".

## 2. Software Requirements

- Python 3.9 or later
- NumPy
- pandas

The Python standard library modules used by the script do not require separate installation.

## 3. Installation

Clone the repository:

```bash
git clone https://github.com/fazirul79/80211ah-selfish-mac-evolutionary-game.git
cd 80211ah-selfish-mac-evolutionary-game
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## 4. Simulator Location

The main implementation is located at:

```text
simulator/modelc_simulator_v2.py
```

The script accepts the following command-line parameters:

| Parameter | Description |
|---|---|
| `--runs` | Number of independent runs per configuration |
| `--events` | Number of generic virtual contention events per run |
| `--packets` | Number of tagged renewal service cycles per class and run |
| `--outdir` | Directory for generated output files |

To inspect all available options:

```bash
python simulator/modelc_simulator_v2.py --help
```

## 5. Reproducing the Initial V2 Campaign

The initial campaign consists of:

- 9 configurations: K = {1, 2, 4} and epsilon = {0.1, 0.2, 0.3}.
- 15 independent runs per configuration.
- 135 simulation runs in total.
- 100,000 generic virtual contention events per run.
- 20,000 tagged renewal service cycles per class per run.

Execute the campaign from the repository root:

```bash
python simulator/modelc_simulator_v2.py --runs 15 --events 100000 --packets 20000 --outdir results/v2_reproduction
```

The explicit parameters are important because the script's built-in defaults use different event and service-cycle counts.

## 6. Generated Outputs

The execution generates the following principal files in the specified output directory:

- `modelc_v2_analytical_reference.csv`
- `modelc_v2_raw_runs.csv`
- `modelc_v2_summary_by_config.csv`
- `modelc_v2_config_comparison.csv`
- `modelc_v2_mape.csv`
- `MODEL_C_SIMULATOR_V2_REPORT.md`

These outputs contain the analytical reference values, individual run records, configuration-level statistics, analytical-to-simulation comparisons, MAPE summaries, and an execution report.

The repository also contains the archived equation-level QA and campaign summary files under `validation/` and `results/`.

## 7. Interpretation of Results

The small differences between the Monte Carlo estimates and analytical reference values are expected because the stochastic event-generation procedure samples directly from the converged Model C probabilities.

Therefore, the results demonstrate numerical implementation consistency and measurement accounting under the adopted analytical formulation. They should not be interpreted as independent predictive validation of the analytical model.

The delay estimates are generated separately using tagged finite-retry renewal-cycle Monte Carlo. They remain diagnostic and should not be presented as analytical-versus-simulation validation without a fully specified corresponding analytical delay equation.

## 8. Scope and Limitations

The simulator samples generic virtual contention events using class-specific Bernoulli attempt indicators. It does not implement individual station backoff-counter evolution or the complete IEEE 802.11ah MAC protocol stack.

The results must be interpreted within the assumptions and limitations documented in:

`docs/MODEL_C_SIMULATOR_V2_REPORT.md`

## 9. Reproducibility Notes

The initial campaign uses a dedicated seed namespace and 135 unique run seeds. The analytical fixed-point solver uses a damping factor of 0.5 and a convergence tolerance of 1e-12.

For reproducibility, retain the explicit campaign parameters and record the Python and package versions used in subsequent executions.
