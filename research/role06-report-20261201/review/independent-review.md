# Role 06 报告冻结候选独立定向抽检

日期：2026-12-01。审查者：未参与本候选撰稿的独立子代理，gpt-6.1-sol。结论：本次指定风险样本未发现需修改的实质缺陷，可作为 Role 06 工作稿交本人和全组评阅；不代表完整小组报告已可提交。

## 冻结版本与操作边界

- 候选：`candidate/`，按同目录上级 `frozen-candidate.json` 逐项 SHA-256 核对，共 28 个冻结文件全部一致。
- PDF SHA-256：`f4f9711c605f25d05ddf261a990eb8f3560744207c032fc71d11bf9a6a630a4c`。
- TeX SHA-256：`c6f6c90beb54fce5b6201e9a9207acb2b329e5624d3a1668674834c627aeb3f5`。
- 未修改候选文件；未训练、评分、选模型、操作 Git、发布或跨会话发送；仅新增本审查脚本和报告。未接触客户行数据。

## 实际抽检样本与结论

1. 读取完整 `Role06_Report_Draft.tex`、README、protocol、两表及 F09 聚合来源、amount-method-excerpt、reference-reading 和 BibTeX。实际查看最终 `checked-page-4.png` 至 `checked-page-8.png` 五页，范围为 V-E、VI-A/C、两表两图三公式与参考文献；没有可见遮挡、越界或图注孤立页。节号保留 V-E/VI-A/C，与组件性质相符。
2. 协议边界：Table I 三行与原始 `extension-cell-support.csv` 对应行逐字段一致，即 16,928/169、4,232/42、29,368/230。正文明确 80/20 是 separate fitting/calibration protocol，January 为 previously examined development cohort；将 full-October 的 50 与本协议 43 分开解释，没有冒称独立盲测或直接同条件排名。
3. 金额模型：`amount-method-excerpt.txt` 的 FEATURES 明确为 F、M、average_order_value、max_order_value 四列；代码仅对 positive fit rows 拟合 log1p/StandardScaler/Gamma、按训练正额均值缩放、训练最大值截断。正文描述与该代码摘录和 protocol 一致，未套用概率模型八列。
4. 三规则数值：Table II 的 43/37/30 buyers、4,598.15/6,557.40/5,857.29 BRL、52/45/38 orders 与原始 `extension-value-capacity.csv` 同 cell/family/capacity 行逐字段一致（显示金额保留两位小数）。由源表独立分组重计得到 18 contexts、15/15/11，等于候选摘要；正文说明上下文存在客户/窗口重叠。未将回溯 merchandise amount 写成利润或联系增量。
5. 校准：F09 候选三行与原始 `extension-calibrated-probabilities.csv` 对应行逐字段一致。0.990%/0.985%/0.997%、0.783% 和三项六位 Brier 均按源数正确舍入。五条 January calibration slope 均为正。正文只声称单一固定模型的严格单调变换保序，另说明三个 CatBoost seed 各自校准后再平均，没有把此保序性质推广到集成均值。训练/校准状态副本与原源逐字节相同，LR objective-change stop 已披露。
6. 解释边界：正文说明 pFM 再次强调频率且非未来货币预测，F-1 对单次购买客户的零分及 ties 有明确提示；金额公式变量 G/Y/x、条件正额均值和 BRL 均有就地解释。新手能从文字辨认概率排序与金额排序对应不同目标，但该稿是课程正式报告组件，不应声称是完整自学教材。
7. 引用范围：实际核对候选中 Shmueli 引用仅支持预测/因果解释区分，Van Calster 仅支持校准/区分能力概念，没有把临床结果迁移成电商证据；这与 `reference-reading.json` 的真实阅读范围一致。BibTeX 的两条期刊 DOI、页码/文章号与记录一致，BMC 为 article 230。此次未另行联网复核出版社全文；不将记录的局部阅读说成全文精读。
8. 当前行政状态：封面明确 DRAFT、学号待确认；README 明确本轮 Canvas 登录阻塞、完整报告待合稿和本人阅稿。没有将本稿或旧 PPT 检索范围升级为正式提交/全部材料学号不存在的结论。

## 未抽范围与交付限制

- 未独立重查七配置开发比较、April/May/June 后期 hits、90 人/2 人分群数字的全部原始来源；这些出现在摘要和结论，仍由作者/对应组员负责来源覆盖。
- 未查看本版第 1–3 页图像（已读对应 TeX），未复查完整 15 个 PPT 的 139 页及备注，不替代主代理既有检索。
- 未复跑 figure generator、模型或客户级拆分；源数据支持表能核汇总一致性，不单独认证逐客户不相交或完整时间可用性。正文已经保留 source revision/ingestion logs 的限制。
- 未审其他组员缺省章节、VI-B 内容、整组页数、全报告行文一致性，也未核最新 Canvas 增量。最终提交前仍需学号、全组通读、合稿编号/引用整合及当前指南核验。

本次无需最小修复或再次抽检；若冻结候选实质变化，按变化内容定向复核，不能把本报告绑定到另一版本。
