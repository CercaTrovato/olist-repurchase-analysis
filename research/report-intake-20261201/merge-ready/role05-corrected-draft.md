# 5号辅助修订稿：评价与后期检查

依据原role5.docx与既有聚合底表制作，供本人合稿；不是成员已经重交/确认。没有新拟合、评分或模型选择。稳定表图ID待最终自动编号。

## IV-C. Evaluation protocol, metrics and uncertainty

The main ranking analyses use October 2017 for training and January 2018 for development comparisons. Later-period checks apply saved October-trained models and preprocessing to April, May and June without refitting. These are fixed-model historical checks: April outcomes had previously been inspected, outcome windows overlap and some customers recur. They are not three independent prospective blind tests. The probability/value extension uses its own fit/calibration protocol and is reported separately.

The October diagnostic uses five stratified folds. Each validation fold contains 4,232 customers and each training partition contains 16,928. With 211 positives across the full October cohort, each validation fold contains 42 or 43 positives. The number 424 is the Top-10% list capacity, computed as the ceiling of 0.10 × 4,232; it is not the number of positive customers. Predictive imputation, scaling and encoding are fitted within each fold's training portion. Group-model CV is conditional on the October H05 mapping fixed before the folds; it is not a fully nested clustering-and-prediction evaluation.

Class weighting changes the fitted scoring function, and its ranking effect is assessed from the actual lists. A single strictly increasing calibration map preserves the ranking of its fixed input scores. This does not imply that every calibration or ensemble/value-ranking procedure preserves ranks, nor that a model fitted on a separate 80% fit subset is identical to a full-October model.

For a candidate population of N customers, each method selects the highest-scoring K customers using the same capacity and tie rule. We report capacities of 5%, 10% and 20% as sensitivity checks. Hits count the observed repeat buyers selected. Precision is hits divided by K; recall is hits divided by the population's positive count. Average precision (AP) summarises precision weighted by recall increments across the score ranking. The area under the receiver operating characteristic curve (ROC AUC) measures pairwise discrimination, with appropriate treatment of tied scores. AP and ROC AUC are computed from the full score ranking and stay fixed when only K changes. They are distinct from the three shortlist metrics.

The Wilson intervals are conditional binomial reference intervals for a fixed model/list; they do not include model fitting, model search, dependence or temporal drift uncertainty. CV mean and fold standard deviation are a separate diagnostic. The paired check counts, among observed repeat buyers, customers selected only by the weighted model and those selected only by the comparator. A two-sided exact discordance calculation uses those two counts. It is not overall classification accuracy across all negative customers. Paired p-values are secondary, dependent across checks and unadjusted for multiple comparisons. Literature citations for the metric, Wilson and paired-test definitions must be completed in the final bibliography; source candidates are listed in this intake package.

## V-C. Fixed-model later-period checks and robustness

Table [T-R5-01] contains all nine method–month rows at 10% capacity, including the May and June recency baselines omitted from the delivered table. It reports N, positive count and K beside the metrics. Weighted versus ordinary logistic regression captures 65 versus 64 buyers in April, 65 versus 67 in May and 59 versus 53 in June. The recency rule captures 45, 57 and 48. Figures [F04] and [F07] retain the fixed-model and paired perspectives.

The weighted-minus-ordinary hit differences are +1, −2 and +6. Their observed positive-only discordant counts are 9/8, 7/9 and 11/5; the two-sided exact p-values are 1.000, 0.804 and 0.210. These checks do not detect a difference at the nominal 5% level. This is not evidence of equivalence or absence of a practically important difference. Against recency, the April p-value is 0.012 before any multiplicity adjustment; the other two are 0.366 and 0.135. These results do not by themselves establish a general advantage across periods or a causal benefit of contact.

Capacity changes can reverse or remove the ordering between models. In April, weighted versus ordinary hits are 40/42 at 5%, 65/64 at 10% and 102/95 at 20%. In May they are 41/42, 65/67 and 103/103. In June they are 38/32, 59/53 and 88/88. Accordingly, the relative ordering does not remain the same at all capacities. Increasing K raises hits and recall for these nested lists; precision decreases at the reported points but is not mathematically required to decrease for every possible ranking. AP and ROC AUC remain unchanged because the underlying scores are unchanged. The periods are reported separately, without pooling their overlapping outcomes as independent experiments.

## Tables and references to merge

- T-R5-01-complete-top10.csv：九行完整10%比较；P/R为百分比，计算原值保留。
- T-R5-03-capacity-direction.csv：九项同月/同容量加权与普通比较，直接反证“方向全相同”。
- 原6行配对计数与p值正确，合稿将列标题改为weighted-only / comparator-only positive customers，并保留未调多重比较说明。
- 采用已核期刊候选Saito2015、Wilson1927、McNemar1947及官方AP/精确二项实现说明；补每条实际引用的支持位置，不能把候选元数据当全文阅读回执。
