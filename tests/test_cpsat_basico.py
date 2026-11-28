"""Primer contacto con el solver CP-SAT de OR-Tools."""

from ortools.sat.python import cp_model


def test_cp_sat_solves_trivial_model() -> None:
    """Un modelo con una variable booleana que se maximiza debe resolverse bien."""
    model = cp_model.CpModel()
    x = model.new_bool_var("x")  # variable que solo puede valer 0 o 1
    model.maximize(x)  # la meta: que x sea lo más grande posible

    solver = cp_model.CpSolver()
    status = solver.solve(model)

    assert status == cp_model.OPTIMAL  # encontró la mejor solución posible
    assert solver.value(x) == 1  # y la mejor es x = 1
