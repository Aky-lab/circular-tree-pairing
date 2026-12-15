# Proof audit

Postnikov’s triangulations already pair the degree vectors without the extra conditions. Rado gives the independent transversal argument behind Section 6. The critical product space argument involves nilpotents, beyond the field setting of Bachoc, Serra and Zémor. The Sylvester resultant itself is classical. The priority question concerns the signed matrix identity, the additional forest and sum constraints, and the sharp rectangle classification.

The bibliography in [the source](paper.tex) links the cited papers. The search covered the terminology of the main result and the neighboring methods listed above. Priority has not been established.

## Points checked

- The last product coefficient vanishes on distinct ranks. The operator correction is needed for the top eigenvector coefficient. The formal differentiation step loses at most one net order, and degree six is retained when n is at least eight.
- The smaller order-six table is checked in Lean. The rectangle, deletion and prescription tests also use independent enumeration.
- Section 6 corrects an initial overstatement of necessity. Of 8,072 connected prescriptions through n=6, twelve extend despite failing the sufficient subset test. The exact case needs one shore covered. The separate star test assumes the initial image is acyclic.
- The degree determinant uses a signed incidence minor in the same edge order as the product determinant. Pairing follows by selecting a nonzero determinant term. This does not allow arbitrary simultaneous choices of degree lists.
- The alternation checks use rank squares and compare direct permutations against a separate subtree computation.

## Formal scope

Folded endpoint bounds, the square of the permutation, doubled-rank injectivity, the end-segment formulas, the order-six enumeration, numerical rank budgets and the residue contradiction are checked. The algebraic and matroid arguments remain written proofs.
