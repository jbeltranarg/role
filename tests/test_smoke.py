"""Tests de humo: comprueban que el entorno básico funciona."""


def test_engine_importable() -> None:
    """El paquete engine se puede importar."""
    import engine

    assert engine is not None


def test_cp_model_importable() -> None:
    """El solver CP-SAT de OR-Tools se puede importar."""
    from ortools.sat.python import cp_model

    assert cp_model.CpModel is not None
