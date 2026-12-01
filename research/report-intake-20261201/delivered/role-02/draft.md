# III-D Descriptive patterns and candidate features

## Question and evidence base

This subsection asks whether service information that is already observable on the prediction day can describe repeat buyers differently from the eight historical purchase fields. Screening uses the October 2017 snapshot (21,160 snapshots, 211 repeat buyers), with a repeat buyer defined by an eligible order in the next 90 days. January 2018 (29,368, 230) was already used in development and is not a blind test. The shared H05-km3-v1 clusters were fitted on October and applied to January: group 0 has 11,489 customers and 114 repeat buyers (0.992%), group 1 has 9,121 and 78 (0.855%), and group 2 has 550 and 19 (3.455%) [Table T-R2-03]. These groups come from an earlier clustering step, not manual recency thresholds.

## Candidate fields and timing

Exploratory data analysis (EDA) showed that the eight shared fields omit delivery and review history. We screened fourteen prediction-day candidates and kept two small groups: G1 fulfilment (pending deliveries, observed approval-to-delivery time, missing flag) and G2 review (mean answered score, review coverage, missing flag). Let F be eligible orders in the six-month history, D those with a valid delivery strictly before the snapshot, and V those with a valid answered review strictly before it. The numeric fields are:

\[
pending = F - D
\tag{E-R2-01}
\]

\[
delivery\_log = \log(1 + \max(delivery\_days, 0))
\tag{E-R2-02}
\]

\[
review\_ratio = V / F
\tag{E-R2-03}
\]

\[
review\_mean = \text{mean answered star score}, 1\text{--}5
\tag{E-R2-04}
\]

Here log1p(x) = ln(1 + x). The delivery field is already logged; applying another log transformation downstream would change its definition. Review stars are kept on the original 1–5 scale. Missing values are not imputed as zero: delivery time and review mean are not available (NA) when no valid event exists, and binary indicators record that state [Table T-R2-01].

Delivery and review timestamps must be strictly earlier than the snapshot; final order status is not used. A late-delivery ratio was excluded because the promised date cannot be proven known at approval and unchanged. Low-review share was excluded because it correlates 0.860 with the retained mean score.

In October, pending and review coverage are complete for all 21,160 snapshots; logged delivery time has 19,131 values (90.411%) and review mean 19,015 (89.863%), with complete missing flags. Repeat buyers had slightly more pending orders (Cohen's d = 0.170), shorter logged delivery time (d = -0.163), higher review scores (d = 0.186) and lower coverage (d = -0.129) [Table T-R2-01]. These are unadjusted descriptive associations, not model gains, and have no multiple-comparison correction.

**Table [T-R2-01].** Retained field definitions, prediction-day availability and October support. Counts and rates use the 21,160 October snapshots; Cohen's d is descriptive only.

**Table [T-R2-03].** October cluster sizes and repeat-buyer rates under the shared H05-km3-v1 mapping.

---

# V-B Additional delivery/review field comparison

## Design

The 26 November repair batch fitted three fixed configurations with Codex assistance: F0 (eight shared fields), G1 (Equations [E-R2-01]–[E-R2-02] plus missing flag) and G2 (Equations [E-R2-03]–[E-R2-04] plus missing flag). All used weighted logistic regression (LR), C = 1.0, an L2 penalty, balanced class weight, 2,000 iterations, tolerance 1e-4 and seed 2026. Fitting used October; evaluation used the already-seen January development snapshot. Capacities were 5%, 10% and 20% of 29,368 customers (1,469, 2,937 and 5,874 places), with descending score and ascending anonymous key for ties. New columns were median-imputed and standardized on October only; base numeric fields kept log1p. No grid search, test-month scoring or reselection followed. These fits are additional development evidence from that batch, not a new blind test or a role-02 experiment.

## Result

At 10%, F0 found 50 repeat buyers, G1 49 and G2 48 [Table T-R2-02; Figure [F03]]. Precision was 1.702%/1.668%/1.634% and recall 21.739%/21.304%/20.870%. Average precision (AP) fell from 0.0298 to 0.0264 and 0.0220; area under the receiver operating characteristic curve (ROC AUC) rose from 0.5817 to 0.5857 and 0.5898. At 5%, G1/G2 found 34/36 versus 31 for F0, and at 20% all found 75; changing capacity is not a model improvement. G2 therefore ranks better only by ROC AUC, not by fixed-capacity hits or AP. Under class imbalance, precision–recall analysis makes the relevant trade-off more visible than ROC alone [saito2015]. AP is reported as computed by the run, not relabelled as trapezoidal PR AUC.

Descriptive separation did not become more fixed-capacity hits. Overlap with existing history and only 230 January positives are plausible explanations, but untested causes. The result does not prove all service information useless; it shows these two groups did not improve the primary metric under the agreed protocol. January was already seen, no multiple-comparison correction was applied, and the new fits used reconstructed formulas rather than byte-identical private tables. Keep F0 as the main comparison and G1/G2 as development diagnostics.

**Table [T-R2-02].** Fixed F0/G1/G2 comparison under the same customers, labels, classifier, capacities and tie rule. Metrics are from run repair-G1G2-20261126; percentages are shown to three decimals and AP/ROC AUC to four.

**Figure [F03].** New fixed comparison with F0 = 50, G1 = 49 and G2 = 48 at the primary January capacity. Only October and January were used for fitting and evaluation; no test month was used for reselection.
