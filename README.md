# IVF: Isaac Validation Framework

**Checks whether two simulator runs still behave the same, and first whether they were the same experiment.** You state in advance which signals must agree, by how much, and which settings must match. IVF then returns one typed verdict and a sealed evidence folder. It is meant for engineers who move an Isaac Lab workload between physics backends (PhysX, Newton/MuJoCo-Warp) or versions.

**Main result: on real PhysX and Newton captures of an uncontrolled cart-pole, the verdict is `FAIL`.** The pole angles left their declared tolerance at step 29 and the fall was detected 2 steps apart, although both engines agreed in all 16 environments on whether the pole fell.

Not shown: which engine is more accurate, or anything about a controlled robot. The real evidence is one passive cart-pole workload on one computer.

## Try it in a minute

CPU only; no GPU or Isaac Sim. Needs [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/yusufdxb/ivf.git && cd ivf
uv sync --frozen
uv run ivf validate validation/examples/synthetic_fault.yaml   # exit code 1
uv run ivf validate validation/examples/synthetic_fixed.yaml   # exit code 0
```

The first run compares a small simulated pendulum with a copy that ignores its reset velocity. A test that looks only at the task outcome passes; the trajectory check finds the defect at the first step (shortened):

```text
FAIL  synthetic-reset-velocity-defect
  [        pass] episode_survival: decision 'episode_success': agreement 1.000 >= 1 over 24 envs
  [        fail] pole_angle_agreement: pole_angle: worst second_largest absolute error 9.207e-02 rad exceeds 2.000e-03 rad; first violation at step 1
```

The second run has the defect fixed and passes. Each run writes a static HTML report; its path is printed at the end.

## Flagship result: PhysX versus Newton/MJWarp

Same cart-pole, 16 environments, 400 steps, no control input, real captures from both engines:

| Check | Result | Declared limit |
|---|---|---|
| Pole angle | fail: 3.533 rad apart at worst, first violation at step 29 | 0.0288 rad |
| Pole angular rate | fail: 12.99 rad/s apart at worst, first violation at step 13 | 0.0910 rad/s |
| Mean pole angle | fail: differs by 0.186 rad | 0.0144 rad |
| Termination time | fail: 2 steps apart | 1 step |
| Falls or survives 400 steps | pass: same in 16 of 16 environments | all |

**What the `FAIL` decides.** Two engines simulating an uncontrolled falling pole are expected to drift apart, so the drift itself is no surprise. The verdict says what may still be carried over for this workload: the fall-or-survive outcome agreed, but step-by-step trajectories or termination times from one engine should not serve as the reference for the other. It does not rank the engines or say why they differ.

Before judging, IVF ran 40 checks that the two captures were the same experiment (actions, timestep, reset, frames, environment order): 36 passed, 3 could not be verified, 1 did not apply. The three unverifiable ones are reported as such, not counted as matches.

Re-verify the shipped evidence, or compute the verdict again from the captures:

```bash
uv run ivf reproduce artifacts/evidence/cartpole-v1-physx-vs-newton-20260810T172728Z-f190cf5b --verify-only
uv run ivf validate validation/examples/cartpole_physx_vs_newton_v1.yaml   # exit code 1
```

More: [case study](docs/case-study.md), [five-minute review](docs/review-in-five-minutes.md), [evidence bundle](artifacts/evidence/cartpole-v1-physx-vs-newton-20260810T172728Z-f190cf5b), [manifest](validation/examples/cartpole_physx_vs_newton_v1.yaml).

## How it works

```mermaid
flowchart TD
    M["Manifest: signals, tolerances with units,<br/>settings that must match"] --> V{"Same experiment?"}
    A["Run A"] --> V
    B["Run B"] --> V
    V -->|no| X["INVALID_EXPERIMENT"]
    V -->|yes| O["Compare the declared signals"]
    O --> R["PASS, FAIL or INCONCLUSIVE"]
    R --> S["Evidence folder: verdict, reasons,<br/>signals, checksums, HTML report"]
    X --> S
```

Each verdict has its own exit code, so a crash or a missing simulator is never reported as a scientific failure ([all six verdicts](docs/verdicts.md)). The checksums detect accidental or uncoordinated changes. They are not a signature: someone who rewrites the whole folder can reseal it.

| Command | Purpose |
|---|---|
| `ivf validate <manifest>` | run a declared comparison and seal the verdict |
| `ivf reproduce <bundle>` | verify checksums, optionally run again |
| `ivf compare <a> <b>` | compare two evidence folders |
| `ivf report <bundle>` | show or rebuild the HTML report |
| `ivf calibrate` | measure which synthetic faults are detected |
| `ivf doctor` | show what this machine can run |

A GPU and Isaac Sim are needed only to record new captures: [procedure](docs/reproduction/independent-rc1-reproduction.md).

## Limitations

- The simulator evidence is one passive cart-pole, one Isaac stack (Isaac Sim 6.0.0.1, Isaac Lab 10.2.0) and one GPU. A verdict applies only to the declared signals, limits and data.
- Neither engine is treated as the truth. A `FAIL` means that they differ, not which one is wrong.
- Whether such a difference predicts that a trained policy will fail to transfer has not been measured ([fault model](docs/fault-model.md)).
- Hosted CI has no simulator, so the simulator tests are skipped there; a skip is not counted as a pass.

## Documentation

- Start: [quickstart](docs/quickstart.md), [concepts](docs/concepts.md), [writing a manifest](docs/manifests.md), [verdicts](docs/verdicts.md).
- Evidence: [claims and evidence](docs/engineering/claims-and-evidence.md), [where each tolerance comes from](docs/engineering/tolerance-provenance.md), [evidence format](docs/evidence-schema.md), [release notes](docs/releases/v0.1.0-rc1.md).
- Boundaries: [compatibility](docs/compatibility.md), [capture format](docs/capture-boundary.md), [release equivalence record](docs/releases/v0.1.0-rc1-equivalence.json).
- [Earlier research evaluation](https://github.com/yusufdxb/ivf/tree/research-archive/failure-corpus-v4-final/research/failure_corpus), archived.

## Related projects

- [physx-newton-bench](https://github.com/yusufdxb/physx-newton-bench) uses IVF's validity layer to refuse PhysX and Newton training runs whose settings do not match. It measures training; IVF compares trajectories.
- `isaaclab_contrib.parity` (upstream Isaac Lab) runs scenarios and calibrates tolerances. IVF reads its trajectory bundles and does not import Isaac Lab.

## License

BSD-3-Clause. See [LICENSE](LICENSE).
