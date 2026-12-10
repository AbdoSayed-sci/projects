# Cell Fate Engine (CFE) v2.1

### Real-time stochastic simulator for proteomic flux

The **Cell Fate Engine** is a desktop biophysical simulation tool built with CustomTkinter, NumPy, SciPy, and Matplotlib. It models protein concentration dynamics with a Hill-type production term and first-order degradation, then visualizes the simulated proteomic flux in real time.

The application provides scenario presets for homeostasis, stress, overexpression, traditional inhibition, and PROTAC-based behavior.

## Biophysical Model

The simulation is driven by:

$$
\frac{dX}{dt} = O_2\left(\frac{S^n}{K^n + S^n}\right) - dX
$$

Where:

- **X**: simulated protein or proteomic state
- **S**: signal strength
- **n**: Hill coefficient controlling cooperative response
- **K**: threshold constant, set to `0.5`
- **d**: degradation rate
- **O₂**: oxygen or production-scaling level

At each refresh interval, the engine integrates the equation for a short time span and adds small Gaussian noise to represent biological variability.

## Features

- Real-time proteomic flux plotting
- Separate biophysics engine and CustomTkinter interface
- Scenario switching during execution
- Dark desktop interface
- Visual threshold alerts when the simulated value exceeds `0.59`
- Five preset biological scenarios

## Project Files

```text
PhasesCFS/
├── PhasesCFS.py
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.9 or newer
- A desktop environment with Tk/Tcl support
- Pip and a virtual-environment tool

The application depends on:

- `customtkinter`
- `numpy`
- `scipy`
- `matplotlib`

## Installation

From the repository root:

```bash
cd PhasesCFS
python -m venv .venv
```

Activate the environment:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python PhasesCFS.py
```

The app opens as a desktop window named **Cell Fate Engine v2.1**.

## Using the Interface

1. Choose a scenario from the sidebar:
   - **Homeostasis**
   - **Stressed**
   - **Overexpression**
   - **Inhibitors**
   - **PROTAC**
2. Observe the live proteomic flux plot.
3. The plot is green below the displayed alert threshold and red when the current value is at least `0.59`.
4. Close the desktop window to stop the simulation.

Scenario parameters are defined centrally in `SCENARIOS` inside `PhasesCFS.py`.

## Scenario Parameters

| Scenario | Signal | Hill coefficient | Degradation | Oxygen |
|---|---:|---:|---:|---:|
| Homeostasis | 0.15 | 2.0 | 0.50 | 1.0 |
| Stressed | 0.20 | 3.0 | 0.12 | 1.0 |
| Overexpression | 0.24 | 3.0 | 0.09 | 0.9 |
| Inhibitors | 0.10 | 2.0 | 0.06 | 1.0 |
| PROTAC | 0.10 | 2.0 | 0.20 | 1.0 |

These values are demonstration presets; they are not calibrated clinical or experimental measurements.

## Architecture

- `BioState` stores scenario parameters.
- `SCENARIOS` defines named biological presets.
- `BiophysicsEngine` owns the history and numerical simulation logic.
- `CellFateApp` owns the CustomTkinter window and Matplotlib visualization.
- `run_engine_loop()` advances the simulation every 100 milliseconds.

## Educational Use and Limitations

This project is an interactive conceptual model for learning about cooperative kinetics and protein-state dynamics. It does not validate real biological behavior, dose-response relationships, or treatment effects.

The hard-coded alert threshold, preset parameters, Gaussian noise, and simplified Hill-type equation should not be interpreted as clinical, laboratory, or regulatory predictions.
