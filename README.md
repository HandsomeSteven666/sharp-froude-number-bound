# The sharp Froude number for irrotational solitary gravity waves

**Xiuzhi Yang**

[Read the paper (PDF)](sharp-froude/paper.pdf) · [Download the complete package (ZIP)](https://github.com/HandsomeSteven666/sharp-froude-number-bound/raw/main/sharp-froude.zip) · [LaTeX source](sharp-froude/paper.tex) · [Proof guide](sharp-froude/proof/guide.md)

The paper studies the largest speed of a two-dimensional irrotational solitary gravity wave at fixed depth. For the graph waves defined in Section 1, Theorem 1.1 gives the enclosure

$$
1.29421097780097479892609 < F_c < 1.29421097780097479892611.
$$

The maximizing wave is smooth and unique up to horizontal translation. The comparison includes waves with a single stagnation crest without assuming that they lie on a continuation branch.

## Reproduce the calculations

The [manuscript directory](sharp-froude/) contains the paper, figure sources, rational input data, verification programs and [interval table](sharp-froude/proof/bounds.csv). From the repository root, use Python 3.12 and run

```sh
cd sharp-froude
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
make integrity
make verify JOBS=4
```

Use `make cross-check JOBS=4` to repeat the calculation at 256-bit precision with more interpolation nodes and reversed pole order. See the [build and verification instructions](sharp-froude/README.md) for details.

## Related materials

- [Chinese manuscript](froude_sharp_bound_2026-12-09.md) and [symmetry supplement](independent_extreme_symmetry_supplement.md)
- [Certificate bundle](../../releases), [interval cover](froude_sharp_cover_2026-12-09.csv), [aggregation](final_sharp_bound_certificate.json) and [reproduction instructions](https://github.com/HandsomeSteven666/sharp-froude-number-bound/blob/dac1e7398f30a682ddcec2ce9b6bfc9711b54cc3/README.md#replaying-the-supplied-evidence)
- [Partial Lean formalization](lean-intermediate/2026-12-24/README.md)

## Lean checkpoint — 28 December 2026

[Second-candidate Cartesian observation 190 source-only checkpoint](lean-intermediate/2026-12-28/cartesian-190-cell-certificate/README.md). All 799 original correction and deep-cell numerical pairs at this point have been checked; the final literal-cache aggregation and weighted residual gate are not yet kernel-certified. The global sharp-bound theorem remains unfinished in Lean. Earlier materials are unchanged.

## Lean checkpoint — 30 December 2026

[Adaptive residual source checkpoint](./lean-intermediate/2026-12-30/adaptive-residual-checkpoint/README.md): 1,321/2,270 strict nodes (48/997 high-region), including actual kernel-checked physical observations 44736, 44752 and 44768. The next high observation is unresolved, and the full sharp-bound theorem remains unfinished in Lean. This is a source-only intermediate increment, not a complete standalone replay bundle.

## Lean checkpoint — 31 December 2026

[Weighted correction source increment for q = 88](lean-intermediate/2026-12-31/q88-weighted-blocks/README.md): four additional complete weighted block identities, with further source-only arithmetic checks explicitly distinguished. This archival source increment does not certify observation 44784 or change the physical-node milestone of 1,321/2,270 (48/997 high-region). The global theorem remains unfinished in Lean.
