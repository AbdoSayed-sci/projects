from pdf_report import generate_pdf_report


def test_pdf_report_handles_unicode_spacing_in_ai_insight():
    pdf_bytes = generate_pdf_report(
        eq_name="Radioactive Decay Law",
        latex_formula="A = A0 * exp(-lam * t)",
        knowns={"A0": 100.0, "lam": 0.5},
        result=60.65,
        unit="MBq",
        unknown_key="A",
        ai_insight="The activity\u202fdecreases over time.",
    )

    assert pdf_bytes.startswith(b"%PDF")
