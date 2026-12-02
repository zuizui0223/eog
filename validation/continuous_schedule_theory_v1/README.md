# EOG continuous time-allocation uncertainty: exact capacity envelopes

## Scope and project decision

Theory-first development, separated from the individual-study reanalysis lane. Base is #765 head e4fe5b31605ec6846e0e8a8c4145b1c7e9d17505. PR #766 head d39c1724c493da0fd23b21aeac8bd312a9d4c473 had CI 7/7; preserve its geometry examples and acquisition STOPs, do not continue Cao'e retrieval or other individual-study scoring. EOG-WF 3 scored / 31 scientific STOP / 3 administrative exclusions and sealed McKee holdout unchanged. Protocol ca89551b975f4caae10a4cd102dc3c75eea5407c was committed before exact reference computation. No new empirical result or main merge.

## 1. Definitions and exact theorem

Let P be a nonempty finite family of path-demand vectors d=(d_1,...,d_n), d_i>=0, each representing one coherent path through fixed ordered snapshots. Components are shortest within-layer distances for its handoff sequence. Dominated demand vectors may be deleted without changing the estimands below. The family is held fixed when time allocations change. Let

    W = { w : 0 < l_i <= w_i <= u_i, sum_i w_i = T },

with sum l <= T <= sum u and fixed T>0. Put

    g_d(w) = max_i d_i/w_i,   g(w) = min_{d in P} g_d(w).
    V_possible = min_{w in W} g(w)
    V_adaptive = max_{w in W} g(w)
    V_fixed    = min_{d in P} max_{w in W} g_d(w).

The names refer to possible feasibility in at least one allocation, every allocation with a path chosen with full allocation knowledge, and one precommitted path that works in every allocation, respectively. V_possible <= V_adaptive <= V_fixed. The middle value is not a guarantee for a causal/online animal that knows only the past. An online policy, if defined with an explicit filtration, lies between full-information recourse and the fixed-path comparator, provided fixed paths are allowed. These are standard robust optimization distinctions, not claimed as newly invented.

### Possible and fixed values

For d fixed, g_d(w)<=v (v>0) iff each w_i>=d_i/v. Feasibility requires d_i/v<=u_i and sum_i max(l_i,d_i/v)<=T. Since sum max equals max over coordinate subsets, the minimum capacity for that path is

    p_d = max( max_i d_i/u_i,
               max_{nonempty S} sum_{i in S} d_i / (T-sum_{i not in S} l_i) ).

All displayed denominators are positive by l_i>0. The all-zero demand vector has value zero. V_possible=min_d p_d. For the fixed path, each coordinate's minimum over W is attained at

    m_i = max(l_i,T-sum_{j != i} u_j).

Hence V_fixed=min_d max_i d_i/m_i.

### Adaptive robust value over the CONTINUUM

Choose a coordinate f(d) for each demand vector. Let I be the set of chosen coordinates and c_i=min_{d:f(d)=i} d_i for i in I. There is no c restriction on unchosen coordinates. Finite distributivity gives the pointwise identity

    min_d max_i d_i/w_i
      = max_f min_{i in I} c_i/w_i.

Proof: every choice f yields a value <= the left side; choose each d's maximizing coordinate to attain equality. Since maxima over w and f commute, it suffices to maximize min_{i in I} c_i/w_i for each assignment. For z>0 the latter is >=z iff w_i<=c_i/z on I, in addition to W. Such w exists iff

    z <= c_i/l_i for i in I
    sum_{i in I} min(u_i,c_i/z) + sum_{i not in I}u_i >= T.

Expanding the second inequality as a minimum over subsets S of I yields the exact bound

    z_f = min( min_{i in I} c_i/l_i,
               min_{S subset I: T>sum_{i not in S}u_i}
                  sum_{i in S}c_i / (T-sum_{i not in S}u_i) ).

An empty inner collection contributes +infinity. If any c_i is zero then z_f=0 directly; otherwise the constraints above are necessary and sufficient, including their closed endpoints. Thus

    V_adaptive = max_f z_f.

To exhibit a worst allocation, take a maximizing assignment, initialize w=l and distribute the remaining T-sum l into the capped intervals [l_i,min(u_i,c_i/z_f)] on I (u_i off I); for z_f=0 choose any W. The constructed point attains z_f, and the pointwise identity makes its g(w) the global maximum. This is a finite proof, not an inference from sampled time allocations. Rational inputs give rational outputs. The method is exponential in path-frontier size (n^|P| assignments); it is a reference, not a macro-scale solver. Strictly positive durations, nonnegative finite demands, nonempty finite family and box-constrained simplex are essential scope restrictions.

## 2. Constructive consequences

A capacity v defines each path's closed feasibility polytope W intersect {w_i>=d_i/v}. The union over paths need not be convex. Consequently, checking W's vertices, or interpolating between favorable observed allocations, does not certify robust reachability.

Example: P={(1,3),(3,1)}, l=(1,1), u=(3,3), T=4. V_possible=1, V_adaptive=3/2 at (2,2), V_fixed=3. Both W vertices work at capacity 1, but the midpoint fails. At capacity 5/4, feasible first-window durations are [1,8/5] union [12/5,3]; exactly 3/5 of the duration interval's length is covered. This is geometric coverage, not a probability without a specified distribution. For three windows use {(1,4,1),(4,1,1),(1,1,4)}, l=1, u=4, T=6: every vertex works at 1, yet (2,2,2) requires 2, the global maximum; fixed path requires 4.

A sharp family with positive demands establishes that the fixed/adaptive ratio has no universal finite upper bound over all allowed instances, even with two windows and two paths. For 0<e<1/2, T=1, l=(e,e), u=(1-e,1-e), P={(e,1-e),(1-e,e)}. At the midpoint both paths require 2(1-e). For w_1<=1/2 choose the first path, for w_1>=1/2 choose the second; its small component requires at most 1 and its large component at most 2(1-e). Therefore V_adaptive=2(1-e), V_fixed=(1-e)/e, ratio=1/(2e). V_possible=1. As e approaches zero the ratio diverges; a fixed positive floor held constant would bound the ratio. This is a structural possibility, not a prevalence estimate. The two paths can be realized as separate handoff nodes with first/second-layer edge lengths given by the two vectors. No assumption of actual ecological foresight.

## 3. Executed verification

Python fractions.Fraction reference evaluated nine constructive cases. An independent oracle enumerates vertices of the arrangement of all ratio-equality hyperplanes and box facets on the sum constraint. Within each chamber g selects a single coordinate ratio; its extrema occur at chamber vertices. The oracle independently reproduced all 18 extrema (possible and adaptive), including fixed schedule, all-zero and partial-zero demands. Exact output and worst witnesses in result.json; no random generator, no empirical replication count. Executed runner Git blob c888f707a0f2d560825476bbf16087b8d9034bf5 and result blob 16eaad3f325797f6edf566ccdeca52623fd9efe6 match local files. SHA256 runner d08a9a4504c8c745e4f1c1d65a681af84c2ed743fd62033df60f4cfc5f4364a3; receipt 1d293fbb3a7aee1b3b3e00aabb6558dc55a848ad3cdf5d5c449381403d120116. Execute without optimization flags: python validation/continuous_schedule_theory_v1/run.py.

## 4. Scientific novelty boundary

Temporal networks and transient ecological connectivity are established: Pan & Saramaki (2011), DOI 10.1103/PhysRevE.84.016105; [Transient windows for connectivity in a changing world](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267606/). Adaptive vs static uncertainty is established in robust optimization, e.g. Ben-Tal et al. (2004), DOI 10.1007/s10107-003-0454-Y. The contribution developed here is the ecological estimand and exact finite continuous-duration specialization connecting coherent path-demand frontiers to alternative knowledge assumptions. A comprehensive prior-art search is still needed before claiming mathematical novelty. Do not treat algebraic inequalities or software verification as independent ecological evidence.
