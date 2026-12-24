from math import exp

import pytest

from equations import EQUATIONS, REGISTRY
from solver import solve_numerical, validate_physics


def equation_by_id(eq_id):
    return next(eq for eq in EQUATIONS if eq["id"] == eq_id)


def test_registry_contains_required_units():
    assert REGISTRY["A"]["unit"] == "MBq"
    assert REGISTRY["D"]["unit"] == "Gy"


def test_radioactive_decay_solver():
    equation = equation_by_id("decay")
    knowns = {"A0": 100.0, "lam": 0.693, "t": 1.0}

    result = solve_numerical(equation, knowns, "A")

    assert abs(result - 50.002) < 0.5


def test_radioactive_decay_cannot_solve_activity_above_initial():
    equation = equation_by_id("decay")

    with pytest.raises(ValueError, match="Final activity cannot exceed initial activity"):
        solve_numerical(
            equation,
            {"A": 120.0, "A0": 100.0, "t": 1.0},
            "lam",
        )


def test_radioactive_decay_solves_large_initial_activity_analytically():
    equation = equation_by_id("decay")

    result = solve_numerical(
        equation,
        {"A": 100.0, "lam": 10.0, "t": 10.0},
        "A0",
    )

    assert result == pytest.approx(100.0 * exp(100.0))


def test_radioactive_decay_rejects_negative_decay_constant():
    equation = equation_by_id("decay")

    with pytest.raises(ValueError, match="lam cannot be negative"):
        solve_numerical(
            equation,
            {"A0": 100.0, "lam": -0.5, "t": 1.0},
            "A",
        )


def test_attenuation_solver():
    equation = equation_by_id("attenuation")
    knowns = {"I0": 100.0, "mu": 0.1, "x": 10.0}

    result = solve_numerical(equation, knowns, "I")

    assert abs(result - 36.787944) < 0.01


def test_half_value_layer_solver():
    equation = equation_by_id("hvl")

    result = solve_numerical(equation, {"mu": 0.693}, "HVL")

    assert abs(result - 1.0) < 1e-6


def test_negative_quantity_validation():
    warnings = validate_physics({"m": 10.0, "t": -1.0}, "t", -1.0)

    assert any("negative value" in warning.lower() for warning in warnings)


def test_activity_cannot_exceed_initial_activity_warning():
    warnings = validate_physics({"A0": 100.0, "A": 120.0}, "A", 120.0)

    assert any("final activity exceeds initial activity" in warning.lower() for warning in warnings)
