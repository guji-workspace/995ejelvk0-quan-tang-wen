# 寇𡨥 跑 guji family 的 dry-run 要点（12-06，manager v0.7.103）

- 命令 `guji family cluster|name-page|train|register <书> <字族名> --dry-run -w <书仓>`；family_flow.py 在 guji-agent 仓，用环境变量 `GUJI_AGENT_ROOT` 指到仓根（缺则 exit 2「找不到 family_flow.py」）。spec 在书仓 `families/寇𡨥.yaml`。
- spec 必填七项：name、chars、outsiders、fold: volume_mod_5、p_min、sim_model、norm_stroke。norm_stroke 不能写 null（算缺项），不传笔画宽写 0。
- **chars 里的两两对必须在 cv 字组登记表里**：冠寇、冠𡨥 不在（登记表只有 寇𡨥），所以 chars 只放 寇／𡨥，冠改成 outsiders 的陪衬字（CV4 12-04：准入范围＝寇／𡨥 两成员组）。要把冠纳成员，得先在 cv `near_groups/shape_pairs.json` 加这两对（CV3）。
- cluster dry-run 通过；train／register 的 dry-run 被「聚类已重做，名页还是旧的」状态检查拦下，要先真跑 cluster、name-page 出页才能往下。真跑等 GM2 发版稳定后、错开写库窗口。
- 金标补写：CV3 的 gold-1206 里 194 格 Sheldon 11-27 聚类页点选的寇𡨥人裁事件没落库；去掉 4 格存疑（035:132:8:14、009:167:3:3、011:166:8:20、029:77:4:3）后补写 190 格，批 H-sheldon-qtw-kou-20261206，actor=user level=human，带 u 与 source_rev，12-06 07:55Z 窗写库，rev_to 2184523，读回 dry-run 0 改动。
- **冠类看图抽样（12-06）**：从标签为冠的 596 格随机抽 60 格（seed 1206）逐张看大图，60/60 都是冠，没有一格是寇／𡨥或别的字，误标 0／60（95% 上界约 5%）。同日抽他类 120 格误拒 0／120。这是我看图判，不是人裁；冠与他类仍只作训练陪衬，不进金标。CV3 12-06 结论：冠不纳入寇𡨥组，成员只寇／𡨥，冠留在 K 类模型里作近邻类。
