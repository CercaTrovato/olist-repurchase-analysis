## IV-B. Customer Segmentation

We grouped customers by purchase history to examine which buyers a contact list limited to 10% of the cohort was likely to miss. For each customer, we measured three features over the six months before the snapshot. Recency ($R$) was the number of days since the last eligible order, frequency ($F$) was the number of eligible orders, and monetary value ($M$) was total merchandise spending in Brazilian reais. We kept recency in days and applied $\ln(1+F)$ and $\ln(1+M)$ before standardizing all three features. The log transformations reduced the influence of unusually large order counts and spending amounts on the distances between customers.

We fitted the scaler and a three-cluster k-means model using the 21,160 customers in the October 2017 training cohort. The algorithm assigns customers to their nearest center and updates each center to the mean of its assigned customers [lloyd1982]. We used k-means++ initialization with 20 starts, a maximum of 300 iterations per start, and a convergence tolerance of 0.0001. We then applied the October scaler and centers to the January cohort. Each customer’s assignment depended only on purchases recorded before the January snapshot.

Table [T-R4-01] describes the three January segments. Customers in clusters 0 and 1 had each placed one order during the six-month window. Those in cluster 0 had purchased more recently, while those in cluster 1 had gone longer since their purchase. Cluster 2 contained customers with multiple orders. To check stability, we repeated the fit with random seeds 7 and 91. Compared with the January assignments obtained using seed 42, the adjusted Rand indices were 0.9932 and 0.9939, respectively. The assignments were therefore stable across these seeds with the number of clusters fixed at three. Comparing average silhouette widths across candidate partitions would address the separate question of how many clusters to retain [rousseeuw1987].

**Table [T-R4-01].** Purchase history and subsequent 90-day repurchase in the January 1, 2018 development cohort. Each repurchase rate uses the number of customers in that segment as its denominator.

| Segment | Customers | Median days since last purchase | Median prior orders | Median merchandise spending (Brazilian reais) | Repeat buyers | Repurchase rate |
|---|---:|---:|---:|---:|---:|---:|
| 0 · More recent single-order | 16,335 | 37.1 | 1 | 89.00 | 112 | 0.686% |
| 1 · Longer-inactive single-order | 12,330 | 135.1 | 1 | 82.99 | 90 | 0.730% |
| 2 · Multiple-order | 703 | 69.2 | 2 | 173.47 | 28 | 3.983% |

Source: [January segment profiles](https://github.com/CercaTrovato/olist-repurchase-analysis/blob/main/report-prep/20261126/data/current-profiles.csv).

## V-D. Segment Coverage and Missed Buyers

Section V-A compared the models by how many repeat buyers they captured. Here we examine which customers made it onto the list. Of the 29,368 January customers, 230 placed a qualifying order in the following 90 days. The global weighted logistic regression model selected the 2,937 customers with the highest scores. It selected 674 of the 703 customers with multiple prior orders, capturing 27 of the 28 who went on to repurchase.

The longer-inactive single-order group accounted for 41.98% of the January cohort but only 2.49% of the global list. The model selected 73 of the group’s 12,330 members. Two of those 73 repurchased, leaving 88 of the group’s 90 repeat buyers outside the list. The two single-order groups had similar observed repurchase rates, yet the model captured 21 of the 112 repeat buyers in the more recent group and only two of the 90 in the longer-inactive group.

Figure [F06] shows how the allocation changed when the models used segment information. Adding the cluster label to the global model increased the number of longer-inactive customers selected from 73 to 181. The number of repeat buyers captured in that group remained at two. The segmented model selected 518 and captured four. Compared with the original global model, it captured two additional repeat buyers in this segment and three fewer across the other segments combined. The overall totals were 50 for the global model, 50 after adding the cluster label, and 49 for the segmented model. As discussed in Section V-A, the segmented model pooled scores without calibrating them across groups, which limits how confidently we can compare scores from different segments.

To examine ranking within the longer-inactive group, we gave each model the same 79 places. The global weighted model and the model with a cluster label each captured two repeat buyers. The segmented model captured one. Giving this segment more places increased its representation on the global list, but the equal-size comparison offers little evidence that the segmented model identified its repeat buyers more effectively.

![Global list allocation and fixed-size comparison within the longer-inactive segment](https://raw.githubusercontent.com/CercaTrovato/olist-repurchase-analysis/main/report-prep/20261126/figures/06-group-coverage.svg)

**Fig. [F06].** Coverage of the longer-inactive single-order segment in January 2018. The global comparison counts customers selected from this segment and their subsequent 90-day repurchases at a total list size of 2,937. The within-segment comparison counts repeat buyers when each model selects 79 of the same 12,330 customers.

Sources: [Global list results by segment](https://github.com/CercaTrovato/olist-repurchase-analysis/blob/main/report-prep/20261126/data/r3-group-methods.csv) and [fixed-size within-segment results](https://github.com/CercaTrovato/olist-repurchase-analysis/blob/main/report-prep/20261126/data/fixed-long79.csv).

## VI-B. Proposed Content Experiment

The longer-inactive group accounted for 90 repeat buyers in January, although few appeared on the global list. We propose testing whether the content of a marketing message affects 90-day repurchase in this group. We would compare a guide to bed, bath, and table products with a general shopping guide. In the corresponding October segment, 838 of 9,121 customers had bought products from this category. This gives us a practical topic to test, even though the proportion was lower than in the October cohort overall.

We would randomly assign eligible customers who can be reached and have agreed to receive marketing messages to the two guides in equal numbers. Both groups would receive one message through the same channel, at the same time, with the same layout and no discount. The primary outcome would be a qualifying purchase within 90 days. Equation [E-R4-01] shows how we would estimate the difference in repurchase rates. For each group, $y$ counts customers who repurchase and $n$ counts all customers assigned to receive that guide, including those who do not open the message.

$$
\widehat{\Delta}
= \frac{y_{\mathrm{guide}}}{n_{\mathrm{guide}}}
- \frac{y_{\mathrm{general}}}{n_{\mathrm{general}}}
\qquad \text{[E-R4-01]}
$$

In the historical segment, 90 of 12,330 customers repurchased, a rate of about 0.730%. A 50% relative increase would bring that rate to about 1.095%. Detecting a difference of this size with 80% power at a two-sided 5% significance level would require approximately 10,654 customers per group, or 21,308 in total. Even if every customer in the historical segment could participate, the trial would still be 8,978 customers short.
## References for integration

[lloyd1982] S. P. Lloyd, “Least squares quantization in PCM,” *IEEE Transactions on Information Theory*, vol. 28, no. 2, pp. 129–137, 1982. [DOI](https://doi.org/10.1109/TIT.1982.1056489).

[rousseeuw1987] P. J. Rousseeuw, “Silhouettes: A graphical aid to the interpretation and validation of cluster analysis,” *Journal of Computational and Applied Mathematics*, vol. 20, pp. 53–65, 1987. [DOI](https://doi.org/10.1016/0377-0427%2887%2990125-7).
