# Elwha braid snapshots: minimum distance-budget capacity

## Question and scope

Does the shortest distance of an order-compatible path suffice to characterize the movement capacity required to reach the opposite anchor within the observed span? No fish records, species traits, measured movement rates, or demographic responses are introduced. This is an exploratory physical-geometry calculation using the same uploaded river archive, common dates, fixed per-panel anchors, and graph representations as the prior ordered-path audit. The archive SHA and both parent receipts are pinned. No change to EOG-WF scored denominator (3/31/3); no causal dam effect or fish passage claim.

## Method and numerical verification

Frozen protocol commit 9b3b211c30f2bddb9d5345c952822574052899d9 precedes threshold scoring. Each snapshot is conditionally available for duration w_i, with a budget v*w_i, and transfer is permitted at a shared cell in consecutive layers. Four time-allocation scenarios have the same 5,923-day total: midpoint, left, right, uniform. Midpoint is primary. Left and right allocate entire observed interdate intervals to the earlier and later snapshot respectively; uniform ignores gap variation. These are assumed availability schedules, not measured between-date persistence. The same-cell transfer and waiting assumptions remain in force.

The finite decision is monotone in v. For each layer, restrict possible transfer cells to the boundary intersection and compute the minimum within-layer distance from the currently reachable input cells. A cached matrix of shortest distances between allowable transfer cells yields the same set as truncated multi-source propagation. Bisection returns an infeasible lower endpoint and a feasible upper endpoint, with width at most 1e-5 of U/T. A 1e-9 m tolerance is applied to the budget comparison. This is a numerical bracket, not an exact-arithmetic certificate or statistical confidence interval. The first direct implementation timed out after 15 panels; no complete result from that run was retained. The optimized cache changes computation only, not any frozen graph, budget, orientation, threshold, or schedule.

Executed all 144 cases; reproduced 468 parent distances. Independent heap-based propagation agreed at both bracket endpoints and all six fixed normalized capacities: 1,152/1,152. Synthetic direction, missing carry, zero-duration and threshold witnesses passed. Max relative bracket width 9.96000720646546e-06. Runner and summary Git blob hashes match the executed local files; full result SHA256 edb834c2639c229067232beba04dfddb0111f5064284bbcf2294c70a1f30d689. Raw upload and full result remain external to the repository.

## Results

| Assumed allocation | Median capacity / (U/T) | Range | Above S/T |
|---|---:|---:|---:|
| midpoint | 1.32015 | 1.24649–1.49932 | 36/36 |
| left | 1.31271 | 1.23051–1.50934 | 36/36 |
| right | 1.30578 | 1.24717–1.48942 | 36/36 |
| uniform | 1.32017 | 1.22387–1.57253 | 36/36 |

The previous unlimited-within-layer shortest-distance result D<S in all 36 orientations does not imply the minimum constant distance budget is below S/T. Here v exceeds S/T in all 144 cases; S/T is a comparator that imagines the best observed single snapshot persisting for the entire span, not a universally valid bound. D/T and U/T are lower bounds up to numerical tolerance. Midpoint median capacity/D/T is 1.20373. Required capacity differs across schedules in all 36 orientations (nonoverlapping brackets for at least two schedules); median max/min ratio 1.04479. At 1.25 U/T, 8/36 orientations are possible under at least one schedule and 0/36 under all; at 1.5 U/T, 36/36 and 32/36; at 2 U/T, 36/36 and 36/36. These are finite-scenario counts, not population frequencies or probabilities. Directional brackets are nonoverlapping in 17/18 midpoint panels.

## Interpretation and limitations

Distance efficiency and the capacity needed to follow changing geometry can conflict. That is the estimand, conditional on the graph and time-allocation rules. The normalized capacity results do not identify dispersal rates or locomotion speed; the absolute capacity (m/day) is distributed across a sixteen-year modeled schedule and must not be compared directly with swimming speeds. Different snapshot persistence assumptions outside the four scenarios could change the result. Three sections and six representations per section are dependent, not independent replication. No inferential p-values. No main merge.

Replay with Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 and the same pyshp/pyproj dependencies as the prior runner; do not disable assertions:

```sh
python validation/river_barrier_restoration_source_gate_v1/braid_mobility_capacity.py \
  /path/to/Elwha_River_braids_2006_to_2022.zip \
  /path/to/braid_snapshot_pooling_result.json \
  /path/to/braid_ordered_snapshot_result.json > capacity_result.json
```
