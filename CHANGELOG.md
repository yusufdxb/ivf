# Changelog

## Unreleased

- Recaptured the five cart-pole bundles and resealed the seven evidence bundles from
  public commit `83f7633`. Trajectories, oracle outputs, divergence records, verdicts and
  reason codes are unchanged from `v0.1.0-rc1`. The bundles now record source commits,
  asset URI and timing semantics, and each validity record holds more checks. The driver
  version is redacted in the regenerated evidence.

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
