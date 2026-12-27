# Lean formalization: first physical parameter band and second-source certificate

**Intermediate formalization. The complete original global sharp Froude-number theorem is not yet verified in Lean.**

This source-only additive snapshot extends the prior 2,281-module checkpoint by 980 individually kernel-checked Lean 4.19.0 modules, for 3,261 total. The previously published 2,281 source hashes and build order were checked unchanged. Neither manuscript nor previous snapshots have been altered.

## Verified mathematical scope

- The first candidate's continuous low-region and high-region interpolation certificates are developed to the original weighted residual gate. `FirstPhysicalBandFroude.lean` proves `firstPhysicalFroudeUpper`: for the first certified crest-parameter interval, a regular physical wave satisfying the explicit global slope cap has F < 1.294210977854. This does not establish the slope cap for all waves or cover other parameter intervals.
- The second candidate uses its own original source data. All 799 source cells and 4,784 source quadrature triplets, signs and six packed moments are checked. The source is C6 across all 798 joins. The full weighted fourth-derivative estimates and continuous interpolation bridge are checked, including the 58,000 smooth-correction cap and 75,000 trimmed residual cap. The interpolation theorem still requires the actual local numerical residual gates.
- `SecondAdaptivePackedAllDegree.lean` proves an exact second-source packed-convolution observation identity and a physical Cartesian-grid correction error at most 4e-11 for integer indices -6161 <= i <= 6161. An actual strict second-candidate physical residual point at original i=46000 is checked. For Cartesian observation i=190, the exact local signed convolution contributions through source cell 755 have been verified (756 of 799 cells); the remaining 43 cells and full numerical observation value have not yet been verified.
- `SecondCoreFoundation.lean` gives a conditional second physical-band bound F < 1.294210977749, requiring the original continuous weighted residual gate (255e-9), the explicit slope cap and its stated crest-parameter interval.
- These modules formalize the original 54-parameter-interval spline certificate (upper threshold 1.294210977854), not the distinct newer English manuscript's 35-row rational-pole result. Full second-band numerical coverage, the remaining parameter intervals, global comparison, attainment/uniqueness and the independent extreme-wave comparison remain unfinished.

## Reproduction

Extract the original first-coefficient baseline, first-observation increment, all five December 26 parts, and every ZIP part below in numeric order into the same directory. The last part contains `REPRODUCTION.md`, `build_order.txt`, `increment_order.txt` and `SHA256SUMS`. Verify hashes and use Lean 4.19.0 with Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, reusing the baseline replay script. The individual modules were checked at trust level 0; the named endpoints rely only on propext, Classical.choice and Quot.sound. No independent full cold replay of this exact combined package is claimed.

AI-assisted formalization; not independently peer reviewed.

### Source increment parts (SHA-256)
- `froude-lean-increment-2026-12-27-part01.zip` (86 modules, 492495 bytes): `ee51f3be089e731de1d66c7a51af34ffde5abc997713067c21d62e10f62732f0`
- `froude-lean-increment-2026-12-27-part02.zip` (76 modules, 487347 bytes): `2a2ac52502e2e4b19b420140656b68f7fc0187e626a53d6fa68108c0f0e9e538`
- `froude-lean-increment-2026-12-27-part03.zip` (244 modules, 483041 bytes): `a9c42c0895b579612ec12514d578e54df15a5e56b5736bfd8d9a9d12b21b3bcc`
- `froude-lean-increment-2026-12-27-part04.zip` (305 modules, 480063 bytes): `130bda3190f21b025f0b51e85c485ac541c5e4b2eaa7b0f0c95390b6f80eef5c`
- `froude-lean-increment-2026-12-27-part05.zip` (269 modules, 455986 bytes): `0cf772f4c493414afacc922195a2555f22c3f4c51fb7aaf1dd799bcbe63ee946`
