# From observed distributions to necessary constraints and possible futures

**Running title:** Constraints and possible futures

## Abstract

**Aim:** To determine which ecological constraints are necessary to explain observed distributions and which future responses remain identifiable when their generating histories are uncertain.

**Location:** Finite theoretical landscapes.

**Taxon:** Virtual species governed by abiotic, biotic and movement constraints.

**Methods:** We formulated observation-conditioned biogeographic inference as a feasible set of ecological and analytical worlds. Its minimum-relaxation frontier quantifies the non-dominated combinations of geographic, environmental and barrier assumptions necessary for compatibility. Projection of compatible worlds identifies possible and robust responses, while retaining coherent origins, transitions and timing within each world. We evaluated this framework using exact constructions and previously frozen known-truth experiments.

**Results:** Three alternative explanations for one occurrence configuration required different minimum relaxations; their coordinatewise minima were jointly infeasible. Alternative origins and analytical representations changed these frontiers. Among 768 truth cases, complete presence–absence identified 25 present BAM states, 174 joint idealised constraint-release maps and 636 joint binary expansion responses. Unrestricted same-distribution decompositions eliminated every nontrivial single-release certificate. Some complete present states nonetheless concealed divergent responses to structured environmental change. Constructed networks with identical accessible areas differed in route redundancy, temporal feasibility and minimum intervention requirements. Exact evidence designs distinguished future targets without necessarily identifying all mechanism parameters.

**Main conclusions:** Distributions constrain explanations without uniquely recording their causes. Joint minimum requirements, world-consistent responses and target-specific evidence are distinct outputs of the same conditional inference framework. Their interpretation depends on declared origins, transitions, model alternatives and observation contracts.

**Keywords:** biogeography, connectivity, counterfactuals, dispersal, ecological constraints, identifiability, species distributions, uncertainty

## 1. Introduction

Species distributions are ecological outcomes and incomplete records of their formation. A suitable location need not be accessible, a reachable location need not be occupied, and an occupied location need not reveal the route by which organisms arrived. Distinguishing these quantities matters when predicting distributions under changing environmental conditions, evaluating barriers or identifying the measurements needed to discriminate competing explanations (Elith & Leathwick, 2009; Soberón & Nakamura, 2009).

The biotic–abiotic–movement (BAM) framework makes the forward structure explicit: abiotic conditions, biotic permissibility and movement accessibility jointly constrain realised ranges (Soberón & Peterson, 2005). Dynamic BAM models retain movement and interaction processes rather than interpreting present suitability alone as a distributional prediction (Soberón & Osorio-Olvera, 2023). However, reversing such a forward model is not generally possible without loss of information. Different ecological constraints can produce the same distribution, and the same environmental support can conceal distinct geographic arrangements and transition pathways.

We approach this problem through three related but distinct questions. What additional ecological assumptions are minimally necessary for a declared model to accommodate the observed distribution? Which possible histories and future responses remain compatible with those observations? Which further evidence would distinguish the remaining alternatives that matter for a particular ecological question? Answering the first question need not require choosing a single historical mechanism; answering the second need not require identifying all parameters; answering the third requires knowledge of which distinctions are still consequential.

Environmental Occupancy Geometry (EOG) links these questions by keeping environmental geometry, geographical transitions and observation compatibility distinct. Its inverse output is not a unique inferred route or an unqualified species-level dispersal estimate. Instead, we define the feasible region of joint ecological requirements and the target values associated with compatible worlds. An explicit minimum requirement frontier describes the boundary of that feasible region. Forecasts and interventions are evaluated within complete worlds, rather than by combining individually favourable assumptions that cannot hold together.

These questions build on several established lines of research. Critical dispersal scales and stepping-stone sensitivity are longstanding landscape-graph topics (Keitt et al., 1997), and functional habitat integrates environmental suitability with geographic and topological accessibility (Van Moorter et al., 2023). Statistical distribution models quantify covariate associations (Beale et al., 2014), and dispersal can be estimated from repeated occupancy under explicit process and detection assumptions (Hall et al., 2018). Circuit-based spatial occupancy models also estimate resistance-linked colonisation (Kervellec et al., 2024). Our exact conditional minimum requirements are not estimates of these parameters, nor do they supersede calibrated process models. Dynamic BAM theory already recognises the difficulty of disentangling movement from niche effects and the need to specify ancestral sources (Soberón & Osorio-Olvera, 2023).

There is an equally important mathematical precedent. The falsification frontier identifies the smallest assumption relaxations that avoid model falsification, and the falsification adaptive set projects the identified sets on that frontier (Masten & Poirier, 2021). Multiobjective bottleneck optimisation is also established (Gorski et al., 2012). MRR is an occurrence-conditioned, ecological specialisation of this family of ideas, not a new generic Pareto principle. For biogeographic inference, however, a minimally compatible explanation need not exhaust the possible future responses: larger compatible relaxations or alternative source hypotheses may change the conclusion. The minimal boundary and the full compatible-world family therefore answer different questions.

Equifinality, counterfactual partial identification and target-oriented prediction and experiment design are established (Beven & Freer, 2001; Atkinson & Cox, 1974; Yanco et al., 2020; Kalouptsidi et al., 2020; Simpson & Maclaren, 2024). We bring these ideas to a common biogeographic problem: joint requirements for observed ranges, the possible future responses of coherent ecological worlds, and the evidence needed to resolve consequential disagreement. Temporal paths and changing connectivity windows are likewise established (Kempe et al., 2002; Holme & Saramäki, 2012; Zeigler & Fagan, 2014). Our contribution is the specific conditional inference formulation, illustrated by exact constructions and controlled known-truth experiments, not a new general graph algorithm or an estimate of how frequently these effects occur in nature.

## 2. Materials and Methods

### 2.1. Environmental geometry and geographic reachability

Let $X$ be a finite geographical node registry with coordinates and an environmental feature vector $z(x)$ for each node. Environmental geometry describes a set of nodes through the distribution of their feature vectors. In the original EOG representation, environmental span is the 90th percentile of positive pairwise distances on a fixed shared reference; centroid dispersion, convex-hull extent and minimum-spanning-tree structure describe different properties. A separate geographic support graph represents geographical adjacency or transition opportunities. Feature-space proximity or an environmental minimum spanning tree is not a geographic dispersal route.

Each ecological world specifies local permissibility, a directed candidate transition network, source populations, and the permitted transitions and horizon. Reachability $R_w$ comprises states that can be attained from the declared source under those rules. Local viability alone does not establish reachability. Endpoint similarity does not establish the existence of a route whose intermediate environmental differences satisfy the declared tolerance. Conversely, intermediate stepping stones can make an otherwise inaccessible endpoint reachable without changing either endpoint's local conditions.

Observed occurrence is distinct from both permissibility and reachability. When a positive occurrence is interpreted as evidence of attainable presence, failure to reach that observation under the declared source and rule is a contradiction of that particular model. Structural reachability is not sufficient for realised occupancy, demographic persistence or historical use of a witness path.

### 2.2. Compatible worlds and target projections

Let $W$ contain the explicitly declared ecological, source, analytical and, when relevant, observation-process alternatives. Evidence $e$ defines a compatible family
$$S_W(e)=\{w\in W:w\models e\}.$$
With exact observations compatibility can be equality of observation signatures. With positive records $P$ interpreted under a fixed reachability contract, it requires $P\subseteq R_w$. The same world must support the entire positive set; testing each observation in a different world does not certify a compatible explanation. Population-level support of several nodes also does not imply that one individual visited all of them.

For a nonempty compatible family, possible reachability is $\bigcup_{w\in S}R_w$, robust reachability is $\bigcap_{w\in S}R_w$, unresolved reachability is their difference, and excluded nodes lie outside the possible set. These labels are conditional on the admitted worlds and evidence. An empty compatible family is a model-family falsification or a specification problem, not a vacuous robust conclusion. When an independently justified negative is unavailable, nondetection does not automatically exclude a node.

For any ecological target $Q$, the identified set is $\mathcal I_Q(e;W)=\{Q(w):w\in S_W(e)\}$. A nonempty singleton means exact identification within the family. If $W$ expands under unchanged evidence and target semantics, $\mathcal I_Q$ cannot shrink; additional valid evidence under unchanged worlds can shrink it. Thus possible reachability expands and robust reachability or exclusion can weaken when alternatives are added. If positive records themselves redefine eligible sources, these nested-family arguments cannot be applied without checking that the forward contract remains fixed.

### 2.3. Minimum required relaxation

For a fixed directed graph, source declaration and finite hop limit $H$, let an edge have a geographic requirement $g$, environmental requirement $b$ on a frozen feature scale and categorical barrier permission $c$. An edge is admitted only when it is not hard-unavailable and all three requirements are within their respective thresholds $\theta=(r,\delta,k)$. We retain distinct axes rather than add distances and barrier permissions with arbitrary weights.

For a nonnegative relaxation vector $u$ above a baseline $\theta_0$, and a hypothesis $h$ fixing origin and representation, define
$$\mathcal F_h(P)=\{u\geq 0:P\subseteq R_h(\theta_0+u;H)\}.$$
Under these monotone edge rules, $\mathcal F_h(P)$ is upward closed in the allowed threshold domain. The minimum required relaxation (MRR) is its coordinatewise minimal frontier,
$$\mathcal M_h(P)=\operatorname{ParetoMin}\mathcal F_h(P).$$
All edge changes occur at finitely many threshold breakpoints. On the fixed graph, complete enumeration of these breakpoints gives the exact frontier and a route witness for each admissible explanation. Hard-unavailable edges remain closed. Empty feasibility means no explanation within the declared graph, sources, horizon and allowed relaxations.

The frontier is a statement about necessary assumptions, not a historical route or a calibrated dispersal parameter. In particular, separately minimising each coordinate need not yield a feasible joint vector. Additional positive evidence under the same forward contract can contract the feasible region and change its frontier.

For a fixed family $\mathcal H$ of alternative source and analytical hypotheses, define
$$\mathcal M_{\exists}=\operatorname{ParetoMin}\left(\bigcup_{h\in\mathcal H}\mathcal F_h\right),\qquad
\mathcal M_{\forall}=\operatorname{ParetoMin}\left(\bigcap_{h\in\mathcal H}\mathcal F_h\right).$$
The first answers whether a vector works in at least one whole hypothesis; the second requires the same vector to accommodate every declared hypothesis, though routes can differ. The intersection is of feasible regions, not of their minimal points. These alternatives require commensurable axis definitions, and do not assign probabilities to sources.

Minimum assumptions are not a prior distribution or an assertion that the generating world lies on the frontier. Retain the hypothesis labels in the joint feasible family $\mathcal S_P=\{(h,u):u\in\mathcal F_h(P)\}$. Projecting a future target over all of $\mathcal S_P$ is distinct from projecting it only over the minimum-relaxation subset. The latter can omit feasible responses. For a fixed hypothesis on a finite monotone threshold lattice, a binary reachability target that is itself nondecreasing in the relaxation vector is true for every feasible vector exactly when it is true at every hypothesis-specific minimum. In contrast, failure at all minima need not imply failure at all feasible vectors. Neither conclusion automatically extends to arbitrary ecological response targets or to a pooled existential frontier that can discard hypotheses. Supporting Information S2.1 gives the exact argument and a constructed counterexample.

For alternative singleton sources $s$, let $h_s=\max_{x\in P}d(s,x)$, with $d$ the directed shortest hop distance and infinity if unreachable. At fixed thresholds, some-source compatibility holds for $H\geq\min_s h_s$ and all-source compatibility for $H\geq\max_s h_s$. Source ambiguity occurs exactly in the intervening interval. When a common baseline source core is strongly connected, the finite difference between the extrema is bounded by its directed diameter. Increasing $H$ expands each feasible set but need not reduce their difference monotonically.

A diagnostic allowance of up to $j$ unexplained positive targets defines a different, explicitly weakened evidence contract. For a fixed source set and environmental/barrier restrictions, for $0\leq j<|P|$, a single-step required geographic radius can be expressed as the $(|P|-j)$th order statistic of target-wise minimum eligible source distances (infinite if too few have finite distances). This is not a licence to declare the remaining observations erroneous. A lower radius obtained by expanding the candidate origins does not imply that any alternative origin actually founded the population.

### 2.4. BAM as an inverse projection and future transformations

For the deterministic BAM special case,
$$G_w=A_w\cap B_w\cap M_w,$$
where $A_w$ is abiotic support, $B_w$ biotic permissibility and $M_w$ accessibility. The complete current mechanism state $C(w)$ additionally contains the original first-arrival state $\tau_w$. Complete positive evidence retains worlds with $G_*\subseteq G_w$; complete perfect presence–absence instead retains $G_w=G_*$. Nested positive supports retain reversed nested families. Thus stronger ecological restriction, when it makes realised supports nested, may leave more permissive alternative explanations.

We used the frozen deterministic programme of 12 activation-qualified landscapes, six 7 by 3 and six 9 by 5 grids, with 64 worlds per system: two abiotic states, four biotic modes and eight movement configurations. Each world served as a truth, yielding 768 cases. Evidence stages were complete positives, perfect current presence–absence, occupied-node arrival timing, direct A, direct B, direct M and complete arrival state. An independent stochastic colonisation/persistence generator used six truth scenarios and 64 replicates each; temporal evidence excluded worlds whose earliest possible arrival was later than a positive observation. An eight-landscape generality panel retained two design stops and six eligible landscapes.

For the same deterministic truths, we evaluated the idealised release maps $B\cap M$, $A\cap M$ and $A\cap B$, with binary targets indicating expansion beyond current $G$. We distinguished present BAM state, exact three-release map signature and joint binary response. For these particular operators the latter targets are successive coarsenings of the present state.

Each original 64-world family was then embedded in a frozen lattice of 2,592 worlds, adding niche-breadth levels, associate-range variants, movement radii and horizons. A third logical family consisted of all binary decompositions reproducing the observed $G$. The latter is an unrestricted closure, not an ecologically plausible parameter distribution.

Structured transformations recomputed A after a synthetic temperature change of +0.08 and moisture change of −0.04; recomputed B after partner-range erosion and antagonist-range dilation by one four-neighbour shell; or recomputed M after forcing barrier permeability. Binary targets were respectively net range loss, strict subset loss and gain of at least one new node. Unlike simple axis release, these transforms can activate latent parameters. A future target is a function of the complete current state only if it is constant within each relevant current-state equivalence class. Parameter identity guarantees deterministic future targets; current-state identity need not.

### 2.5. Coherent origins, paths and time

World-specific reachability is calculated before aggregating outputs. Pooling edges can manufacture a route supported in no world. Even when every world admits some complete path, it does not follow that one path is shared by every world. A universally necessary geographic waypoint need not have one universally necessary time of passage. These distinctions are essential when topology or movement history is the target.

The temporal extension uses a directed time-indexed graph with explicit transitions and waiting rules. A single trajectory conditioned on ordered observations must have a consistent sequence of locations and timestamps, not independently compatible adjacent pairs. Geographic step, environmental difference, barrier permission, time gap and speed constraints may each supply an axis of a joint path-demand frontier. Hop counts and conditional displacement-over-time requirements are not measured movement speeds.

For a fixed nonempty finite set $\mathcal D$ of coherent temporal path-demand vectors $d$ and positive layer durations $w_i$, the smallest constant movement capacity is
$$v_*(w)=\min_{d\in\mathcal D}\max_i d_i/w_i.$$
If $T=\sum_iw_i$ and $D=\min_d\sum_i d_i>0$, then $v_*T/D\geq1$. This scheduling premium distinguishes the total shortest distance from the ability to complete its individual segments within their windows.

For a declared family of time allocations $\mathcal W$, possible capacity is $\min_{w\in\mathcal W}v_*(w)$, schedule-specific robust capacity is $\max_{w\in\mathcal W}v_*(w)$ and fixed-path robust capacity is $\min_d\max_{w\in\mathcal W}\max_i d_i/w_i$. Their ordering follows from the minimax inequality. The middle value allows full knowledge of each schedule; it is not an online animal policy. This is the ecological interpretation of the established distinction between fixed and adjustable robust decisions (Ben-Tal et al., 2004). For box-constrained schedules with fixed total duration, the fixed-path feasibility regions are convex, but their union need not be, so a vertex-only uncertainty audit can fail.

### 2.6. Loss, restoration and common intervention requirements

A physical intervention is not the same operation as relaxing an inferential threshold. For a fixed temporal graph and a declared action library of persistent sites, let $F(K)$ indicate target reachability after removing all time copies of sites in $K$. If deletion only removes states and edges, $F$ decreases with set inclusion of $K$. The same monotonicity holds for the predicates of possible and all-world reachability under a common deletion.

For a declared damaged set $L$, define the minimal destructive sets $\mathcal C=\min_{\subseteq}\{K\subseteq L:\neg F(K)\}$ and minimal repair sets $\mathcal A=\min_{\subseteq}\{R\subseteq L:F(L\setminus R)\}$. Repair is restricted to the original graph edges. A repair succeeds precisely when it intersects every minimal destructive set. Hence the two families are mutual minimal hitting-set duals; they need not have equal minimum cardinalities. An empty cut family permits no-action repair; an empty set as a cut marks intact infeasibility. This conditional graph restoration is not ecological regeneration.

The cut that destroys at least one world's reachability differs from the cut that eliminates all possible reachability. A robust repair must use the same selected sites across worlds, although subsequent routes may differ. For positive additive site costs the minimum cost for possible restoration cannot exceed the minimum cost for all-world restoration when both are feasible. The reference implementations enumerate minimal families or use exact bounds for a minimum-cost decision. Output explosion can make full frontier enumeration impracticable without invalidating the finite estimand. Robust optimisation has previously been applied to conservation planning (Haider et al., 2018); here the action targets are explicitly conditioned on the occurrence-compatible worlds, rather than presented as a new generic optimisation technique.

### 2.7. Evidence design and evaluation

A future response is a target projection of the compatible world family, not necessarily a function of the present map. A truth-relative exact measurement set resolves a target if its observations distinguish the truth from every surviving alternative with a different target. A nonadaptive set required to work for every possible exact outcome must distinguish every target-discordant pair. The corresponding finite covering problems and adaptive policy depths are evaluated relative to a specified measurement library; truth-relative minima do not automatically constitute prospective survey designs.

We retain observation-process uncertainty as a distinct world axis. A finite sequence of observations with positive likelihood under both hypotheses cannot exactly exclude either solely by its support. Repeated measurements can nevertheless reduce statistical error under a justified stochastic model. Exact exclusion, posterior preference and bounded classification risk are different claims. Evidence used for forecasting must be available at the stated cutoff; retrospective smoothing is a different target.

All quantitative results below were already frozen within their original protocols. The integrated article is a post-result synthesis; it is not a new preregistered joint experiment. The 768 BAM truth cases are reused across several targets. Other known-truth panels have their own denominators and are not pooled with them. Constructive witnesses establish possibility or impossibility of an inference; numerical oracle checks verify computation, not ecological prevalence. The supporting theory atlas retains the principal variants, negative controls and unresolved source boundaries.

## 3. Results

### 3.1. Necessary assumptions form a joint frontier

In the original fixed-source MRR construction, the baseline geographic step was 10 km, environmental tolerance one feature unit and barrier permission zero. Three routes to the same positive endpoint required respectively $(0,1,0)$, $(20,0,0)$ and $(0,0,1)$ in extra geographic, environmental and barrier assumptions (Figure 2). All three vectors were non-dominated; the joint zero vector failed despite each axis having a minimum of zero. Adding another positive with a 15 km direct requirement, on the same candidate graph, changed the frontier to $(20,0,0)$, $(5,1,0)$ and $(5,0,1)$. The finite enumerations reproduced the expected 7/8 compatible worlds in the first case and contraction from 10 to 7 of 12 in the second.

Endpoint equality can conceal these requirements. In the canonical pathwise example the source and endpoint had identical environments, yet the only route crossed an environmental gap of ten units. An endpoint-only comparison admitted a connection that the pathwise rule excluded.

With a second possible origin and a hard-mask versus soft-crossing representation, the some-hypothesis frontier in the constructed example was $(15,0,0)$, $(0,1,0)$ and $(0,0,1)$; the every-hypothesis frontier was $(20,0,0)$ and $(15,1,0)$. Thus the same observations did not establish one particular relaxation or true founding population. In the independently generated source-horizon panel, the diameter bound and integrated ambiguity identity held for all 192 graph panels and 2,172 threshold worlds; 120/192 panels had an interior horizon at which the ambiguity gap increased. The predicted larger mean gap for cycles than stars was refuted (0.29492 versus 0.33398 hops). A bound is not a ranking of realised ambiguity.

Across 384 earlier analyst-representation landscapes, a mean fraction of 0.366 of locally permissive non-source targets changed reachability status across three environmental transition rules. The environmental-autocorrelation association reversed sign between rules; the barrier-density contrast retained its direction in this generator. The result argues for declaring analytical alternatives rather than attributing all graph uncertainty to biological mechanisms.

### 3.2. Different questions require different information

The same 768 deterministic truths yielded no uniquely identified present BAM state with complete positive evidence and 25 with perfect presence–absence. Arrival timing increased the count to 159, direct A to 275, direct B to 565 and direct M to 768. The hypothesised universal final movement bottleneck was refuted. All 304 strict positive-support inclusion comparisons satisfied the exact ordering. Timing contracted the compatible family in 256/384 stochastic runs without uniquely identifying the truth; universal positive witnesses and strict gains from unordered accumulated history were not supported.

With perfect present G in the original family, 174/768 truths identified all three exact idealised release maps and 636/768 identified all three binary expansion responses, compared with 25/768 present states (Figure 3). Of the 743 unresolved present states, 149 agreed on all exact maps, 462 disagreed on at least one map while agreeing on all binary responses, and 132 retained at least one binary disagreement. These are matched identification targets, not independent predictions or accuracy estimates.

The three separate binary release counts (A, B, M) declined from 652, 705 and 732 in the original family to 646, 693 and 691 under structured expansion. Unrestricted same-G decomposition retained only 34 full-domain cases for each release. Indeed, for any proper G the decompositions $(G,G,G)$ and $(G,X,X)$ reproduce the same present range yet give opposite A-release expansion decisions; permuting the components proves the corresponding statements for B and M. The unrestricted logical counterexamples and the relatively high retention under the limited ecological expansion are compatible. The preregistered directional margin-asymmetry hypothesis was refuted.

For structured climate, biotic and restoration changes, the original binary identification counts were 646, 603 and 744; expanded counts were 636, 498 and 700. No expanded parameter-world identity was recovered from G and only eight complete present states were identified. In a 29-node current distribution, all 36 compatible expanded parameter worlds shared one complete present BAM state but split into two climate future maps and both net-loss decisions. A dormant niche parameter therefore defeated the inference from exact current state to future response.

### 3.3. The current range does not retain its transitions or resilience

In the environmental geometry readout, distinct generating BAM worlds with identical G necessarily share all G-only geometry statistics when the environmental reference is fixed. This does not imply equality of physiological tolerance, route structure or future geometry.

In the directed source experiment, full positive coverage identified the true source in 0/272 undirected worlds, 53/272 directed static worlds and 71/272 directed temporal worlds. Temporal evidence contracted 70/272 directed-static survivor sets but did not increase robust-impossibility recovery at full coverage. Identity information and geographical envelope information therefore differed in that generator.

In the source-placement experiment on 384 directed landscapes, two dispersed sources increased mean accessible coverage relative to two clustered sources (0.4454 versus 0.4042), while clustering increased worst-source-loss retained reachability (0.6933 versus 0.2641). Both contrasts occurred jointly in 280/384 panels. More initial coverage did not imply greater structural insurance. The subsequent source-history comparison found identical equilibrium occupancy in all 768 constructed designs but different provenance in 507 and transient occupancy in 552. Combining temporal and provenance evidence identified 687 histories, compared with 579 from temporal occupancy and 272 from provenance alone. History-sensitive current-state readouts depended on the specified arrival-age transformation; these were not measurements of demographic memory.

Identical static A/B/M/G and marginal-score maps were also constructed on different transition graphs. At 14 active nodes, chains retained a mean 0.538 of remaining-node reachability after one non-source removal, compared with 1.000 for stars. In the later temporal knockout panel, pooling alternative worlds manufactured false support for 73/320 target pairs; restricting to their common edges missed 43/50 robust pairs. These are graph-representation outcomes, not realised ecological losses.

Under fixed ordered observations, pairwise timestamp compatibility could conceal a globally infeasible schedule; the temporal Pareto panel also contained 96/480 worlds with separately accessible checkpoint and endpoint but no coherent checkpoint path. For the two-window capacity example, paths demanded distances $(1,3)$ and $(3,1)$ with total time four and each duration in [1,3]. Both extreme allocations worked at capacity one; the midpoint required 1.5, and a fixed path valid for every allocation required three. This separates total distance, time allocation and route flexibility (Figure 5).

In the persistent-deletion panel, 72/256 initially possible target pairs required more than one removable site to eliminate all support, and 32 had no allowed all-support cut. Of 15 initially robust target pairs, eight required multiple sites to eliminate possibility even though individual worlds had singleton cuts. In a separate repair panel, all-world minimum restoration required more sites than minimum destruction in 18/20 repair-eligible pairs; 460/480 pairs were intact-infeasible for all-world reachability. Thus the eligible denominator is small and nonrandom. In the structured minimum-cost example the possible cost was two and the all-world cost fourteen. Both are hypothetical graph-action costs.

### 3.4. Geometry and evidence must be tied to the target

Across 129 same-G fibers from the deterministic panel, A, B and M release maps were identified in 110, 96 and 95 fibers, while directions of environmental span change were identified in 119, 124 and 121. A geometry direction can be identified despite exact-map ambiguity; five M-release fibers nevertheless allowed both increases and decreases in span. In one such fiber every candidate increased convex-hull area, but the span change ranged from −0.20417 to +0.51946 shared-reference units. Range extent and point-cloud dispersion cannot be used interchangeably.

For the expanded structured-change family, 132 climate, 270 biotic and 68 restoration binary responses remained unresolved given G. Complete present-state evidence could resolve 122, 270 and 58 respectively. All present-state measurements together were insufficient for the remaining ten climate and ten restoration truth cases. Exact parameter assays resolved the climate target with at most one channel and the other two with at most two, compared with a median of five and maximum of seven for complete parameter recovery. These are ideal channel counts, not comparative field costs (Figure 6).

In the joint ecological–observation experiment, 51/387 unique-fiber-by-target comparisons required strictly more evidence when both world axes expanded than under either expansion alone; nine newly required calibration in every minimum design. In a separate full-support stochastic-assay model, finite repeat sequences never provided support-disjoint exact separation in 67 target-unresolved fibers, although repetition achieved the specified pairwise risk bound. The hypothesis that quality calibration reduced minimum total repeat burden was refuted. Likewise, more potentially observable source tags did not guarantee future-target information under the strictly as-of-time history experiment. Evidence sufficiency must be evaluated relative to the target, observation channel and information available at the intended decision time.

## 4. Discussion

### 4.1. Minimum requirements, not unique historical explanations

The MRR frontier makes the inverse problem operational. An observed range can rule out a combination of assumptions while remaining consistent with several non-dominated repairs to the model. These alternatives can involve larger geographical steps, greater environmental tolerance or a different barrier permission. A scalar composite distance would conceal the difference, and independently optimal components may form an impossible explanation. The frontier reveals exactly which extra assumptions are necessary jointly within the declared graph. It does not establish which assumption is biologically true. This parallels the minimal-nonfalsification principle of Masten & Poirier (2021). Crucially, our full-family target projections do not assume that the true relaxation is minimal. For example, a target requiring both a larger geographic step and greater environmental tolerance can remain unreachable at each of two alternative one-axis minimum requirements, yet become reachable under their joint, larger relaxation. Reporting only the minimum frontier would then overstate exclusion. Conversely, a reachability guarantee at every hypothesis-specific minimum is preserved under additional monotone relaxation in those same hypotheses. These are different inferential claims, and the latter requires that the target itself be monotone.

This interpretation also changes the meaning of origin uncertainty. A required geographic threshold conditioned on a particular source is not a universal minimum for the species. Alternative origins and intermediate habitats can alter that requirement. Independent information about sources or barrier semantics can make the inverse boundary tighter, while adding arbitrary hypothetical sources can trivially weaken it. The appropriate inference is therefore conditional, rather than an estimate of unobserved dispersal reconstructed solely from endpoint presences.

### 4.2. A present distribution compresses ecological information

The BAM intersection discards the identities of exclusions, environmental point-cloud summaries discard some spatial relationships, and accessible-node sets discard transition histories. Each is a useful representation for some targets and inadequate for others. A coarser environmental geometry or binary response may be known even when the full map is not, while an intervention acting on latent parameters or particular connections can require information absent from a perfectly observed map.

The contrast between 25 identified present BAM states and 636 joint binary responses must consequently be read alongside the unrestricted closure and dormant-parameter counterexamples. Apparent agreement depends on the alternatives admitted. Logical closure exposes an information limit; independently justified ecological restrictions can permit much stronger conclusions. This distinction complements rather than replaces generative distribution theory, probabilistic uncertainty analysis and dynamic BAM modelling (Soberón & Osorio-Olvera, 2023; Simpson & Maclaren, 2024).

### 4.3. Space, time and intervention are not interchangeable

The transition examples explain why connectivity must be conditioned on whole worlds. A pooled graph can connect paths from incompatible hypotheses, whereas a common-edge graph can erase alternative complete paths that support the same target in every world. Time indexing adds another consistency condition. Even with fixed total duration and identical total path demand, the minimum feasible movement capacity depends on its allocation among segments.

Intervention targets expose these distinctions particularly clearly. Expanded geographical coverage, redundancy against source loss, robustness across alternative worlds and the cost of restoring access answer different questions. A minimal destructive set and a minimal restoration set are linked by a finite duality when the action exactly reverses deletion, but their sizes need not agree. This conditional theory can guide which bottlenecks, temporal windows or source relationships warrant independent measurement. It does not estimate conservation success or assume that habitat restoration is the physical inverse of habitat degradation.

### 4.4. Target-specific evidence and limits

An informative survey need not identify every uncertainty. If competing worlds agree on the response, additional evidence may add mechanism knowledge without changing that response. If complete present-state evidence cannot distinguish competing futures, a perturbation, direct parameter assay or independent transition measurement may be required. If measurement error has full support, statistical risk and logical exclusion must be reported separately.

Our results are exact or conditional on finite declared inputs. They are not natural frequencies, calibrated movement limits, posterior probabilities or empirical conservation effects. Several panels reuse worlds, and failed design or acquisition gates remain part of the evidence record. The temporal examples do not demonstrate animal foresight; field use requires defensible availability, source, detection, movement and action contracts. No claim of generic new graph, Pareto or optimisation mathematics is made. A targeted closest-prior audit positions the framework as a biogeographic specialisation rather than a claim of mathematical priority; it does not establish the absence of other related work. The integrated anonymous reproduction archive and author approvals are still required before submission.

The central contribution is to treat the feasible set of distribution-forming explanations as the common object linking minimum necessary constraints, conditional future responses and the information required to resolve them. Biogeographic inference can then report what is necessary, what is only possible, what is excluded by the declared alternatives, and why further evidence matters.

## Data availability

The integrated paper uses existing frozen simulation protocols, mathematical constructions, results and code. A supporting result atlas has been drafted. The V2 figure sources and new anonymised review archive must be assembled and verified before submission. No new species observations were collected or scored for this draft.

## References

Atkinson, A.C. & Cox, D.R. (1974). Planning experiments for discriminating between models. *Journal of the Royal Statistical Society: Series B*, 36, 321–334. https://doi.org/10.1111/j.2517-6161.1974.tb01010.x

Beale, C.M., Brewer, M.J. & Lennon, J.J. (2014). A new statistical framework for the quantification of covariate associations with species distributions. *Methods in Ecology and Evolution*, 5, 421–432. https://doi.org/10.1111/2041-210X.12174

Ben-Tal, A., Goryashko, A., Guslitzer, E. & Nemirovski, A. (2004). Adjustable robust solutions of uncertain linear programs. *Mathematical Programming*, 99, 351–376. https://doi.org/10.1007/s10107-003-0454-y

Beven, K. & Freer, J. (2001). Equifinality, data assimilation, and uncertainty estimation in mechanistic modelling of complex environmental systems using the GLUE methodology. *Journal of Hydrology*, 249, 11–29. https://doi.org/10.1016/S0022-1694(01)00421-8

Elith, J. & Leathwick, J.R. (2009). Species distribution models: ecological explanation and prediction across space and time. *Annual Review of Ecology, Evolution, and Systematics*, 40, 677–697. https://doi.org/10.1146/annurev.ecolsys.110308.120159

Gorski, J., Klamroth, K. & Ruzika, S. (2012). Generalized multiple objective bottleneck problems. *Operations Research Letters*, 40, 276–281. https://doi.org/10.1016/j.orl.2012.03.007

Haider, Z., Charkhgard, H. & Kwon, C. (2018). A robust optimization approach for solving problems in conservation planning. *Ecological Modelling*, 368, 288–297. https://doi.org/10.1016/j.ecolmodel.2017.12.006

Hall, L.A., Van Schmidt, N.D. & Beissinger, S.R. (2018). Validating dispersal distances inferred from autoregressive occupancy models with genetic parentage assignments. *Journal of Animal Ecology*, 87, 691–702. https://doi.org/10.1111/1365-2656.12811

Holme, P. & Saramäki, J. (2012). Temporal networks. *Physics Reports*, 519, 97–125. https://doi.org/10.1016/j.physrep.2012.03.001

Kalouptsidi, M., Kitamura, Y., Lima, L. & Souza-Rodrigues, E.A. (2020). Partial identification and inference for dynamic models and counterfactuals. *NBER Working Paper*, 26761. https://doi.org/10.3386/w26761

Keitt, T.H., Urban, D.L. & Milne, B.T. (1997). Detecting critical scales in fragmented landscapes. *Conservation Ecology*, 1(1), 4. https://ecologyandsociety.org/vol1/iss1/art4/

Kempe, D., Kleinberg, J. & Kumar, A. (2002). Connectivity and inference problems for temporal networks. *Journal of Computer and System Sciences*, 64, 820–842. https://doi.org/10.1006/jcss.2002.1829

Kervellec, M., Couturier, T., Bauduin, S., Chenesseau, D., Defos du Rau, P., Drouet-Hoguet, N., Duchamp, C., Steinmetz, J., Vandel, J.-M. & Gimenez, O. (2024). Bringing circuit theory into spatial occupancy models to assess landscape connectivity. *Methods in Ecology and Evolution*, 15, 2141–2152. https://doi.org/10.1111/2041-210X.14418

Masten, M.A. & Poirier, A. (2021). Salvaging falsified instrumental variable models. *Econometrica*, 89, 1449–1469. https://doi.org/10.3982/ECTA17969

Simpson, M.J. & Maclaren, O.J. (2024). Making predictions using poorly identified mathematical models. *Bulletin of Mathematical Biology*, 86, 80. https://doi.org/10.1007/s11538-024-01294-0

Soberón, J. & Nakamura, M. (2009). Niches and distributional areas: concepts, methods, and assumptions. *Proceedings of the National Academy of Sciences*, 106, 19644–19650. https://doi.org/10.1073/pnas.0901637106

Soberón, J. & Osorio-Olvera, L. (2023). A dynamic theory of the area of distribution. *Journal of Biogeography*, 50, 1037–1048. https://doi.org/10.1111/jbi.14587

Soberón, J. & Peterson, A.T. (2005). Interpretation of models of fundamental ecological niches and species' distributional areas. *Biodiversity Informatics*, 2. https://doi.org/10.17161/bi.v2i0.4

Van Moorter, B., Kivimäki, I., Panzacchi, M., Saura, S., Niebuhr, B.B., Strand, O. & Saerens, M. (2023). Habitat functionality: integrating environmental and geographic space in niche modeling for conservation planning. *Ecology*, 104, e4105. https://doi.org/10.1002/ecy.4105

Yanco, S.W., McDevitt, A., Trueman, C.N., Hartley, L. & Wunder, M.B. (2020). A modern method of multiple working hypotheses to improve inference in ecology. *Royal Society Open Science*, 7, 200231. https://doi.org/10.1098/rsos.200231

Zeigler, S.L. & Fagan, W.F. (2014). Transient windows for connectivity in a changing world. *Movement Ecology*, 2, 1. https://doi.org/10.1186/2051-3933-2-1

## Figure legends (V2)

**Figure 1.** Environmental Occupancy Geometry as an observation-conditioned inference framework. (a) Schematic feature-space comparison and geographical transition graph. Equal or similar endpoint environments do not remove an intermediate path constraint. Environmental coordinates and graph lengths are schematic. (b) Compatible worlds support joint minimum requirements and target projections under the same declared forward contract.

**Figure 2.** Minimum required relaxation (MRR) for observed positives. (a) Non-dominated increment vectors in geographic step (km), environmental tolerance (feature units) and categorical barrier permission. In the additional-positive comparison the augmented candidate graph is held fixed, and compatibility contracts from 10 to seven of 12 worlds. Some- and every-hypothesis frontiers combine feasible regions across alternative singleton sources and analytical graphs before Pareto filtering. The baseline coordinatewise minimum is not jointly feasible. (b) Schematic source ambiguity between the minimum and maximum source-conditioned positive-target hop requirements, assuming finite extrema. The 192-panel source-horizon experiment contains 2,172 threshold worlds; 120 panels exhibit an interior increase in ambiguity. The prespecified cycle-versus-star mean ranking is refuted. Hops are not elapsed time.

**Figure 3.** Current mechanism and idealised future-response identification. (a) Joint counts for the same 768 generating truths under complete current presence–absence in the original families. Exact and binary targets concern all three idealised single-component releases. (b) Decomposition of the 743 present-state-unresolved truth cases. (c) Binary single-release target identification under the original 64-world family, 2,592-world structured expansion and unrestricted same-G binary decomposition closure. Only the 34 full-domain cases remain identified under the latter. The same truth cases are reused; identification is not forecast accuracy.

**Figure 4.** Information discarded by a current distribution. (a) Exact map and environmental q90 span-direction identification for three idealised releases across 129 unique same-G fibres. Five M-release fibres admit opposite span signs. (b) Mean reachable coverage and worst-source-loss retained reachability for clustered versus dispersed two-source layouts across 384 frozen directed landscapes. These are structural reachability fractions, not demographic persistence. (c) A frozen counterexample: 36 compatible parameter worlds share one complete present BAM state and one 29-node observed distribution but disagree on net range loss after a synthetic climate change. Separate panel estimands and denominators must not be pooled.

**Figure 5.** World coherence, temporal availability and intervention requirements. (a) Constructed split-world paths: the target is reachable in each world, but no complete route is shared. If the two intermediates are unavailable, restoring both is required for all-world reachability in this witness. Removing either from the intact graphs destroys robustness but leaves possibility. (b) Coherent path demands (1,3) and (3,1), total duration four, both durations in [1,3]. Dashed curves show fixed-path capacities and the solid curve their lower envelope. The worst schedule-specific capacity is 1.5 at the midpoint. Full schedule knowledge is assumed. (c) Separate cut, repair and minimum-cost panels. Of 256 initially possible targets, 72 require at least two sites to eliminate all support and 32 have no permitted all-support cut. In the repair panel, 18 of 20 all-world repair-eligible targets require more sites than the minimum destructive cut, and 460 of 480 are intact-infeasible. The 96-site gateway witness has minimum possible and all-world costs of two and fourteen. These are not actual recovery, animal foresight or monetary costs.

**Figure 6.** Target-specific evidence and observation-process limits. (a) State-only resolvable and state-only insufficient binary truth cases among unresolved structured future targets in the expanded family. (b) Maximum exact parameter-assay burden for each binary target and median burden for complete parameter identity, distinct summaries of ideal unit-channel costs. (c) Under a separate full-support stochastic assay model, none of 67 unresolved fibres admits support-disjoint exact separation at finite repeat depth, whereas all 67 cross the declared equal-prior worst-pair Bhattacharyya upper bound of 0.05. The quality-calibration cost-saving prediction is refuted. The time-cutoff table is a post-result diagnostic at synthetic t=2 → t=5 among 126 uncertain cases; opportunity means potential availability under the original model, not an actual measurement. More opportunities do not necessarily provide more target information.
