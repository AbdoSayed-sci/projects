# PyPT-Sim: Photothermal Simulation and Validation Showcase

## Project Title & Executive Summary

**PyPT-Sim** is a computational photothermal analysis tool for studying light-to-heat behavior in nanoparticle suspensions and related laboratory systems. It helps researchers and engineers assess thermal trends, compare operating conditions, and identify the sensitivity of modeled outcomes before experimental work or costly parameter studies.

The project supports academic and applied audiences, including biophysics laboratories, photothermal therapy researchers, materials groups, and engineering teams. It combines optical response, nanoscale heat transfer, and suspension-level temperature behavior while clearly separating model estimates from experimental validation.

## Key Results & Validation

The showcase reports numerical-verification and illustrative-simulation results:

| Check | Observed error or result | Interpretation |
|---|---:|---|
| Homogeneous Mie lossless benchmark | `1.654977e-11` relative error | Agreement with the reference case |
| Coated-sphere zero-shell limit | `0.0` maximum relative error | Continuous limit matches homogeneous-sphere behavior |
| Coated-sphere equal-index limit | `1.229037e-16` maximum relative error | Agreement at the degenerate optical limit |
| Absorbed-power normalization | `1.203914e-16` relative error | Integrated heat source matches absorbed power |
| Spherical-shell conduction | `3.898530e-15` relative error | Agreement with the analytical shell result |
| Illustrative 300 s bulk heating | `3.443 K` mean rise; `3.797 K` maximum cell rise | Spatial suspension estimate at the showcased baseline |
| Equal-fluence CW/pulsed comparison | `2.30e-05 K` CW peak; `1.124 K` pulsed peak | Demonstrates strongly different particle-scale temporal behavior |

These checks verify numerical implementation and limiting behavior. They are **not claims of sample-specific accuracy or independent experimental validation**.

## Visual Showcase

### Bulk suspension heating

![Bulk suspension heating](assets/bulk_heat/bulk_heat.png)

**Caption:** Modeled suspension temperature response and associated switch-off spatial fields for the recent presentation scenario.

### Particle-light interaction

![Particle-light interaction](assets/particle_light_interaction/particle_light_interaction.png)

**Caption:** Wavelength-dependent optical response and the absorption-versus-scattering breakdown at the showcased operating wavelength.

### CW versus pulsed heating

![CW versus pulsed heating](assets/cw_vs_pulsed/cw_vs_pulsed_temperature.png)

**Caption:** Equal-fluence continuous-wave and pulsed particle-scale temperature comparisons.

### 1 ns pulsed comparison

![1 ns pulsed comparison](assets/cw_vs_pulsed_1ns/cw_vs_pulsed_temperature.png)

**Caption:** A shorter-pulse comparison illustrating temporal confinement and peak-temperature behavior.

### Particle-size sensitivity

![Particle-size sensitivity](assets/size_and_assumptions_sweeps/particle_size_sweep.png)

**Caption:** Bulk thermal response across a particle-size sweep under the illustrated baseline conditions.

### Operating-condition sensitivity

![Operating-condition sensitivity](assets/size_and_assumptions_sweeps/assumptions_sweep.png)

**Caption:** One-at-a-time sensitivity to concentration, irradiance, and boundary heat-transfer assumptions.

Additional machine-readable summaries are provided in [`sample_outputs/`](sample_outputs/).

## System Architecture (High-Level)

```text
Input conditions
  -> optical response estimation
  -> particle-scale heat source and transfer
  -> suspension/bulk thermal processing
  -> temperature fields, trends, and sensitivity reports
```

At a high level, the system accepts geometry, optical, irradiation, and thermal assumptions; performs staged calculations; and produces plots, tabular outputs, and benchmark summaries. Proprietary formulas, calibrated parameters, solver internals, and commercial configuration remain private.

## Tech Stack

- **Python** for scientific workflows and testable calculation interfaces
- **NumPy** and **SciPy** for numerical arrays, interpolation, integration, and solvers
- **Matplotlib** for publication-quality plots and thermal maps
- **CustomTkinter** for desktop-facing interface workflows
- **Pytest** for limiting-case and numerical regression tests
- **CSV, JSON, and NPZ-style data pipelines** for reproducible numerical outputs

## Code Quality Sample

[`examples/csv_summary.py`](examples/csv_summary.py) demonstrates a clean, dependency-light Python utility with:

- explicit type hints
- concise docstrings
- command-line argument parsing
- CSV validation
- numeric parsing and safe summary generation

The public example is intentionally independent of the proprietary calculation engines.

## Source Code Availability & Licensing

Copyright (c) 2026. All rights reserved. The core source code is currently maintained in a private repository due to ongoing commercial development. Full code access is available to academic supervisors, lab directors, and scholarship evaluators upon direct request.
