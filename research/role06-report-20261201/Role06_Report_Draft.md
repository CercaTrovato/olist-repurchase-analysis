# Role 06 Report Draft

## Executive Summary

This project studies repeat purchasing among customers in the Brazilian Olist marketplace dataset. A customer-management team with limited outreach capacity needs a practical way to prioritise existing customers. We construct customer snapshots from information available before prediction and observe qualifying purchases over the following 90 days.

In the initial seven-configuration development comparison, weighted logistic regression selected 2,937 customers and captured 50 repeat buyers, compared with 30 for the recency rule. Separate delivery/review field checks did not improve the primary hit count. Fixed-model later-period checks varied: weighted versus ordinary logistic regression captured 65/64 buyers in April, 65/67 in May and 59/53 in June. The evidence supports a useful reference model, with performance monitored over time.

Segmentation explains the composition of the list. The longer-inactive single-order group contained 90 January repeat buyers, but the global reference list captured only two. Such profiles identify coverage gaps and content hypotheses even when adding a group label does not increase total hits.

A separate probability/value extension illustrates a different objective. At the same list size, probability ranking captured 43 buyers and 4,598.15 Brazilian reais (BRL) in observed merchandise amount; a historical value score captured 37 buyers and BRL6,557.40. These are retrospective amounts, not additional revenue caused by contact.

We recommend matching the ranking rule to the business objective, checking group coverage and evaluating proposed content through a controlled pilot. Operational use requires current data, contact permission and cost information.

## I. Introduction

We study repeat purchasing in Olist's anonymised Brazilian marketplace transaction records from 2016–2018 [olist2021]. For a customer-management team with limited outreach capacity, the practical question is which existing customers to prioritise and how to understand the resulting list.

The project combines a customer ranking with behavioural profiles. The ranking prioritises customers under a fixed list capacity. Segmentation shows which types of customers occupy those places and which are missed. Together they provide a clearer basis for deciding what to investigate and test. Predictive performance and causal explanation serve different purposes [shmueli2010]; our purchase predictions do not identify the effect of sending a message.

## II. Problem Statement

The primary question is: at a prediction date, which eligible existing customers should appear on a limited-capacity shortlist? The outcome is at least one qualifying purchase in the next 90 days. Each comparison holds the candidate cohort and list size $K$ constant. The 10% capacity is an experimental comparison point; an operating capacity would depend on actual resources and costs.

A second question concerns coverage: which customer groups are underrepresented in the list, and what common characteristics do missed repeat buyers share? This information can guide content ideas without imposing a quota or claiming a predictive improvement.

The value extension asks a separate question: if the objective is to cover more future merchandise amount, how does the selected list change? We evaluate these objectives separately, since a list containing more buyers need not contain the largest merchandise total.

## V-E. Separate Probability and Value Extension

This extension uses a separate fitting and calibration protocol. For the January single-snapshot example, October customers are split 80/20 into disjoint fitting and calibration samples, as shown in Table I. The fitting sample contains 169 positive customers and the calibration sample 42. January remains a previously examined development cohort [projectdata].

We fit ordinary and weighted logistic regression (LR), plus native-input CatBoost with seeds 2026, 2027 and 2028. Each model receives its own sigmoid calibration; the three CatBoost probabilities are then averaged. For customer $i$, raw score $s_i$ is mapped to probability estimate $\hat p_i$ using slope $a$ and intercept $b$ fitted on the calibration sample:

$$\hat p_i=\frac{1}{1+\exp[-(a s_i+b)]},\quad a>0.\tag{1}$$

**Table I.** January single-snapshot extension support.

|Sample|Customers|Positive customers|
|---|---:|---:|
|October fit|16,928|169|
|October calibration|4,232|42|
|January evaluation|29,368|230|

## Calibration diagnostics

The positive slope $a$ in Equation (1) preserves the ordering of one fixed model's scores. Calibration seeks agreement between probability estimates and observed frequencies, a different property from discrimination [vancalster2019]. The full-October ranking model and this 80% fitting model have different training protocols and optimisation settings; their 50 and 43 hits should be interpreted in their respective comparisons.

Figure 1 shows that calibration is still imperfect in January. Mean predictions are 0.990%, 0.985% and 0.997%, against an observed rate of 0.783%. The corresponding Brier scores, which measure squared probability error, are 0.007769, 0.007758 and 0.007672. A mean-rate check alone does not establish calibration across risk levels. Stored LR runs stopped by relative objective change rather than meeting the requested gradient tolerance.

![Mean probability diagnostic](figures/F09-calibration-mean.png)

**Fig. 1.** January mean predicted probabilities after calibration; observed rate 230/29,368. See PDF for full caption.

## Value scores

Let $F_i$ be historical order frequency and $M_i$ the six-month merchandise total. A historical-preference score is

$$S_i^{\mathrm{hist}}=\hat p_i F_i M_i.\tag{2}$$

## Historical preference and amount prediction

Equation (2) gives additional priority to frequent, high-spending customers. Because $M_i$ already sums past orders, multiplying by $F_i$ emphasises frequency again. This score is a preference rule, rather than a forecast of future currency. Replacing $F_i$ by $\max(F_i-1,0)$ assigns zero to all 28,665 January single-order customers, making tie-breaking important.

For a monetary target, let $G_i$ be total qualifying merchandise amount in Brazilian reais (BRL) over the next 90 days, $Y_i$ indicate a qualifying purchase, and $x_i$ denote available purchase history. We estimate

$$\hat v_i=\hat p_i\hat\mu_+(x_i),\quad\hat\mu_+(x_i)\approx\mathbb E[G_i\mid Y_i=1,x_i].\tag{3}$$

## Extension results

In Equation (3), $\hat\mu_+$ estimates the positive-purchase conditional amount. A Gamma regression uses historical frequency, total spending, average order value and maximum order value, fitted only to positive fitting-sample customers [gammadoc]. Inputs are log-transformed and standardised using fitting data. The target is scaled by its fitting mean and predictions are capped at the fitting maximum.

Table II and Figure 2 compare three rules using the same calibrated weighted-LR probabilities, January candidates and 2,937 places. The historical score captures more observed amount with fewer buyers. The learned amount rule also exceeds probability ranking in captured amount, but does not beat the historical score in this example.

Across the broader rolling extension's 18 contexts—November 2017, December 2017 and January 2018, each with single-snapshot or pooled-history training and three probability families—the historical and learned-amount rules each exceed probability ranking in captured amount in 15 contexts. Learned amount exceeds the historical score in 11. Overlapping customers and outcome windows make these dependent comparisons, rather than 18 independent trials [projectdata].

**Table II.** January value-rule comparison, K=2,937.

|Rule|Buyers|Amount (BRL)|Orders|
|---|---:|---:|---:|
|Probability|43|4,598.15|52|
|Historical pFM|37|6,557.40|45|
|Learned expected amount|30|5,857.29|38|

![Value-rule trade-off](figures/F10-value-tradeoff.png)

**Fig. 2.** Observed repeat buyers and merchandise amount under the same separate protocol; amount is not incremental revenue or profit.

## VI-A. Business Recommendation

Use the weighted-LR list as a transparent reference for finding repeat buyers, and select a practical capacity from available resources. Check both list concentration and capture of all repeat buyers, then monitor fresh cohorts before operational use. The later-period results show why one development winner should not be treated as universally superior.

Use segment profiles to explain coverage. The missed longer-inactive customers provide a concrete topic for the content experiment described in the team's proposal. That comparison tests one guide against another among contacted customers; estimating the effect of contact itself would require a separate appropriate control.

Keep buyer-finding and amount-oriented decisions explicit. If the business values merchandise coverage, compare the historical score and learned-amount rule while adding actual margin and contact-cost information. The present amount totals support a retrospective trade-off, not a profit forecast.

## VI-C. Limitations and Next Decisions

January has been used repeatedly for development, and April had prior historical exploration. Later windows and customers overlap. These facts limit the independence of the evidence. The extension also has only 42 calibration events and 169 positive amount-fitting customers in its January single-snapshot example; rare events, heavy-tailed spending and temporal change can affect the estimates.

The export lacks historical revision and ingestion logs, so event-time filtering does not establish complete source availability. Anonymised historical transactions also provide no live contact permission, channel cost, margin or intervention outcome. The next steps are to verify current data availability, freeze the chosen implementation, assess it on a fresh cohort and carry out the proposed controlled content evaluation.
