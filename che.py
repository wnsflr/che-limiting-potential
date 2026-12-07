"""Limiting potential and overpotential from computational hydrogen electrode (CHE) step free energies.

Each step transfers one proton-electron pair. Give the step free energies at U = 0 V vs RHE, in eV:
- oxidation (e.g. OER: H2O -> *OH -> *O -> *OOH -> O2): U_L = max(dG_i) / e
- reduction (e.g. ORR: O2 -> *OOH -> *O -> *OH -> H2O): U_L = min(-dG_i) / e
Overpotential: eta = U_L - U_eq (oxidation) or U_eq - U_L (reduction).
Reference: J. K. Norskov et al., J. Phys. Chem. B 108, 17886 (2004).
"""
from __future__ import annotations

import argparse
import math


def limiting_potential(dg: list[float], direction: str) -> tuple[float, int]:
    """Return (U_L in V, index of the potential-determining step)."""
    if not dg or not all(math.isfinite(x) for x in dg):
        raise ValueError("step free energies must be a non-empty list of finite numbers")
    if direction == "oxidation":
        i = max(range(len(dg)), key=lambda k: dg[k])
        return dg[i], i
    if direction == "reduction":
        i = max(range(len(dg)), key=lambda k: dg[k])  # the most uphill step at U = 0 limits
        return -dg[i], i
    raise ValueError("direction must be 'oxidation' or 'reduction'")


def overpotential(u_l: float, u_eq: float, direction: str) -> float:
    return u_l - u_eq if direction == "oxidation" else u_eq - u_l


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("dg", type=float, nargs="+", help="step free energies at U = 0 V vs RHE (eV)")
    p.add_argument("--direction", choices=["oxidation", "reduction"], default="oxidation")
    p.add_argument("--ueq", type=float, default=1.23, help="equilibrium potential (V vs RHE)")
    a = p.parse_args()
    u_l, i = limiting_potential(a.dg, a.direction)
    print(f"U_L = {u_l:.3f} V vs RHE (step {i + 1}), eta = {overpotential(u_l, a.ueq, a.direction):.3f} V")


if __name__ == "__main__":
    main()
