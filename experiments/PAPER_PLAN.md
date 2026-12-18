# ICML main-track paper: end-to-end plan

Status: drafted 2026-12-16, after JEEBench and GSM8K verification waves completed.
Scope note: this file plans the NEW paper. The AgenticSE workshop version is frozen for
camera-ready and is not edited. No LaTeX is touched until the template lands.

---

## 0. Relationship to the workshop paper

The workshop paper contributed (a) ESV v3, a gold-free structured verification method, and
(b) Eq. (2), the threshold law, stated and estimated **in-sample** on a rotating solver pool.

This paper keeps (b) and demotes (a). The law is the contribution; ESV v3 was the vehicle that
carried it. Three things changed that make a main-track paper:

1. The law is now validated **out of sample** (fit on dev pairs, sign committed, scored on test).
2. ESV v3's structured form is shown to add nothing over free-form judging, so the law is
   demonstrated to be about *selection under a vote prior*, not about ESV's label schema.
3. The select-or-solve comparison, which the workshop paper never ran, inverts the framing.

**Citation posture.** ESV v3 is cited as prior work (our own, by reference not self-reference in
the anonymised version) at three points: the method section where candidates are generated, the
baseline table where ESV v3 appears as an arm, and the related-work paragraph on structured
verification. The paper must state plainly that ESV v3 under-performs free-form judge-select in
19/21 primary cells (Section 12.1), which the workshop paper itself already publishes (Section 11.2,
item 1). Reporting that is what makes this an advance rather than a reprint. The two exceptions are
both llama-3.1-8b, and they matter: see Section 12.1.

**ACTION / BLOCKER.** Verify the ICML dual-submission policy against the AgenticSE paper's
archival status and its arXiv posting before submission. If AgenticSE is archival, the overlap
must be quantified in the submission form. Unresolved.

---

## 1. Research questions (revised)

The workshop paper asked "does structured verification beat voting?". That question is retired.

- **RQ1 (marginal).** Given k candidates already sampled, when is one checker call worth more
  than the free majority vote over those same samples?
  -> Eq. (2), validated out of sample: 93% precision when it licenses, 100% with a 1.25x margin.

- **RQ2 (system).** Given a checker, should it select among a weaker model's candidates, or just
  solve the problem itself?
  -> Almost always solve. The conditions for "select" are anti-correlated by construction.

- **RQ3 (mechanism).** Does the value of the vote depend on *why* an item is hard?
  -> Yes. Strategy-breaking perturbations collapse the vote's prior odds; the paired benchmark
  construction is what makes this measurable.

RQ1 is the positive result, RQ2 the negative one, RQ3 the mechanism. The paper needs all three:
RQ1 alone is a +4-point method paper; RQ2 alone reads as "nothing works"; together they are a
characterisation of when a whole family of methods applies.

---

## 2. Title

RETRACTED: "Select or Solve?" collides with arXiv 2611.00507, "Selecting or Solving? What
Best-of-N Verification Delivers in Video Reasoning", which is the closest related work. Do not use
any variant of it.

Preferred:
  **When Should a Verifier Overrule the Majority? A Calibrated, Vote-Conditioned Threshold**
  - "overrule" is the precise differentiator against the two nearest papers: RISC calibrates
    whether to ACCEPT a vote and explicitly "does not change the vote"; 2611.00507 measures
    selection without deriving a threshold. Only this paper commits to a minority candidate.

Alternatives:
  - *The Price of Overturning a Vote: Calibrated Verifier-Guided Selection*
  - *Overruling Self-Consistency: Calibrated Thresholds for Verifier-Guided Selection*

Avoid: anything with "Select or Solve", "Agreement Is Not Truth", "Verification Beats Voting"
(the last is our own workshop title and must not be re-used).

---

## 3. Abstract skeleton

1. Setup: a cheap solver emits k candidates; a stronger checker is asked to pick one. Prior work
   reports that this helps for weak verifiers and saturates for strong ones, as an observed
   boundary.
2. We derive the boundary instead of observing it: overturn the majority only when the checker's
   likelihood ratio exceeds the prior odds ratio favouring that majority, conditioned on the vote
   split.
3. Validation: fit on held-out pairs, commit the sign, score out of sample. 7 checkers x 2
   benchmarks x 5 vote splits. The rule licenses overturns at 93% precision (100% with a margin);
   licensed overturns net +332, forbidden ones would have netted -22.
4. The negative half: the checker's likelihood ratio and its own solving accuracy are the same
   axis (Spearman 0.82), so the regime where selection is *needed* and the regime where it is
   *possible* barely intersect. One checker of seven satisfies the headroom condition on each
   benchmark, and it is the one the rule correctly forbids from acting.
5. Mechanism: saturation is not a separate gate but the strong-majority bar exploding (69.8 on
   GSM8K vs 3.6 on JEEBench). Paired structural perturbations show the bar is error-type
   dependent.
6. Takeaway for practitioners, stated as the decision rule.

---

## 4. Contributions, concretely

C1. **A calibrated, out-of-sample-validated threshold for verifier-guided selection.**
    **Updated to all three benchmarks, post-rescore (Section 12.3):** 70/86 bucket-level sign
    predictions correct (81%); **58/62 = 94% precision when licensing, 38/39 = 97% on buckets whose
    own outcome is significant**, with a clustered-bootstrap 95% interval of [85%, 95%] and [97%, 97%]
    respectively; 54/55 = 98.2% at a 1.25x margin. Fit on dev pairs (<60), scored on test (>=60).
    Forbid-precision is only 13/24 = 54%, and that asymmetry is reported, not buried.

C2. **[DEMOTED -- REPLICATION, NOT NOVELTY] The capability coupling.**
    arXiv 2610.15897 ("Review Rarely Beats the Stronger Model", Oct 2026, 12 models, 48 pairs,
    96 review directions, 4 domains) already reports that review beats the stronger model alone in
    only 9 of 96 directions. That is the same finding. Our version is a REPLICATION in a different
    setting -- k samples from one solver with a vote prior, rather than two models' single answers
    -- and must be presented as corroboration, not discovery. Keep the statistics; drop the claim.
    Original content:
    Spearman(checker solve accuracy, Lambda) = +0.821; Spearman(Lambda, CVS accuracy) = 0.857.
    Headroom falls and Lambda rises with the same variable, so C1-necessary and C2-possible
    regimes are nearly disjoint. **Replicated on all three benchmarks: of 42 (benchmark, checker,
    solver) cells, 32 are out of scope, 6 voting-wins, and only 4 crossover (Section 12.4).**

C3. **Saturation reduced to the bar.**
    Prior work's empirical "selection stops helping above ~87% majority accuracy" is recovered as
    a consequence of a single inequality: the 3-1 bar is 69.8 on GSM8K and 3.6 on JEEBench, a 19x
    spread. Conditioned on the split, selection remains licensed and profitable at 87% majority
    accuracy (licensed +24 vs forbidden -5 net).

C4. **[DEMOTED -- SECOND TO THE INSIGHT] A correction to the Selection Increment metric.**
    2610.15897 already argues that "judging review by its gain over the generator confuses
    verification with capability transfer", and already proposes an equal-call baseline. We apply
    the same structural argument to a different metric (Selection Increment, from 2611.00507). Cite
    2610.15897 as having made the argument first and claim only the application. Note their
    equal-call baseline also pre-empts our budget-asymmetry discussion.
    Original content:
    acc(selection) - acc(standalone verifier) credits the verifier for the ensemble's votes.
    Decomposition on the weakest checker: +12.7 total = +12.2 from the solvers' votes + 0.5 from
    the checker's selection (n.s.). The checker with the largest Selection Increment in the ladder
    has the smallest genuine selection contribution in the ladder.

C5. **Separating the judge's contribution from the gate's.**
    CVS - maj@4 = +332 (the judge's picks on licensed overturns);
    CVS - judge-select = +22 (the gate, entirely in the forbidden set);
    judge-select - maj@4 = +310. The gate is protective, not productive, and the paper reports
    the two owners separately rather than letting +332 read as evidence for the gate.

C6. **Error-type-conditional priors, enabled by paired items.**
    bar(2-1-1) = 2.66 original / 3.47 strategy-preserving / 1.58 strategy-breaking. Lambda falls
    too but less (preserving > breaking in 7/9 checkers, one-sided p=0.09 on one benchmark;
    MATH-500 needed for power). No prior work conditions verifier reliability on error type
    because no prior work has paired items.

C7. **Negative and methodological results.**
    - ESV v3's structured form adds nothing over free-form judging (CVS beats it in 19/21; on GSM8K the
      mid-tier ESV v3 scores within 0.3pp of doing nothing). **Already published -- cite, do not
      claim (Section 11.2).**
    - Stratifying Lambda by vote split never helps (0/14 cells improved, 3 made worse; not yet
      re-run on the three-benchmark grid): the bar is
      estimated from all candidates, Lambda only from picked ones, so stratifying the thin side
      costs more variance than it recovers in bias.
    - Failure modes are localised: **within 2x of the threshold 15/24 = 62%, beyond it 55/62 = 89%**
      (Section 12.3);
      the bar is unbounded above as the challenger-right cell empties, so sparse-cell pathologies
      land exclusively on false forbids.
    - USC loses to maj@4 on JEEBench; DQA maj@4 sometimes loses to DQA 1x.

---

## 5. Section-by-section plan

**1. Introduction.** Lead with the practitioner's dilemma (select or solve), not with the method.
Figure 1 = the coupling plot. Three bullet contributions: calibrated threshold, coupling,
mechanism.

**2. Related work.** Restructure into four paragraphs, see Section 7 below.

**3. Setup.** Benchmarks, the paired perturbation construction, the fixed solver pool, the checker
ladder, dev/test pair split. State the pool rotation as a secondary robustness design and say why
(the JEEBench weak-checker cells use a delisted model and cannot be reproduced).

**4. The rule.** Derivation of Eq. (2) from posterior odds. Two estimands: the split-conditioned
bar and the selection likelihood ratio. Estimation protocol: dev fit, frozen application, the
1.25x margin, clustered bootstrap. Explicitly note the prior must be the *unconditional* challenger
odds because Lambda carries the pick information -- this pre-empts a reviewer reading it as
double-counting.

**5. Does the rule predict?** The out-of-sample table (C1). This is the paper's centrepiece and it
must come before any accuracy table, because the accuracy tables are only interesting if the rule
is predictive.

**6. Select or solve?** Checker-alone vs CVS across the ladder (C2), the Selection Increment
correction (C4), the coupling statistics.

**7. Where the gains come from.** The three-way decomposition (C5), the per-cell accuracy matrix,
arm comparisons including ESV v3 and USC.

**8. Mechanism.** Saturation as the bar (C3), error-type-conditional priors (C6).

**9. Limitations.** Written as a section, not a paragraph. Budget asymmetry; the empty yes/yes
cell may be a property of these model scales rather than a law; the bar's sparse-cell instability;
single-language, single-domain; k=4 only.

---

## 6. Tables and figures manifest

| id | content | source artifact |
|---|---|---|
| Fig 1 | the coupling: solve-accuracy on x, Lambda and headroom on twin y | matrix.md + checker-alone |
| Fig 2 | Lambda vs CVS-minus-maj@4, 21 primary cells, all three benchmarks | matrix.md |
| Fig 3 | prediction accuracy vs distance from threshold (60% within 2x, 90% beyond) | predict_vs_outcome.md |
| Tab 1 | benchmarks, pool, checker ladder, dev/test sizes | RUN_PLAN.md |
| Tab 2 | the split-conditioned bar per benchmark (3-1 ... ragged) | audit_eq2.*.md |
| **Tab 3** | **out-of-sample prediction vs outcome, per bucket** | **predict_vs_outcome.md** |
| Tab 4 | select-or-solve: checker-alone vs CVS vs maj@4, 42 cells by regime | matrix.md + c1_map.md |
| **Tab 4b** | **joint C1 x C2: scope, licence and outcome in one row** | **`analysis/c1_c2_matrix.py` -> `results/audit/c1_c2_matrix.md`** |
| Tab 5 | full arm matrix: DQA 1x/4x, CoT 1x/4x, USC, pass@4, ESV v3, judge, CVS | matrix.md |
| Tab 6 | three-way decomposition, judge / gate / vote | predict_vs_outcome.md |
| Tab 7 | bar and Lambda by perturbation stratum | lambda_by_perturbation.*.md |
| Tab 8 | cost per 1,000 instances in dollars, incl. checker-alone | `analysis/cost_table.py` -> `results/audit/cost.md` |

Tab 8 is the answer to the budget-asymmetry objection, and it is now scripted (Section 12.5). It
reports that CVS spends a checker call maj@4 does not, with the gate-open rate as the amortiser (0.30
calls/instance on GSM8K, 0.62 on MATH-500, 0.90 on JEEBench). **Read Section 12.5 before writing this
table: on this grid the budget argument does not survive in its simple form.**

---

## 7. Related work, restructured

Four paragraphs, each ending in the specific gap this paper fills.

1. **Selection vs solving.** arXiv 2611.00507 (video reasoning) defines Selection Increment and
   reports two gates, saturation and strength, as "an observed boundary rather than a calibrated
   threshold". Gap: we derive the boundary, correct the metric (C4), and replicate in text/math.
   This is the closest work and must be engaged head-on, not buried.

2. **Verifier capability.** Variation in Verification (2509.17995, ICLR 2026) establishes that
   verification ability correlates with the verifier's own problem-solving ability. We cite this
   as *support* for the coupling rather than claiming it. Its Section 5.1 claim that a weak
   generator plus strong verifier can match a strong generator must be reconciled explicitly:
   that comparison has no majority-vote baseline, which is where our +332/+310 split lands.

3. **Calibrated judging and abstention.** Trust or Escalate (ICLR 2025), CalibJudge, CIC.
   Gap: all calibrate a judge against ground truth or self-consistency; none tests whether a gate
   prevents harm when the judge itself is weak. Our +52/-8 on llama-3.1-8b is that test.

4. **Perturbation benchmarks.** MATH-Perturb (2502.06453) already defines simple =
   strategy-preserving and hard = strategy-breaking. GSM-Symbolic, 2608.22138, the GAP critique.
   **Do not claim the construction is novel.** Claim the *use*: paired items as an instrument for
   measuring priors conditional on error type.

5. **Odds/likelihood framing.** 2606.15712 defines Lambda = beta/alpha and proves the posterior
   odds update, but with a single generator's correctness as prior, no vote split, no override
   rule, and no experiments. Cite for the algebra, distinguish on the prior.

---

## 8. Remaining work before submission

**Data: COMPLETE as of 2026-12-16.** 42/42 primary cells. See `DATA_INVENTORY.md` and Section 12.
- [x] MATH-500 verification, 7 checkers, fixed pool
- [x] GSM8K top-up (mistral-nemo x gpt-oss-20b, x qwen3-14b)
- [x] MATH-500 top-up (mistral-nemo x gemma-3-12b-it, 2 instances)
- [x] Self-check judge-select, 3x2 grid (1,533 calls) -- the final experimental run
- [x] checker-alone, 21/21 cells

**Analysis (all free, all on stored records).** Current state in Section 12.7.
- [ ] Clustered bootstrap for the out-of-sample table; replace the anti-conservative binomial
- [ ] Redefine or drop the per-cell predictor; it is degenerate (19/21, YES for nearly every cell)
- [x] Margin sweep + Jeffreys shrinkage, out-of-sample table re-run under both (Section 12.3)
- [ ] Cost table (Tab 8) -- computed but not scripted (Section 12.5)
- [ ] Cross-checker transfer: fit the bar on checker A, apply to B held out
- [x] lambda_by_perturbation on all three benchmarks

**Known holes, decide explicitly.**
- [ ] Budget asymmetry: reporting cost rather than adding a maj@8 arm. Blocked anyway on the
      run_methods.py sample-padding bug (IndexError at NUM_SAMPLES=8). Decision: report cost.
- [ ] Workshop-paper defects to not inherit: see Section 11.5. The "32.4-vs-51.9 inconsistency"
      previously listed here is **retracted** -- both are in the published paper and labelled as
      different estimators. The live ones are the Eq. (3)/(4) numbering drift, "self-check loses
      everywhere" (JEE p=0.078), and the anonymous link in a de-anonymized arXiv version.
- [ ] Git history scrubbing decision, unresolved across many sessions.

---

## 9. What MATH-500 came back as (RESOLVED 2026-12-16)

This section was written as a pre-commitment before MATH-500 ran. The pre-registered watch was:
*"watch act-precision specifically; if it falls below ~85% the margin must be raised and the change
reported as a fitted hyperparameter."*

**Outcome: the first case.** CVS beats maj@4 on 6 of 7 MATH-500 checkers, 5 of them significantly,
with the seventh (llama-3.1-8b, -0.7, p=0.302) correctly forbidden by the gate. **Act-precision with
MATH-500 included is 58/62 = 94% overall and 38/39 = 97% on significant buckets** (Section 12.3), so
the pre-registered trigger did not fire and **the margin stays at m = 1.00 in the primary fit.** The
sweep is reported as a sweep (Section 12.3), not as a tuned value.

One correction the pre-commitment forces into the open: adding MATH-500 moved the 1.25x margin from
37/37 = 100% precision to 54/55 = 98.2%. The surviving harmful bucket is MATH-500, llama-3.1-8b,
2-2, and it survives every margin up to 3x. Recorded in Section 12.3; the paper must not claim the
rule never licenses a harmful overturn.


---

## 10. Literature verdict (searched 2026-12-16)

The field is substantially more crowded than the earlier assessment in this file assumed. Two
contributions are demoted above. The following must all be cited.

**Closest method -- distinguish explicitly.**
`Agreement Is Not Truth: Characterizing and Controlling Consistent-but-Wrong Reasoning in LLMs`
(EMNLP 2026 main, pp. 14482-14521; method name RISC). Combines the majority ratio with a verifier
signal and calibrates an acceptance threshold by Learn-then-Test with finite-sample selective-risk
validity. The distinguishing sentence, verbatim from its introduction: **"RISC calibrates whether
to accept the vote; it does not change the vote."** RISC is accept-or-abstain over a selective
prediction curve; this paper overturns the majority and commits to a minority candidate at full
coverage. That is the gap, and the title should carry it.
  Two of its results SUPPORT our design and should be cited as such:
  - Its Theorem 1: no procedure reading only the answer distribution can separate a modal-correct
    from a modal-wrong question. That is the argument for bringing in an external checker at all.
  - "Calibration survives a change of generator but not a change of task (violation rates 15-20%
    against 31-63%)." This is independent justification for fitting the bar PER BENCHMARK, and it
    is a caution for the cross-checker transfer analysis (transfer across checkers is plausible;
    across benchmarks it is not).

**Biggest novelty threat.** `Review Rarely Beats the Stronger Model: Separating Verification from
Capability Transfer in LLM Pipelines` (2610.15897). Decomposes pipeline gain as DeltaG = gamma +
DeltaS, separating capability transfer from verification. Has the stronger-model-alone reference,
an equal-call selector baseline, and the follows-the-generator mechanism. Has NO majority voting,
NO vote splits, NO Bayesian or likelihood framing, NO threshold. Engage head-on in related work.

**Precedent that makes our out-of-sample table necessary.** `From Apparent Search Gains to
Selection Failures` (2611.00579) reports that a best post-hoc threshold gives a descriptive gain
over majority selection which **disappears under leave-one-run-out threshold selection**. This is
exactly the attack our frozen-mode table defends against, and we pass it. Cite it as the reason
the in-sample A2 tables are insufficient.

**Also cite.**
  - 2609.26144 `When Verifiers Vote Backwards under Verdict Substitution` -- a plurality margin of
    at least 3 means the winner cannot change; a margin-based threshold, closest prior work to
    conditioning on the vote split.
  - 2610.23255 `Sample, Mix, or Verify? Allocating Test-Time Compute under Imperfect Verifiers` --
    the verifier must be re-measured whenever the generator changes. Bears on transfer.
  - 2612.12902 `When Solver Progress Outruns Selection in Self-Evolving Agents` -- defines a
    verification gap VG = coverage - realized accuracy. Agent trajectories, no voting, no Bayes.
    Minor overlap on the headroom notion only.
  - 2608.11403 `When Self-Consistency Backfires` -- majority vote hurts on hard science problems
    for small models. Supports the weak-split result.
  - 2611.14794 `When Is Proof-Step Verification Worth Its Cost?` -- "operating requirements"
    framing, adjacent.
  - 2608.06940 `Blind to the Pivotal Vote` -- aggregate independence metrics miss where
    verification helps. Supports conditioning on the split rather than averaging.
  - 2510.02377 / EMNLP 2025 Findings -- calibrated log-likelihood selection beating majority voting
    at equal calls. Check whether its score is vote-conditioned before writing the paragraph.

**What survives as genuinely novel after this search.**
  1. C1 -- a calibrated threshold for OVERTURNING the vote, conditioned on the vote split pattern,
     validated out of sample. No prior work overturns; RISC accepts, 2611.00507 does not calibrate,
     our own workshop paper fits in-sample.
  2. C3 -- saturation reduced to the strong-majority bar.
  3. C5 -- separating the judge's contribution from the gate's (+332 vs +22).
  4. C6 -- error-type-conditional priors from paired items.
  5. C7 -- the negative results, including that stratifying Lambda never helps and that failures
     localise within 1.4x of the threshold.

C1 is the paper. Everything else supports it.

**Still unverified.** 2510.02377's exact score; whether any of the above conditions a threshold on
the vote split pattern specifically (none found so far); the ICML dual-submission policy question.

---

## 11. Workshop paper read-through (2026-12-17)

**Source: the published version, arXiv 2611.38395, 21 pages, read end to end** -- Abstract, 1
Introduction, 2 Related Works, 3 Preliminaries and Problem Formulation, 4 Method, 5 Experimental
Setup, 6 Results, 7 Discussion and Limitations, 8 Conclusion and Future Work, References, A
Appendix (A.1-A.12). Title: *"Verification Beats Voting, If the Verifier Is Stronger: Gold-Free
Answer Selection Without Re-Solving"*.

### 11.1 The git copy is stale -- do not plan against it

An earlier pass read `docs/paper/main.tex` from git history (commit `c981d0a^`, before `docs/` was
deleted) and recorded two template stubs as a blocker. **That is void.** In the published version
Sections 7 and 8 are fully written, and the appendix runs to A.12. Any claim in this plan sourced
from the `.tex` must be re-checked against arXiv before it is acted on. The `.tex` is useful for one
thing only: it is the editable source nearest to the published text.

### 11.2 Already published -- eight items, not four

The central finding of the read-through. Each of these is in the published paper and cannot be sold
as new.

1. **ESV's structured form loses to free-form judging.** The paper's own headline negative result.
   Abstract: *"Free-form adjudication by the same checker beats ESV by 0.6, 3.7 and 9.2 points."*
   Table 1: 94.1 vs 93.5, 66.0 vs 62.3, 36.7 vs 27.5. Table 3: `ESV vs. Judge` 0/7, 4/40, 2/73.
   Section 7: *"the recommendation is free-form judging by a stronger model."* Figure 4 draws
   judge-select up and to the left of ESV on all three. **A restatement, not a result.**
2. **Eq. (2) itself**, in "When a verdict is worth acting on", in the same algebraic form, with the
   same `rho(v_m)/rho(v_c)` and the same dev-split estimation of `p(v)`.
3. **The bars and the Lambda ladder for one checker.** `p(v)` = 9.7 / 51.1 / 77.8% on the GSM8K dev
   split gives bars 32.4 (3-1), 9.7 (2-1-1), 1.0 (tie). Table 6 gives TPR/FPR/precision and both
   Lambda flavours for self-check (1.6 / 1.3 / 1.1) and gpt-oss-120b (47.5 / 11.8 / 48.9). Figure 2
   plots them against the bars with the shaded no-overturn region.
4. **The capability claim** -- in the title and the abstract.
5. **The split-conditioned bar, re-estimated per benchmark. Appendix Table 7.** This is the one that
   hurts. Table 7 is `n`, bar, overturns and F/B **per vote split per benchmark**, with the bar
   *"re-estimated on that benchmark's own candidates and conditioned on the whole split rather than
   on the majority's vote count alone."* The published bars are GSM8K 51.9 / 6.3 / 0.2 / 0.7,
   MATH-500 27.9 / 3.4 / 2.2 / 1.2 / --, JEEBench 3.6 / 2.5 / 0.6 / 1.0 / 1.5. **Our `audit_eq2.py`
   in `all` mode reproduces these** (MATH-500 3-1 = 27.9 exactly). N2 and N3 below are therefore
   demoted from "new" to "already done descriptively".
6. **A maj@8 argument by subsampling.** Appendix A.8, "What more samples would buy": maj@k for
   k=1..4 is 85.1/84.7/87.9/88.5 (GSM8K), 51.6/51.8/54.9/56.4 (MATH-500), 20.5/21.0/23.1/24.0
   (JEEBench); the fourth sample is worth +0.60, +1.41, +0.91 on concave curves. Reported honestly
   as an extrapolation. **This is why skipping maj@8 is defensible** -- but the new paper cannot
   present the same argument as its own.
7. **The clustered bootstrap.** Appendix A.3: 5,000 resamples over the 198/244/193 **source
   problems**, absorbing both the `P`/`P'` pairing and sharing across solvers. 95% clustered
   intervals are already published for ESV and judge-select. Our out-of-sample table must use the
   same resampling unit, not a fresh convention.
8. **The ESV-then-judge cascade.** Table 3 has a `Cascade vs. Judge` block (0/2, 2/3, 2/2; p = 0.50,
   1.00, 1.00) and Table 2's ablation has a `+ free-form fallback on abstain` row. The obvious
   "fall back to free-form when ESV abstains" move is run and reported as a wash.

### 11.3 What is actually new, stated honestly against 11.2

| # | new in the ICML paper | what the workshop already had | status |
|---|---|---|---|
| N1 | Lambda of the **selection**, `P(picked\|right)/P(picked\|wrong)` | Lambda of the SOUND **verdict** only (Table 6) | **new** |
| N2 | bar conditioned on the split pattern | **already in Table 7** | **demoted** |
| N3 | bars fitted per benchmark | **already in Table 7** | **demoted** |
| N4 | **7 checkers** spanning Lambda 1.6-45, so capability is a trend, not a contrast | 2 conditions: self and gpt-oss-120b | **new** |
| N5 | **out-of-sample**: dev pairs fit the bar, the sign is committed, test pairs score it | Table 7 compares Lambda against the bar **in-sample and after the fact** | **new, and the paper** |
| N6 | **CVS**: Eq. (2) applied as a gate that decides what to commit | Eq. (2) used to explain which overturns were licensed, never to gate one | **new, and the paper** |
| N7 | Lambda measured per evidence configuration | `Lambda_{S+F}` computed assuming independence -- but Section 7 **already calls it an upper bound** and argues the approximation never favours the conclusion | **weakened to a refinement** |
| N8 | **checker-alone** as a comparator, with dollar cost | named in Section 7 as a missing control and in Section 8 as next work; never run | **new, and explicitly owed** |

**N5 and N6 carry the paper.** The difference from Table 7 is the difference between a diagnostic and
a decision rule: Table 7 counts, after the fact and on the same data it was fitted to, how many of
ESV's overturns fell where the bar would have licensed them. CVS fits the bar on held-out pairs,
commits a sign per bucket in advance, and is scored on pairs it never saw. That is the claim Table 7
cannot make and the one a reviewer will care about.

N4 and N8 are the empirical body. N1 is the technical correction that makes the law usable: a
selection rule needs the likelihood ratio of *being picked*, not of *being called sound*.

### 11.4 Section 8 of the published paper is our agenda, verbatim

> *"Next we will run the matched-compute and checker-alone baselines, replicate across seeds, vary
> checker size within one model family to separate strength from independence, audit the pairs with
> human annotators, and test the criterion beyond mathematics."*

| promised | state |
|---|---|
| checker-alone baseline | **done** -- 21/21 cells, three benchmarks, with cost |
| vary checker size within one family | **partly done** -- gemma-3-12b/27b and gpt-oss-20b/120b are same-family pairs on the ladder |
| matched compute (maj@8) | **not done** -- skipped; A.8's subsampling argument stands in |
| replicate across seeds | **not done** -- one sample set per instance, as in the workshop |
| human annotation of pairs | **not done** -- A.2's 19-pair hand audit is all there is |
| beyond mathematics | **not done** |

Writing the ICML paper as "we did what Section 8 said we would" is a clean framing, and two of the
six are genuinely delivered. The Limitations section must say plainly which four are not.

### 11.5 Defects not to inherit

- **"Self-check ESV lowers accuracy on all three benchmarks."** Appendix Table 2 gives JEEBench
  `-2.2, p = 0.078`. Say "on two of three, and directionally on the third".
- **Numbering drift.** The Method section defines the strict rule as Eq. (3); Appendix A.4 refers to
  *"the strict form of Eq. (4)"* and Table 7's caption says the bar is *"from Eq. (3)"* when Eq. (2)
  is the threshold law. Three references, two wrong.
- **The published arXiv version still carries the anonymous link** `anonymous.4open.science/r/
  Project_structural-perturbations-esv-09E7/` and the sentence *"the de-anonymized link will replace
  the one above in the camera-ready version"*, in a version that names all four authors. Re-issue the
  link for the new venue and drop the review-contingent language.
- **The checker is also a dataset verifier.** gpt-oss-120b accepted every perturbed pair *and* checks
  them. The workshop handles this honestly by reporting originals separately (Table 8). In the new
  paper it becomes a *strength*: six of the seven checkers had no construction role, so acceptance
  filtering is a controlled variable rather than a caveat. Keep gpt-oss-120b flagged in the ladder.
- **GSM8K uses three solvers (1,170 instances)** including qwen-2.5-7b-instruct, since delisted;
  MATH-500 (976) and JEEBench (772) use two. Our grid is the two-solver pool throughout, so GSM8K is
  792 here against 1,170 there. Every GSM8K number will differ and the setup section must say why.
- **A prior note in this plan called "32.4 vs 51.9" a threshold inconsistency. Half-retracted.** Both
  numbers are in the published paper and it explains them: 32.4 is the vote-count bar from the GSM8K
  dev-split `p(v)`, 51.9 is the same split's bar re-estimated on all GSM8K candidates and conditioned
  on the full split pattern. Different estimators, both labelled. Not a bug. The plan's earlier
  claim that "51.9 appears nowhere" was true of the stale `.tex` and false of the published paper.
- `audit_eq2.py` calls the split-conditioned bar the "Table 9 convention". In the published paper it
  is **Table 7**. Fix the comment.
- The commented-out author block in `docs/paper/main.tex` carries real names and institutional
  emails, and is in git history. Still relevant to the undecided history scrub.

### 11.6 Numbers our data must reconcile with

| quantity | published | ours |
|---|---|---|
| MATH-500 maj@4 | 56.4% (976) | 56.4% (976) -- **matches** |
| JEEBench maj@4 | 24.0% (772) | 24.0% (772) -- **matches** |
| GSM8K maj@4 | 88.5% (1,170, 3 solvers) | 86.2% (792, 2 solvers) |
| MATH-500 3-1 bar | 27.9 (Table 7) | 27.9 (`audit_eq2.py --fit all`) -- **matches** |
| GSM8K 3-1 bar | 51.9 (Table 7) | 69.8 (two-solver pool) |
| JEEBench 3-1 bar | 3.6 (Table 7) | 3.6 -- **matches** |
| JEEBench judge-select | 36.7% | CVS 37.4% frozen, gpt-oss-120b |
| disagreement rate | 25.9 / 61.6 / 89.9% | 30.1 / 61.6 / 89.9% (GSM8K: solver mix) |
| headroom (pass@4 - maj@4) | 6.1 / 12.4 / 17.9 | matches on MATH-500 and JEEBench |

MATH-500 and JEEBench agreeing to the decimal, including the Table 7 bars, is a strong integrity
check: the two papers share those stored records. Every GSM8K divergence traces to the dropped third
solver.

### 11.7 Section-by-section: current role -> planned action

Against the **published** structure.

| # | section | what it currently does | action |
|---|---|---|---|
| - | Title | *"Verification Beats Voting, If the Verifier Is Stronger"* | **REPLACE.** Cannot be reused; see Section 2 |
| - | Abstract | ESV's gains, then the negative result, then the capability claim | **REWRITE** around the threshold, per Section 3 |
| 1 | Introduction | R1-R3 requirements, Eq. (1) bounds, four ESV contributions | **REWRITE.** Keep R1-R3 verbatim as framing -- they still bind. Replace the contributions with N1/N4/N5/N6/N8 |
| 2 | Related Works | five themes: aggregation, self-correction, learned verifiers, perturbation, test-time compute | **RESTRUCTURE** to four per Section 7; add the 2026 papers. The self-correction paragraph already claims our capability finding -- extend it to the ladder |
| 3 | Preliminaries | candidates, selection task, R1-R3, Eq. (1), **Eq. (2)**, perturbation pairs | **KEEP AND PROMOTE.** Eq. (2) moves from a preliminary to the subject. Add the Lambda(selection) vs Lambda(verdict) distinction here |
| 4 | Method | pair construction protocol, ESV's three stages, methods compared, Figure 1 | **SPLIT.** Construction -> Setup. ESV -> one paragraph of prior work with Table 1 cited. New method = CVS: the two Lambda flavours, split-conditioned fitting, the three modes, the dev/test pair holdout |
| 5 | Experimental Setup | datasets, models, baselines, metrics, implementation | **EXTEND** with the seven-checker ladder, the pair-level dev/test split (`DEV_MAX_PAIR = 60`), the fitting modes, and `--verifier-reasoning` per checker |
| 6 | Results | main (Table 1), ablation (Table 2), analysis: why the structured form loses, Figure 2, perturbation arms, cost | **REBUILD.** Order: (a) out-of-sample prediction, (b) the ladder and the scissors, (c) select-or-solve with dollar cost, (d) the miss decomposition. ESV's own numbers survive as a cited baseline row |
| 7 | Discussion and Limitations | fully written: what the results support, the Lambda_{S+F} upper bound, the checker-alone debt, the acceptance filter, seeds | **REWRITE.** The checker-alone debt is paid; the Lambda_{S+F} argument is superseded by measurement. New limitations: maj@8 still unrun, one seed, math only, the gate's sign flip |
| 8 | Conclusion and Future Work | fully written; the future-work list is our agenda (11.4) | **REWRITE.** Say which items of that list this paper delivers |
| A.1 | Code and data | anonymous link, 140MB inventory, Apache 2.0 | update; decide git tracking of the ~400MB of records |
| A.2 | Datasets | pair counts, acceptance, formats, held-out split, excluded originals | keep; add the dev/test **pair** convention and the two-solver pool |
| A.3 | Exact tests and confidence intervals | McNemar table, clustered bootstrap, 95% intervals | keep; extend the same bootstrap to the out-of-sample table |
| A.4 | Decisions, selection quality, checker rates | Tables 4-6, judge-select precision and NONE rates | keep Table 5 (selection quality); Table 4 becomes ESV-as-prior-work |
| -- | Table 7 | split-conditioned bars and overturns | **PROMOTE to the body** as the in-sample baseline the out-of-sample table improves on |
| A.5 | Perturbation arms and answer formats | accuracy by arm, format breakdown | **EXTEND** -- three benchmarks of power now |
| A.6 | Error attribution | ESV labels vs the trap, Table 10 | keep as ESV prior work; the one thing the structured form bought |
| A.7 | Supporting figures and tables | Figures 1-3, Table 11 (what each method may see) | keep; add a CVS row to Table 11 |
| A.8 | Compute | Table 12 tokens, Figure 4, the maj@8 subsampling argument, gate economics | **EXTEND** to dollar cost per 1,000 instances including checker-alone. Cite A.8's maj@8 argument, do not re-derive it |
| A.9 | Large solvers | Qwen-72B / Mistral-Small-24B / Llama-3.3-70B at 96.9% maj@4, 2.1 points of headroom | keep, 4 lines. Note this is why the solver pool is small |
| A.10 | Verification transcripts | two self-check failures from the GSM8K dev split | keep |
| A.11 | Prompts and decoding | the two prompts under test, in full | keep |
| A.12 | Prompt note | the bare-option-letter bug | keep; add the GSM8K USC resolver note (the 2026-11-04 file predated the value fallback) |

---

## 12. Results, all three benchmarks (frozen as of 2026-12-17)

Every number below regenerates offline from stored records. Source file is named per block. The
experimental grid is closed: 42/42 primary cells (3 benchmarks x 7 checkers x 2 solvers), 10,731 ESV
and 10,731 judge-select calls, `usage` populated on all 50,668 stored calls. See `DATA_INVENTORY.md`.

**Re-scored 2026-12-17.** Every MATH-500 figure below post-dates the `\(x\)` / `\[x\]` normalizer
fix (Section 12.9). GSM8K and JEEBench are unaffected -- their answers are integers and option
letters, so no math delimiter ever appears. Pre-fix MATH-500 numbers are in
`results/_backup_math500_rescore_20261217/`.

**Which pool, which mode.** The primary fit is `frozen`: the bar is fitted on dev pairs
(`pair_id < 60`) and scored on test pairs only. `all` is in-sample and diagnostic. Numbers below are
`frozen` unless the block says otherwise. The solver pool is `{gemma-3-4b-it, mistral-nemo}`
throughout, which is why GSM8K differs from the workshop's three-solver figures (11.6).

### 12.1 Headline: CVS vs CoT maj@4, 21 primary cells, frozen mode

Source: `results/audit/all3.<checker>.md`, `## Mode frozen` -> `### A4`.

| benchmark | checker | n | maj@4 | ESV v3 | judge | **CVS** | delta | F | B | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| gsm8k | llama-3.1-8b | 552 | 87.0 | 87.0 | 82.4 | **87.1** | +0.1 | 3 | 2 | 1.000 |
| gsm8k | gemma-3-12b | 552 | 87.0 | 87.9 | 90.0 | **89.1** | +2.1 | 15 | 3 | 0.008 |
| gsm8k | mistral-small-24b | 552 | 87.0 | 87.0 | 88.6 | **89.5** | +2.5 | 21 | 7 | 0.013 |
| gsm8k | gpt-oss-120b | 828 | 87.8 | 92.5 | 93.1 | **92.4** | +4.6 | 39 | 1 | 0.000 |
| gsm8k | gemma-3-27b | 552 | 87.0 | 87.0 | 91.3 | **91.8** | +4.8 | 28 | 1 | 0.000 |
| gsm8k | gpt-oss-20b | 552 | 87.0 | 92.2 | 92.9 | **92.6** | +5.6 | 32 | 1 | 0.000 |
| gsm8k | qwen3-14b | 552 | 87.0 | 91.7 | 92.9 | **92.6** | +5.6 | 31 | 0 | 0.000 |
| math500 | llama-3.1-8b | 736 | 55.7 | 55.4 | 51.8 | **55.2** | -0.5 | 6 | 10 | 0.454 |
| math500 | mistral-small-24b | 736 | 55.7 | 56.5 | 59.1 | **59.2** | +3.5 | 44 | 18 | 0.001 |
| math500 | gemma-3-12b | 736 | 55.7 | 57.1 | 61.1 | **60.6** | +4.9 | 48 | 12 | 0.000 |
| math500 | gemma-3-27b | 736 | 55.7 | 56.8 | 62.8 | **62.1** | +6.4 | 57 | 10 | 0.000 |
| math500 | qwen3-14b | 736 | 55.7 | 61.3 | 65.4 | **64.3** | +8.6 | 66 | 3 | 0.000 |
| math500 | gpt-oss-120b | 736 | 55.7 | 62.2 | 65.9 | **65.1** | +9.4 | 69 | 0 | 0.000 |
| math500 | gpt-oss-20b | 736 | 55.7 | 62.6 | 65.8 | **65.1** | +9.4 | 70 | 1 | 0.000 |
| jeebench | llama-3.1-8b | 532 | 25.4 | 22.7 | 23.3 | **23.7** | -1.7 | 15 | 24 | 0.200 |
| jeebench | mistral-small-24b | 532 | 25.4 | 25.0 | 25.2 | **25.8** | +0.4 | 36 | 34 | 0.905 |
| jeebench | gemma-3-12b | 532 | 25.4 | 24.1 | 26.9 | **26.3** | +0.9 | 30 | 25 | 0.590 |
| jeebench | gemma-3-27b | 532 | 25.4 | 24.4 | 26.1 | **26.3** | +0.9 | 11 | 6 | 0.332 |
| jeebench | qwen3-14b | 532 | 25.4 | 28.9 | 34.8 | **34.8** | +9.4 | 60 | 10 | 0.000 |
| jeebench | gpt-oss-20b | 532 | 25.4 | 29.5 | 36.8 | **36.8** | +11.4 | 62 | 1 | 0.000 |
| jeebench | gpt-oss-120b | 532 | 25.4 | 29.3 | 37.4 | **37.4** | +12.0 | 64 | 0 | 0.000 |

**15 of 21 significant wins, 0 significant losses.** (An earlier note in this plan said 14; that
undercounted. The frozen-mode table above is the source of record.)

**Judge-select beats ESV v3 in 19/21 cells; CVS beats ESV v3 in 19/21.** The two exceptions to the
first are *both* llama-3.1-8b (GSM8K 87.0 vs 82.4, MATH-500 54.6 vs 50.7), and they are not noise:
ESV's strict-SOUND rule refuses to commit where no candidate is clean, which protects against a weak
checker in the same way the Eq. (2) gate does. **The structured form is a crude gate.** That reading
is worth a paragraph -- it connects the workshop's negative result to this paper's positive one,
since CVS is what you get when you replace an implicit, uncalibrated brake with a calibrated one.
The two exceptions to the second are both 0.1pp (GSM8K gpt-oss-120b, MATH-500 llama) and are noise.

The two negative cells are both llama-3.1-8b, the weakest checker, and neither is significant. That
is the gate working: ungated judge-select on those cells is 82.4 / 50.7 / 23.3 against maj@4's
87.0 / 55.2 / 25.4, so free-form adjudication by a weak checker is actively harmful and CVS absorbs
most of the harm. On GSM8K llama the protection is measurable: **CVS vs judge-select 52/8,
p < 0.001** (`all` mode, `matrix.md`).

### 12.2 Lambda ladder and the licensing rate

Source: `results/audit/matrix.md` section 3 (`all` pool, full n).

| checker | Lambda gsm8k | Lambda math500 | Lambda jeebench | licensed/attempted (math500) |
|---|---|---|---|---|
| llama-3.1-8b | 1.5 | 1.6 | 1.5 | 83/221 (38%) |
| mistral-small-24b | 4.9 | 3.5 | 1.9 | 221/252 (88%) |
| gemma-3-12b | 5.2 | 5.1 | 2.0 | 172/194 (89%) |
| gemma-3-27b | 8.2 | 5.7 | 1.8 | 187/209 (89%) |
| qwen3-14b | 16.3 | 22.1 | - | 116/129 (90%) |
| gpt-oss-20b | 19.4 | 32.0 | 62.2 | 124/124 (100%) |
| gpt-oss-120b | 25.9 | 45.2 | 333.1 | 113/113 (100%) |

Lambda here is the **selection** likelihood ratio (N1), not the workshop's verdict LR. The ladder is
monotone in capability on GSM8K and MATH-500 and spans 1.5 to 333. The licensing rate is the
mechanism: a weak checker is forbidden most of its overturns (38%), a strong one all of them (100%).

**Split-conditioned bars, 3-1 split:** GSM8K 69.8 / MATH-500 27.9 / JEEBench 3.6 -- monotone in
benchmark difficulty, because a 3-1 majority on an easy benchmark is a much stronger prior.
MATH-500 and JEEBench match the published Table 7 exactly (11.6).

### 12.3 The centrepiece: out-of-sample prediction

Source: `results/audit/predict_vs_outcome.md` (primary, no shrinkage) and
`predict_vs_outcome.jeffreys.md` (sensitivity).

Fit the bar and Lambda on dev pairs, commit a sign per (checker, benchmark, vote split) bucket,
score on test pairs the fit never saw.

| subset | all | predicted act | predicted forbid |
|---|---|---|---|
| every scored bucket | 70/86 = 81% | **58/62 = 94%** | 12/24 = 50% |
| **outcome significant (p<0.05)** | **41/44 = 93%** | **38/39 = 97%** | 3/5 = 60% |
| outcome not significant | 29/42 = 69% | 20/23 = 87% | 9/19 = 47% |

7 buckets had an undefined bar (dev half held no correct challenger in that split: division by zero,
not a forbid) and are excluded rather than scored as misses; 5 were exact ties. Per-cell: 19/21.

**Clustered bootstrap (DONE 2026-12-17).** 5,000 resamples of the 455 held-out source problems
(GSM8K 138, JEEBench 133, MATH-500 184), seed 2026, matching published Appendix A.3's convention.
The draw is made once per benchmark and applied to every bucket of that benchmark, so the fact that
all seven checkers read the same pairs is carried into the interval rather than averaged away.
Dev-fitted predictions are held fixed, since the prediction is pre-registered and what is being
resampled is the outcome it is scored against.

| quantity | point | 95% interval | full range |
|---|---|---|---|
| sign accuracy, all scored buckets | 70/86 = 81% | [74%, 86%] | 69-92% |
| precision when the rule licenses | 58/62 = 94% | [85%, 95%] | 81-98% |
| precision when licensed **and** significant | 38/39 = 97% | [97%, 97%] | 95-100% |

The third interval collapses onto one value because the statistic is coarse, not because anything is
broken: those 39 buckets carry nets of +6 to +34, so resampling the pairs beneath them almost never
flips a sign and 97% of resamples return the identical count. Report the full range beside it.

The one-sided binomial (p = 1.60e-09) is kept in the output only because readers expect it, and is
labelled anti-conservative. **Quote the bootstrap interval, not the binomial.**

**The asymmetry is the honest story.** Act-predictions are 92% reliable; forbid-predictions are 54%,
barely better than a coin. The rule is good at saying "this overturn will help" and poor at saying
"this one will hurt". Ten of the nineteen forbid-misses are buckets where the gate forbade an
overturn that would in fact have helped -- a cost in missed fixes, not in damage.

**Margin sweep** (reported as a sweep, never fitted):

| m (act only when L > m x bar) | licensed | helped | hurt | precision |
|---|---|---|---|---|
| 1.00 | 63 | 58 | 5 | 92.1% |
| 1.10 | 59 | 56 | 3 | 94.9% |
| **1.25** | 55 | 54 | 1 | **98.2%** |
| 1.50 | 52 | 51 | 1 | 98.1% |
| 2.00 | 48 | 47 | 1 | 97.9% |
| 3.00 | 41 | 40 | 1 | 97.6% |

**No value of m drives the harmful count to zero.** One bucket (MATH-500, llama-3.1-8b, 2-2,
L/bar = 3.85x, net -4, p = 0.125) survives every margin to 3x and still hurts. The paper must not
claim the rule never licenses a harmful overturn. An earlier note in this plan claimed 1.25x gave
37/37 = 100% precision; that was the two-benchmark table, before MATH-500 entered.

**Miss decomposition, 16 misses** (the 7 undefined-bar buckets are reported separately and are not
counted as misses). **13 of the 16 are buckets whose own outcome is not significant.** The three
genuine failures are all within 1.4x of the threshold:

| benchmark | checker | split | predicted | L/bar | net | p |
|---|---|---|---|---|---|---|
| jeebench | llama-3.1-8b | 2-1-1 | act | 1.07x | -12 | 0.036 |
| gsm8k | gemma-3-12b | 2-1-1 | forbid | 0.73x | +9 | 0.022 |
| jeebench | gemma-3-27b | 1-1-1-1 | forbid | 0.92x | +9 | 0.035 |

**The line for the paper: within 2x of the threshold, 15/24 = 62%. Beyond it, 55/62 = 89%.** Two
noisily estimated quantities compared against each other should be unreliable exactly at their
boundary, and they are.

**Jeffreys sensitivity.** Haldane-Anscombe (+0.5 per cell) removes all 7 undefined bars; sign
accuracy 78/93 = 84%, act-precision 66/70 = 94%. **The significance-conditioned row is identical
under both estimators (41/44 = 93%, act 38/39 = 97%)** -- shrinkage moved only noise buckets. This is
the robustness statement; the estimator is a reporting choice, not a result.

### 12.4 Select-or-solve: the C1 scissors

Source: `results/audit/c1_map.md`.

Solver pool ceiling (pooled pass@4): GSM8K 93.3%, MATH-500 68.8%, JEEBench 41.7%.
Checker solve-alone accuracy spans 9.6% (llama-3.1-8b on JEEBench) to 95.5% (qwen3-14b on MATH-500).

**Of 42 (benchmark, checker, solver) cells: 33 out of scope, 6 voting-wins, 3 crossover.**

| regime | n | meaning |
|---|---|---|
| out of scope | 33 | the checker solves at or above the solver pool's pass@4 -- even a perfect selector loses to asking it directly |
| voting wins | 6 | the checker solves worse than maj@4 -- selection is not needed; the only job is not to break the vote |
| **CROSSOVER** | **3** | the checker sits between maj@4 and pass@4 -- selection must earn its place |

The three crossover cells, with the share of the oracle gap selection must capture. `needs` is
`(checker_alone - maj@4) / (pass@4 - maj@4)`: where the checker already sits on the ladder from the
vote to the oracle, and therefore the share of the gap selection must capture merely to draw level
with asking the checker directly.

| benchmark | checker | solver | checker solves | maj@4 | pass@4 | needs |
|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b | mistral-nemo | 93.2% | 83.6% | 93.4% | 97% of gap |
| jeebench | gemma-3-12b | gemma-3-4b-it | 43.8% | 31.6% | 50.5% | 64% of gap |
| jeebench | mistral-small-24b | gemma-3-4b-it | 47.4% | 31.6% | 50.5% | 84% of gap |

**Boundary caveat, and the paper must state it.** Before the 2026-12-17 re-score this tally was
32 / 6 / 4, the fourth crossover being MATH-500 `mistral-small-24b x gemma-3-4b-it`. That cell
flipped only because the checker's accuracy moved 77.0 -> 77.3% on a single instance and the solver's
pass@4 is also 77.3%: `c1_map.py` classifies with `a < p4`, so an exact tie falls to "out of scope".
The flip is a knife-edge artifact of one answer, not a change of regime. Report that cell as a tie
rather than letting a strict inequality decide it, and do not quote 3 versus 4 as if it were a
finding.

**This is the paper's most uncomfortable number and it must be stated plainly.** The regime where
selection is *needed* (weak checker) and the regime where it is *possible* (strong checker) barely
intersect. Two of the three crossover cells require capturing 84-97% of the oracle gap, which no
selector achieves. **The scissors replicate on all three benchmarks**, which makes them a finding
about verified selection rather than an artifact of one benchmark.

Framing: this does not kill CVS. It relocates it. CVS is for the case where the checker *cannot* be
called on every instance -- not because it is weak, but because calling it n times costs n times as
much. The gate is a budget instrument, and 12.5 is where that argument is settled or lost.

### 12.5 Cost (Table 8) -- SCRIPTED 2026-12-17

Source: `analysis/cost_table.py` -> `results/audit/cost.md`. Dollars per 1,000 instances at
OpenRouter list prices frozen in the script (recorded 2026-12-17, all nine models), so the table
regenerates offline with no key. Every figure is an upper bound: a provider routing to a cheaper
endpoint pays less. CVS is charged exactly what judge-select is charged, because Eq. (2) is applied
offline to picks already made -- that row is what makes the method's central cost claim checkable.

| benchmark | checker | gate open | maj@4 | ESV v3 | judge-select / **CVS** | **checker alone** |
|---|---|---|---|---|---|---|
| gsm8k | gemma-3-12b | 30% | $0.16 | $0.24 | **$0.19** | **$0.06** |
| gsm8k | gpt-oss-120b | 27% | $0.10 | $0.34 | **$0.20** | **$0.16** |
| gsm8k | qwen3-14b | 30% | $0.16 | $0.37 | **$0.28** | **$0.21** |
| math500 | llama-3.1-8b | 62% | $0.32 | $0.60 | **$0.45** | **$0.53** |
| math500 | gpt-oss-20b | 62% | $0.32 | $0.72 | **$0.48** | **$0.21** |
| math500 | gpt-oss-120b | 62% | $0.32 | $1.14 | **$0.76** | **$0.53** |
| math500 | qwen3-14b | 62% | $0.32 | $0.97 | **$0.94** | **$0.72** |
| jeebench | llama-3.1-8b | 90% | $0.52 | $0.96 | **$0.77** | **$0.85** |
| jeebench | gpt-oss-20b | 90% | $0.52 | $1.29 | **$0.91** | **$0.42** |
| jeebench | gpt-oss-120b | 90% | $0.52 | $2.12 | **$1.58** | **$1.26** |

Full 3 x 9 table in `results/audit/cost.md`. A solver appearing as its own self-checker has no
checker-alone run, so that cell is blank rather than $0.00.

**The result that has to be reported: for gpt-oss-20b on MATH-500, checker-alone is cheaper AND 30
points more accurate than CVS** ($0.21 vs $0.48; 95.3% vs 65.1%). Same story on JEEBench
($0.42 vs $0.91; 94.8% vs 36.8%). The only cells where CVS is *both* cheaper and better are
**llama-3.1-8b on MATH-500 ($0.45 vs $0.53) and on JEEBench ($0.77 vs $0.85)** -- and those are
precisely the cells where CVS's gain over maj@4 is -0.5 and -1.7 points.

**Two corrections to earlier notes in this plan.** The ad-hoc scratchpad figures quoted before
(MATH-500 llama CVS $0.28) were wrong; the script charges the full 4-sample solver baseline to every
arm, which the ad-hoc pass did not, and the script is now the source of record. And ESV v3 is
consistently *dearer* than judge-select (1.3-1.5x on the checker call), which corroborates the
workshop's Figure 4 on the dollar axis rather than the token axis.

**So the budget argument does not survive in its simple form on this grid, and the paper must say so.**
What survives is narrower: CVS is the right instrument when the checker's per-instance cost is high
relative to the solver's *and* its solve accuracy does not dominate the pool's ceiling. On this grid
that is two cells, both llama. A grid with a genuinely expensive checker (a frontier API model against
a local solver pool) is where the argument would be tested, and we have not run it.

### 12.6 Does the gate rescue a weak checker? (self-check rung)

Source: `results/audit/gated_selection.frozen.md`, now including the self-check arm from the
2026-12-16 top-up (1,533 judge-select calls: GSM8K 238, MATH-500 601, JEEBench 694).

| benchmark | checker | n | Lambda | maj@4 | ungated | **GATED** | gated - maj@4 | p |
|---|---|---|---|---|---|---|---|---|
| gsm8k | gemma-3-4b-it (self) | 545 | 2.3 | 87.3% | 85.0% | **88.6%** | +1.3 | 0.039 |
| gsm8k | mistral-nemo (self) | 552 | 1.7 | 89.5% | 87.7% | **89.3%** | -0.2 | 1.000 |
| math500 | gemma-3-4b-it (self) | 368 | 1.9 | 44.3% | 38.3% | **45.1%** | +0.8 | 0.648 |
| math500 | mistral-nemo (self) | 368 | 1.4 | 66.0% | 64.7% | **65.2%** | -0.8 | 0.629 |
| jeebench | gemma-3-4b-it (self) | 532 | 1.4 | 25.6% | 22.9% | **26.3%** | +0.8 | 0.424 |
| jeebench | mistral-nemo (self) | 532 | 1.3 | 33.6% | 30.5% | **33.8%** | +0.2 | 1.000 |
| gsm8k | gpt-oss-120b | 828 | 27.3 | 87.8% | 92.5% | **92.1%** | +4.3 | 0.000 |
| math500 | gpt-oss-120b | 736 | 23.3 | 55.2% | 61.3% | **60.6%** | +5.4 | 0.000 |
| jeebench | gpt-oss-120b | 532 | 54.2 | 25.4% | 29.3% | **29.3%** | +3.9 | 0.000 |

**This is the cleanest statement of what the gate does.** At Lambda ~ 1.3-2.3 the ungated checker
loses 1.3 to 6.0 points against the vote; the gate recovers essentially all of it (5 of 6 self-check
rows are within 0.8 points of maj@4, none significantly below). At Lambda ~ 23-54 the gate costs
0.0 to 0.7 points against ungated. **The gate is cheap insurance: it gives up almost nothing when
the checker is strong and prevents almost all the damage when it is weak.** It closes 4-19% of the
oracle gap with a weak checker and 22-69% with a strong one.

This is also the self-check rung the workshop asked for, at the Lambda ~ 1 extreme, and it extends
the workshop's published self-check Lambda (1.6 / 1.3 / 1.1) with a selection arm it did not have.

### 12.7 Analysis debts, explicit

- [x] **Clustered bootstrap for the out-of-sample table.** DONE 2026-12-17: 5,000 resamples over the
      455 held-out source problems, drawn once per benchmark so the shared-pair correlation carries.
      See 12.3. The binomial is retained but explicitly labelled anti-conservative.
- [x] **`analysis/cost_table.py`.** DONE 2026-12-17; see 12.5 and `results/audit/cost.md`.
- [ ] **Cross-checker transfer of the bar** (Move B): fit on checker A, apply to B held out. Not run.
- [ ] Per-cell predictor is degenerate (19/21 with YES for nearly every cell) and is labelled as such
      in the script. Either redefine it or drop it; do not report it as evidence.
- [x] Candidate-normalizer sweep: DONE and FIXED 2026-12-17. Prevalence was 13 of 601 MATH-500
      gate-open instances; see 12.9.
- [ ] Verify 2510.02377's exact score form.
- [ ] **ICML dual-submission policy** against AgenticSE's archival status and the arXiv posting.
      Open for several sessions and it gates submission.

### 12.8 Provenance notes for the reproducibility appendix

- `verifier_reasoning` is not recorded in `esv3_records` metadata. `checker_alone.json` records it
  and is correct throughout (`default` for non-reasoning checkers, `medium` for `openai/gpt-oss-*`).
  Stored `usage` has no reasoning-token field, so the verification runs' setting cannot be confirmed
  from disk. Provenance gap, not a results gap.
- 127 of 26,880 verifier calls (0.47%) are truncated or partial, concentrated on llama-3.1-8b
  (34 on a single JEEBench cell).
- The GSM8K self-check file was written 2026-11-04, before `usc_choice` gained its value fallback;
  all 238 of its USC calls had `selection: None`, so GSM8K's USC arm had been scored under a
  different resolution rule than MATH-500's and JEEBench's. The 2026-12-16 top-up re-decided them
  onto the current rule (164 label, 62 value, 9 unresolved, 3 ambiguous). Net effect is a wash:
  2 fixed, 2 broken, pooled GSM8K USC 87.6% before and after. Worth one sentence; ESV verdicts were
  unchanged on every instance.
- `provider_sort: price` is recorded on several runs where `throughput` was intended. Wall-clock
  only; no effect on results.

### 12.9 The MATH-500 normalizer fix (2026-12-17)

**What was wrong.** `expression_answers.normalize()` stripped `$...$` but not the LaTeX math-mode
delimiters `\(x\)` and `\[x\]`. Two consequences, both MATH-500 only -- GSM8K and JEEBench answer with
integers and option letters, so no delimiter ever appears, and both are byte-identical after the fix.

1. **Mis-scoring.** A committed answer such as `\[(a+5)(b+2)\]` was compared against gold
   `(a+5)(b+2)` as a string and scored wrong, so the arm that committed it was penalised for being
   right. 141 arm-outcomes were stored as incorrect and are actually correct, **all in that
   direction, none the other way**: ESV 58, judge-select 72, USC 11 across the seven checker files,
   which deduplicates to 11 / 13 / 11 distinct (solver, instance) pairs.
2. **Manufactured disagreement.** `\(X\)` and `X` were distinct dict keys, so they became two
   candidates. That split a vote the solver never split. 13 of 601 MATH-500 gate-open instances
   (2.16%) were affected; **5 of the 13 landed in the 3-1 bucket**, which is where the bar is most
   sensitive. On 8 of the 13 every candidate collapsed to one, meaning the disagreement gate should
   never have opened at all.

Worked example, `142_original` / mistral-nemo: candidates were
`[(a+2)(b+2), (a+10)(b+1), \[(a+5)(b+2)\], (a+5)(b+2)]` -- a 1-1-1-1 split with the last two being
the same answer, one flagged correct and one flagged wrong. ESV picked index 2 and was scored wrong
for committing the right answer in display math. After the fix it is a 2-1-1 split, the correct
candidate holds 2 votes, and both ESV and judge-select score correct.

**The fix.** `_strip_math_delimiters()` in `src/expression_answers.py` unwraps `\(x\)` and `\[x\]`
only as a matched pair around the whole answer, never as interior tokens, because both sequences
occur inside legitimate answers: `\\[2pt]` is a matrix row separator and `(-\infty,0]` is an interval.
A mismatched pair such as `\(a\) + \(b\)` is refused rather than mangled.

**Records re-scored, not just the code.** The analysis reads stored `correct` flags, so fixing the
function alone would have changed nothing. A one-off migration re-normalized candidates and
`cot_answers`, re-derived every correctness flag from gold, merged collapsed candidates keeping the
first representative in sample order (which is what the pipeline would have shown the checker had
grouping been right), dropped the duplicate's verifier check with it, and remapped every method's
`chosen` index. Where merging left one candidate the committed answer reverts to the majority and the
instance is marked `gate_reopened_in_error`; **the verifier call is kept on disk, because it was
really made and really billed.** The migration is idempotent -- a second run reports zero changes.

Backup of the pre-fix state: `results/_backup_math500_rescore_20261217/` (114 MB).

**Effect on conclusions: none.** maj@4 on MATH-500 goes 55.2 -> 55.7%; every CVS cell rises 0.7-1.0
points; deltas rise slightly (gpt-oss-120b +9.1 -> +9.4). Significant wins stay **15 of 21, 0
significant losses**. On the out-of-sample table, act-precision improves 92 -> 94% and the
significance-conditioned figure is unchanged at 97%. llama-3.1-8b on MATH-500 moves -0.7 -> -0.5 and
stays non-significant and correctly forbidden.

**This is a disclosure the AgenticSE camera-ready also owes**, because the published MATH-500 figures
(56.4 / 62.3 / 66.0 and Table 7's 27.9 bar) inherit the same bug.

**Process note worth keeping.** Several measurements during this investigation were wrong because the
sweeps were run with `python -I`. Isolated mode drops `site-packages`, so sympy was not importable and
`match()` silently fell back to string comparison, making it stricter than the pipeline's real
behaviour. **Never run analysis over these records with `-I`.** The expression test suite passes only
without it.

### 12.10 The joint C1 x C2 matrix (SCRIPTED 2026-12-18)

`analysis/c1_c2_matrix.py` -> `results/audit/c1_c2_matrix.md`. Row = (benchmark, checker, vote
split), solvers pooled for Lambda and the bar, pool filtered to the fixed two. C1 is carried as
`x/2`: how many of the two solvers have `pass@4 > checker_alone`. It cannot be pooled, because the
two solvers disagree inside a cell -- on GSM8K with gemma-3-12b-it, gemma-3-4b-it is out of scope
while mistral-nemo is a crossover.

**Validation.** The script reproduces `predict_vs_outcome.md` exactly on both headline figures --
70/86 = 81% sign accuracy, 58/62 = 94% act-precision -- from an independent bucket construction.

**The `x/2` distribution, 21 cells.** `2/2` = 3 (llama-3.1-8b on all three benchmarks, both solvers
in the voting-wins regime). `1/2` = 3 (gsm8k x gemma-3-12b, jeebench x gemma-3-12b, jeebench x
mistral-small-24b). `0/2` = 15. The in-scope solver in each `1/2` cell is the one with the higher
pass@4 on that benchmark.

**The crosstab, and it is the scissors at its sharpest.** 91 buckets, 86 decided:

| C1 in scope | C2 | buckets | helped | hurt | tie | total net |
|---|---|---|---|---|---|---|
| 2/2 | act | 7 | 2 | 2 | 3 | -12 |
| 2/2 | forbid | 6 | 1 | 5 | 0 | -54 |
| 1/2 | act | 10 | 7 | 2 | 1 | +19 |
| 1/2 | forbid | 4 | 2 | 2 | 0 | +5 |
| 0/2 | act | 50 | 49 | 0 | 1 | **+624** |
| 0/2 | forbid | 14 | 9 | 5 | 0 | +13 |

Where C1 holds for both solvers, licensed overturns net **-12**; where it holds for neither, they
net **+624** and help in 49 of 50 buckets. Selection works best exactly where it is pointless,
because both Lambda and the net depend on checker capability and so does being out of scope. **This
is the central tension of the paper and the table that states it.** Eq. (2) is still doing its job
inside each band -- act beats forbid at every level of `x/2` -- but the bands themselves are ordered
by capability, not by licence.

**Solver-pooling sensitivity (`--per-solver`).** Refitting both sides inside each solver flips
**26 of 161 comparable buckets (16%)**. Pooling is the convention (`audit_eq2.fit()`, and the
published appendix Table 7 is "pooled over solvers"), but 16% is too large to leave unstated: the
paper must report it as a limitation, not bury it.

**Defect found in `predict_vs_outcome.py`.** It does not filter the solver pool, so the delisted
third solver `qwen-2.5-7b-instruct` leaks into gsm8k x gpt-oss-120b -- the only cell that has one.
The GSM8K 3-1 bar is 99.00 for six checkers and **59.50** for that one, although the bar is a
property of the benchmark's candidates and must not vary by checker. Lambda shifts 23.92 -> 21.91
and the 3-1 overturn count 14 -> 8. The four affected buckets keep their signs, so 70/86 and 58/62
are unaffected, but the reported Lambda, bars and counts for that cell are wrong and incomparable to
the other six checkers. **Fix is a one-line pool filter; the bootstrap must then be re-run.**
