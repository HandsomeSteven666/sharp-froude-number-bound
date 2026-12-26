# Lean formalization: complete first-candidate analytic residual bounds and partial strict observation checks

**Intermediate formalization. The original global sharp Froude-number theorem remains unproved in Lean.**

This additive snapshot extends the 1,535-module first-observation checkpoint by 746 individually kernel-checked Lean 4.19.0 modules, to 2,281 modules total. It does not alter the manuscript or earlier source snapshots.

## Exact verified mathematical scope

- The original first-candidate shared near-field moment table is complete for all 1,664 required rows and eight moments per row at the original absolute tolerance 1e-17. All 40 true left/right rate caches and their physical integration bridge are checked. The original smooth correction uses the actual 13,313 table rows, 4,784 source quadrature nodes, 97 checked packed convolution blocks and 12,323 correction output nodes. The uniform physical correction integral error is at most 2e-14.
- `FirstCorrectionFourthActualFull.lean`: the genuine first-candidate physical smooth correction satisfies the weighted fourth logarithmic derivative bound 58,000 on 0 < x <= 30, strictly below the required 63,000. Its proof incorporates the actual source moment and tail bounds, exact far-kernel derivatives and all 120 rigorous quarter-interval gates. `firstTrimmedResidualFourth_full` proves the actual weighted trimmed residual fourth derivative bound 75,000 on 1e-13 <= x <= 30. `firstActualStrictR16Interpolation` proves the original weighted residual threshold < 255e-9 from strict actual node caps <= 17e-9, with all analytic fourth-derivative premises discharged.
- `FirstActualLowEightInterpolation.lean` and `FirstLowCoarseGridCover.lean`: for the low physical region, the actual weighted trimmed fourth derivative is <= 11, allowing eight times the original R16 logarithmic step while maintaining the original strict node and interpolated residual thresholds. The 1,272 true coarse cells from indices m=104 to 1376 and the 1,275 selected stencil nodes m=103 through 1377 (original observation index i=32m) are explicitly covered. `FirstOriginResidual52.lean` extends the actual origin residual integral through original node 52 while preserving its original budget <= 1e-12.
- **193 distinct actual strict observation nodes** pass <= 17e-9: 192 previously checked high-region nodes and the new low coarse node m=103 (i=3296, `FirstLowSelected103.lean`). In total 449 distinct actual observations meet the broader <= 255e-9 threshold, including the strict nodes. The actual interpolation and grid-cover theorems do not assert that the remaining node checks have passed.

## Remaining work

The remaining 1,274 selected low-region strict node gates, middle and high-region strict nodes and end patches, continuous integrated residual bound, parameter comparisons, physical class reduction, global comparison, attainment/uniqueness and independent extreme-wave comparison remain unfinished. No claim is made that the original sharp bound, numerical global closure, or complete original theorem has been verified.

## Reproduction

Download all ZIP parts below. Extract the original first-coefficient baseline, the previous first-observation increment, and every part here into the same directory in numeric order. The final part contains `REPRODUCTION.md`, `build_order.txt`, `increment_order.txt` and `SHA256SUMS`. The prior 1,535 source hashes and build order match the current verified prefix. Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. The named endpoint theorems use only propext, Classical.choice and Quot.sound. Individual modules were checked in the pinned environment; no independent full cold replay of this precise archive is claimed.

AI-assisted formalization; not independently peer reviewed.

### Increment parts (SHA-256)
- `froude-lean-increment-2026-12-26-part01.zip` (377 modules, 856102 bytes): `da73490b3dd3db69335f3f23d3668c5c9cbcf4056c5520b6763e5acd30180dee`
- `froude-lean-increment-2026-12-26-part02.zip` (110 modules, 893632 bytes): `7d2f277d13e9190c0418b3de53849ad3089d7cc9a5bd9f72d2afc31c36ae7245`
- `froude-lean-increment-2026-12-26-part03.zip` (68 modules, 724239 bytes): `e77603e8ee46072d3df7d68c409e29302d298a8230f4d9a7cc7469e8e38de38b`
- `froude-lean-increment-2026-12-26-part04.zip` (4 modules, 860213 bytes): `86578a6490737a6e87ad96f0896bd8a8e0b03a6130b11df2e7664a8681f943c9`
- `froude-lean-increment-2026-12-26-part05.zip` (187 modules, 478479 bytes): `95f67203c39bb698bd7770979e4f93154acb21ee3c3efa0256820f4e6f3b2a24`
