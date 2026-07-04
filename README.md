# Side-Channel Analysis of AES using ChipWhisperer-Husky

This repository contains the source code, Jupyter notebooks, firmware, and datasets developed for my Bachelor's thesis on side-channel analysis of AES-128 using the ChipWhisperer-Husky platform.

The project investigates the effectiveness of Correlation Power Analysis (CPA) against both unmasked and masked AES implementations by analyzing power consumption traces collected from an ARM Cortex-M4 microcontroller.

## Repository Contents

The repository is organized into the following folders:

- `data/` – captured datasets used throughout the experiments.
- `notebooks/` – Jupyter notebooks for data acquisition, processing and analysis.
- `src/` – Python helper used by the notebooks.

## Notebooks

The notebooks should be executed in the following order:

- `01_setup_and_initial_capture.ipynb`  
  Initial hardware configuration and communication testing.

- `02_unmasked_trace_capture_and_datasheet.ipynb`  
  Acquisition of power traces for the unmasked AES implementation.

- `03_SNR_Analysis.ipynb`  
  Signal-to-Noise Ratio analysis of the unmasked dataset.

- `04_CPA_Analysis.ipynb`  
  Correlation Power Analysis of the unmasked AES implementation.

- `06_masked_trace_capture_and_datasheet.ipynb`  
  Acquisition of power traces for the masked AES implementation.

- `07_SNR_Analysis_masked.ipynb`  
  Signal-to-Noise Ratio analysis of the masked dataset.

- `08_CPA_Analysis_masked.ipynb`  
  Correlation Power Analysis of the masked AES implementation.

- `Integrity_check.ipynb`  
  Verification of dataset integrity and consistency.

## Python Modules

The `src` directory contains several helper modules used throughout the project:

- `cw_setup.py` – ChipWhisperer initialization and scope configuration.
- `datasheet_setup.py` – Dataset creation, storage and data management.
- `aes_helper.py` – AES helper functions and leakage model utilities.
- `SNR.py` – Signal-to-Noise Ratio computation functions.

## Installation

To install and configure the ChipWhisperer environment, please follow the official installation guide:

https://chipwhisperer.readthedocs.io/en/latest/installation.html

After completing the ChipWhisperer installation, install the remaining Python packages with:

```bash
pip install numpy pandas scipy matplotlib tqdm notebook
```
The target firmware should be compiled and flashed from the [ChipWhisperer firmware repository](https://github.com/newaetech/chipwhisperer/tree/develop/firmware) before running the notebooks.

## Running the Project

After setting up the environment, execute the notebooks in numerical order.

The general workflow is:

1. Configure the ChipWhisperer hardware.
2. Capture power traces from the unmasked AES implementation.
3. Verify the generated dataset.
4. Perform SNR analysis.
5. Execute the CPA attack.
6. Repeat the acquisition and analysis for the masked AES implementation.

## Hardware

The experiments were performed using:

- ChipWhisperer-Husky capture device
- CW313 Target Base Board
- CW312T-SAM4S target board
- Atmel ATSAM4S ARM Cortex-M4 microcontroller

## Thesis

This repository accompanies the Bachelor's thesis:

> *Side-Channel Analysis of AES Implementations: Correlation Power Analysis and Countermeasure Evaluation*

The repository contains the software and notebooks required to reproduce the experiments presented in the thesis.