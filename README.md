# che-limiting-potential

A small, dependency-free Python tool for the computational hydrogen electrode (CHE) model: given the free energy of each
proton-electron transfer step, it returns the limiting potential, the potential-determining step and the overpotential.

```bash
python che.py 1.60 1.45 1.75 1.12                         # OER: U_L = 1.750 V (step 3), eta = 0.520 V
python che.py --direction reduction -- -1.12 -1.75 -1.45 -1.60   # ORR: U_L = 1.120 V (step 1), eta = 0.110 V
python -m pytest -q                                       # tests
```

The numbers above are illustrative, not data from any study.

Reference: J. K. Nørskov, J. Rossmeisl, A. Logadottir, L. Lindqvist, J. R. Kitchin, T. Bligaard, H. Jónsson,
"Origin of the overpotential for oxygen reduction at a fuel-cell cathode", J. Phys. Chem. B 108, 17886 (2004).

License: MIT (see LICENSE).
