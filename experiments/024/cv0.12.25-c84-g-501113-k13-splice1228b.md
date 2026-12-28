# cv0.12.25-c84-g-501113-k13-splice1228b

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| column_gate | 194 | 0.7.53、0.7.68 | 11-17 00:01 → 11-18 07:55 | 0.6 分 |
| row_segment_gate | 194 | 0.7.104、0.7.53、0.7.68 | 11-17 00:10 → 12-02 13:53 | 0.3 分 |
| seed_admit | 194 | 0.7.104 | 11-25 04:12 → 12-06 19:56 | 71.1 分 |
| page_survey | 194 | 0.12.25、0.7.5 | 11-10 15:03 → 12-24 19:25 | 0.0 分 |
| invert_detect | 194 | 0.12.25、0.7.5 | 11-10 15:03 → 12-24 19:25 | 1.4 分 |
| border_detect | 194 | 0.12.25、0.7.37 | 11-14 20:10 → 12-24 19:26 | 14.2 分 |
| border_detect_gate | 194 | 0.12.25、0.7.37 | 11-14 20:13 → 12-24 19:26 | 2.1 分 |
| seal_detect | 194 | 0.12.25、0.7.37 | 11-14 20:14 → 12-24 19:26 | 1.5 分 |
| column_warp | 194 | 0.12.25、0.7.53、0.7.68 | 11-16 23:56 → 12-24 19:26 | 22.3 分 |
| column_band | 1 | 0.12.25 | 12-24 19:26 → 12-24 19:26 | 0.0 分 |
| column_end | 1 | 0.12.25 | 12-24 19:27 → 12-24 19:27 | 0.0 分 |
| column_geometry | 1 | 0.12.25 | 12-24 19:27 → 12-24 19:27 | 0.0 分 |
| row_segment | 194 | 0.12.25、0.7.104、0.7.53、0.7.68 | 11-17 00:02 → 12-24 19:28 | 33.2 分 |
| cell_shrink | 194 | 0.12.25、0.7.104、0.7.53、0.7.68 | 11-17 00:10 → 12-24 19:28 | 10.4 分 |
| cut_gate | 1 | 0.12.25 | 12-24 19:28 → 12-24 19:28 | 0.0 分 |
| glyph_match | 194 | 0.12.25、0.7.101、0.7.104 | 11-24 21:31 → 12-24 19:30 | 82.1 分 |
| glyph_near | 1 | 0.12.25 | 12-24 19:30 → 12-24 19:30 | 0.0 分 |
| rare_candidates | 194 | 0.12.25、0.7.101、0.7.104 | 11-24 21:53 → 12-24 19:30 | 5.5 分 |
| cell_traits | 1 | 0.12.25 | 12-24 19:30 → 12-24 19:30 | 0.0 分 |
| glyph_analyzer | 1 | 0.12.25 | 12-24 19:31 → 12-24 19:31 | 0.0 分 |
| align_ref | 194 | 0.12.25、0.7.101、0.7.104 | 11-24 21:54 → 12-24 19:31 | 1.0 分 |
| context_decide | 194 | 0.12.25、0.7.101、0.7.104 | 11-24 21:55 → 12-24 19:36 | 0.3 分 |
| cell_state | 1 | 0.12.25 | 12-24 19:37 → 12-24 19:37 | 0.0 分 |
| group_decision | 1 | 0.12.25 | 12-24 19:37 → 12-24 19:37 | 0.0 分 |
| char_decide | 1 | 0.12.25 | 12-24 19:40 → 12-24 19:40 | 0.1 分 |
| decide_gate | 1 | 0.12.25 | 12-24 19:40 → 12-24 19:40 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.25 | 12-24 19:40 → 12-24 19:40 | 0.0 分 |
| glyph_final | 1 | 0.12.25 | 12-24 19:41 → 12-24 19:41 | 0.0 分 |

## 基本信息

- 册：024
- 存包：2026-12-28T17:26:36Z；说明：QTW 12-28：024 拼接 p154（候选 cv0.12.19）；页外与现 main 逐字节同；GM2 12-28 窄例外
- 基线（存包时该册的 main）：`cv0.7.104-c83-g-3c4474-k13-rc024-2192469`
- 包：`products/995ejelvk0/024/cv0.12.25-c84-g-501113-k13-splice1228b`（2956 个文件，13.7 MB）；取回 `guji products pack fetch 024 --label cv0.12.25-c84-g-501113-k13-splice1228b --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.25 | bd4ba04fe613 | 84 | 27 | — | h1:12446:5011138f89c963a0 | 995ejelvk0@main:3806330 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 24 册＝清華 CADAL 卷83-84＋卷85-86（2 件，去封面封底，共 194 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/24。
id: "024"
title: 欽定全唐文（卷83–86）
edition: keben
corpus: 84             # 12-08 总览：底库 b32→b38（书库 v89 不变；cv≥0.10.36 变体表配 b38，供 decide-bench，CV0 建议）；之前 corpus 82 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v86＋底库 b30（切分线 11-18）；之前 语料总号：书库 v78＋底库 b27（切分线 11-16：右半小字标半格 R031；v77 002:33:9 表行；v76 闕；钉子账 corpus-pack/pins/）
code: 13               # 11-25：k13（cv#1914 起与 k11 全 27 步指纹相同、不过期，CV4；cv dev 不再认 k11，网站精校要用）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
raw_dir: data_full/024
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 194]

# 2026-12-23 QTW：154 是册末/卷末短页（正文 2–3 列），border_detect_gate 误判页型 label 整页跳过、书文 0 字；按正文切（根因归问题归类表 D13，CV0/CV1 12-23 定书线写页级 body）。本册现役主包 cv 较旧，不识页级开关表，写后只补跑这一页（--pages），不整册重跑。
page_kinds:
  body: [154]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
    form: column
    script: trad
    accuracy: high
    accuracy_evidence: "CV0 11-27 全唐文 030/050/070/090 一致 99.57–99.96%，下限 99.52%；码位异体差 1.36%（已归一）"
iron_gate: true
params:
  # 2026-11-10 切分线（016–030 开工）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      5: [{kind: crisp, bbox: [665, 2889, 1299, 3540]}, {kind: crisp, bbox: [577, 3766, 1318, 4521]}, {kind: crisp, bbox: [547, 4701, 1354, 5485]}]
      94: [{kind: crisp, bbox: [3004, 4628, 3802, 5432]}]
      97: [{kind: crisp, bbox: [643, 2894, 1265, 3545]}, {kind: crisp, bbox: [545, 3703, 1235, 4458]}, {kind: crisp, bbox: [566, 4671, 1345, 5474]}]
      194: [{kind: crisp, bbox: [3032, 4670, 3837, 5476]}]
  # 2026-11-10 切分线：016 起不再离线两遍出格位表（make_qtw_layout），Step3 自动配页边跑边出（cv #1162 column_text；A22 005–015 原型：与离线表逐列同约 96%、正文页 1,800 多页配页 0 错）。
  # 人核改格写 corpus/qtw_pagemap_overrides.jsonl（page_map_overrides）；开着 page_map 时 layout_prior 不用。
  row_segment:
    page_map: strict
    page_map_ref: column_text
    page_map_ref_file: qtw_kanripo_grid.txt
    page_map_pins: page_pins.jsonl
    page_map_overrides: qtw_pagemap_overrides.jsonl
  align_ref:
    page_pins: page_pins.jsonl
  seed_admit:
    group_flow_ref_alias: {"間": "閒"}   # 2026-12-02 总览补：001–030 各轮交单 params 都带（同 031–060 册层），书层/册层原缺，status 复现不出
    lane_lib_veto_pairs: ["寇𡨥", "奧奥", "遙遥", "皐臯", "冑胄", "冊𠕋", "稟禀", "污汚", "并幷", "祆祅", "裨禆", "汜氾", "曡疊", "㮣槩", "場塲", "望朢", "襃裦", "豎䜿", "圯圮", "冗宂", "剿勦", "協恊", "柳栁", "類𩔖"]
    consensus_lib_cov: 0.97   # 2026-11-11 Sheldon 卡定（cv v0.7.8 #1418）：共识升档 same 库字放行，016–030 实放 80 格 0 错
    group_flow_pair_shape_nm_5b: true   # 2026-11-11 总览：同 001–003（cv #1388）；f1 回放放 46、f2 放 16（王／大太刻形），形近字线逐格看图 0 错
    solo_5b_cov: 0.98   # 照 005–015（2026-11-10 Sheldon 定）
    ji_yi_si_review: true
    ji_yi_si_ctx_rule: true
    rare_ref: true
    context_guard_diff: true
    context_guard_ref_blank: true
    context_guard_ref_prefer: true
    shadow_veto: true
    shadow_conf: 0.8
    lane_witness3: true
    lane_coord: true
    lane_seal: true
    occluded_manual_seal_blank: true   # 2026-11-21 切分线（A31 cv v0.7.92 #印框格记空，总览定 001–060 全开）：人定印框压着、无坐标对位字的遮挡格判非字
    occluded_seal_align_yield: true    # 同上，A31 建议同开（印框下对位字让位）；保险 occluded_seal_keep_cov 缺省 0.93
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-28T19:18:42Z ★ 标为 main：QTW 12-28：024 拼接包（p154）标 main，GM2 12-28 窄例外
