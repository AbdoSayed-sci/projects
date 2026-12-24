import streamlit as st

from ai_context import get_ai_insight
from equations import EQUATIONS, REGISTRY
from pdf_report import generate_pdf_report
from solver import solve_numerical, validate_physics


st.set_page_config(page_title="Biophysics Inference Engine", layout="centered", page_icon="⚛️")

st.markdown("""
    <style>
    .stApp { background-color: #121212; color: #E0E0E0; }
    .stSelectbox label, .stTextInput label { color: #A0A0A0; font-weight: bold; }
    h1, h2, h3 { color: #4DA8DA; }
    .stAlert { background-color: #1E1E1E; border: 1px solid #333; }
    </style>
""", unsafe_allow_html=True)

st.title("⚛️ Socratic Inference Engine")
st.markdown("*Health Physics & Biophysics Numerical Solver*")
st.divider()


def reset_engine():
    for key in list(st.session_state.keys()):
        if key != "row_count":
            st.session_state[key] = ""


if "row_count" not in st.session_state:
    st.session_state.row_count = 3

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("➕ Add Variable Row"):
        st.session_state.row_count += 1
with col2:
    if st.button("➖ Remove Row") and st.session_state.row_count > 1:
        st.session_state.row_count -= 1

st.markdown("### Input State")
st.info("Select variables and input values. **Leave exactly ONE value blank** to act as the unknown.")

user_inputs = {}
for i in range(st.session_state.row_count):
    c1, c2 = st.columns([2, 3])
    with c1:
        var_choice = st.selectbox(
            f"Variable {i+1}",
            options=["None"] + list(REGISTRY.keys()),
            format_func=lambda x: f"{x} - {REGISTRY[x]['name']}" if x != "None" else "Select...",
            key=f"var_{i}",
        )
    with c2:
        val_input = st.text_input(
            "Value (Leave blank to solve)",
            key=f"val_{i}",
            placeholder=f"Unit: {REGISTRY[var_choice]['unit'] if var_choice != 'None' else ''}",
        )

    if var_choice != "None":
        user_inputs[var_choice] = val_input

st.divider()

col_solve, col_clear = st.columns([1, 1])

if "ai_insight" not in st.session_state:
    st.session_state.ai_insight = ""

with col_solve:
    analyze_clicked = st.button("🔬 Analyze & Solve", type="primary")

with col_clear:
    st.button(" 🧹 Clear All Inputs", on_click=reset_engine)

if analyze_clicked:
    selected_vars = set(user_inputs.keys())

    if not selected_vars:
        st.warning("Please input at least one variable.")
        st.stop()

    knowns = {}
    unknowns = []

    for key, value in user_inputs.items():
        if value.strip() == "":
            unknowns.append(key)
        else:
            try:
                knowns[key] = float(value)
            except ValueError:
                st.error(f"Invalid numerical input for {key}.")
                st.stop()

    if len(unknowns) != 1:
        st.error(
            "Engine Exception: You must leave exactly ONE variable blank. "
            f"Currently missing: {len(unknowns)}."
        )
        st.stop()

    unknown_key = unknowns[0]

    matches = [eq for eq in EQUATIONS if selected_vars == eq["vars"]]

    if len(matches) == 0:
        st.error("### ❌ Zero Matches Found")
        st.write("The provided variable set does not map perfectly to a known physical law in the registry.")

        st.markdown("#### Did you mean to use one of these?")
        for eq in EQUATIONS:
            missing = eq["vars"] - selected_vars
            extra = selected_vars - eq["vars"]
            if len(missing) <= 2 and len(extra) == 0:
                st.info(f"**{eq['name']}**: You are missing variables: `{', '.join(missing)}`")
                st.latex(eq["latex"])

    elif len(matches) > 1:
        st.warning("### ⚠️ Physical Context Required")
        st.write("Multiple laws match this exact variable signature. Please clarify the physical scenario.")
        context = st.radio("Select Intended Phenomenon:", [match["name"] for match in matches])
        selected_eq = next(match for match in matches if match["name"] == context)
        st.latex(selected_eq["latex"])

    elif len(matches) == 1:
        eq = matches[0]
        st.success(f"### ✅ Identified: {eq['name']}")
        st.latex(eq["latex"])

        try:
            result = solve_numerical(eq, knowns, unknown_key)

            for warning in validate_physics(knowns, unknown_key, result):
                st.warning(warning)

            st.markdown("### **Solved Result:**")
            st.markdown(
                f"**{REGISTRY[unknown_key]['name']} ({unknown_key})** = "
                f"`{result:.4g}` {REGISTRY[unknown_key]['unit']}"
            )

            with st.spinner("🧠 Consulting the Socratic Peer..."):
                st.session_state.ai_insight = get_ai_insight(
                    eq["name"],
                    knowns,
                    f"{result:.4g} {REGISTRY[unknown_key]['unit']}",
                )

            st.divider()
            st.markdown("#### 📄 Need this for a lab report?")

            pdf_bytes = generate_pdf_report(
                eq_name=eq["name"],
                latex_formula=eq["latex"],
                knowns=knowns,
                result=result,
                unit=REGISTRY[unknown_key]["unit"],
                unknown_key=unknown_key,
                ai_insight=st.session_state.ai_insight,
            )

            st.download_button(
                label="📥 Download Official Lab PDF",
                data=bytes(pdf_bytes),
                file_name=f"Biophysics_Report_{eq['id']}.pdf",
                mime="application/pdf",
            )
        except ValueError as error:
            st.error(f"Calculation rejected: {error}")
        except Exception as error:
            st.error(f"Numerical Solver Failed: {error}")

if st.session_state.ai_insight:
    st.markdown("---")
    st.markdown("### 💬 Socratic Peer Insight")
    st.info(st.session_state.ai_insight)
