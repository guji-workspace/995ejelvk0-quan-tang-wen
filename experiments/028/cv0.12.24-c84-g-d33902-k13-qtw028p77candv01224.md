# cv0.12.24-c84-g-d33902-k13-qtw028p77candv01224

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| column_gate | 160 | 0.7.53、0.7.68 | 11-17 00:11 → 11-18 07:55 | 0.5 分 |
| row_segment_gate | 160 | 0.7.104、0.7.53、0.7.68 | 11-17 00:16 → 12-02 21:37 | 0.3 分 |
| seed_admit | 160 | 0.7.104 | 11-25 04:38 → 12-06 02:12 | 52.7 分 |
| page_survey | 160 | 0.12.24、0.7.6 | 11-10 17:01 → 12-24 08:04 | 0.0 分 |
| invert_detect | 160 | 0.12.24、0.7.6 | 11-10 17:01 → 12-24 08:04 | 1.2 分 |
| border_detect | 160 | 0.12.24、0.7.37 | 11-14 21:01 → 12-24 08:05 | 13.1 分 |
| border_detect_gate | 160 | 0.12.24、0.7.37 | 11-14 21:05 → 12-24 08:05 | 2.0 分 |
| seal_detect | 160 | 0.12.24、0.7.37 | 11-14 21:05 → 12-24 08:05 | 1.5 分 |
| column_warp | 160 | 0.12.24、0.7.53、0.7.68 | 11-17 00:06 → 12-24 08:05 | 19.4 分 |
| column_band | 1 | 0.12.24 | 12-24 08:05 → 12-24 08:05 | 0.0 分 |
| column_end | 1 | 0.12.24 | 12-24 08:05 → 12-24 08:05 | 0.0 分 |
| column_geometry | 1 | 0.12.24 | 12-24 08:05 → 12-24 08:05 | 0.0 分 |
| row_segment | 160 | 0.12.24、0.7.104、0.7.53、0.7.68 | 11-17 00:11 → 12-24 08:06 | 21.5 分 |
| cell_shrink | 160 | 0.12.24、0.7.104、0.7.53、0.7.68 | 11-17 00:16 → 12-24 08:06 | 9.1 分 |
| cut_gate | 1 | 0.12.24 | 12-24 08:06 → 12-24 08:06 | 0.0 分 |
| glyph_match | 160 | 0.12.24、0.7.101、0.7.104 | 11-24 21:36 → 12-24 08:07 | 56.2 分 |
| glyph_near | 1 | 0.12.24 | 12-24 08:07 → 12-24 08:07 | 0.1 分 |
| rare_candidates | 160 | 0.12.24、0.7.101、0.7.104 | 11-24 21:52 → 12-24 08:07 | 3.5 分 |
| cell_traits | 1 | 0.12.24 | 12-24 08:08 → 12-24 08:08 | 0.0 分 |
| glyph_analyzer | 1 | 0.12.24 | 12-24 08:08 → 12-24 08:08 | 0.0 分 |
| align_ref | 160 | 0.12.24、0.7.101、0.7.104 | 11-24 21:53 → 12-24 08:08 | 0.9 分 |
| context_decide | 160 | 0.12.24、0.7.101、0.7.104 | 11-24 21:53 → 12-24 08:08 | 0.3 分 |
| cell_state | 1 | 0.12.24 | 12-24 08:09 → 12-24 08:09 | 0.0 分 |
| group_decision | 1 | 0.12.24 | 12-24 08:09 → 12-24 08:09 | 0.0 分 |
| char_decide | 1 | 0.12.24 | 12-24 08:09 → 12-24 08:12 | 3.4 分 |
| decide_gate | 1 | 0.12.24 | 12-24 08:12 → 12-24 08:12 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.24 | 12-24 08:12 → 12-24 08:12 | 0.0 分 |
| glyph_final | 1 | 0.12.24 | 12-24 08:13 → 12-24 08:13 | 0.0 分 |

## 基本信息

- 册：028
- 存包：2026-12-24T16:13:57Z；说明：QTW 补漏字页候选包（cv v0.12.24，只含 028 第77页重出，带整列钉；不标 main、未换包，供 CV4 只读验 scratch_suspect 闸）
- 基线（存包时该册的 main）：`cv0.7.104-c83-g-13cb83-k13-qtw028-qg`
- 包：`products/995ejelvk0/028/cv0.12.24-c84-g-d33902-k13-qtw028p77candv01224`（2446 个文件，12.3 MB）；取回 `guji products pack fetch 028 --label cv0.12.24-c84-g-d33902-k13-qtw028p77candv01224 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.24 | d2211a942135 | 84 | 27 | — | h1:12457:d33902f4d80a51a3 | 995ejelvk0@main:3369710 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 28 册＝清華 CADAL 卷99-100＋卷101-102（2 件，去封面封底，共 160 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/28。
id: "028"
title: 欽定全唐文（卷99–102）
edition: keben
corpus: 84             # 12-08 总览：底库 b32→b38（书库 v89 不变；cv≥0.10.36 变体表配 b38，供 decide-bench，CV0 建议）；之前 corpus 82 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v85＋底库 b30（d1 换底，切分线 11-18）；之前 书库 v78＋底库 b27（切分线 11-16：右半小字标半格 R031；v77 002:33:9 表行；v76 闕；钉子账 corpus-pack/pins/）
code: 13               # 11-25：k13（cv#1914 起与 k11 全 27 步指纹相同、不过期，CV4；cv dev 不再认 k11，网站精校要用）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
raw_dir: data_full/028
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 160]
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
  # 2026-11-10 切分线 f2：p31 左边最后一条界行漏探，第 9 列框到版心外线、把版心书名卷次框进来，人核界行（右上原点 x，看图量）
  border_detect:
    vline_overrides:
      31: [518, 858, 1208, 1551, 1890, 2249, 2590, 2950, 3303, 3650]
  # 2026-11-10 切分线（016–030 开工）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      5: [{kind: crisp, bbox: [659, 2815, 1296, 3471]}, {kind: crisp, bbox: [586, 3724, 1321, 4477]}, {kind: crisp, bbox: [511, 4701, 1298, 5491]}]
      70: [{kind: crisp, bbox: [3079, 4713, 3833, 5512]}]
      77: [{kind: crisp, bbox: [635, 2944, 1258, 3593]}, {kind: crisp, bbox: [553, 3742, 1287, 4493]}, {kind: crisp, bbox: [517, 4695, 1306, 5496]}]
      160: [{kind: crisp, bbox: [3000, 4630, 3806, 5425]}]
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

