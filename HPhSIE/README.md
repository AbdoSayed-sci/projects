# BioPhysSolve — Socratic Inference Engine

A Streamlit-based health physics and biophysics calculator that identifies common physical laws from the variables you provide, numerically solves for one unknown quantity, and produces a downloadable laboratory PDF report with AI-generated context.

## Features

- Solves for one unknown variable at a time
- Supports eight health physics and biophysics equations
- Uses numerical residual solving with `SciPy` and `NumPy`
- Validates physically impossible results such as negative mass, time, or distance
- Generates short real-world/clinical context with Groq and Llama 3.1
- Downloads a formatted PDF report using `FPDF2`
- Includes a dark Streamlit interface

## Supported Equations

| Physical law | Formula | Variables |
|---|---|---|
| Radioactive Decay Law | `A = A₀e^(−λt)` | `A`, `A0`, `lam`, `t` |
| Photon Attenuation | `I = I₀e^(−μx)` | `I`, `I0`, `mu`, `x` |
| Inverse Square Law | `I₁d₁² = I₂d₂²` | `I1`, `d1`, `I2`, `d2` |
| Half-Value Layer | `HVL = ln(2)/μ` | `HVL`, `mu` |
| Effective Half-Life | `1/Teff = 1/Tp + 1/Tb` | `Teff`, `Tp`, `Tb` |
| Radiation Exposure | `X = Q/m` | `X`, `Q`, `m` |
| Absorbed Dose | `D = E/m` | `D`, `E`, `m` |
| Exposure Rate | `X_dot = ΓA/d²` | `X_dot`, `Gamma`, `A`, `d1` |

The engine matches the selected variables against the equation library. The provided variable set must match the full set required by one equation.

## Project Structure

```text
HPhSIE/
├── app.py
├── requirements.txt
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Requirements

- Python 3.9 or newer
- Streamlit
- NumPy
- SciPy
- Groq Python SDK
- FPDF2

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

The application requires a Groq API key.

Create `.streamlit/secrets.toml` inside the `HPhSIE` directory:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

The key is read by `app.py` through `st.secrets`. The `.gitignore` file excludes `.streamlit/secrets.toml`, so the key is not intended to be committed to Git.

When deploying on Streamlit Community Cloud, add `GROQ_API_KEY` under **App settings > Secrets** instead.

## Run the Application

From the repository root:

```bash
cd HPhSIE
streamlit run app.py
```

Streamlit normally opens the application at `http://localhost:8501`.

## How to Use

1. Add or remove variable rows as needed.
2. Select a variable for each row.
3. Enter numerical values for the known variables.
4. Leave exactly one value blank to select the unknown variable.
5. Select **Analyze & Solve**.
6. Review the identified equation, solved result, validation warnings, and AI-generated insight.
7. Download the generated laboratory PDF report if needed.

## Physical Units

Examples of units used by the interface include:

- Activity: `MBq`
- Decay constant: `s^-1`
- Time: `s`
- Intensity: `W/m^2`
- Distance and thickness: `m` and `cm`
- Effective, physical, and biological half-life: `s`
- Exposure: `C/kg`
- Absorbed dose: `Gy`
- Exposure rate: `R/h`

Always verify that inputs use the units shown for each variable.

## PDF Reports

The PDF report includes:

- The identified physical law
- The formula reference
- All known input values
- The calculated result and unit
- Groq-generated practical or clinical context
- An educational-use footer

## AI Guidance

The Groq integration uses the `llama-3.1-8b-instant` model. Its system instruction asks for concise educational context under three sentences and references ICRP and IAEA concepts. The response is intended as a learning aid and is not a substitute for professional dosimetry, medical physics, or clinical judgment.

## Limitations

- Variable matching requires exact equation variable sets.
- `fsolve` is used to find numerical solutions and can fail or converge to an unsuitable root for an input set.
- The application applies basic physical positivity and activity checks, not a complete uncertainty or radiological safety assessment.
- AI output is not audited by a medical physicist and must be reviewed before clinical or operational use.

## Educational Use

This project is for educational and research-learning purposes. For patient care, radiation protection, regulatory compliance, or safety-critical calculations, use validated professional software and qualified expert review.
