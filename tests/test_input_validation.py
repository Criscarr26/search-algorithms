import math

import pytest

from algorithms import busqueda_costo_uniforme, busqueda_profundidad_limitada, busqueda_profundizacion_iterativa


@pytest.mark.parametrize("cost", [-1, math.nan, math.inf, "free", True])
def test_ucs_rejects_costs_outside_its_nonnegative_finite_domain(cost):
    with pytest.raises(ValueError, match="finite, non-negative number"):
        busqueda_costo_uniforme({"A": ["B"], "B": []}, {("A", "B"): cost}, "A", "B")


def test_ucs_accepts_zero_cost_edges():
    path, _, _, total = busqueda_costo_uniforme(
        {"A": ["B"], "B": []}, {("A", "B"): 0}, "A", "B"
    )
    assert path == ["A", "B"]
    assert total == 0


@pytest.mark.parametrize("limit", [-1, 1.5, True])
def test_dls_rejects_invalid_depth_limit(limit):
    with pytest.raises(ValueError, match="non-negative integer"):
        busqueda_profundidad_limitada({}, "A", "A", limit)


@pytest.mark.parametrize("limit", [-1, 1.5, True])
def test_ids_rejects_invalid_maximum_depth(limit):
    with pytest.raises(ValueError, match="non-negative integer or None"):
        busqueda_profundizacion_iterativa({}, "A", "A", limit)
