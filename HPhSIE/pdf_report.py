import unicodedata

from fpdf import FPDF


def _normalize_core_font_text(text):
    normalized = unicodedata.normalize("NFKC", text)
    return normalized.encode("latin-1", errors="replace").decode("latin-1")


def generate_pdf_report(eq_name, latex_formula, knowns, result, unit, unknown_key, ai_insight=None):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_fill_color(26, 54, 93)
    pdf.rect(0, 0, 210, 30, "F")

    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 10, "SOCRATIC INFERENCE ENGINE - REPORT", ln=True, align="C")
    pdf.ln(12)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"Physical Law: {eq_name}", ln=True)
    pdf.set_font("Helvetica", "I", 11)
    pdf.cell(0, 8, f"Formula Reference: {latex_formula}", ln=True)
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Input Parameters:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    for key, value in knowns.items():
        pdf.cell(0, 7, f" - Given Variable ({key}): {value}", ln=True)
    pdf.ln(5)

    pdf.set_fill_color(240, 244, 248)
    pdf.rect(10, pdf.get_y(), 190, 18, "F")

    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(26, 54, 93)
    pdf.cell(0, 10, "  CALCULATED RESULT:", ln=True)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 2, f"  {unknown_key} = {result:.4g} {unit}", ln=True)
    pdf.ln(12)

    if ai_insight:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, "Professor's Biophysics Insight:", ln=True)
        pdf.set_font("Helvetica", "I", 10)
        pdf.multi_cell(0, 6, _normalize_core_font_text(ai_insight))

    pdf.set_y(-20)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(128, 128, 128)
    pdf.cell(
        0,
        10,
        "Generated automatically via BioPhysSolve Inference Engine. For educational use only.",
        align="C",
    )

    return pdf.output()
