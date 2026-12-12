import math

import pytest

from lab.drift import psi


def test_psi_is_zero_for_identical_distributions():
    assert psi({"a": 0.6, "b": 0.4}, {"a": 0.6, "b": 0.4}) == pytest.approx(0)


def test_psi_handles_categories_missing_from_one_distribution():
    value = psi({"a": 1.0}, {"b": 1.0})

    assert value > 0
    assert value == pytest.approx(2 * (1 - 1e-4) * math.log(1 / 1e-4))
