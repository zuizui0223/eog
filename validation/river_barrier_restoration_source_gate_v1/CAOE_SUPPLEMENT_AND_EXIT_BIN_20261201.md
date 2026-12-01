# Cao'e supplement intake and exact exit-bin compatibility

## Actual data-access result

Parent PR #766 commit 4d4f05a19e6e6b74fb5e5e4e3ea6ea0a2a5a428c passed 6/6 workflows. The publisher and PMC confirm that Dataset S1 contains fish passage and tidal-level data, but the actual supplement has not been obtained. The [Europe PMC supplementary-files API](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13663515/supplementaryFiles) was reserved in protocol 071b949afc32811ded4cb8f0082bd8e061fd0337 before archive acquisition. One local request failed DNS, one CI request returned HTTP 503. Downloaded CI receipt artifact 15496626451 (376 bytes) verified against SHA-256 1941711e7e969a77f37379872ec39facaac5282722562c6a591a8133507be8f1. Green CI does not establish successful data acquisition. No further automatic network requests on subsequent commits. Keep the same candidate and response STOP; no alternative candidate search or outcome scoring.

## Implemented analysis component

Frozen protocol f1872517dffcf0944a80675dd06c4c20f3b6b526. Given independently justified half-open environmental intervals with open/closed/unknown screening states, exit observation bin [s,e), and continuous fixed lag domain [a,b], the code determines whether each lag admits a positive-duration intersection of its shifted entry support with the exit bin. For entry interval [l,r), the compatible lag interval is OPEN (s-r,e-l); an isolated missing boundary cannot be bridged by merging touching lag intervals.

Union exit support expands each maximal entry interval to [l+a,r+b); common exit support erodes it to [l+b,r+a). All-lag bin compatibility (for every lag there exists some time in the bin) differs from common-instant compatibility (there exists a time compatible with every lag). Report durations, not an inferred actual passage time. Unknown and all unobserved preceding history remain not excluded, never known closed. The hydraulic screen and lag range remain conditional hypotheses, not verified necessary fish-passability limits. An excluded bin is incompatible only with this declared screen/source/lag model, not proof that fish could not pass. Zero counts are not absences.

The solver deliberately reports marginal per-bin compatibility; a shared fixed lag across all positive bins would require the intersection of their compatible lag sets. Do not use independent per-bin possible decisions as proof of a single globally coherent lag. Real data may contain isolated point measurements rather than validated intervals; no implicit interpolation or use of fish observations to infer the environmental availability mask is authorized.

## Actual local verification

243 ternary state registries, 2,187 bin/lag combinations, two support sets each. Independent rational critical-endpoint and midpoint evaluation agreed in 4,374/4,374 support comparisons; three canonical witnesses passed (quantifier reversal, touching-open lag intervals, missing history). No raw response rows. This is an offline software regression, NOT independent biological evidence, and not a validation of the Elwha scheduling premium. Runner Git blob a01b49c97a36ed903e350c78526020402fe33b63 matched the locally executed file. Intake safety fixtures also passed locally and Git blob d95abe9fb9da39f81f1771891f95a50082cea075 matched. Replay: python validation/river_barrier_restoration_source_gate_v1/caoe_exit_bin.py

## Next required input

Original publicly supplied `animals-16-03014-s001.zip` from [publisher supplementary materials](https://www.mdpi.com/article/10.3390/ani16193014/s1). For a directly supplied original ZIP, first inspect its manifest and provenance separately (the Europe PMC outer-ZIP intake expects a nested member). Authenticate timestamps, vertical datum, observation coverage, and separate environmental data from fish counts before fixing interval construction and response evaluation. If these semantics cannot be independently justified, retain HOLD rather than impose a hard passage threshold. No EOG-WF denominator change (3/31/3), no main merge.
