# Independent macroecology design: temporal ordering and synchronization in surface-water networks

Status: design only; no raster access, extraction, global analysis or biological claim. Theory first. No attempt to finish individual fish studies or reopen EOG-WF. Do not add further single-case sensitivities as independent support.

## Data and distinct question

Use [JRC Global Surface Water Monthly History v1.4](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_MonthlyHistory), 454 monthly Landsat-derived observations March 1984 to December 2021, 30 m, values 0=no data, 1=not water, 2=water. Monthly detection is not continuous monthly presence. Reference: Pekel et al. (2016), DOI 10.1038/nature20584. Need a reproducible access and tiling plan, no assumed Earth Engine credentials. Freeze the basin/landscape sampling frame, data version, coordinates, grid resolution, analysis interval and seeds before examining reachability scores; use geographically stratified independent units rather than choose dramatic floods. No actual raster acquisition yet.

## Primary estimand and null

Question: holding the set of observed monthly landscapes fixed, does their order support or impede a coherent route relative to order-shuffled alternatives? Define fixed first/last layers and anchors before analyzing path scores, permute ONLY intermediate whole snapshots with their missingness masks. Equal-duration primary windows isolate order; a real-calendar-duration sensitivity must specify whether durations travel with snapshots. Shuffling preserves each included monthly spatial configuration, per-cell observed frequency and the total water amount, but intentionally destroys chronological autocorrelation and seasonal ordering. This is a conditional reference, not a null of no climate effect. A block/cyclic sensitivity should preserve some temporal structure; do not compare p-values from incomparable references.

For every source-target panel, preserve separate outcomes: pooled reachable vs ordered unreachable; where distances are finite and positive U (union), D (ordered minimum total), v* (minimum constant per-window distance capacity); report D/U and v*T/D and their product. Do not drop disconnected targets. Compare observed order to conditional shuffle distribution for reachability and finite conditional ratios, distinguish denominator changes. Test BOTH facilitation and inhibition (no theorem fixes sign relative to shuffled chronology). If only amount/turnover predicts differences, a separate mechanism claim is unsupported.

## Observation uncertainty

For the initial independent-water-cell representation, construct lower graph from known wet cells only, and upper graph from known wet plus unknown cells, keeping known dry cells excluded. Under the explicitly fixed edge/handoff rules, all intermediate completions lie between these two graph sequences; monotone reachability gives possible/not-robust bounds, and minimum capacity decreases as graph options expand. This extremal bracket is conditional on arbitrary missing-cell completions, not a calibrated hydrological confidence interval. Do not silently treat dry/no-data as identical. Within-month water persistence and water-column barriers are unobserved; state assumptions or restrict estimand to image-defined structural connectivity. Do not call capacity fish swimming speed or colonization rate.

## Scale gate

Do not enumerate all demand vectors globally; use chronological propagation and shortest-distance budget decisions for fixed durations, with continuous-duration reference theorem on small interpretable frontiers or certified bounds. First establish source access, exact monthly codes, spatial grain and independent regional sample design, then a predeclared limited feasibility pilot before full macro rollout. No data access or pilot execution occurred in the present turn. No empirical effect, population inference or new EOG-WF endpoint.
