# Partial Lean checkpoint: weighted correction blocks for q = 88

This source-only increment supplements the [30 December adaptive residual checkpoint](../../2026-12-30/adaptive-residual-checkpoint/README.md). It preserves previously checked material from the subsequent intermediate stages, not a new or complete formal proof.

## Verified scope

The original adaptive physical residual certificate remains at **1,321 / 2,270 strict nodes**, including **48 / 997 high-region nodes**. The last verified physical observation is 44768. The next high observation, 44784 (q = 88), is **not** certified end to end. The global sharp Froude bound remains unfinished in Lean.

The five modules in `src/` contain previously kernel-checked intermediate arithmetic for the weighted sparse correction at q = 88:

- The 64-term prefix proof and the complete 239-term block starting at index 6912.
- Complete blocks starting at indices 1792 (172 terms), 5888 (185 terms), and 6400 (374 terms).

These modules were checked with Lean 4.19.0, `--trust=0 -j1 -s65536`, and successful exit status. Their recorded theorem dependencies are confined to the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`. This does not imply a zero-axiom theorem or a formal proof of the global result.

The eight files in `source-only/` were also checked successfully as source, but no compiled object was archived for those checks. They include the former q = 88 blocks starting at indices 768, 3840, 4352, 4864, and 5376, and related table/positivity gates. They are included as historically verified source, not counted as a completed importable aggregate. No pending or failed candidate module is included.

The complete weighted correction and strict physical gate for observation 44784 still require integration. The physical node count is unchanged.

## Source integrity and reproduction

`SHA256SUMS` lists the exact included source files. `verification.json` records source hashes and historical check receipts, with the two verification scopes distinguished. Historical build objects and logs are not published in this increment.

Check the included source bytes with:

```sh
sha256sum -c SHA256SUMS
```

The immediate imported prerequisites are present in the preceding adaptive-residual source checkpoint: in particular, `SecondWeightedSparseAll379.lean`, `SecondSparseQBlock0379.lean`, and the four Q256 table modules. The prefix module in this increment is imported by the full tail module. Restore those preceding sources and their earlier transitive certificate dependencies, with the original filenames and matching Lean/mathlib versions, before attempting a future replay in the existing project. The files are separated into two directories only to preserve their historical verification status.

This archival transfer did not run Lean or perform a fresh dependency replay. The source snapshots are not an independently complete build environment. Earlier repository checkpoints and the paper and numerical certificate remain unchanged.
