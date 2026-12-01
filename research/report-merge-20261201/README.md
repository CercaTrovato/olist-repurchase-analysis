# Six Sigma · 25页报告合稿审阅版

六人回传按已认可的单栏 IEEEtran 课程样式合成同一报告：A4、25 mm页边距、Times New Roman 11 bp、22 bp双倍基线，封面与一页摘要、六章、附录参考文献合计25页。含6幅矢量图、11表、8式、16条自动编号引用。表题到表上边线新增8 bp间距。

[公开审阅PDF](IS6400_Report.pdf) · [可编辑LaTeX](IS6400_Report.tex) · [引用源](references.bib) · [聚合数据](data/) · [核查依据](evidence/)

姓名封面用于公开审阅；六人学号只在本地私有封面版本，公开源与ZIP不含学号/聊天截图。没有正式提交。

正文沿教师六章：I背景与研究对象；II业务问题；III数据、窗口、清洗和EDA；IV模型/分群/评价；V筛选、补字段、后期检查、覆盖、概率/价值；VI业务行动、内容试验、局限与下一步。合稿采用已核修订：CV每折42/43个正例、同容量不同名单、恢复五月/六月基线、单独列后期依赖和各run身份。

实验结果沿用已存历史拟合与聚合底表，本批没有新训练、客户评分或测试集选模。概率/价值扩展的80/20拟合校准不与全十月主线混用。五月普通LR多2个命中、分群未提高总命中、内容试验尚未实施等结果保留。

## 编译与图源

安装Times New Roman与TeX工具，目录内运行 `tectonic IS6400_Report.tex`，或XeLaTeX→BibTeX→XeLaTeX两遍。IEEEtran.cls随源包保留；IEEEtran.bst由TeX发行版提供。只重画主线四图可运行 `python make_figures.py`；概率/价值两图运行 `python make_role06_figures.py`。需要pandas与Matplotlib；只读本包CSV，不拟合模型、不读取客户明细、不联网。图源同时保留PDF/SVG/PNG。

当前是供本人及全组核阅的合稿，成员回传不等于已共同核准每项合稿修订；最终提交人、全文内容认可和Canvas上传仍需实际完成。独立抽检记录随review目录保存，抽检不冒称全篇逐句审稿。
