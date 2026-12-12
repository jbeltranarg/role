"""Equidad: la primera sesión de cualquiera vale más que la segunda de cualquiera.

Especificación, sección 13. Cada usuario tiene una "escalera" con tantos escalones como
sesiones puede tener. El escalón k vale 1/k, así que repartir primeras sesiones entre
todos vale más que dar segundas o terceras a unos pocos. Lo que pidió cada usuario solo
marca cuántos escalones tiene.
"""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from ortools.sat.python import cp_model

from engine.models import Session
from engine.session_limits import SessionLimits

# El escalón k vale STEP_SCALE / k (OR-Tools solo trabaja con enteros).
STEP_SCALE = 1_000_000
# La satisfacción reciente (de 0 a 1) se convierte en un peso entero de 0 a PAST_SCALE.
PAST_SCALE = 1000


@dataclass(frozen=True)
class EquityTerms:
    """Las tres magnitudes que se maximizan, una detrás de otra y por este orden."""

    stair_value: cp_model.LinearExprT  # valor total de los escalones (la regla principal)
    past_priority: cp_model.LinearExprT  # desempate 1: sesiones de quien peor lo pasó
    requested_priority: cp_model.LinearExprT  # desempate 2: sesiones de quien pidió más


def add_equity_terms(
    model: cp_model.CpModel,
    sessions: Sequence[Session],
    variables: Sequence[cp_model.IntVar],
    limits: Mapping[str, SessionLimits],
    past_satisfaction: Mapping[str, float],
) -> EquityTerms | None:
    """Añade al modelo la escalera de cada usuario y devuelve las magnitudes a maximizar.

    - `stair_value`: suma, para cada usuario, de los escalones que alcanza. Un usuario con
      `n` sesiones (como closer o como lead) recoge los escalones 1 a `n`. Como cada
      escalón vale menos que el anterior, al maximizar se reparten primero las primeras
      sesiones.
    - `past_priority`: sesiones de cada usuario ponderadas por lo mal que lo pasó
      recientemente (1 - satisfacción reciente). Sin historial cuenta como 0, es decir,
      máxima prioridad: los usuarios nuevos van primero.
    - `requested_priority`: sesiones de cada usuario ponderadas por lo que pidió.

    Los dos últimos solo desempatan: se maximizan después de fijar el valor de la escalera.

    Lo pedido son los límites ya resueltos (`limits`). Se ignoran los usuarios que no pidieron
    nada o que no aparecen en ninguna sesión candidata. Devuelve `None` si no queda nadie.
    """
    sessions_of: dict[str, list[cp_model.IntVar]] = defaultdict(list)
    for session, variable in zip(sessions, variables):
        sessions_of[session.closer_id].append(variable)
        sessions_of[session.lead_id].append(variable)

    stair_terms: list[cp_model.LinearExprT] = []
    past_terms: list[cp_model.LinearExprT] = []
    requested_terms: list[cp_model.LinearExprT] = []

    for user in sorted(sessions_of):
        requested = limits[user].closer + limits[user].lead
        if requested == 0:
            continue
        done = sum(sessions_of[user])  # sesiones del usuario en cualquier rol

        # Un escalón por cada sesión posible. Se ocupan en orden (el 2 solo si está el 1,
        # etc.) y su número es exactamente el de sesiones del usuario. Así cada valor de
        # `done` tiene una única combinación de escalones: sin esto, el solver pierde mucho
        # tiempo probando combinaciones equivalentes (escalón 2 u escalón 3).
        steps = min(requested, len(sessions_of[user]))
        step_variables = [model.new_bool_var(f"step_{user}_{k}") for k in range(1, steps + 1)]
        model.add(sum(step_variables) == done)
        for previous, following in zip(step_variables, step_variables[1:]):
            model.add(previous >= following)
        for k, step in enumerate(step_variables, start=1):
            stair_terms.append(round(STEP_SCALE / k) * step)

        past = past_satisfaction.get(user, 0.0)
        past_terms.append(round(PAST_SCALE * (1 - past)) * done)
        requested_terms.append(requested * done)

    if not stair_terms:
        return None
    return EquityTerms(
        stair_value=cp_model.LinearExpr.sum(stair_terms),
        past_priority=cp_model.LinearExpr.sum(past_terms),
        requested_priority=cp_model.LinearExpr.sum(requested_terms),
    )
