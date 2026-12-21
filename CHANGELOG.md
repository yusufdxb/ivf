# Changelog

## Unreleased

- Recaptured the five cart-pole bundles and resealed the seven evidence bundles.
  Trajectories, oracle outputs, divergence records, verdicts and reason codes are
  unchanged from `v0.1.0-rc1`. The recorded source is public commit `83f7633`, with
  one difference: three of the seven manifests were re-pinned to the digests of the
  recaptured bundles, so those manifest digests differ from that commit.
- The bundles now record source commits, asset URI and timing semantics, so each validity
  record holds more checks. Some of the added checks are controls that the inputs cannot
  verify: unverifiable counts rose from 0 to 14 in the two synthetic records and from 9 to
  19 in the passive cross-backend record. They are reported as `unverifiable`, not as passes.
- The recorded Isaac Lab commit `290149083ec5` is an unpublished local branch. The core,
  asset, PhysX and Newton packages in it are identical to public commit `7f7c6148a06a`; see
  `docs/compatibility.md`.
- The driver version is redacted in the regenerated evidence.

## 0.1.0rc1

First release candidate of the Isaac Validation Framework.

- Offline acceptance execution with typed verdicts and deterministic defect localization.
- Strict, checksummed `trajectory_bundle/v1` ingestion and evidence sealing.
- Real Isaac Lab cart-pole capture through PhysX and Newton/MJWarp.
- Machine-readable provenance for every shipped acceptance tolerance.
- Explicit provenance and default-off guard for the simulator reset perturbation.
- CPU-reproducible synthetic, corrected, benign-difference, reset-defect and
  cross-backend examples.

The release makes no claim of physical correctness, general backend equivalence,
cross-hardware determinism, learned-policy transfer or sim-to-real prediction.
