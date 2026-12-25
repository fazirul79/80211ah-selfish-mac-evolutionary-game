[README.md](https://github.com/user-attachments/files/36847816/README.md)
# Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks

**An Evolutionary Game-Theoretic Framework**

This repository is being prepared to support the reproducibility of the research reported in:

> **“Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework”**

## Repository status

The repository structure and documentation are being prepared. Source code, experiment configurations, and reproducibility materials will be added after the final code audit and execution checks.

**Important:** Until that process is complete, this repository should not be treated as a complete, executable release of the study.

## Research overview

This study investigates selfish medium access control (MAC) behaviour in IEEE 802.11ah networks using an evolutionary game-theoretic framework. It considers the interaction between honest and selfish stations, analytical modelling of their contention behaviour, and mechanisms intended to detect and suppress selfish access.

The study includes:

- An aggregate common-\(p\) mean-field formulation used as an analytical reference.
- A class-specific finite-population formulation that distinguishes honest and selfish stations through separate collision probabilities.
- Evolutionary-game analysis of the interaction between honest and selfish strategies.
- An access-point-assisted detection mechanism evaluated under different levels of selfish contention aggressiveness.
- Event-driven MAC-level experiments examining selected contention and transmission behaviours.
- Fairness and ACK-suppression experiments.
- Numerical stability assessments using throughput-based and reciprocal-delay-based payoff functions.

## Scope and modelling assumptions

The results should be interpreted within the assumptions and abstraction levels stated in the manuscript. In particular, the study uses representative restricted-access-window (RAW) configurations and saturated-traffic assumptions for the relevant evaluations.

The event-driven experiments examine selected MAC-level behaviours. They are **not** presented as a complete packet-level implementation of the IEEE 802.11ah protocol stack.

The Monte Carlo assessment samples contention events using converged class-specific analytical probabilities. It is intended to assess numerical consistency between the analytical event formulation and its Monte Carlo implementation; it is **not** an independent validation using a separate packet-level IEEE 802.11ah simulator.

The manuscript also identifies conditions not explicitly modelled, including detailed beacon/TIM and inter-RAW scheduling, channel fading, hidden terminals, mobility, and adaptive attack behaviour. These limitations should be considered when interpreting the findings and their generalizability.

## Repository organisation

The following structure is planned. Directories will be populated as the corresponding code and materials complete the audit.

```text
80211ah-selfish-mac-evolutionary-game/
├── README.md
├── RUN_INSTRUCTIONS.md
├── requirements.txt
├── CITATION.cff
├── LICENSE
├── .gitignore
├── analytical_model/
├── simulator/
├── experiments/
├── validation/
├── configs/
├── results/
└── docs/
```

### Planned contents

| Directory or file | Purpose |
|---|---|
| `analytical_model/` | Analytical formulations, numerical solver, and equilibrium calculations. |
| `simulator/` | Event-driven MAC-level simulation components. |
| `experiments/` | Detector, fairness, ACK-suppression, and other experiment scripts. |
| `validation/` | Analytical–Monte Carlo consistency checks and validation utilities. |
| `configs/` | Experiment parameters, configurations, and random-seed settings. |
| `results/` | Generated data, tables, and figures associated with the manuscript. |
| `docs/` | Additional descriptions of the model, assumptions, and implementation. |
| `RUN_INSTRUCTIONS.md` | Installation, execution, and output-generation instructions. |
| `requirements.txt` | Python dependencies, once the final environment is confirmed. |

## Reproducibility

The intended release will provide, where applicable:

1. The source code for the analytical model and numerical calculations.
2. The event-driven MAC-level simulation code.
3. Experiment configuration files and random seeds.
4. Scripts for reproducing the reported analyses, tables, and figures.
5. Software requirements and step-by-step execution instructions.

The exact commands and expected outputs will be documented in `RUN_INSTRUCTIONS.md` after the code audit and reproducibility tests have been completed.

## How to use this repository

The repository is not yet ready for execution. Please revisit this section after the source-code release, when the installation and run instructions will be available.

## Citation

If you use this work, please cite the associated manuscript:

> Hashim, F. (and co-authors). “Modeling and Suppressing Selfish MAC Behavior in IEEE 802.11ah Networks: An Evolutionary Game-Theoretic Framework.” Manuscript submitted to the *Journal of Engineering Science and Technology*.

The complete bibliographic details and a machine-readable citation record will be added when the publication details are confirmed.

## License

A license will be specified before the source code is publicly released. Until then, no additional permission to reuse, modify, or redistribute repository contents should be inferred.

## Contact

For questions about the research or repository, please contact the corresponding author through the contact information provided in the associated manuscript.
