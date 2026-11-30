# Elwha measured channel geometry: ordered-snapshot paths

Protocol frozen at 56c7e32c1dcee77ef84f38e84f09fea423c2b288 before ordered-path scoring. Parent #766 head 1a1dc403323effe691bf9baec5b0ca83fd4d1261 had six successful CI runs. Input is the same user-uploaded archive (SHA-256 3ffd464c3328aaf40ee07ae58941625618cf5b1836f938f7c58c5d4f5f5a5782), with the previous full receipt pinned at SHA-256 2915c718303a8b84900c2d9fb5161658acff0dad7b996d18cff7a453e4a379f9. Publisher checksum not independently established.

## Estimand

Reuse all 18 previous grid/origin/section panels, 22 complete dates and fixed within-panel anchors. In each snapshot allow undirected traversal of its grid graph with the same distance weights as the parent analysis. Between consecutive observed snapshots allow a zero-cost directed arc only when the same grid cell is present in both. Start at one anchor at the first date and finish at the other at the final date. Repeat in the opposite spatial orientation without reversing time. Denote pooled shortest distance U, ordered shortest distance D, and best single-snapshot distance S. Every ordered path projects onto the union graph; a single-snapshot route can be used with waiting at common anchors. Thus U <= D <= S in this particular model. No claim that a cell stayed wet between observations or that any route was biologically traversable. Unlimited within-snapshot travel, instantaneous zero-distance intersnapshot carry, and shared-cell identification are conditional modeling choices.

## Executed results

All 1,188 parent distance comparisons reproduced. All 792 ordered-path decisions agreed with independent explicit sparse time-expanded graph Dijkstra (tolerance 1e-7 m); zero mismatches. Local Python 3.13.5. All full and pair cases connected under the chosen anchors; no inference about disconnected sites elsewhere.

- Whole series, 18 panels x 2 orientations = 36 decisions: U < D < S in 36/36. D exceeds U by median 10.4479% (range 2.6898–20.5523%); D is shorter than S by median 4.0638% (1.3204–7.8163%). Fraction (D-U)/(S-U) of the pooled shortcut removed is median 66.8805% (28.5714–89.8254%).
- Median fraction removed by section: LR 72.4151%, MR 71.0914%, CR 62.4764%; effect present in the control section, not a dam-specific effect.
- Adjacent complete-date pairs: 378 pairs x 2 orientations = 756 decisions, with 730 pooled shortcuts relative to S. Of those 730, 709 have D > U; 262 have D = S, 447 retain some ordered shortcut (U < D < S), 21 have D = U. Among the 730 positive pooled-shortcut cases median fraction removed is 86.5124%. Across all 756, 468 have D < S. Comparisons are dependent; not independent statistical replicates.
- Opposite spatial orientations give different D in 18/18 full panels (median absolute distance difference 115.15 m, range 18.58–413.73 m); 297/378 adjacent-date pairs. This is chronology-induced direction dependence on undirected snapshot graphs, not measured upstream/downstream asymmetry, flow resistance, or fish behavior.

For illustration, first LR 20 m origin-zero panel: pooled 3,852.203 m, chronological A-to-B 4,307.107 m, B-to-A 4,180.244 m, best single snapshot 4,492.548 m.

## Boundary and next decision

This is an exploratory audit of physical geometry and temporal representation. The observed intervals are 46–780 days (median 204); the continuous availability of cells in between is unknown. No actual temporal reachability probability, passage rate, movement speed, causal dam-removal effect, original 22-reach crosswalk or fish observations established. No new EOG-WF scored endpoint (3/31/3 unchanged), no main merge. Standard time-expanded shortest-path calculation, not new mathematical theory. The next empirical extension should independently calibrate habitat availability between snapshots and movement constraints before making ecological claims; a sensitivity analysis may instead report explicitly hypothetical assumptions.

Replay:
```sh
python validation/river_barrier_restoration_source_gate_v1/braid_ordered_snapshot.py /path/to/Elwha_River_braids_2006_to_2022.zip /path/to/braid_snapshot_pooling_result.json > ordered_result.json
```
Runner Git blob bbdb48b2b9e6afb9cd48f97e130f6faaaaf31a26 matches executed local file. Full local result SHA-256 599f7f7d84036895487a80cd48f6139004da2dfa8ef912d6fc19b06044e26d7d. Summary archived as braid_ordered_snapshot_summary.json; full result and input kept outside repository. Run without Python optimization flags. New CI not verified.
