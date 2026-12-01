# 3号合稿替换：人数与CV身份

本文件是本人接稿核验后的辅助修订建议，不是组员重交件。原Word与附件保留。

## V-A 第一句

将“selected the same 2,937 customers”替换为：

All seven configurations were evaluated on the same January cohort, and each selected a list of 2,937 customers. The selected customer identities could differ across configurations.

50/46等命中数不同已足以说明名单身份不可能全部相同。本次保持数据与方法不变，只改比较对象的表述。

## Table T-R3-04

已交CSV的variant为F0_base、F1_delivery、F2_review，各有普通/加权两行；model_label却将六行全部写成F0。修订CSV保留六行数字，按variant＋weighted恢复标签。它们是原R3内部CV的输入变体，不是11/26新G1/G2开发拟合，也不是六个随机种子重复。

可选正文简写只采用F0_base两行7.0/6.8，并把其余变体明确另列；若保留六行，必须保留variant列。原cv_hits_mean/SD/AP/AUC不改。

## 合稿格式

Precision/Recall统一显示百分比三位，正文图/表采用最终自动编号；先展开ROC AUC等缩写。参考文献中的“verify before...”管理提醒移入引用支持清单，不留在最终文献条目。五篇已给期刊均真实存在，但成员清单明确支持段落尚待核读，不能据此标为全文已核。
