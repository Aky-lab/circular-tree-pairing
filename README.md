# Spanning trees with prescribed edges or degrees under a circular edge permutation

[Read the paper](paper.pdf) · [TeX source](paper.tex) · [Lean checks](Checks.lean) · [Change log](CHANGELOG.md)

For prime order 2n+1 the paper classifies minimum-rank rectangles and studies prescribed edges. A separate determinant pairs degree lists under additional independence constraints.

Prescriptions of edges and degrees are separate. A forest in the image does not prescribe an increasing image or an arbitrary tree shape. Section 6 includes a counterexample to the converse of the general subset test.

## Reproduce the checks

From the repository root, use Python 3.11 or later with assertions enabled and Lean 4.36.0 via elan. The Python scripts use only the standard library. The Lean file imports Std. No private research checkout is needed.

```sh
python check.py
lean -DwarningAsError=true Checks.lean
tectonic paper.tex
```

The last command rebuilds the PDF with Tectonic. An initial build may download TeX resources. The verification commands are independent of TeX.

The Python tests include a direct calculation on the supplied 12 small fixtures in roots.txt. To regenerate the independent subtree coefficients and replay the prescribed-shape test through order 11, use PowerShell 7.4 or newer.

```powershell
./roots.ps1
```

Order 14 is an optional longer run with `./roots.ps1 -Extended`. It is outside the numerical claims made in this version.

## Scope of verification

Folded endpoint bounds, the square of the permutation, doubled-rank injectivity, the end-segment formulas, the order-six enumeration, numerical rank budgets and the residue contradiction are checked. The algebraic and matroid arguments remain written proofs. Each exported theorem has an axiom report. No claim of full formalization or independent human review is made.

[Proof audit and literature boundaries](AUDIT.md) gives the checks behind this version.

## Contact

Akram Younso directed this project. AI agents developed the proofs, implementation and exposition. The [version 1.0 archive](https://github.com/Aky-lab/circular-tree-pairing/releases/tag/v1.0) includes the verification files. The manuscript and TeX source are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Research support

We welcome access to computation and research tools for independent verification and formalization. Interested laboratories can reach [Akram Younso](mailto:AkramYounso@protonmail.com).
