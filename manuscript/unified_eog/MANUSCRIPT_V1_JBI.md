# From present distributions to possible futures: the limits of biogeographic inference

**Running title:** From distributions to futures

## Abstract

**Aim:** To establish when present distributions identify future range responses despite uncertainty about their generating mechanisms, and which additional evidence can resolve consequential ambiguity.

**Location:** Synthetic finite landscapes.

**Taxon:** Virtual species governed by abiotic, biotic and movement constraints.

**Methods:** We formulated the inverse biotic–abiotic–movement (BAM) problem as a family of ecological worlds compatible with observations, and distinguished identification of present mechanism states, future maps and binary responses. We examined nested candidate families, idealised constraint releases, specified changes in climate, biotic interactions and barriers, and constructive movement-network examples. Exact evidence designs quantified which measurements separated target-disagreeing worlds.

**Results:** Across 768 known-truth cases in 12 systems, complete presence–absence maps uniquely identified 25 present BAM states, but identified all three constraint-release maps in 174 cases and their binary expansion responses in 636. Enlarging each candidate family from 64 to 2,592 worlds preserved most release-response certificates, whereas unrestricted same-distribution BAM decompositions eliminated all nontrivial single-release certificates. Under structured climate shifts and barrier restoration, complete present BAM states remained insufficient for binary responses in ten truth cases each. A time-dependent path example showed that favourable extreme time allocations need not imply feasibility at intermediate allocations. Target-specific parameter evidence required fewer assays than complete parameter recovery in the declared structured-change experiments.

**Main conclusions:** Present-state and future-response knowledge are not interchangeable. Biogeographic inference should distinguish ecological questions that observations already resolve from those that require information about latent parameters, transitions or observation processes. Evaluating target agreement across explicit alternative worlds provides a conditional basis for that distinction.

**Keywords:** biogeography, counterfactuals, dispersal, environmental change, identifiability, movement, species distributions, uncertainty

## 1. Introduction

A species distribution is simultaneously an ecological outcome and a record of processes that have acted over space and time. Predicting where species will occur under altered climate, interactions or connectivity requires more than reproducing the present map. The processes that are consistent with that map may respond differently to change. Conversely, differences among plausible processes need not affect every future ecological question. Thus, the uncertainty that matters for predicting a range loss, a gain or access to a particular site is not necessarily the uncertainty that matters for explaining the present range.

The distinction is particularly transparent in the biotic–abiotic–movement (BAM) framework, which separates ecological suitability from biotic permissibility and accessibility (Soberón & Peterson, 2005; Soberón & Nakamura, 2009). Its forward logic combines these components to delimit a realised distribution. Dynamic formulations explicitly represent movement, niche tolerances and interactions, and recognise that their effects can be difficult to disentangle (Soberón & Osorio-Olvera, 2023). Distribution modelling can therefore be useful without providing a unique reconstruction of the processes responsible for a range (Elith & Leathwick, 2009). Quantifying associations of environmental and biotic covariates with distributions is a related, but different, goal (Beale et al., 2014).

The inverse BAM question is what can be recovered from a distribution when the ecological components are not known. An intersection does not record which component excluded each unoccupied location. Nor does a final accessibility set record the transition paths by which the set was reached. Even a perfectly observed present state may omit latent differences in the mechanisms that become consequential under a changed environment. These are distinguishable failures of information, rather than a single problem of insufficient sample size.

Non-identifiability, equifinality and prediction under structural uncertainty are already recognised in ecology and mathematical modelling (Beven & Freer, 2001; Yanco et al., 2020; Simpson & Maclaren, 2024). Similarly, partial identification of counterfactual targets and design of discriminating experiments are established inferential ideas (Atkinson & Cox, 1974; Kalouptsidi et al., 2020). We do not propose that uncertain mechanisms can agree on predictions as a new general principle. Rather, we investigate how the specific information-reducing maps of biogeography determine which future ecological outcomes are invariant, which remain unresolved and what kind of evidence could discriminate them.

We integrate four questions. First, how does present occurrence information constrain a finite family of BAM mechanisms? Second, when does remaining mechanism ambiguity change a future ecological response, and how does this depend on the admitted alternative worlds? Third, can present ecological states omit movement relationships and temporal constraints that are necessary for predicting responses? Fourth, how can additional measurements be chosen for the future target rather than for indiscriminate recovery of all mechanism parameters?

To address these questions, we combine exact finite-set arguments with a sequence of known-truth computational experiments. The main deterministic experiments intentionally reuse the same landscapes and generating truth cases so that changes in identifiability can be compared while holding the present-distribution problem fixed. An independent stochastic generator challenges the occurrence-evidence results. Additional constructive network examples isolate transition and timing information. These are theoretical experiments, not estimates of the prevalence of non-identifiability across real taxa.

## 2. Materials and Methods

### 2.1. Evidence, ecological worlds and targets

Let $W$ be a declared family of ecological worlds, including model parameters, movement relationships and, when relevant, observation rules. Denote evidence by $e$, and write $w\models e$ if world $w$ is compatible with that evidence under the specified observation contract. Define the survivor family

$$S_W(e)=\{w\in W:w\models e\}.$$

For an exact observation map $E$, compatibility means $E(w)=e$. Other observation contracts need not be equality relations. For example, positive records only require that observed locations are possible under the world; they do not imply that all other locations are absent.

Let $C(w)$ describe the present ecological state, $F_a(w)$ the counterfactual future state under a specified transformation $a$, and $T_a(w)=q_a(F_a(w))$ the ecological quantity of interest. The map $q_a$ can retain the entire future distribution or reduce it to a question such as whether range size decreases. We define the identified set for that quantity by

$$\mathcal I_{T_a}(e;W)=\{T_a(w):w\in S_W(e)\}.$$

An identified target is a singleton image of a nonempty survivor family. Multiple target values imply unresolved alternatives. An empty survivor family signals incompatibility with the declared models and evidence, not identification of a true mechanism. Identification here is exact and conditional, not a statement about posterior probability or forecast accuracy.

When $T_2=h(T_1)$ for some fixed function $h$, identification of $T_1$ implies identification of $T_2$. This implication does not run in reverse. In particular, identifying the current state $C$ guarantees a future target only if that target is constant over every relevant current-state equivalence class. For a given survivor family, a future target may be identified even though $C$ varies; it may also vary among worlds with the same $C$. These cases motivate separate assessments of present and future information (Figure 1).

### 2.2. The inverse BAM problem

On a finite set of geographical nodes $X$, each world has abiotic support $A_w$, biotic permissibility $B_w$ and accessible area $M_w$, all subsets of $X$. Its realised support in the deterministic model is

$$G_w=A_w\cap B_w\cap M_w.$$

The complete current BAM state additionally records the first-arrival structure $\tau_w$, as defined in the original movement simulation. It is the state $C(w)=(A_w,B_w,M_w,\tau_w)$, rather than the model's parameter label, that we call the current mechanism state.

For observed positives $P$, the compatible family is $\{w:P\subseteq G_w\}$. If all true positives are known but absence information is unavailable, this becomes $S_W^+(G_*)=\{w:G_*\subseteq G_w\}$. A false world with a more permissive support than the truth therefore cannot be eliminated by further valid positive records from that truth. With complete perfect presence–absence information, the compatible family is instead $S_W^=(G_*)=\{w:G_w=G_*\}$. Even this stronger evidence does not in general determine the three components.

For the same $W$ and positive-evidence contract, $P_1\subseteq P_2$ implies $S_W^+(P_2)\subseteq S_W^+(P_1)$. The conclusion follows directly from set inclusion. Its ecological relevance is conditional: a stronger restriction that produces a nested, smaller realised support can leave at least as many permissive explanations compatible with positive-only data. It does not follow that all changes in ecological restriction produce nested supports.

### 2.3. Known-truth experiments

We used the previously frozen deterministic programme of 12 landscapes, comprising six 7 by 3 and six 9 by 5 node grids, with environmental gradients and closed or gapped barriers. Each admitted family $W_0$ contained 64 parameter worlds: two focal abiotic states, four biotic interaction modes and eight movement states. Biotic modes included no restriction, an obligate partner, antagonist exclusion and both constraints. Movement states combined two dispersal radii, two barrier-permeability conditions and two horizons. Each world was used as a generating truth, yielding 768 truth cases.

The response-free activation gates required nondegenerate associate distributions and examples of separable A, B and M effects, exact-distribution equivalence and positive-superset alternatives. All 12 passed. The design thus deliberately admits ecological mechanisms that can be expressed separately as well as ambiguities between them; it is not a probability sample of natural landscapes.

The original evidence ladder compared complete positive support, complete perfect presence–absence, exact arrival times on occupied nodes, and progressively direct observations of A, B, M and the complete first-arrival state. For each evidence stage, we tested whether the current BAM state was a singleton target, regardless of parameter aliases.

An independently implemented stochastic colonisation and persistence generator challenged the deterministic conclusions in a 12 by 8 landscape. Six truth scenarios and 64 replicates per scenario yielded 384 runs. The compatible worlds specified structural possibility; stochastic non-occurrence was not evidence of structural absence. Temporal compatibility required the earliest structurally possible arrival not to exceed observed first-occurrence time. An additional eight-landscape challenge retained two preregistered design stops instead of replacing them after inspection; six eligible landscapes contributed 1,152 runs. The stochastic challenges and deterministic truth cases answer different questions and were not combined into a pooled identification rate.

### 2.4. Idealised constraint releases and target resolution

With complete current $G$, we first used the original 64-world families to compare three idealised interventions. Releasing A gives $F_A(w)=B_w\cap M_w$; releasing B gives $F_B(w)=A_w\cap M_w$; releasing M gives $F_M(w)=A_w\cap B_w$. For each release, the binary target is whether $F_a(w)\setminus G_w$ is nonempty. These are mathematical removal operators, not calibrated environmental interventions. We compared the joint signature of the three exact maps and the joint signature of the three binary responses with the current BAM-state target.

Under these specific operators, the released maps are functions of the current BAM state. Therefore the joint binary target is a coarsening of the exact-map target, which is itself a coarsening of the current state. The resulting ordering of identification is exact, although its magnitude depends on the candidate families.

### 2.5. Expanded worlds and structured environmental changes

To distinguish agreement within a model family from robustness to additional explanations, we retained the original worlds and their 768 truth cases while expanding each family to $W_1$, a frozen lattice of 2,592 parameter worlds. The lattice added one niche-breadth level on either side of the original pair, one-shell erosion/base/dilation variants of partner and antagonist ranges, one dispersal-radius level and one movement-horizon level. Only alternatives with the same observed $G$ were retained for each exact present-distribution comparison.

For a fixed evidence contract and target, $W_0\subseteq W_1$ entails $S_{W_0}(e)\subseteq S_{W_1}(e)$, and consequently $\mathcal I_T(e;W_0)\subseteq\mathcal I_T(e;W_1)$. Thus admitting additional worlds cannot resolve existing target disagreement, though it can destroy agreement. We also evaluated the unrestricted binary decomposition closure $\mathcal C(G)=\{(A,B,M):A\cap B\cap M=G\}$. This closure is a logical boundary, not a plausible ecological parameter distribution.

We next used the frozen structured interventions: (i) shift temperature by +0.08 and moisture by −0.04 in the synthetic environmental coordinates and recompute A under each world's niche parameters; (ii) erode the partner range by one four-neighbour shell and dilate the antagonist range by one shell, retaining interaction mode; (iii) force barrier permeability while retaining dispersal radius and movement horizon. Other BAM components were held unchanged as specified by each operator. Binary targets were net range loss for climate change, strict subset loss for biotic stress, and gain of at least one new node for restoration. They are not interchangeable definitions of range change. We assessed each exact future map and its binary target independently in $W_0$ and $W_1$.

Structured changes depend on parameters that need not be recovered from the current BAM state. Accordingly, the guaranteed target hierarchy is parameter world → exact future map → binary response. Current BAM-state identification was evaluated separately rather than placed within that hierarchy.

### 2.6. Transition information and temporal availability

To isolate why accessibility need not determine responses to changes in connectivity, we used the earlier 192-replicate constructive comparison of four movement graph families with identical A, B, M, G and nodewise marginal-score vectors. The graphs differed in their internal transition structure (chain, balanced branching, star and redundant graphs). Removing a non-source node and recalculating reachability tested the sensitivity of those transition structures, not a demographic extinction process.

A second constructive example extends the target to temporal movement. For a fixed ordered sequence of environmental layers, let $d=(d_1,\dots,d_n)$ denote the within-layer distances required by one coherent path, and let $\mathcal D$ be the finite family of such demand vectors. Transfer nodes must agree across adjacent layers. If layer $i$ is available for a positive duration $w_i$ and movement capacity is $v$ distance units per time unit, that path is feasible if $d_i\leq vw_i$ in every layer. Thus

$$v_*(w)=\min_{d\in\mathcal D}\max_i\frac{d_i}{w_i}.$$

With $T=\sum_iw_i$ and $D=\min_{d\in\mathcal D}\sum_i d_i>0$, the ratio $v_*T/D$ is at least one: every feasible path covers at least $D$ in total, but has to meet the budget in each layer. This dimensionless scheduling premium can remain even after chronological shortest-distance calculation.

When admissible positive schedules form a family $\mathcal W$ with fixed total duration, we distinguish three capacities:

$$V_{\rm possible}=\min_{w\in\mathcal W}v_*(w),\qquad
V_{\rm adaptive}=\max_{w\in\mathcal W}v_*(w),\qquad
V_{\rm fixed}=\min_{d\in\mathcal D}\max_{w\in\mathcal W}\max_i\frac{d_i}{w_i}.$$

The first permits a favourable schedule; the second permits a schedule-specific coherent path for every schedule; the third commits to one path across schedules. The latter two are not equivalent. The middle expression assumes perfect knowledge of the schedule, not a causal online decision policy. Their order follows from exchanging minimisation and maximisation. The two-window example in Figure 5 is evaluated exactly over a continuous positive-duration interval, not just sampled schedules.

This formulation retains entire paths within each alternative world before comparing target values. Combining individually permissible edges from distinct worlds is not equivalent to calculating reachability in those worlds. We use this as an inferential example, not as a simulation of animal cognition or a measurement of swimming, flight or dispersal speed.

### 2.7. Target-specific evidence

For an exact finite evidence library, each measurement $m$ maps worlds to possible measurement values. For a truth-relative design, a candidate measurement removes alternative worlds that disagree with the truth's result. A collection of measurements identifies the target precisely when it separates the truth from every surviving target-disagreeing alternative. The smallest such collection is a set-cover problem on the alternative worlds. For a nonadaptive design required to work for every possible measurement result, it instead suffices and is necessary to distinguish every pair of surviving worlds with different target values. These are different design guarantees.

We used the frozen ideal exact direct node assays in the original family and the parameter-coordinate and present-state assays in $W_1$. Counts represent unit combinatorial assay burden, not financial expense, feasibility or expected sampling effort. Present-state-only sufficiency was determined by whether the future target was constant within the truth's full current-state equivalence class. We also retained a separate finite joint-world extension allowing alternative deterministic observation processes; its unit-cost designs were assessed over the full surviving ecological–observation family rather than independently by axis.

### 2.8. Evidence and statistical interpretation

All experiments reported here are drawn from previously frozen protocols, with their original decisions and stopping rules. The integrated presentation was assembled after those results were known; it is not a new preregistered joint test. Counts are exact for the stated finite families and, where noted, truth-weighted rather than unique-fiber counts. Many rows reuse candidate worlds, so no p-values treating them as independent landscapes or natural replicates are reported. Mathematical implications, deliberately constructed counterexamples, known-truth outcomes and software verification are distinguished. The proofs and reproducibility materials are to be supplied with the final review package.

## 3. Results

### 3.1. The current distribution is not the current mechanism

Complete positive support uniquely identified none of the 768 current BAM states in the deterministic panel. Even complete perfect presence–absence identified only 25/768 (3.3%). The evidence ladder then increased the number of identified states to 159 after occupied-node timing, 275 after direct abiotic-state evidence, 565 after direct biotic-state evidence and 768 after movement-accessibility evidence (Figure 2). The final count means that the remaining arrival-state ambiguity was also resolved in this particular candidate library; it is not a guarantee that measuring M always recovers movement history. The original prediction that M would invariably be the final bottleneck was refuted.

All 304 strict support-inclusion pairs in the frozen audit obeyed the positive-support ordering. This is a check of an exact relation, not 304 independent biological confirmations. The stochastic experiment also retained more permissive compatible worlds when positive witnesses could not separate them. First-occurrence timing strictly reduced the compatible family in 256/384 runs but never uniquely recovered the generating world. Neither universal realised positive witnesses nor a strict advantage of unordered accumulated occurrence over a final snapshot was supported. These results delimit what additional information means: more records may reproduce the same support, whereas a different evidence type can expose a discrepancy between mechanisms.

### 3.2. Future-response identification can exceed current-state identification

For the same 768 deterministic truths under complete present G, the joint exact three-release signature was identified in 174/768 (22.7%), and the joint binary response in 636/768 (82.8%), compared with 25/768 current BAM states (Figure 3). The difference between 25 and 636 does not measure forecast accuracy; it measures how much information the different targets require under a shared candidate family.

Among the 743 truth cases with unresolved current BAM state, 149 (20.1%) retained identical exact release maps; 462 (62.2%) had different release maps but agreed on all three binary responses; and 132 (17.8%) differed in at least one binary response. Thus ambiguity can be immaterial to a particular ecological question even when it is consequential for a spatial forecast.

### 3.3. Agreement depends on admitted ecological alternatives

For A, B and M releases, respectively, identified binary responses declined from 652, 705 and 732 in $W_0$ to 646, 693 and 691 in $W_1$. The structured expansion retained 99.1%, 98.3% and 94.4% of original response certificates. This is a sensitivity to a specified expansion, not a posterior probability that the decision is true.

Under the unrestricted same-G decomposition closure, only 34/768 truth cases retained an identified binary response for each release. These were the trivial cases with $G=X$. To see why, for any proper $G$, the decomposition $(G,G,G)$ yields no expansion under any one release. For release of A, for instance, $(G,X,X)$ reproduces the same G but produces X after release. Analogous constructions apply to B and M. Hence occurrence alone cannot identify a nontrivial single-release expansion decision over the unrestricted closure. The result distinguishes logical possibility from a restricted ecological neighbourhood (Figure 4a). The prior directional-asymmetry prediction for structured flip margins was refuted; the unrestricted construction does not determine which direction is fragile within a plausible neighbourhood.

The structured interventions showed that the distinction was not confined to axis release. In $W_0$, binary climate, biotic-stress and restoration responses were identified in 646, 603 and 744 of 768 truth cases; in $W_1$, the corresponding numbers were 636, 498 and 700. Exact future maps in $W_0$ were identified in 622, 558 and 604 cases, compared with 610, 442 and 604 after expansion. In the expanded family no parameter world was uniquely recovered from current G, and only eight present BAM states were uniquely recovered. Yet many future targets remained invariant. The biotic-stress response was most sensitive to this particular ecological expansion; this is not a general ranking of abiotic, biotic and movement mechanisms.

Conversely, complete present-state knowledge could fail. In one 9 by 5 gapped landscape, a 29-node current distribution corresponded to 36 parameter worlds in $W_1$. All 36 shared one complete present A/B/M/arrival-state class, but the climate shift produced two future-map classes and both net-loss outcomes (Figure 4b). Niche-breadth differences were dormant under the present environment and became relevant under the transformation. This establishes why the present-state projection cannot generally replace the parameter-world family when predicting responses.

### 3.4. Transition and timing information can determine a future response

In the constructive graph comparisons, the static nodewise representations were identical by design. Nevertheless, in the 14-active-node configuration the mean number of critical non-source nodes was 12 for chains and zero for stars. The mean fraction of remaining active nodes reachable after single-node removal was 0.538 for chains and 1.000 for stars (Figure 5a). These graph families illustrate a missing aspect of the accessible-area representation: local vulnerability depends on relationships within the accessible set. The experiment was constructed to vary topology and does not estimate the frequency of such vulnerabilities in natural landscapes.

Timing can be consequential even when paths are explicitly available. Consider two successive periods with total duration four, each duration constrained to [1,3]. Two coherent paths have distance requirements $(1,3)$ and $(3,1)$. Both extreme allocations $(1,3)$ and $(3,1)$ allow passage at capacity one, but the interior allocation $(2,2)$ requires capacity 3/2. Neither extreme is the worst schedule. A single path that must succeed for every allocation requires capacity three (Figure 5b). Therefore, even testing all vertices of the allowed allocation interval would not certify reachability at capacity one. The feasible schedule set is the union of the sets associated with individual paths; it need not be convex.

In this example the chronological minimum total distance is four regardless of the selected path, yet the required capacity ranges from one to 3/2 when path selection can use the schedule. This is a constructive separation of distance and temporal synchronization. It illustrates how ecological worlds with the same present accessible area, or even the same shortest distance, can disagree on a future movement target. It is not evidence that a species knows or adapts to future schedules.

### 3.5. What additional evidence is needed depends on the future question

For the original release operators, full present BAM-state recovery required a median of two exact direct measurements and at most four. The binary release questions required at most two, one and two measurements for A, B and M respectively. Such maxima reflect the specified library and do not imply that real mechanism measurements are inexpensive.

Under the structured changes in $W_1$, the numbers of unresolved binary truth cases were 132 for climate, 270 for biotic stress and 68 for barrier restoration. Full present-state evidence could resolve 122, 270 and 58 of these respectively. In the remaining ten climate and ten restoration cases, current-state evidence alone could not resolve the binary outcome, regardless of how completely that state was measured (Figure 6a). All 132 unresolved climate cases could be resolved by an exact assay of the niche-breadth level. For biotic stress, every unresolved binary case was resolvable from present-state evidence, and the combined state/parameter library required only one additional channel per unresolved truth.

Full parameter-world recovery required a median of five exact parameter assays in $W_1$. The corresponding maximum burden for each binary transformation target was one for climate, two for biotic stress and two for barrier restoration (Figure 6b). Every truth in the declared expanded family required strictly fewer parameter assays for each binary target than for full parameter recovery. This comparison concerns defined ideal evidence channels, not field costs.

In the separate joint observation-world extension, expanding both ecological and observation families raised exact target-separation burden beyond the larger of the two single-axis expansions in 51/387 unique-fiber-by-target comparisons. In nine comparisons every minimum design newly required observation-process calibration after ecological expansion. These are finite deterministic observation alternatives, not estimated measurement-error rates. The result illustrates why the evidence that resolves a future target can depend on which other ecological explanations remain possible.

## 4. Discussion

### 4.1. Present ranges and future responses are different objects of inference

Our results locate three separate losses of information along the chain from ecological mechanism to observation and future response. A present range does not generally specify its abiotic, biotic and movement components. The current mechanism state itself can omit latent parameters or transition relationships. Finally, a specific ecological question compresses a future state and can be invariant to distinctions that matter for another question. The important question is therefore not simply whether the generating mechanism can be recovered, but whether the evidence suffices for the target at issue.

The contrast between 25 identified present states and 636 identified joint binary release responses illustrates the potential magnitude of this distinction under specified worlds. It is especially informative because it uses the same present distributions, not a comparison between different experiments. Neither the algebraic hierarchy nor the observed identification frequencies imply that uncertain mechanisms always permit reliable predictions. The unrestricted decomposition closure gives a counterexample to such an interpretation, and the structured-change results show precisely how a complete present-state description can still be insufficient.

These results complement dynamic BAM approaches rather than replacing them. A forward model specifies how ecological processes generate the distribution (Soberón & Osorio-Olvera, 2023). Inverse inference asks which distinctions between those processes can actually be learned, and the target projection asks whether those distinctions change the response under a specified transformation. Together they allow biogeographic explanations and forecasts to be evaluated using the same declared ecological alternatives.

### 4.2. Conditional robustness, not universal certainty

The apparent agreement of candidate mechanisms can reflect the boundaries of the candidate family. For example, the original finite families supported a large number of range-release decisions; structured additional alternatives removed some certificates, and unrestricted decompositions removed every nontrivial certificate. Those three findings are compatible. The first establishes agreement within a chosen family, the second tests an explicitly specified enlargement and the third describes a logical information limit.

The full logical closure is deliberately permissive. Treating its failure as evidence that no ecological prediction is possible would be as inappropriate as treating agreement in a narrow family as certainty. Independent biological knowledge about tolerance, partner dependence, barriers and movement can justify exclusions from the unrestricted closure. For a particular forecast, reporting which restrictions are necessary and which alternative families were tested gives a more informative conclusion than reporting only agreement across fitted models.

This conditional perspective also distinguishes exact target identification from statistical forecast uncertainty. A probabilistic model may assign different plausibilities to compatible worlds and yield a useful prediction interval despite imperfect parameter identification (Simpson & Maclaren, 2024). Our set-based analysis does not estimate those weights, forecast intervals or errors. It instead specifies a structural limit and the kinds of additional evidence needed to contract it. A singleton set is informative only if the family and observation assumptions are credible; an empty set may reveal misspecification or incompatible evidence.

### 4.3. Accessibility, time and the environmental response

The movement examples link the inverse problem directly to spatial and temporal mechanisms. The same accessible-node set can conceal whether a range is connected through redundant paths or a small number of crucial locations. If the target is the impact of a local barrier, this missing information is consequential even though the present map does not change. Likewise, knowing which locations are accessible over an interval does not reveal whether transitions are possible in the required order or whether a moving organism can use them during the available windows. Temporal networks already establish the significance of time-respecting paths (Holme & Saramäki, 2012); our examples illustrate how that structure enters the target-identification problem.

There is a useful distinction between movement distance, available travel time and the ability to alter a route with changing conditions. A shorter chronological route can concentrate its travel demands into a brief window and thereby require a higher movement capacity than the mean distance-per-time would suggest. The schedule-specific and fixed-path capacities make different knowledge assumptions. Intermediate allocations can be more restrictive than extremes because paths that work at different extremes may not work at intermediate conditions. This is a precise reason to retain the transition and timing structure when such information is relevant to the ecological response.

The implication for empirical biogeography is a hypothesis about evidence: when changes in connectivity govern a forecast, measurements of transition relationships, persistence of passage windows and feasible movement rates may be more diagnostic than additional occurrences in the already accessible set. We have not tested real movement behaviour or evaluated a calibrated population response. The network constructions specify where to look for such evidence, rather than providing that evidence themselves.

### 4.4. Target-aware observation design

Evidence gathering should begin with the ecological quantity that matters. When all surviving worlds agree on a target, further discrimination may improve mechanistic understanding without changing the identified target. When they disagree, the differences can be used to identify the observations required to resolve that question.

The most important distinction is between present-state ambiguity and dormant parameter ambiguity. A future climate response can depend on an ecological tolerance not expressed within the currently realised conditions. Further surveys of current distributions or even perfect measurement of the current support masks cannot distinguish parameter alternatives if those alternatives induce exactly the same state. In such a case a diagnostic experiment that exposes the latent tolerance, rather than another survey of the same state, is the relevant type of evidence. Conversely, where present-state variation already separates competing futures, a direct current-state observation may suffice. The evidence class matters as much as its quantity.

In practice the exact assay library is rarely available, and observation models may themselves be uncertain. The joint-world result shows why measurement calibration should not automatically be treated as an independent preliminary exercise: whether a measurement distinction matters depends on which ecological distinctions survive. Future implementations should define realistic observation operators and costs, include missing data and imperfect detection, and compare the target agreement achievable with those constraints. No finite set-cover result ensures that all relevant latent processes are observable.

### 4.5. Scope and limitations

Our evidence is primarily mathematical and simulation-based. The candidate families are deliberately limited and activation-qualified; some stochastic landscapes failed prior eligibility checks. The 768 truth cases and their expansions are matched computational evaluations, not independent empirical replications. Numerical identification rates and assay bounds are conditional on this design. The structured transformations are hypothetical interventions in synthetic environmental units; they are not emissions scenarios, observed biotic change or actual restoration treatments. Actual range responses can involve abundance, colonisation, local extinction and adaptation beyond the binary support models used here.

The movement examples distinguish possible trajectories from realised trajectories. Their rate, path selection and availability assumptions are explicit, and no measured demographic or movement outcome is implied. The broad identification framework accommodates alternative ecological or observation models, but the present calculations do not determine how to assign biological plausibility to all such alternatives. Independent calibration of model restrictions, detection processes and changes in environmental availability is required for applications.

Finally, there is no claim here of superior empirical prediction by EOG, a new general graph algorithm or a new generic theory of robust optimisation or experiment design. The contribution is to connect the information structure of BAM, specified ecological transformations, movement relationships and diagnostic evidence in one conditional biogeographic inference problem.

### 4.6. Conclusions

A present range can support different amounts of information about its causes and possible futures. Recovering every present mechanism is sometimes unnecessary for a future response, and sometimes insufficient. The ecological conditions under which these two situations arise are clarified by retaining observation-compatible worlds, projecting each through the same declared transformation, testing the resulting target agreement against additional alternatives, and selecting evidence for the remaining target disagreement. The objective is not to eliminate uncertainty indiscriminately, but to establish exactly which ecological conclusions the available information supports.

## Data availability

The simulation protocols, source implementations, frozen result tables, exact constructive examples and figure-generation materials will be provided in an anonymised reproduction archive at submission. The integrated review archive has not yet been built or verified. The underlying results are retained without rescoring; no primary species-occurrence data are collected for this manuscript.

## References

Atkinson, A.C. & Cox, D.R. (1974). Planning experiments for discriminating between models. *Journal of the Royal Statistical Society: Series B*, 36, 321–334. https://doi.org/10.1111/j.2517-6161.1974.tb01010.x

Beale, C.M., Brewer, M.J. & Lennon, J.J. (2014). A new statistical framework for the quantification of covariate associations with species distributions. *Methods in Ecology and Evolution*, 5, 421–432. https://doi.org/10.1111/2041-210X.12174

Beven, K. & Freer, J. (2001). Equifinality, data assimilation, and uncertainty estimation in mechanistic modelling of complex environmental systems using the GLUE methodology. *Journal of Hydrology*, 249, 11–29. https://doi.org/10.1016/S0022-1694(01)00421-8

Elith, J. & Leathwick, J.R. (2009). Species distribution models: ecological explanation and prediction across space and time. *Annual Review of Ecology, Evolution, and Systematics*, 40, 677–697. https://doi.org/10.1146/annurev.ecolsys.110308.120159

Holme, P. & Saramäki, J. (2012). Temporal networks. *Physics Reports*, 519, 97–125. https://doi.org/10.1016/j.physrep.2012.03.001

Kalouptsidi, M., Kitamura, Y., Lima, L. & Souza-Rodrigues, E.A. (2020). Partial identification and inference for dynamic models and counterfactuals. *NBER Working Paper*, 26761. https://doi.org/10.3386/w26761

Simpson, M.J. & Maclaren, O.J. (2024). Making predictions using poorly identified mathematical models. *Bulletin of Mathematical Biology*, 86, 80. https://doi.org/10.1007/s11538-024-01294-0

Soberón, J. & Nakamura, M. (2009). Niches and distributional areas: concepts, methods, and assumptions. *Proceedings of the National Academy of Sciences*, 106, 19644–19650. https://doi.org/10.1073/pnas.0901637106

Soberón, J. & Osorio-Olvera, L. (2023). A dynamic theory of the area of distribution. *Journal of Biogeography*, 50, 1037–1048. https://doi.org/10.1111/jbi.14587

Soberón, J. & Peterson, A.T. (2005). Interpretation of models of fundamental ecological niches and species' distributional areas. *Biodiversity Informatics*, 2. https://doi.org/10.17161/bi.v2i0.4

Yanco, S.W., McDevitt, A., Trueman, C.N., Hartley, L. & Wunder, M.B. (2020). A modern method of multiple working hypotheses to improve inference in ecology. *Royal Society Open Science*, 7, 200231. https://doi.org/10.1098/rsos.200231

## Figure legends

**Figure 1. The inverse and future-response problem.** Observation-compatible ecological worlds can differ in their present mechanisms and agree or disagree on a specified future target. Complete present-state equivalence is a different relation from future-response equivalence. Schematic, not data.

**Figure 2. Present-state identification along the evidence ladder.** Numbers of identified present BAM states among the same 768 deterministic truth cases. Timing in the stochastic challenge is reported separately; it is not pooled with this ladder. Perfect presence–absence and direct ecological assays are ideal observation contracts.

**Figure 3. Identification of present state, release maps and binary responses.** (a) Joint identification counts for 768 truth cases under the original 64-world families and exact current G. (b) Classification of the 743 current-state-unresolved cases. All three idealised single-axis releases are included in the joint targets. These are matched truth cases, not independent samples.

**Figure 4. World-family expansion and dormant parameter ambiguity.** (a) Binary release-response identification in original, structured expanded and unrestricted same-G decompositions. The last column retains only trivial full-domain cases. (b) Binary identification under structured changes in the original and expanded families. (c) The same-current-state, 36-world climate counterexample. No empirical probabilities are represented.

**Figure 5. Transition relationships and time allocation.** (a) Chain and star graph examples with identical accessible-node supports but different sensitivity to a non-source knockout; mean retained reachability in the 14-node panel. (b) Two-path, two-period capacity example with fixed total time four. Best path capacity is the lower envelope of the two path requirements. The interior allocation has worst schedule-specific capacity 1.5 despite both extremes being feasible at one; a precommitted path requires three across the family.

**Figure 6. Evidence requirements for a specified future response.** (a) Numbers of unresolved binary truth cases that are or are not resolvable with complete present-state evidence, under each structured intervention in the expanded family. (b) Maximum ideal parameter-assay burden for each binary target, compared with the distribution of full parameter-recovery burden (median five, maximum seven). Unit combinatorial channels, not field costs.
