import pytest

from che import limiting_potential, overpotential

# Illustrative numbers, not data from any study. The four steps sum to 4.92 eV = 4 x 1.23 eV.
OER = [1.60, 1.45, 1.75, 1.12]


def test_oer_limiting_step():
    u_l, i = limiting_potential(OER, "oxidation")
    assert (u_l, i) == (1.75, 2)
    assert overpotential(u_l, 1.23, "oxidation") == pytest.approx(0.52)


def test_orr_is_the_reverse_path():
    orr = [-x for x in reversed(OER)]  # O2 -> *OOH -> *O -> *OH -> H2O at U = 0
    u_l, _ = limiting_potential(orr, "reduction")
    assert u_l == pytest.approx(1.12)
    assert overpotential(u_l, 1.23, "reduction") == pytest.approx(0.11)


def test_ideal_catalyst_has_zero_overpotential():
    assert overpotential(limiting_potential([1.23] * 4, "oxidation")[0], 1.23, "oxidation") == pytest.approx(0.0)


@pytest.mark.parametrize("bad", [[], [1.0, float("nan")], [float("inf")]])
def test_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        limiting_potential(bad, "oxidation")
