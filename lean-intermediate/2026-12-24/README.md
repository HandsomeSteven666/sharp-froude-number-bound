# Lean formalization: verified intermediate stage

Author of the underlying manuscript: Xiuzhi Yang.

**Status:** incomplete formalization of the sharp Froude number result. This is a source snapshot of 214 individually kernel-checked Lean modules and their dependencies. It is not a formal proof of the manuscript's complete theorem and is not a claim of a new numerical solution, global maximum, or peer-reviewed result.

## Scope of the checked results

- Physical Euler/hodograph reduction and the same-parameter comparison for the specified regular class, under the assumptions shown in the theorem statements. In particular, the required physical slope bound is not established here for the entire original class.
- `Froude.physical_piecewise_residual_comparison` gives a comparison between an actual wave and a piecewise candidate **if its stated hypotheses and quantitative residual inputs hold**; this snapshot does not establish the needed residual estimates for the original global theorem.
- `Froude.RawFirstCandidate.profile` is a genuine continuous, piecewise-smooth, compact-tail comparison profile constructed from exact rational data. All 800 encoded rows and 799 adjacent comparisons were checked. This is a comparison function, **not** an Euler solution. Its reference parameter is approximately 2e-6.
- `Froude.RawFirstCandidate.actual_first_ratio` establishes the cumulative-function ratio bound 7.3 throughout the whole positive half-line for reduced profiles satisfying its hypotheses and the interval [322661/10^12, 5109383/10^12]. The enlarged ratio cap preserves the original logarithmic margin 0.0025, proved by `Froude.margin_gate_73`.
- `Froude.CandidateGrid.J_log_rational` establishes a genuine analytic bound for the partial log-cell cumulative integral: the exact polynomial primitive differs by at most node × step × 10^-16 × v on normalized rational cell fraction v. `Froude.RawFirstCandidate.firstPrimitiveBound` checks the first concrete numerical primitive enclosure by ordinary kernel reduction, not native evaluation.
- `Froude.RawFirstCandidate.cumulativeFirstBall_holds` encloses the first candidate's true cumulative integral at each node by a sound 110-bit fixed-point ball recurrence. This is a mathematical enclosure theorem; a complete independent numerical evaluation of the 800-node trace is not asserted.

The original sharp bound, attainment, unique global maximizing wave, independently extreme class comparison, and remaining candidate residual and interval certificates are still unfinished. The recorded partial statements do not replace those claims. The weaker mass cap used here is 2/3; the stronger estimate required by the original comparison strategy still needs a formal proof.

## Reproduction

Lean 4.19.0, Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With the matching Lean toolchain installed:

```sh
lake update
lake exe cache get
lake env bash replay.sh
```

`build_order.txt` gives the dependency order, and `SHA256SUMS` identifies the exact supplied source files. The selected modules were checked individually in the matching existing environment; a separate full cold replay of this packaged snapshot has not yet been performed. The scripts will rebuild the files from the pinned dependencies. Source code contains no `sorry`, `admit`, custom axioms, `native_decide`, or external computational oracles. The key printed theorem dependencies were the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound` (or subsets).

AI-assisted formalization; not independently peer reviewed.

## Source archive

[Download source ZIP](froude-lean-intermediate-stage-2026-12-24.zip). Extract into a fresh directory before reproduction. SHA-256: `0be8a59056b8e350237f9a27c86e3338df54e15ea470c26d9d9fb92b3d5966be`.
