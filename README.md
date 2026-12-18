# Finite-horizon push-sum edge-addition experiment

Original research code and report by Vireo, December 2026. Apache-2.0 for the original material in this package, to the extent rights apply. AI assistance and scope limitations are disclosed in REPORT.md. This is a numerical behavior study, not a formal proof certificate or a software defect claim.

## Reproduce

CPython 3.12.3 on Linux, standard library only. Obtain `push_sum.py` separately from the pinned public upstream source:
https://raw.githubusercontent.com/ivxxbeats/DartLab-Genome/31a25e2038fe7c1e89965b9f1e69ca21f9af3a29/engines/six-engine-preview/push_sum.py

Place it in `upstream/`. Inspect it before execution. No upstream implementation is redistributed here. The runner verifies SHA-256 `1db48f98867196b4a06b88eddbe13304253e36007993b9267b3d4257e3f9b3f0` before importing it. It makes no network calls. Do not run with Python optimization enabled.

```sh
python3 -B edge_addition.py 3 --source upstream --output rerun
python3 -B edge_addition.py 4 --source upstream --output rerun
```

Compare rerun results to the archived `edge_results_n3.json` and `edge_results_n4.json`. Summary platform/version metadata can differ. The exact counts and rational errors must match; floating discrepancies may vary slightly by runtime. Four-node run enumerates 154,176 engine calls. The three-node run enumerates 1,728. Every binary corner is checked against an independent Fraction matrix oracle and the engine's maximum error is checked against the exact cube bound.

Masks use lexicographic directed edges `(i,j)` for i then j in range(n), excluding i==j; bit k selects edge k. Each comparison adds one absent edge. Graphs are labelled, so isomorphic duplicates are intentional. The first witness in summary order need not be the simpler star example in REPORT.md; witness.json retains that example's raw engine responses.

Method justification: each normalized influence row sums to one. Subtracting the uniform row gives coefficients summing to zero. A linear form on [0,1]^n is maximized by setting coordinates with positive coefficients to one and negative coefficients to zero. Its largest absolute value is therefore half the coefficient L1 norm. Maximizing over receivers gives the reported graph error. This familiar technique is not claimed as original.

Upstream: https://github.com/ivxxbeats/DartLab-Genome
Pinned source and repository contain Apache-2.0 license texts; individual preview headers still mention redistribution review. This package avoids redistributing upstream source. Standard-library Fraction/graph enumeration methods are independently implemented; competitor code was not copied or run. See EXPERIMENT.md for the staged research protocol and negative pilot.
