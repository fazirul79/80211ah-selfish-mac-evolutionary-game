[RUN_INSTRUCTIONS.md](https://github.com/user-attachments/files/36847916/RUN_INSTRUCTIONS.md)
# Run Instructions

## 1. Repository Status

This repository is currently under preparation.

The source code, experiment configurations, and execution scripts are being reviewed and tested before public release.

Therefore, the commands and procedures below describe the planned workflow. They should not be treated as verified execution commands until the final code release.

## 2. Software Requirements

The intended environment includes:

- Python 3.x
- NumPy
- SciPy
- Pandas
- Matplotlib

The exact Python version and package dependencies will be specified in `requirements.txt` after the final environment audit.

## 3. Installation

After the source code is released, users will be able to clone the repository:

```bash
git clone https://github.com/fazirul79/80211ah-selfish-mac-evolutionary-game.git
cd 80211ah-selfish-mac-evolutionary-game
```

The verified installation commands will be provided in a subsequent update.

## 4. Experimental Workflow

The planned execution workflow consists of the following components:

1. Analytical model and numerical calculations.
2. Class-specific finite-population analysis.
3. Monte Carlo consistency assessment.
4. Event-driven MAC-level experiments.
5. AP-assisted detector evaluation.
6. Jain fairness and ACK-suppression experiments.
7. Throughput-based and reciprocal-delay-based evolutionary stability analysis.

## 5. Reproducing Results

The final release will include scripts and configuration files to reproduce the relevant numerical results, tables, and figures reported in the manuscript.

Random seeds and experiment parameters will be documented wherever applicable.

## 6. Important Notes

- The Monte Carlo assessment evaluates numerical consistency with the analytical event formulation.
- The event-driven experiments represent selected MAC-level behaviours, not a complete IEEE 802.11ah protocol-stack implementation.
- Results should be interpreted within the modelling assumptions and limitations described in the manuscript.

## 7. Updates

This document will be updated after the final source-code audit, dependency verification, and reproducibility tests.
