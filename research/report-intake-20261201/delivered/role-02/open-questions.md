# Open questions and material notes

No blocking material gap prevents the 2026-11-30 22:00 HKT first draft.

1. 3号 to confirm that F0/G1/G2 in the 26 November repair batch map to the same field groups described here. The plan file `feature-experiment-plan.json` lists the field names, but the final report should keep one shared configuration table.
2. 5号 to check the final rounding: Precision and Recall to three decimals, AP and ROC AUC to four. Raw values stay in `tables/source-feature-experiment-results.csv`.
3. 6号 to convert stable IDs (`Figure [F03]`, `Table [T-R2-01]`, etc.) into automatic cross-references and assign final Figure/Table numbers. Do not leave bracket IDs in the final PDF.
4. The PNG preview is generated from aggregate `T-R2-02` data for layout checking; the authoritative figure is the SVG/PDF copied from the 11/26 repair package.
5. Saito2015: full-text body was read via the publisher page. Figure/table image numerics and the S1 File were not opened. It supports the imbalance/PRC point only, not an AP versus trapezoidal PR AUC distinction.
6. The additional F0/G1/G2 fits are attributed to the 11/26 repair batch with Codex assistance, not to a new model run by role 02. Row-level private candidate tables are intentionally not included.
