# Unified EOG manuscript — one theory paper, not a concatenation

Status: proposed integrated submission manuscript, author approval pending. Supersession for active submission planning only; the original frozen BAM, counterfactual, EOG-WF and dynamic evidence and protocols remain intact. No analyses or scores changed. Based on main 39bf420cc83465165678c2f202b11ba8ea250e6d, with pinned dynamic theory evidence from PR #767 (82ca3e5e12c36f82c8c366ea141c05ac947426ec) and #766 (d39c1724c493da0fd23b21aeac8bd312a9d4c473). No main merge or external submission.

## Working title

**From present distributions to possible futures: the limits of biogeographic inference**

Alternative if a theory-first venue is chosen: **When species distributions do and do not determine their ecological futures**

Question: When can present distributional evidence support a definite conclusion about future range change, and which ecological or observation information is necessary when it cannot?

Central claim: A distribution is an information-reducing observation of a generative ecological world. The information needed to identify a future response is target-dependent and may be smaller than, different from, or absent from complete knowledge of the current BAM state. Therefore, future inference must retain the compatible-world family, evaluate coherent counterfactual responses within each world, and identify the evidence that distinguishes target-disagreeing worlds.

## Unifying formal object

Let W be the explicitly declared universe of ecological and observation models, E(w) the available observation signature, C(w) the current ecological state, F_a(w) the future state under specified intervention a, and T_a(w)=q(F_a(w)) the target (range map, net loss or gain, connectivity, required movement capacity, or decision as appropriate). For evidence e, the survivor set S(e)={w in W:E(w) is compatible with e}. Under exact deterministic evidence this is a preimage; under positive-only evidence it is a compatibility family, not necessarily equality of observations.

The target is identified if S(e) is nonempty and its image T_a(S(e)) is a singleton. Empty S is a declared-model falsification, not proof of a historical mechanism. A precise current-state target need not determine F_a: parameter or transition distinctions can be dormant in C but activated by a. Conversely, distinct C may map to the same T_a. The implications between targets hold only when the relevant map actually factors through the proposed coarser representation.

Use two kinds of robustness: (i) within-W agreement and (ii) retention of that agreement as W expands under fixed evidence/target semantics. Additional valid observations shrink S; enlarging W may enlarge S. This is not a posterior probability and no guarantee extends beyond declared models.

For movement targets, M is a projection of a world-specific directed/time-layered transition structure. Compute reachability and minimal relaxation in each whole world before pooling target images; the union of edges is a different object. In the continuous-duration extension, capacities V_possible <= V_adaptive <= V_fixed distinguish existence, schedule-specific paths with perfect knowledge, and one path valid for all schedules. This is an illustration of target/evidence sufficiency, not an online biological policy.

## Six-figure main-text architecture (one shared logical arc)

| Fig. | Message | Primary evidence |
|---|---|---|
| 1 | Same observed range can arise from different mechanisms; same present range can yield different futures, and different mechanisms can yield the same future decision | Constructive BAM inverse fiber + future target image, exact definitions |
| 2 | More complete distribution information need not identify mechanism; restrictiveness can preserve more positive-compatible worlds | 12 systems/768 truths: 0 positive-only, 25 complete G, 159 timing, 275 A, 565 B, 768 M; 304 nested-support pairs; 256/384 temporal gains with no unique truth |
| 3 | Mechanism, exact map and binary response are different inferential targets | SAME 768 truth cases, 25/174/636 under three idealized releases, split 743 unresolved into 149/462/132; not independent of Fig. 2 |
| 4 | Agreement inside a model universe can be fragile, and complete current state can be insufficient | Same-G nested worlds 64/2592/complete closure, release A 652/646/34, B 705/693/34, M 732/691/34; structured future climate/biotic/barrier targets W0 646/603/744 and W1 636/498/700; S11 dormant-state example |
| 5 | Static maps discard transition relationships and timing; a future connectivity target can require route/schedule knowledge | v10 identical masks with chain versus star; #767 exact two-window witness (1, 1.5, 3) and interior worst case. Include one compact example, not every algorithm version |
| 6 | Resolve the target, not every uncertain parameter; choose an evidence class that can distinguish surviving futures | W1 unresolved binary targets: state-only insufficient 10/132 climate, 0/270 biotic, 10/68 barrier; exact parameter assay maxima 1/2/2 vs median 5 for full parameter recovery; joint uncertainty 51/387 as compact secondary panel or supplement |

Main text ordering: Introduction (why predicting a range response differs from identifying its cause); Methods/Theory (world/evidence/target mapping, exact BAM special case, counterfactual construction, time-layered witness, target separation); Results (mechanism ambiguity -> target sufficiency -> universe fragility and hidden dynamics -> evidence routing); Discussion (ecological consequence and limits). Target JBI Research Article <= 6000 main-text words and ~6 displays; 5,300–5,800 words as editorial budget, not current word count. If time-layered derivation displaces the main question, reduce it to one mathematical box within Fig. 5 and append proofs.

## Scope exclusions

- Do not include EOG-WF prediction benchmarking as the paper's evidence for future identification: different estimand, frozen 3 scored / 31 scientific STOP / 3 administrative exclusion pattern stays archived, not rewritten.
- Elwha measured geometry may appear as a short optional illustration in supplement only if clearly labelled retrospective conditional physical geometry, not a fish-movement validation. Cao'e response remains unopened/HOLD. No new individual-study reanalysis, no JRC acquisition or global result.
- Full repair/cut enumeration, all continuous-duration proofs, solver scalability, multiple source/provenance/history panels and assay-risk tests go to selective supplement only if they support the same claim; archive the remainder. No "three new papers" submission plan at this stage.
- Do not count repeated 768-truth analyses, nested universes or parameter perturbations as independent natural systems; no claims of general ecological identification rates. Retain prior refutations and DESIGN_STOPs.
- Original separate manuscript V4 and counterfactual spine remain provenance; do not submit both with overlapping claims in parallel. This proposal changes manuscript scope and needs fresh manuscript, figure, reference, archive and anonymity audits; prior V4 submission-ready receipt does not certify the merged article.

## Literature positioning and journal route

Prediction under non-identifiability is already established, including Simpson & Maclaren (2024), DOI 10.1007/s11538-024-01294-0 (verified publisher 2026-12-02). The proposal must not claim that good predictions despite poorly identified parameters are newly discovered. Dynamic ecological models, temporal network reachability, robust optimization and optimal design likewise have established literatures. Candidate contribution: exact occurrence-conditioned BAM target equivalences, model-universe erosion, dormant current-state aliases, and a coherent transition-dependent example, integrated with target-specific evidence selection. Comprehensive closest-prior comparison before final novelty claims.

Primary: Journal of Biogeography, theoretical Research Article; current [author guidelines](https://onlinelibrary.wiley.com/journal/10.1111/%28ISSN%291365-2699/homepage/ForAuthors.html) explicitly welcome theoretical approaches, structured abstract <=300 words, main text normally <=6000 words and ~6 displays. Secondary: The American Naturalist Major Article if ecological conceptual generality becomes primary; [author instructions](https://www.journals.uchicago.edu/journals/an/instruct) allow new theory, usually <=7500 words and <=6 figures/tables. This is scope fit, not acceptance prediction. No journal submission authorized.

Next: assemble the integrated full manuscript and new six-figure plan from pinned frozen evidence, then audit references/claims and reconstruct a new anonymized bundle. No new analysis needed to decide this structure.
