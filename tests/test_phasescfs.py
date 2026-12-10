import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from PhasesCFS import BiophysicsEngine, SCENARIOS


def test_hill_equation_returns_expected_shape():
    engine = BiophysicsEngine()
    state = SCENARIOS["Homeostasis"]

    result = engine.hill_equation(0.1, 0.0, state.s, state.n, state.o2, state.d)

    assert isinstance(result, (float, np.floating))


def test_compute_next_step_returns_finite_nonnegative_value():
    engine = BiophysicsEngine()

    result = engine.compute_next_step(SCENARIOS["Stressed"])

    assert np.isfinite(result)
    assert result >= 0


def test_history_is_bounded():
    engine = BiophysicsEngine()

    for _ in range(150):
        engine.compute_next_step(SCENARIOS["Overexpression"])

    assert len(engine.history) == 100


def test_scenario_definitions_exist():
    assert set(SCENARIOS) == {
        "Homeostasis",
        "Stressed",
        "Overexpression",
        "Inhibitors",
        "PROTAC",
    }
