# 寇𡨥 跑 guji family 的 dry-run 要点（12-06，manager v0.7.103）

- 命令 `guji family cluster|name-page|train|register <书> <字族名> --dry-run -w <书仓>`；family_flow.py 在 guji-agent 仓，用环境变量 `GUJI_AGENT_ROOT` 指到仓根（缺则 exit 2「找不到 family_flow.py」）。spec 在书仓 `families/寇𡨥.yaml`。
- spec 必填七项：name、chars、outsiders、fold: volume_mod_5、p_min、sim_model、norm_stroke。norm_stroke 不能写 null（算缺项），不传笔画宽写 0。
- **chars 里的两两对必须在 cv 字组登记表里**：冠寇、冠𡨥 不在（登记表只有 寇𡨥），所以 chars 只放 寇／𡨥，冠改成 outsiders 的陪衬字（CV4 12-04：准入范围＝寇／𡨥 两成员组）。要把冠纳成员，得先在 cv `near_groups/shape_pairs.json` 加这两对（CV3）。
- cluster dry-run 通过；train／register 的 dry-run 被「聚类已重做，名页还是旧的」状态检查拦下，要先真跑 cluster、name-page 出页才能往下。真跑等 GM2 发版稳定后、错开写库窗口。
- 金标补写：CV3 的 gold-1206 里 194 格 Sheldon 11-27 聚类页点选的寇𡨥人裁事件没落库；去掉 4 格存疑（035:132:8:14、009:167:3:3、011:166:8:20、029:77:4:3）后补写 190 格，批 H-sheldon-qtw-kou-20261206，actor=user level=human，带 u 与 source_rev，12-06 07:55Z 窗写库，rev_to 2184523，读回 dry-run 0 改动。
- **冠类看图抽样（12-06）**：从标签为冠的 596 格随机抽 60 格（seed 1206）逐张看大图，60/60 都是冠，没有一格是寇／𡨥或别的字，误标 0／60（95% 上界约 5%）。同日抽他类 120 格误拒 0／120。这是我看图判，不是人裁；冠与他类仍只作训练陪衬，不进金标。CV3 12-06 结论：冠不纳入寇𡨥组，成员只寇／𡨥，冠留在 K 类模型里作近邻类。

## 补记 12-07：寇𡨥 194 格 11-27 人裁当初没落库（答 GM2）

- 已知：11-27 Sheldon 点选的标签（kou_family.spec.json 的 labels）在 001–030 共 284 格，当时只写了 213 条事件，12-03 补了 35；031–060 的人裁当时整批没走事件。
- 12-06 补写 190 条（031–060 共 166，001–030 共 24），来源是 CV3 gold-1206 的 kou_gold.json 里 human_unlanded 条目（194）去掉 4 个 doubt 格；写入 :55 窗口，rev_to 2184523，再 dry-run 0 改动读回确认。
- **没核实的**：漏落的根因（标注页回收漏了／聚类页 picks 没走 ingest 或 emit --cluster）我没有追 emit/ingest 代码，也没逐格对 Sheldon 原始点选 JSON；190 格是对 kou_gold.json 的标签，而该标签由 11-27 点选衍生，所以对得上点选的程度取决于 CV3 的衍生是否准确。建议 GM2 用原始点选 JSON 对一遍 190 格，并查 emit --cluster 是否会跳过 031 之后的册。
- 因此暂不能断定是共用工具缺陷还是流程缺口。

### 12-07 GM2 核对后的更正
- 来源写作：**spec labels（11-27 点选转存），未对原始点选**。GM2 已核：190 格与 kou_gold human_unlanded 一致、194 格与 spec labels 逐格同字、12-03 的 35 条与这 194 格 0 重叠。
- 结论：11-27 点选只存进 spec labels、没走事件（031–060 整批同理）。emit --cluster 无按册过滤缺陷，只发聚类页类、不碰 spec labels，属流程缺口，不是工具漏格。
- 原始点选 = 11-27 聚类页（https://claude.ai/artifact/QL5fyGnpdYdz4Bh1ggx9SA ，寇/𡨥 456 格聚 11 类、每类一次点选，叠基准标签得 460）；页数据另见 /mnt/project-files/qtw-tools/寇𡨥分类器-2026-11-27/ 与 形近对聚类一页定夺-2026-11-27/sheldon点选结果/。
- 以后用 spec labels 作人裁来源，要同时走一次事件落库并读回。
