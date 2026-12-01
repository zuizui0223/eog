# Elwha temporal windows: synchronization premium and fixed-total-time sensitivity

## Provenance and scope

Protocol 8601ed0870d1c938bec7f8e1c7fce32d846edcd6 frozen before scoring; parent PR #766 head ceff92c42d901ed58a5bb6a6a586bd4092af0ec3 passed all six workflows. Same user-provided archive, all 18 fixed graph panels and both anchor orientations; no biological observations or new EOG-WF endpoint. Input and prior receipt SHA-256 are asserted by the runner. Results are conditional on stationary-per-window geometry, same-cell transfers, and waiting. No new empirical measurement of environmental change rate.

## Theory: a finite minimax capacity

Let d_i(x,y) be the shortest distance inside snapshot i between admissible handoff cells, and w_i its assigned nonnegative duration. Each transition must respect the same coherent sequence of handoff cells. A zero duration admits only zero-distance transitions; disconnected transitions have infinite requirement. The minimum constant distance capacity is

v* = min_path max_i d_i/w_i.

A forward dynamic program minimizes the maximal rate along each prefix; a backward program does the same for each suffix. Changing a single duration by r and scaling all other durations by q=(T-r*w_i)/(T-w_i) gives a new optimum by minimizing max(prefix/q, d_i/(r*w_i), suffix/q) over entry/exit cells of that layer. This is a standard minimax recurrence, not a new mathematical algorithm.

If D is the minimum ordered total distance and T=sum(w_i), then v*T >= D by summation. If duration allocation is entirely free (including zero durations), equality is attainable by assigning durations proportional to layer distances on an ordered shortest path. Define gamma=v*T/D >=1 as a dimensionless scheduling premium for D>0. Uniform rescaling of every duration by k changes v* to v*/k and leaves gamma invariant; this identity is not empirical evidence. Nonuniform reallocation is not monotone even when one window is shortened because the other windows grow.

## Executed physical-geometry results

All previous 144 bisection brackets contain the finite minimax result within the frozen floating-point tolerance. Baseline midpoint gamma min/median/max 1.117085/1.203733/1.406883. Uniform rescaling identities matched 72/72. Prefix/suffix formula reproduced 792 unperturbed cases, 216 full DP recomputations for predeclared windows, and 72 independent heap threshold decisions. No mismatches. This checks calculation, not model validity.

Single-window counterfactuals, each preserving total 5,923 days:

| Retained duration | Cases | Higher v* | Lower v* | Relative change min / median / max |
|---|---:|---:|---:|---|
| 0.5 | 792 | 253 | 539 | -5.144% / -0.565% / +5.985% |
| 0 | 792 | 208 | 584 | -6.756% / -1.137% / +5.164% |

30/36 orientations have at least one adverse half-duration perturbation; 27/36 have at least one adverse zero-duration perturbation. All 1,584 counterfactuals remain feasible at some finite capacity. The largest adverse effect per orientation has a median +1.401% for half duration and +1.863% for zero duration. A zero-duration layer still permits a common-cell carry; it is NOT removal of a habitat/snapshot. Negative changes reflect compensating time in other layers, not benefits of habitat destruction.

For the midpoint baseline plus its 44 local perturbations per orientation, at 1.25 U/T, 7/36 are possible under at least one scenario and 0/36 under all scenarios; at 1.5 and 2 U/T, both are 36/36. These finite-scenario counts are not biological probabilities and do not include the previous other three baseline schedules. All orientations share dependent geometry/time data and no p-values are claimed.

## Reproducibility and limits

Local runner SHA256 47910b7d479220c8288ec441d88522f862061283b077334194827d7691039b4a (Git blob b6861375c5e2d75ca0c00a48bb802532589db153). Full result SHA256 2d7b7f82662ab53f0b0e00805457962e4f84b8652d4ba1f5c695451181a0052c; summary SHA256 bf583930797a64ddc2bf9aac4b24512ac976cd3a9a4f445ef6836ee1b0ad5. Summary committed; full receipt and source archive remain external. Previous two verified Python modules are reused. Replay (without optimization flags):

```sh
python validation/river_barrier_restoration_source_gate_v1/braid_local_window.py \
  /path/to/Elwha_River_braids_2006_to_2022.zip \
  /path/to/braid_snapshot_pooling_result.json \
  /path/to/braid_ordered_snapshot_result.json \
  /path/to/capacity_result.json \
  /path/to/window_result.json > window_summary.json
```

Do not confuse the algebraic scheduling premium or redistribution experiment with an independently estimated dispersal rate, environmental persistence, fish mobility, or causal intervention effect. The main ecological limitation remains lack of independent evidence for continuous habitat availability and calibrated movement constraints. Do not add yet more same-archive sensitivities as independent validations. EOG-WF 3/31/3 unchanged, no main merge. New full-head CI not yet verified.
