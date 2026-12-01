# IS6400 五位初稿收件：独立定向抽检

日期：2026-12-01。审查者：独立子代理 /root/report_intake_review，未参与本轮候选写作。作者：主代理 /root。本次只审收件证据和指定合稿修补，不是最终报告验收，也不是全篇课程教学审查。

## 绑定版本与读取条件

冻结候选目录：E:/app-data/codex/scratchpad/is6400-report-intake-20261201/candidate。
冻结清单：同级 frozen-candidate.json；SHA-256 为 bb7299b4cfed99035e492dbca849ac257b2c2cd8c8f27b5053b84b4f9d948450。实际逐文件复算 87 项 SHA，全部与清单一致。

按委派顺序先读 AUDIT.md、findings.csv、三份 merge-ready 修订稿，再核原件与金表。收到的委派本身已点出风险，本次是带风险线索的独立定向抽检，不冒称盲审或独立发现所有问题。下述初读观察与回源结果属于同一次抽检；未另造此前不存在的阶段一文件。

初读可复述的关键区别：424 是名单名额；42/43 才是验证折正例。相同名单长度不要求相同身份。加权与普通模型的相对结果会随容量改变。配对计数仅在实际正例中数两个名单的独有捕获。未显著不能推出等效。三份辅助修订稿就这几处区分清楚，未在初读中发现新的阻塞。

关键候选 SHA-256：
- merge-ready/role05-corrected-draft.md：07d74a43f8e854726e2b985b81e485e1e0c642fd079a986ab1b3e1b7ad5ed2e9。
- merge-ready/role03-corrections.md：d86e0c017d69aa1349cab4ab7c0cc4a657ff779f62b25a3fe92edec00a6208f4。
- merge-ready/role02-equations.md：874907631d5a70cfa8553ddbad6c319737b07cdc3cf639c0de7ce1c41bd3cd40。

## 实际样本与核对结果

### 5 号：CV 正例、容量方向与统计解释

实际视觉查看 pages/role05-pair-1.png（原 Word 第 1–2 页）及 role05-pair-3.png（第 5–6 页）。原第 1 页确写“Out of those test customers, 424 are people who actually repurchased”；第 5 页确写各容量下总体结论方向相同。源缺陷不是只存在于主代理的转述。

十月 21,160 人、211 正例，五折每折验证 4,232 人、训练 16,928 人：211 分层分成五份只能为四份 42 加一份 43；ceil(0.10 × 4,232) = 424。辅助稿保留正确单位与人数，没有把名额再次误写成正例。

以 work/report-repairs-20261126/data/frozen-test-metrics.csv 为金表，逐行比较 T-R5-01-complete-top10.csv 的 9 行和 8 个数值字段：N、positive_count、K、hits、AP、ROC_AUC 精确对应；Precision/Recall 对应原比例乘 100，容差 1e-12。各 K 均为 ceil(0.10N)。五月、六月 recency 的 57、48 命中确已补入，未挪用其他 run。

T-R5-03-capacity-direction.csv 的 9 项比较与金表 27 行中相应月份、容量、方法完全对应。四月加权/普通为 40/42、65/64、102/95；五月为 41/42、65/67、103/103；六月为 38/32、59/53、88/88。四月 5% 与 10% 已足以构造排序方向反例，五月/六月 20% 为平手。辅助稿的方向结论符合这些数据。

独立用 gained/lost 正例数复算 frozen-test-paired.csv 全部 6 项双侧精确二项 p 值，与金表一致（绝对容差 1e-14）。加权对普通为 1.000、0.803619、0.210114；对 recency 为 0.011928、0.366294、0.135156。辅助稿把对象限定为已观测复购者中的 weighted-only / comparator-only，明确未调多重比较、未检出不代表等效，也未由命中推导联系的因果增益。

单一严格递增映射作用于同一组固定分数时才保序；相同 tie rule 下既有并列关系也保留。辅助稿保留该条件，并区分单模型校准、80% 子集拟合、集成/价值排序。它没有宣称任意校准均保序。固定 H05 群映射的 CV 非完整嵌套、四月已见、三期窗口重叠等边界均在稿中明确。本次未重跑模型来证明这些历史操作，只核修订表述与既有记录没有冲突。

### 3 号：相同 K 与 CV 变体身份

读 readouts/docx-04.txt P011、P013、T04；实际视觉看 pages/role03-pair-3.png（原第 5 页）。原文确写同选“the same 2,937 customers”，原 T-R3-04 六行确均显示 F0。原 delivered/role-03/tables/T-R3-04_October_CV.csv 则保留 F0_base/F1_delivery/F2_review 变体。

同一候选与标签下若所选身份完全相同，命中数必相同；50/46 因而说明原句至少错误暗示了相同身份。替换为同 cohort、每个方法各选 2,937 人并允许身份不同，修得恰当。

对 T-R3-04-corrected.csv 的 6 行逐字段与金表 r3-cv.csv 比较，原 9 字段全部保持原值；新增显示标签与 variant、weighted 对应，未把 R3 F1/F2 误写成新 G1/G2 run 或六次随机种子重复。样本中的数字和 run 身份没有新增断点。

### 2 号：Word 丢式与原 Markdown 恢复

实际视觉看 pages/role02-pair-1.png（原第 1–2 页），并读 delivered/role-02/draft.md。Word 第 1 页 numeric fields are 后直接跳到 Here log1p，第 2 页仍引用 E-R2-01–04；确实缺四条独立公式。

辅助稿的 pending = F − D、delivery_log = log(1 + max(delivery_days,0))、review_ratio = V/F、review_mean 为有效答复星级均值，与已交 MD 对应。F/D/V 的预测日前条件和 F≥1 的资格已交代。恢复并没有引入二次 log、把缺失补成零或对星级取 log。可用于合稿恢复，最终 Word/PDF 仍须重新实际渲染确认公式显示，不能用本次文本抽检代替。

## 收件、文献与公开副本边界

读 receipt.json、references/support-status.csv 和 publication-map.json。收件状态区分可用、辅助修补已备与最终未验收；member_revisions_confirmed=false、full_report_accepted=false，与本次实际动作一致。没有把主代理修订写成成员重交或团队认可。

独立复核 scratch 中 6 个原附件副本的字节数与 SHA 均对 receipt；4 个 ZIP CRC 均通过。候选 87 文件未包含已识别的 Word 锁文件、.tmp 或 *_args_v3 载荷。原件的永久库外保存由主代理负责，本次未将 scratch 副本当作长期备份完成的证明。

逐一比较 5 份原 DOCX 与公开 DOCX 的 ZIP 部件：部件集合相同，差异只在 docProps/core.xml、docProps/app.xml，正文、媒体及其他部件不变。逐页比较 rendered/role01–05.pdf 与公开 PDF 的解码页面内容流，3/4/5/4/6 页共 22 页全部相同。这个检查证明本次副本未改变页面内容流；不是对所有可能隐私载体的额外全库认证。

文献状态表明确分开元数据/摘要核验、成员自报阅读位置与支持段落待读；3 号 5 篇支持段落仍 pending，5 号 Wilson/McNemar 仍候选且未在原稿引用，没有冒称全文核验。本次未联网重核 10 篇论文，不扩大为全文文献审查，最终逐句引用绑定仍待合稿完成。

## 结论、未抽范围与后续验收

本次指定样本未发现需先修复的新阻塞。可将这一版本作为“已收件、关键缺陷已识别、辅助修订可供合稿”的结果归档；原 5 号稿仍不能原样拼接，原 2/3 号稿须应用对应恢复/更正。

未独立通读五份 Word 共 22 页，也未独立重新审计 1/4 号全部内容、每个图/模型参数、全部引用支持、报告页数与提交要求；主代理已做的全页视觉及其他数值检查不变成本代理的检查。本次仅实际看所列四张页对图共 7 个源页，未检查最终合稿渲染。未拟合、评分、重新选模、执行交件脚本、修改项目文件、Git 操作或发送跨会话消息。

最小后续动作沿候选既有安排：将三份辅助修订和三张修正 CSV 真正并入整稿；在最终字号/尺寸下检查公式、表头、图注及图中文字；补被实际使用的文献支持位置；完成 6 号剩余内容及整稿一致性。上述尚未执行，用户学习、团队认可、最终完成和正式提交均不由本抽检升级。
