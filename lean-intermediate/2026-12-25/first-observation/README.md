# Lean formalization: first complete pointwise residual, shared moment tables

**Intermediate formalization; the original global sharp Froude-number theorem remains unproved in Lean.**

This 644-module increment extends the previous 891-module first-coefficient snapshot to 1,535 individually kernel-checked Lean 4.19.0 modules. It leaves the manuscript and earlier sources unchanged.

## Exact verified results

In `src/FirstObs46000Residual.lean`, `firstObs46000Residual` bounds the actual original first-candidate residual at observation index 46000 by 5e-12, including the physical deep-kernel integral, origin and exterior integrals, smooth correction and wave-angle value. Its companion theorem `firstObs46000WeightedResidual` proves the original weighted threshold there (255/10^9). This is **one complete observation**, not the entire core.

All 799 actual source Taylor panels, 785 residual-weight panels, and the first-candidate smooth correction integral and source quadrature error bounds have been developed, including the original gtable interval enclosures and uniform correction remainder. Actual left and right far-field rate caches (20 rates per side, 799 states per rate) and physical far-sum soundness are checked; see `FirstFarUniformPhysical.lean`. The shared near-field original moment table has rigorous absolute error at most 1e-17 for eight degrees at every contiguous row 0–465, with additional scattered far-moment rows checked. The near moment primitive on its proven domain uses a rigorously bounded 40-term expansion (absolute error at most 1e-20); the original moment tolerance is unchanged.

## Remaining work

The shared near-moment table is not yet complete; the checked far sums are not a proof of all pointwise residuals. Global uniform observation/correction evaluation and complete residual gates, parameter comparisons, physical class reduction, global comparison, attainment/uniqueness and independent extreme-wave comparison remain unfinished. No claim of full numerical or original theorem closure is made.

## Reproduction

Extract the previous first-coefficient archive at `../first-coefficient/froude-lean-first-coefficient-2026-12-24.zip`, then overlay the increment in this directory. See `REPRODUCTION.md`, `build_order.txt` and `SHA256SUMS` within the increment. The 891 earlier sources have unchanged hashes. Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. The key theorems rely only on the standard Lean axioms propext, Classical.choice, and Quot.sound. All 1,535 modules were checked in the pinned environment, not independently cold-replayed from this exact public package. No compiled cache or internal development log is included.

AI-assisted formalization; not independently peer reviewed.

Increment SHA-256: `98d94e102de185067ae0509e3b0da45df7e7635548f832df83f68db7637ccae9`.
