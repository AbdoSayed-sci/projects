from math import exp

from scipy.optimize import fsolve


def _validate_decay_state(state):
    for key in ("A", "A0", "lam", "t"):
        if key in state and state[key] < 0:
            raise ValueError(f"{key} cannot be negative for radioactive decay.")

    if "A" in state and "A0" in state and state["A"] > state["A0"]:
        raise ValueError(
            "Final activity cannot exceed initial activity under radioactive decay. "
            "Check the activity, decay constant, and time inputs."
        )


def validate_physics(knowns, unknown_key, result):
    """Return basic boundary warnings for a solved physical state."""
    test_state = knowns.copy()
    test_state[unknown_key] = result

    warnings = []
    if any(
        key in test_state and test_state[key] < 0
        for key in ("m", "t", "d1", "d2", "x", "Tp", "Tb", "lam")
    ):
        warnings.append(
            "Warning: Calculated a negative value for a strictly positive physical quantity "
            "(mass, time, distance, etc)."
        )

    if "A" in test_state and "A0" in test_state and test_state["A"] > test_state["A0"]:
        warnings.append("Warning: Violation of Thermodynamics - Final activity exceeds initial activity.")

    return warnings


def solve_numerical(eq, knowns, unknown_key):
    is_radioactive_decay = eq.get("id") == "decay"
    if is_radioactive_decay:
        _validate_decay_state(knowns)

        if unknown_key == "A0":
            try:
                result = knowns["A"] * exp(knowns["lam"] * knowns["t"])
            except OverflowError as error:
                raise ValueError(
                    "Initial activity exceeds the supported numeric range."
                ) from error

            state = knowns.copy()
            state[unknown_key] = result
            _validate_decay_state(state)
            return result

    def objective(value):
        test_vars = knowns.copy()
        test_vars[unknown_key] = abs(value[0])
        return eq["func"](test_vars)

    trial_guesses = [1e-9, 1e-6, 1e-3, 0.1, 1.0, 10.0, 100.0, 1e4, 1e7]

    best_guess = 1.0
    min_error = float("inf")

    for guess in trial_guesses:
        try:
            error = abs(objective([guess]))
            if error < min_error:
                min_error = error
                best_guess = guess
        except Exception:
            continue

    result, _info, ier, _message = fsolve(
        objective,
        [best_guess],
        full_output=True,
    )

    if ier != 1:
        result = best_guess
    else:
        result = abs(result[0])

    if is_radioactive_decay:
        state = knowns.copy()
        state[unknown_key] = result
        _validate_decay_state(state)

    return result
