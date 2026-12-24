# BioPhysSolve — Socratic Inference Engine

A Streamlit-based health physics and biophysics calculator that identifies common physical laws from the variables you provide, numerically solves for one unknown quantity, and produces a downloadable PDF report.

**Try the deployed app:** [hphinferenceengine.streamlit.app](https://hphinferenceengine.streamlit.app)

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
├── .streamlit/
│   └── config.toml
├── tests/
│   └── test_engine.py
├── .gitignore
├── README.md
├── ai_context.py
├── app.py
├── equations.py
├── pdf_report.py
├── requirements.txt
└── solver.py
```

The Python modules separate the Streamlit interface (`app.py`), equation definitions (`equations.py`), numerical solving and validation (`solver.py`), AI-generated context (`ai_context.py`), and PDF generation (`pdf_report.py`). The `tests/` directory contains the engine tests. The local `.streamlit/secrets.toml` file described below is intentionally not tracked in the repository.

## Requirements

- Python 3.9 or newer
- Streamlit
- NumPy
- SciPy
- Groq Python SDK
- FPDF2

## Run Locally

From the repository root:

```bash
cd HPhSIE
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and start the app:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit normally opens the application at `http://localhost:8501`.

## Run Tests

From the `HPhSIE` directory, install the test runner and run the tests:

```bash
python -m pip install pytest
python -m pytest
```

## Configure the Groq API Key

The app uses a Groq API key to generate contextual insights. For local use, create `HPhSIE/.streamlit/secrets.toml` with:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

The key is read by `ai_context.py` through `st.secrets`. The `.gitignore` excludes `.streamlit/secrets.toml`; do not commit secrets or paste them into source files.

For Streamlit Community Cloud, add `GROQ_API_KEY` under the app's **Settings → Secrets**. Keep the key private and rotate it if it is ever exposed.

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

- The identified physical law and formula reference
- All known input values
- The calculated result and unit
- Groq-generated practical or clinical context
- An educational-use footer

## AI Guidance and Safety

The Groq integration uses the `llama-3.1-8b-instant` model. Its system instruction asks for concise educational context under three sentences and references ICRP and IAEA concepts. AI-generated content is not a substitute for professional review.

This project is for educational and research-learning purposes. It is not validated for patient care, radiation protection, regulatory compliance, or safety-critical calculations. Use validated professional tools and consult qualified experts for clinical or operational decisions.

## Limitations

- Variable matching requires exact equation variable sets.
- `fsolve` is used to find numerical solutions and can fail or converge to an unsuitable root for an input set.
- The application applies basic physical positivity and activity checks, not a complete uncertainty or radiological safety assessment.
- AI output is not audited by a medical physicist and must be reviewed before clinical or operational use.
