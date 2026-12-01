# 2号四条公式：从已交Markdown恢复

Word实际渲染缺少四条独立公式，原draft.md包含完整文本；没有推造新公式。合稿采用下列可编辑数学形式，稳定ID稍后统一自动编号。F为六个月内合格订单，D为预测日前已有效送达订单，V为预测日前有有效答复评价的订单；样本资格保证F≥1。

$$\mathrm{pending}=F-D. \tag{E-R2-01}$$
$$\mathrm{delivery\_log}=\log\bigl(1+\max(\mathrm{delivery\_days},0)\bigr). \tag{E-R2-02}$$
$$\mathrm{review\_ratio}=\frac{V}{F}. \tag{E-R2-03}$$
$$\mathrm{review\_mean}=\operatorname{mean}(\text{valid answered review stars}),\quad\text{stars}\in\{1,2,3,4,5\}. \tag{E-R2-04}$$

源Word第1页“numeric fields are”之后直接跳到“Here log1p”，第2页仍引用E-R2-01–04；本修补消除这四个悬空公式引用。missing flags保持原定义，新的配送对数列不再二次log，星级不取log。
