# `families/` — 欽定全唐文（`995ejelvk0`）形近字族 Spec 说明

本目录存放 `tools/shape_family/family_flow.py` 使用的形近字族 YAML 配置。

## 与中心 D1（`guji-data-main`）对齐状态（2026-12-27）

| 状态 | 字族 | 说明 |
|---|---|---|
| **已对齐（10）** | `bei`, `bing`, `da`, `han`, `hu`, `liang`, `sheng`, `tan`, `yao`, `zhang` | 中心 `config/groups/family/<name>.json` 与本目录 YAML 一一对应，且均已收录于中心 `config/groups/pair_clf.json`（v21）。 |
| **本次补齐（4）** | `chan`, `gua`, `ji`, `nie` | 中心模型已于 `2026-12-11T02:34:27Z` 活跃上线（`rev 2396349–2396355`），并已收录于中心 `pair_clf.json` v21；本次依据中心模型 JSON 补建对应 YAML（注：`nie.yaml` 的 `p_min: 0.994` 按中心模型取值）。因中心 JSON 未持久化 `outsiders` 候选字表（仅记录 `n_train['他']`），4 份 YAML 的 `outsiders.chars` 暂留空并注明，重跑 `outsiders` 阶段前需补全。 |
| **半上线（1）** | `ya` | 仓库已有 `families/ya.yaml` 与本地训练产物 `experiments/family-ya/model.json`（`n=128`, `held: err_hard=3, give=2, give_err=0`），且 3 对（`𠌤𠍴` / `𠌤𠎝` / `𠍴𠎝`）已并入中心 `pair_clf.json` v21；但中心 D1 **缺失** `config/groups/family/ya.json`，待协调确认是否补传。 |
| **未训练（1）** | `xia` | 仓库仅有 `families/xia.yaml`（`[祫, 袷]`），无中心模型、未收录于 `pair_clf.json`，待确认立项训练或归档。 |
| **旧专项流程（1）** | `寇𡨥` | 走 `stages.final: [kou]` 与 `config/groups/ids/kou.json`（不走 `family/*.json`），`寇𡨥` 对已在中心 `pair_clf.json` v21 生效（tier 3）。 |

## `pair_clf` 快照说明

- 历史陈旧副本 `config/groups/pair_clf_after_1207.json`（v10，128 对，169,154 B，SHA-256 `d643c05c…`，仓库内 0 引用）已于本次 PR 移除。
- 中心权威模型为 `config/groups/pair_clf.json`（v21，156 对，207,387 B，`rev=2407287`，SHA-256 `d37a136f23f72bc5025bd9f3e28530da9f763b9396194e497ad0ccec4c80ee4e`），与仓库 `experiments/family-ya/pair_clf.merged.json` 字节级一致。
