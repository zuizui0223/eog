# Independent biological synchronization gate — Cao'e River fishway

Parent 5e2942fff7c7448b45843a564edcd0ec62ed80fc: CI 6/6. Source discovery protocol 14af4d5b0900034dea62d94f3625ed13c33069d6 froze search and selection before discovery. First five primary families and their blockers archived in independent_tidal_movement_receipt.json. Reserve the first plausible source, Cao'e River, for a **reduced** endpoint only. None is fully qualified for direct individual mobility/synchronization-premium validation. Not a fourth EOG-WF endpoint, no McKee holdout or Elwha fish response access.

## Source and overlap with prior work

Lv et al. (2026-09-24), [Animals 16:3014](https://doi.org/10.3390/ani16193014), [PMC13663515](https://pmc.ncbi.nlm.nih.gov/articles/PMC13663515/). Methods: 961 monitored half-hour intervals, 30 days, 480.5 h, 2025–2026. Crossings at a sonar section near freshwater-side exit; not unique tracked fish over the whole fishway. Gates remained open; hydraulic access changes with tides. Five steady water-level simulations, and entrance drying not independently field validated. Source already reports aggregate counts, tidal/seasonal association, assumed lag sensitivity, and limitations of exit records. Therefore neither tidal associations nor simple time-lag adjustment constitutes a new EOG discovery. The public paper results are exposed; not blind.

Published parameters for the illustrative physical screen: 12 h normalized tide, 5.7–6.2 h meeting the reference (seaward level 1.16 m, mean entrance depth about 0.55 m); an approximate 0.5–3 h lag range assumes effective travel distance 530 m and ground speeds 0.05–0.3 m/s. These are not known necessary biological thresholds or observed individual transit times. Longer residence, repeated local crossings, other sources, and water-level/model uncertainty remain admissible explanations.

## Conditional calculation, executed locally

Freeze 104adbc3fc59939a2a49bffe32c533bd313f3a46 before calculation. For illustration ONLY let A be a single contiguous periodic entry screening interval of width W on a 12 h clock, with arbitrary phase. For each fixed lag t in [0.5,3] h, exit support E_t=A+t. At these widths the union has length W+2.5 h and the intersection W-2.5 h. No statement about actual observed window continuity or tidal phase. The intersection is a common exit instant with support under every fixed lag, not a guarantee of successful passage. For interval-censored detections, all worlds having some compatible time in a bin need not imply a common compatible time.

| W | Entry screening share | Some lag exit support | Every lag common exit support | Outside all assumed lag supports |
|---|---:|---:|---:|---:|
| 5.7 h | 47.5% | 68.33% (8.2 h) | 26.67% (3.2 h) | 31.67% |
| 6.2 h | 51.67% | 72.5% (8.7 h) | 30.83% (3.7 h) | 27.5% |

Local execution verified exact tick sets for 151 integer-minute lag worlds and four rotations at both widths. No additional synthetic study or empirical test is claimed; this is a source-parameter algebraic illustration of the uncertainty that must be handled before analysis. Git blobs 62fb20f89002985523f8e8eb755bceae3dd07baa (runner) and 6a06782a401fc18a6a72a9d30e32390d3101949b (receipt) match executed local files. No raw fish rows or biological scores.

## Concrete next input and test

Official [supplement](https://www.mdpi.com/article/10.3390/ani16193014/s1), PMC advertises animals-16-03014-s001.zip containing Dataset S1 and supplementary tables/figures. Direct web open failed. Exact payload or file checksum not established. Local DNS unavailable for tested public data hosts; no raw supplemental download attempted locally. User-provided original supplement is the next input; record filename, origin, SHA256 and inspect manifest before opening tables. If environment and response are mixed, establish explicit custodian split/analyst firewall for prospective scoring; no claim that retrospective published outcomes are blinded. No individual tags or entrance time can be reconstructed from a half-hour count.

First authenticate clock, datum, seaward-level sampling cadence, monitored intervals, hydraulic screen definition, missing windows, and feasible transit/source policies independently of raw counts. Use positive exit bins as compatibility witnesses: test existence of an admissible entry time and travel lag in each whole world. Unknown environmental coverage gives unresolved, not closed. Quantify modeled exit support coverage under the static baseline, fixed-lag models and the declared world family, as well as the count of positive bins entirely outside all admissible supports. No classification of within-bin individual times, actual origin, actual passage completion probability, or absence from zero counts. No tuning lag or water-level threshold to observed incompatibilities. A direct test of the Elwha gamma still requires individual movement, calibrated travel constraints and verified continuous availability. If this narrower endpoint cannot be qualified, report STOP instead of shopping for a favorable replacement.

No EOG-WF denominator change (3/31/3), no main merge. New commits await CI.
