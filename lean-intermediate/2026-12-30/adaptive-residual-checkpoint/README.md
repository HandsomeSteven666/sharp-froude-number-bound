# Partial Lean checkpoint — 30 December 2026

## Verified scope
The adaptive residual certificate has **1,321 of 2,270 strict physical nodes**, including 48 of the 997 high-region nodes. The low-region original 1,275-node certificate and the subsequent high-region milestones are intermediate pieces of the proposed global bound.

The original physical weighted gates for observations 44736, 44752, and 44768 were kernel-checked. The latest completed high-observation source includes `SecondPhysical44768Combined380.lean`. The shared signed sparse correction bridge and additional weighted block arithmetic are partial verified components. Observation 44784 (q88) is not completed. Neither this source checkpoint nor its arithmetic checks establishes the global sharp-bound theorem in Lean.

After an execution-environment interruption, historical objects were recovered from exact recorded hashes; that recovery is not counted as mathematical progress. A fresh full dependency replay is not yet complete.

## Source-only increment
This package contains **593 verified-source entries** selected from actual prior Lean 4.19.0 kernel-checked material. It includes the relevant historical source hashes and recorded object/log hashes, not the build objects or logs. It is an incremental source snapshot, not an independently complete dependency bundle. Different verified versions of a source name are identified with a digest suffix. Use the preceding repository checkpoints and original certificate data for dependencies. The compiler checks used `--trust=0`; this repository does not claim an end-to-end formal proof.

### Reassemble and examine
Download the numbered binary parts in this directory and run:
```sh
cat source-checkpoint.zip.part* > source-checkpoint.zip
sha256sum -c SHA256SUMS
unzip -t source-checkpoint.zip
unzip source-checkpoint.zip
```

The extracted `source-manifest.json` records the included Lean sources and their individual SHA-256 hashes. With Lean 4.19.0, place sources and the requisite earlier dependencies into the existing Lean project, match the original filenames for any digest-suffixed historical version before replay, and check the desired actual module with `lean --trust=0`. Missing prerequisites must be restored first; no fully self-contained build is represented here.

The [paper and numerical certificate](../../../../sharp-froude/) remain unchanged.
