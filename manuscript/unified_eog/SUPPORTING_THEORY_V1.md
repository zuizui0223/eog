# Supporting information S1: exact information and movement limits

This supplement accompanies the unified theory draft. It collects definitions and proofs; it introduces no additional empirical evidence or new simulations.

## S1. Target-specific identification

Let \(S(e)=\{w\in W:E(w)\text{ is compatible with }e\}\). For a nonempty \(S(e)\), a target \(T\) is identified exactly when its restriction to \(S(e)\) is constant. If \(T_2=h(T_1)\) on the admitted family, identification of \(T_1\) implies identification of \(T_2\). The converse need not hold. More generally, a future target is a function of a current-state representation \(C\) on a family if and only if it is constant on every fiber of \(C\) in that family: necessity follows by composition; for sufficiency define \(h(c)=T(w)\) for any representative with \(C(w)=c\). This is well-defined precisely under the constancy condition.

Thus an unresolved current state may leave an identified future response, and an identified current state can leave future-response ambiguity if parameters that determine the response were lost by the current projection. An empty survivor family is not a singleton certificate.

## S2. Positive support and family expansion

Under the positive-only BAM contract, compatibility with support \(P\) requires \(P\subseteq G_w\). For nested supports \(P_1\subseteq P_2\), any world compatible with \(P_2\) is compatible with \(P_1\). Consequently \(S^+(P_2)\subseteq S^+(P_1)\). This is not a statement about arbitrary nonnested ecological changes.

For fixed evidence and target semantics, \(W_0\subseteq W_1\) implies \(S_{W_0}(e)\subseteq S_{W_1}(e)\) and \(T(S_{W_0}(e))\subseteq T(S_{W_1}(e))\). A nonempty target disagreement cannot disappear by adding alternatives alone. Restrictions based on independently obtained ecological knowledge can change the admitted family and therefore the identified set.

For an exact present \(G\subsetneq X\), the unrestricted decomposition \((G,G,G)\) gives no expansion on any single-axis release. For release of A, \((G,X,X)\) has the same present intersection but gives \(X\) after release; permuting the components proves the other cases. When \(G=X\), expansion within \(X\) is logically impossible. This proof concerns unrestricted binary set decompositions, not all biologically realistic parameter worlds.

## S3. Temporal movement capacities

Use the fixed nonempty finite path-demand family \(P\), with \(d_i\geq0\) and schedule family
\[
\mathcal W=\{w:0<l_i\leq w_i\leq u_i,\ \sum_iw_i=T\},\qquad
\sum l_i\leq T\leq\sum u_i .
\]
All demand vectors correspond to coherent paths; the family is held fixed when schedules vary. Define \(g_d(w)=\max_i d_i/w_i\) and \(g(w)=\min_{d\in P}g_d(w)\). Then
\[
V_p=\min_{w\in\mathcal W}g(w),\quad V_a=\max_{w\in\mathcal W}g(w),\quad
V_f=\min_{d\in P}\max_{w\in\mathcal W}g_d(w).
\]
The minimax inequality yields \(V_p\leq V_a\leq V_f\). \(V_a\) is full-information recourse, not an online policy or an observation of animal foresight. In this model, feasibility at a capacity \(v>0\) is the union over paths of the sets of schedules satisfying \(w_i\geq d_i/v\). Each individual set is convex but their union need not be.

For a single path, feasibility is equivalent to \(d_i/v\leq u_i\) for every i and \(\sum_i\max(l_i,d_i/v)\leq T\). Expanding the sum of maxima over coordinate subsets gives
\[
p_d=\max\left(\max_i\frac{d_i}{u_i},\
\max_{\varnothing\ne J\subseteq\{1,\dots,n\}}
\frac{\sum_{i\in J}d_i}{T-\sum_{i\notin J}l_i}\right).
\]
Every denominator is positive. The zero-demand vector has value zero. Hence \(V_p=\min_d p_d\). The smallest admissible duration of coordinate i is \(m_i=\max(l_i,T-\sum_{j\ne i}u_j)\), so \(V_f=\min_d\max_i d_i/m_i\).

For adaptive robustness choose one coordinate \(f(d)\) for every path-demand vector. Let \(I\) be the image of \(f\) and \(c_i=\min_{d:f(d)=i}d_i\) for \(i\in I\). Pointwise,
\[
g(w)=\max_f\min_{i\in I}c_i/w_i.
\]
Indeed every coordinate assignment is bounded by \(g\), and choosing a maximizing coordinate for each path attains equality. The maximum over schedules and assignments can be exchanged. For a fixed assignment and \(z>0\), attaining \(\min_{i\in I}c_i/w_i\geq z\) requires and suffices that \(z\leq c_i/l_i\) for every \(i\in I\) and \(\sum_{i\in I}\min(u_i,c_i/z)+\sum_{i\notin I}u_i\geq T\). Expanding this sum of minima gives the exact value
\[
z_f=\min\left(\min_{i\in I}\frac{c_i}{l_i},\
\min_{\substack{J\subseteq I\\ T>\sum_{i\notin J}u_i}}
\frac{\sum_{i\in J}c_i}{T-\sum_{i\notin J}u_i}\right),\qquad
V_a=\max_f z_f .
\]
An empty inner minimum is \(+\infty\); if any \(c_i=0\), the assignment value is zero. A witness is obtained by allocating the remaining total duration above the lower bounds without exceeding the capped upper bounds, which are feasible by the derived inequalities. This finite reference procedure can be exponential in the number of paths. No general scalability or new robust-optimisation priority claim is made.

In the two-period witness, \(P=\{(1,3),(3,1)\}\), \(T=4\), and both durations lie in \([1,3]\). At the two extreme schedules capacity 1 suffices; at the midpoint both paths require 1.5. By symmetry and monotonicity of the dominant coordinate ratio on either half of the interval, the midpoint is the worst full-information schedule. The fixed-path robust capacity is 3. With \(D=\min_d\sum_i d_i=4\), the scheduling premium \(g(w)T/D\) equals \(g(w)\). More generally \(g(w)T/D\geq1\) for \(D>0\), because every feasible path covers at least D and no more than \(g(w)T\).

## S4. Evidence-design contracts

With exact measurement operators \(M_j\) and a generating truth \(w_*\), a truth-relative collection \(Q\) resolves \(T\) if every survivor \(w\) with \(T(w)\ne T(w_*)\) disagrees with \(w_*\) on at least one \(M_j\), \(j\in Q\). Equivalently the union of the per-measurement elimination sets covers all target-disagreeing alternatives. A nonadaptive collection that must work regardless of the outcome instead needs to distinguish every pair of survivors with unequal targets. The first criterion is not automatically a prospective field design; the second is a stronger design guarantee. The existing exact assay counts use their own frozen ideal unit-cost contracts.

## S5. Reproduction and scope

The two copied schedule-reference files are byte-identical to the frozen theory source at commit 82ca3e5e12c36f82c8c366ea141c05ac947426ec. The reference uses Python rational arithmetic and an independent arrangement oracle for nine constructed cases. Run `python manuscript/unified_eog/schedule_reference.py` to obtain the frozen output. The main paper uses the two-period witness, not a new study of nine ecological systems. The original protocol, definitions and larger proof family remain available in the theory branch. No empirical species behaviour, movement rate, global-water result or EOG-WF endpoint is added by this supplement.
