# cv0.12.19-c84-g-de23d6-k13-qtw011p8splicev01226

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| column_gate | 174 | 0.7.53、0.7.68 | 11-16 23:40 → 11-18 05:48 | 0.6 分 |
| row_segment_gate | 174 | 0.7.104、0.7.53、0.7.68 | 11-16 23:46 → 12-02 12:29 | 0.3 分 |
| seed_admit | 174 | 0.7.104 | 11-25 08:02 → 12-02 13:04 | 84.5 分 |
| page_survey | 174 | 0.12.25、0.6.1.dev188+gb85f881a7730 | 11-03 15:57 → 12-26 00:57 | 0.0 分 |
| invert_detect | 174 | 0.12.25、0.6.1.dev188+gb85f881a7730 | 11-03 15:57 → 12-26 00:57 | 1.6 分 |
| border_detect | 174 | 0.12.25、0.7.37 | 11-14 18:30 → 12-26 00:57 | 14.2 分 |
| border_detect_gate | 174 | 0.12.25、0.7.37 | 11-14 18:33 → 12-26 00:57 | 2.1 分 |
| seal_detect | 174 | 0.12.25、0.7.37 | 11-14 18:34 → 12-26 00:58 | 1.6 分 |
| column_warp | 174 | 0.12.25、0.7.53、0.7.68 | 11-16 23:33 → 12-26 00:58 | 27.4 分 |
| column_band | 1 | 0.12.25 | 12-26 00:58 → 12-26 00:58 | 0.0 分 |
| column_end | 1 | 0.12.25 | 12-26 00:58 → 12-26 00:58 | 0.0 分 |
| column_geometry | 1 | 0.12.25 | 12-26 00:58 → 12-26 00:58 | 0.0 分 |
| row_segment | 174 | 0.12.25、0.7.104、0.7.53、0.7.68 | 11-16 23:40 → 12-26 00:59 | 26.0 分 |
| cell_shrink | 174 | 0.12.25、0.7.104、0.7.53、0.7.68 | 11-16 23:46 → 12-26 00:59 | 9.3 分 |
| cut_gate | 1 | 0.12.25 | 12-26 00:59 → 12-26 00:59 | 0.0 分 |
| glyph_match | 174 | 0.12.25、0.7.101、0.7.104 | 11-24 20:28 → 12-26 01:00 | 72.3 分 |
| glyph_near | 1 | 0.12.25 | 12-26 01:00 → 12-26 01:00 | 0.2 分 |
| rare_candidates | 174 | 0.12.25、0.7.101、0.7.104 | 11-24 20:49 → 12-26 01:00 | 4.3 分 |
| cell_traits | 1 | 0.12.25 | 12-26 01:00 → 12-26 01:00 | 0.0 分 |
| glyph_analyzer | 1 | 0.12.25 | 12-26 01:01 → 12-26 01:01 | 0.0 分 |
| align_ref | 174 | 0.12.25、0.7.101、0.7.104 | 11-24 20:50 → 12-26 01:01 | 0.9 分 |
| context_decide | 174 | 0.12.25、0.7.101、0.7.104 | 11-24 20:51 → 12-26 01:01 | 0.2 分 |
| cell_state | 1 | 0.12.25 | 12-26 01:02 → 12-26 01:02 | 0.0 分 |
| group_decision | 1 | 0.12.25 | 12-26 01:02 → 12-26 01:02 | 0.0 分 |
| char_decide | 1 | 0.12.25 | 12-26 01:03 → 12-26 01:03 | 0.0 分 |
| decide_gate | 1 | 0.12.25 | 12-26 01:03 → 12-26 01:03 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.25 | 12-26 01:03 → 12-26 01:03 | 0.2 分 |
| glyph_final | 1 | 0.12.25 | 12-26 01:04 → 12-26 01:04 | 0.0 分 |

## 基本信息

- 册：011
- 存包：2026-12-26T09:15:17Z；说明：011 整册包：main 底包 cv0.7.104 + 候选 p8
- 基线（存包时该册的 main）：`cv0.7.104-c83-g-a84863-k13-qtw011-b8-a2`
- 包：`products/995ejelvk0/011/cv0.12.19-c84-g-de23d6-k13-qtw011p8splicev01226`（2655 个文件，13.7 MB）；取回 `guji products pack fetch 011 --label cv0.12.19-c84-g-de23d6-k13-qtw011p8splicev01226 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.19 | 8337b1ea2ba9 | 84 | 27 | — | h1:12506:de23d6e8b1da4d3a | 995ejelvk0@main:3690202 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 11 册＝清華 CADAL 卷31-32＋卷33-34（2 件，去封面封底，共 174 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/11。
id: "011"
title: 欽定全唐文（卷31–34）
edition: keben
corpus: 84             # 12-08 总览：底库 b32→b38（书库 v89 不变；cv≥0.10.36 变体表配 b38，供 decide-bench，CV0 建议）；之前 corpus 82 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v85＋底库 b30（d1 换底，切分线 11-18）；之前 书库 v78＋底库 b27（切分线 11-16：右半小字标半格 R031；v77 002:33:9 表行；v76 闕；钉子账 corpus-pack/pins/）
code: 13               # 11-25：k13（cv#1914 起与 k11 全 27 步指纹相同、不过期，CV4；cv dev 不再认 k11，网站精校要用）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
raw_dir: data_full/011
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 174]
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
  # 2026-11-03 成片页列线：卷首页藏书印（清華 CADAL 本三方印，seal_detect 模板认不出）人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      90: [{kind: crisp, bbox: [3005, 4717, 3755, 5487]}]   # 卷末空页左下藏书印（11-03 模板定位）
      174: [{kind: crisp, bbox: [3094, 4724, 3844, 5494]}]   # 卷末空页左下藏书印（11-03 模板定位）
      7: [{kind: crisp, bbox: [481, 2876, 1231, 3550]}, {kind: crisp, bbox: [481, 3812, 1280, 5520]}]
      95: [{kind: crisp, bbox: [435, 2873, 1213, 3514]}, {kind: crisp, bbox: [435, 3701, 1222, 4475]}, {kind: crisp, bbox: [435, 4637, 1280, 5523]}]
  row_segment:
    layout_prior: corpus/qtw_layout.jsonl
  align_ref:
    page_pins: page_pins.jsonl
  seed_admit:
    group_flow_ref_alias: {"間": "閒"}   # 2026-12-02 总览补：001–030 各轮交单 params 都带（同 031–060 册层），书层/册层原缺，status 复现不出
    lane_lib_veto_pairs: ["寇𡨥", "奧奥", "遙遥", "皐臯", "冑胄", "冊𠕋", "稟禀", "污汚", "并幷", "祆祅", "裨禆", "汜氾", "曡疊", "㮣槩", "場塲", "望朢", "襃裦", "豎䜿", "圯圮", "冗宂", "剿勦", "協恊", "柳栁", "類𩔖"]
    solo_5b_cov: 0.98   # 2026-11-10 Sheldon 定（卡片）：005–015 同 001–003 开无参照放行；c42 离线估放 31 格（𥳑 27 等）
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

