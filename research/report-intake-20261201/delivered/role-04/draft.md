## IV-B. Customer Segmentation

We grouped customers by purchase history to see which buyers a limited contact list was likely to miss. For each customer, we measured the days since the most recent eligible order (recency, R), the number of eligible orders (frequency, F), and total merchandise spending in Brazilian reais (M). All three measures used the six months preceding the snapshot. We retained recency in days and took the natural logarithms of 1 + F and 1 + M before standardizing the three inputs. This reduced the influence of large order counts and expenditures on distances between customers.

We fitted the scaler and k-means model on the 21,160 customers in the October 2017 training snapshot. The algorithm assigns customers to their nearest centre and updates each centre to the mean of its assigned customers, following the least-squares principle [lloyd1982]. We fixed the number of centres at three. This gave a useful distinction between recent and longer-inactive single-order customers while keeping multiple-order customers visible as a separate group. We used k-means++ initialization, 20 starts, a maximum of 300 iterations and a tolerance of 0.0001. We applied the October scaler and centres to January without refitting or using subsequent purchases to assign customers.

Table [T-R4-01] shows the resulting January profiles. The two single-order groups differed most visibly in time since purchase: their medians were 37 and 135 days. Repeating the fit with seeds 7 and 91 gave adjusted Rand indices of 0.9932 and 0.9939 against seed 42 on the January cohort. These results measure sensitivity to initialization at a fixed number of centres. Comparing average silhouette widths across candidate partitions would address the separate question of how many groups to retain [rousseeuw1987].

**Table [T-R4-01].** Purchase history and subsequent 90-day repurchase in the 1 January 2018 development cohort. Each rate uses the number of customers in its own segment as the denominator.

| Segment | Customers | Median days since purchase | Median prior orders | Median spending (Brazilian reais) | Repeat buyers | Repurchase rate |
|---|---:|---:|---:|---:|---:|---:|
| 0 · More recent single-order | 16,335 | 37.1 | 1 | 89.00 | 112 | 0.686% |
| 1 · Longer-inactive single-order | 12,330 | 135.1 | 1 | 82.99 | 90 | 0.730% |
| 2 · Multiple-order | 703 | 69.2 | 2 | 173.47 | 28 | 3.983% |

## V-D. Segment Coverage and Missed Buyers

Section V-A compared models by the number of repeat buyers captured in a common list. Here we examine who occupied those places. Of the 29,368 January customers, 230 made a qualifying purchase in the next 90 days. The global weighted logistic regression selected the highest-scoring 2,937 customers across all three segments. Multiple-order customers accounted for only 703 customers in the cohort, yet the model selected 674 of them and captured 27 of their 28 repeat buyers. The longer-inactive single-order group received far fewer places.

The longer-inactive segment represented 41.98% of the cohort and contributed 90 repeat buyers. Only 73 members appeared in the global list, or 2.49% of its places. Two of them repurchased, leaving 88 repeat buyers outside the list. The more recent single-order group had a similar observed repurchase rate and also accounted for many misses: the model captured 21 of its 112 repeat buyers. The longer-inactive group stands out because so few of its members received a place despite its size and observed repurchase rate.

Figure [F06] shows what changed when the models used segment information. Adding the cluster label to the global model increased the longer-inactive group's allocation from 73 to 181 places and captured the same two repeat buyers. The segmented model assigned 518 places to this group and captured four. Across the whole list, the three models captured 50, 50 and 49 repeat buyers, respectively. The extra two hits in the longer-inactive group came with fewer hits elsewhere. Section V-A notes that the segmented model pooled scores without calibrating them across groups.

To check whether the models ranked this group more effectively, we also took the top 79 customers within the segment under each model. The global weighted model and the model with a cluster label each captured two repeat buyers. The segmented model captured one. These small counts give little support for changing the ranking policy. They do identify a sizeable group for a separate test of marketing content.

![List allocation and fixed-size within-segment comparison](figures/F06.png)

**Fig. [F06].** January 2018 development cohort. Panel (a) counts longer-inactive customers in each global list of 2,937 and labels their 90-day repeat buyers. Panel (b) counts repeat buyers when each model selects 79 of the same 12,330 longer-inactive customers.

## VI-B. Proposed Content Experiment

We propose testing whether a guide to bed, bath and table products changes repurchase among longer-inactive single-order customers. This category reached 838 of the 9,121 customers in the corresponding October segment, making it a practical topic for a guide. Its share was lower than in the October cohort overall. Historical coverage gives us a topic to test, while the response to the guide remains an open question.

Among customers who can be reached and have consented to contact, we would randomly assign individuals in equal proportions to a category-specific guide or a general shopping guide. Both groups would receive one message through the same channel, at the same time, with the same layout and no discount. The primary outcome would be a qualifying purchase within 90 days. We would compare the proportion repurchasing in each arm using every randomly assigned customer in the denominator, including those who never opened the message. Equation [E-R4-01] gives the planned effect as the difference in 90-day repurchase proportions. Here y counts repeat buyers and n counts all customers assigned to the indicated arm.

$$\Delta = y_{\mathrm{guide}}/n_{\mathrm{guide}} - y_{\mathrm{general}}/n_{\mathrm{general}} \qquad \text{[E-R4-01]}$$

At the historical rate of 90 repurchases among 12,330 customers, a 50% relative increase would raise repurchase from about 0.730% to 1.095%. At a two-sided 5% significance level and 80% power, the plan requires about 10,654 customers per arm, or 21,308 in total. Even the full historical segment falls short by 8,978 customers before consent and contactability checks. A business pilot would first need a credible recruitment estimate and a prespecified follow-up period. No customers have been contacted through this proposed experiment.
