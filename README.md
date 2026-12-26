# Model C Simulator V2: Selfish MAC Behavior in IEEE 802.11ah Networks

This repository provides the Python implementation and reproducibility data for **Model C Simulator V2**, developed to support the evolutionary game-theoretic analysis of selfish MAC behavior in IEEE 802.11ah networks.

## 1. Overview

Model C Simulator V2 implements a stochastic contention-event sampling procedure using the converged class-specific probabilities obtained from the analytical formulation.

The simulator is designed to assess the numerical consistency between the analytical probability model and its stochastic event-generation and measurement procedures.

**Important:** This simulator is a model-consistency and implementation-compliance tool. It is a MAC-level validation of the analytical model of our work on "Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework".

## 2. Repository Structure

| Directory | Description |
|---|---|
| `simulator/` | Model C Simulator V2 Python implementation |
| `analytical_model/` | Analytical reference data |
| `configs/` | Experiment configuration resources |
| `experiments/` | Raw Monte Carlo run data |
| `results/` | Simulation summaries and QA results |
| `validation/` | Analytical comparison and equation-level checks |
| `docs/` | Technical report and methodology documentation |

## 3. Simulation Campaign

The initial V2 campaign comprises:

- 9 configurations, covering three values of K and three selfish-population fractions.
- 15 independent random-seed runs per configuration.
- 135 simulation runs in total.
- 100,000 generic virtual contention events per run.
- 20,000 tagged renewal service cycles per class per run.

## 4. Analytical Consistency Results

The reported mean absolute percentage errors (MAPE) are:

| Metric | MAPE |
|---|---:|
| Aggregate throughput | 0.0889% |
| Honest collision probability | 0.1251% |
| Selfish collision probability | 0.1338% |
| Honest access probability | 0.0917% |
| Selfish access probability | 0.0950% |

These small discrepancies are consistent with stochastic sampling from the converged analytical probabilities. They demonstrate numerical implementation consistency under the adopted formulation, rather than independent predictive validation.

## 5. Running the Simulator

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Run the 135-run campaign using:

```bash
python simulator/modelc_simulator_v2.py --runs 15 --events 100000 --packets 20000 --outdir results
```

The explicit parameters reproduce the campaign settings. The script's built-in defaults may differ from these settings.

## 6. Technical Documentation

Refer to [`docs/MODEL_C_SIMULATOR_V2_REPORT.md`](docs/MODEL_C_SIMULATOR_V2_REPORT.md) for the implementation details, methodology, equations, QA procedures, results, and limitations.

## 7. Scope and Limitations

Model C Simulator V2 samples generic contention events using probabilities supplied by the analytical formulation. It does not independently reconstruct the complete IEEE 802.11ah MAC operation.

In particular, it should not be interpreted as a full implementation of packet-level backoff evolution, channel sensing, retransmission behavior, beacon/TIM scheduling, or the complete IEEE 802.11ah protocol stack.

The delay estimates are diagnostic outputs and should be interpreted according to the methodology described in the technical report.

## 8. Citation

If you use this implementation or its generated data, please cite the associated manuscript:

F. Hashim et al., “Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework,” manuscript submitted to *Engineering Science and Technology, an International Journal*.

A DOI or archival identifier will be added when available.
