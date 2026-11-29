# Measured Elwha braid geometry: exploratory snapshot-pooling audit

## Source and audit

Input: user-uploaded `Elwha_River_braids_2006_to_2022.zip` (DOI association: 10.5066/P13RXGHA; exact publisher checksum not independently verified). Input SHA-256 `3ffd464c3328aaf40ee07ae58941625618cf5b1836f938f7c58c5d4f5f5a5782`, 1,132,084 bytes. All 240 archive members passed CRC validation; all 30 shapefile CRS definitions agree with EPSG:6339. 4,608 polylines and 4,608 parts. The maximum discrepancy between recorded and independently calculated length was 0.000143 m. Coverage LR 30, MR 29, CR 22; 22 complete dates, including actual filename date 20080813 (metadata typo resolved at the filename level). Missing sections remain missing.

Protocol frozen at commit 0a464aafa7732968c2f3a7570be1795a508ab0f7 **after inspecting archive schema and before calculating network results**. This is exploratory physical-geometry work on a user-provided archive, not an independently prospectively sampled ecological validation.

## Actual calculation

Three sections, three grid sizes (20, 40, 80 m) and two grid origins. Densified consecutive polyline points provide undirected edges between grid cells; separate lines in a common cell are identified. No adjacency-only edges. Anchors are the most separated pair of grid cells common to all 22 complete dates in each section/representation. The identical anchor pair is used for each snapshot and pooled graph within that panel. Anchors can differ across representations. Distances are graph distances in the stated representation, not measured fish routes.

All 18 pooled graphs give a strictly shorter path than even the shortest of the 22 individual snapshots: 8.604–20.005%, median 12.925%. Section ranges LR 12.863–20.005%, MR 10.210–13.854%, CR 8.604–15.024%. Consecutive complete-date pairs: 365/378 strict shortcuts (LR 126/126, MR 126/126, CR 113/126). All 396 same-date paths were connected; no union-only connectivity in these anchor comparisons. Each strict shortcut has no single included snapshot containing all edges of the selected union path. Thus this is route-shortening by snapshot pooling, not evidence of opening an otherwise disconnected corridor.

Independent SciPy shortest-path verification on the same constructed graphs: 1,548 comparisons, zero mismatches; full result replay identical. This verifies computation, not the physical validity of graph construction. See `braid_snapshot_pooling_summary.json`.

## Claim boundary and replay

The effect occurs also in the control reach; do not interpret it as a dam-removal effect. The mainline is intentionally digitized continuously and all-date pooled reachability can be permissive by construction. Shared-cell snapping, line position error, date spacing, and changing anchors across representations remain limitations. No movement direction, transit time, waiting, water depth, flow-dependent passage, or persistence calibration; no fish observation, realized movement, occupancy, causal restoration efficacy or new EOG-WF endpoint. Frozen EOG-WF 3/31/3 unchanged. Original 22-reach fish-survey crosswalk remains unresolved. No main merge.

Replay with the SHA-pinned upload:
```sh
python validation/river_barrier_restoration_source_gate_v1/braid_snapshot_pooling.py /path/to/Elwha_River_braids_2006_to_2022.zip > result.json
python validation/river_barrier_restoration_source_gate_v1/verify_pooling.py /path/to/Elwha_River_braids_2006_to_2022.zip result.json
```

Local Python 3.13.5, NumPy 2.3.5, NetworkX 3.6.1, pyshp 2.3.1, pyproj 3.7.2 and SciPy 1.17.0. Runner and summary Git blobs matched local copies. Full result SHA-256 `2915c718303a8b84900c2d9fb5161658acff0dad7b996d18cff7a453e4a379f9`. Raw archive and full coordinate-derived receipt are not committed; the summary and rerunnable code are retained. Assertions are part of the validation, so do not run Python with optimization flags. CI at new head not yet verified.
