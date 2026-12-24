# Lean formalization: first complete correction coefficient

**Status: verified intermediate stage; the original sharp Froude-number theorem is not yet formally proved.**

This source snapshot contains 891 individually kernel-checked Lean 4.19.0 modules in their checked dependency order. It updates the earlier 214-module snapshot without replacing the original manuscript or other research materials.

## Exact checked result

Theorem `Froude.RawFirstCandidate.wholeZeroFirstCoeff_numeric` establishes the following interval for the actual first nonzero Taylor coefficient, `wholeCorrectionCoeff 1 0`, of the first original candidate's smooth correction integral:

```
-0.101864351869719 <= wholeCorrectionCoeff 1 0
wholeCorrectionCoeff 1 0 <= -0.101864351784966
```

The interval width is 8.4753e-11. The integration domain is the original complete physical interval from grid node 0 to node 799. The first 320 panels are enclosed together by a rigorous analytic bound, and the remaining 479 original panels are enclosed by certified quadrature; the last 63 panels use the rigorous fourfold subdivision and an eighth-derivative error bound. The logarithmic coordinate change, actual source function, exact physical Gaussian nodes, finite-ball arithmetic, and adjacent-interval summation are proved in Lean. No omitted or double-counted panels are used. See `src/FirstZeroCoeffWholeNumeric.lean` for the theorem and `src/FirstZeroCoeffPhysicalSum.lean` for the block integral relation.

The checked foundations also include the actual first comparison profile, all 799 source center jets with eighth derivative bounds, all 798 C6 joins, 785 actual weight panels, and the 13,313 needed correction-table nodes for the first candidate (39,939 exact dyadic values for derivative orders 0–2 with absolute error at most 1e-18). The original correction interpolation error constant KERR = 2^-49 is retained on its proved domain. The whole smooth correction integral has a verified Taylor remainder bound; the even zero-centered coefficients vanish.

## What remains unfinished

This snapshot does **not** establish the complete original pointwise residual (including its 2.55e-7 core threshold), the remaining higher-order and other-center coefficients, the complete singular/deep-kernel moment tables, all parameter comparisons, the physical slope estimate for the entire wave class, the global branch comparison, attainment and uniqueness of the global maximizing solitary wave, or the independent extreme-wave comparison. The original sharp Froude-number result is therefore not claimed as Lean-verified.

## Reproduction

Lean 4.19.0, Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With the matching toolchain installed:

```sh
lake update
lake exe cache get
lake env bash replay.sh
```

`build_order.txt` gives the checked dependency order, and `SHA256SUMS` identifies the exact included files. All rational certificate data needed by the included Lean statements are embedded in the included source modules. No binary build cache is included. Compilation is performed by ordinary Lean kernel checking; numerical gates use `decide +kernel`. The key theorem uses only the standard axioms `propext`, `Classical.choice`, and `Quot.sound`. The modules were individually verified in the pinned existing environment, not yet as a separate complete cold replay of this exact public archive.

AI-assisted formalization; not independently peer reviewed.

Archive SHA-256: `457054bb31160478b680e4c9635226e4124f32b06772772465564e3a451a3565`.
