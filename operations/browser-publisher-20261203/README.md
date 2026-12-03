# IS6400 已提交状态的线上同步修复

本地与GitHub已记录报告提交，线上仍停在12/1旧版本。本轮用户要求完成同步并实际确认看板显示“报告已提交”。

## 实际定位与修复

1. Vercel项目管理页显示系统DDoS Mitigation挑战拦截；自定义规则为0，Bot Protection和Attack Mode未开启。命令行请求会收到安全检查HTML。采用独立浏览器发布入口，在正常通过验证的浏览器里执行原发布协议；没有复制挑战会话或关闭防火墙，没有新增成员权限或付费升级。
2. 发布推进到新增附件时，签名上传通道创建失败。对该内容寻址对象做只读诊断，实际4558字节与清单相同、SHA-256一致。新增恢复逻辑：签名通道失败后尝试读取既有对象，只有实际长度和SHA-256均吻合才把当前草稿附件记为已核；缺失或不符就保留失败，不覆盖存储对象。

原发布令牌校验、GitHub身份、课程绑定、只读成员策略、文件白名单、逐件字节校验和发布版本冲突检查保留。新增页面不含凭据和课程正文，当前只接收本机IS6400发布包；凭据仅存在本地临时包及浏览器内存，任务结束清除。

## 代码与核验

- [浏览器页面](source/src/publish.html)与[客户端](source/src/publish-client.mjs)。
- [断点恢复处理](source/server/app.mjs)与[4项回归测试](source/test/resume-upload.test.mjs)。
- [构建入口](source/scripts/build.mjs)及[实现检查记录](implementation-checks.json)。
- 40项测试通过，覆盖既有真实数据库/RLS/发布流程测试与新恢复场景；构建通过。
- 生产部署 `dpl_97KqVC3PjHSR4gQ6Qhhxqq7fj41V` READY，正式域名为 `cityu-board-online.vercel.app`。

本轮的实际发布结果与页面回读在完成后记录于`publication-receipt.json`；此目录不保存本机发布令牌、私有上传包或任何组员学号。


## 实际发布与页面回读已完成

版本 `975351b8-2b57-47a6-aa7f-8fb85a452152`，内容SHA256 `c8bf0470f3ba4513f836380dabad06b798e89d1cced8cb8066743a7ced380ff8`。250附件全部核验，复用249、上传1。浏览器发布接口提交后回读release/hash一致；再刷新正式看板，实际看到“最终报告已提交，等待评分”、17:10成功回执文件名，以及报告交付已完成。

[实际截图](online-report-submitted.jpg) · [发布与UI回执](publication-receipt.json) · [本机导出示例](source/scripts/prepare-job.example.mjs)。线上更新时间显示2026/12/3 20:32:49，评分仍未知。
