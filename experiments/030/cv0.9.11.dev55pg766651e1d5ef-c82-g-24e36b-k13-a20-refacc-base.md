# cv0.9.11.dev55pg766651e1d5ef-c82-g-24e36b-k13-a20-refacc-base

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 194 | 0.7.5 | 11-10 15:03 → 11-10 15:03 | 0.0 分 |
| invert_detect | 194 | 0.7.5 | 11-10 15:03 → 11-10 15:04 | 1.5 分 |
| column_gate | 194 | 0.7.53、0.7.68 | 11-17 00:13 → 11-18 07:55 | 0.6 分 |
| row_segment_gate | 194 | 0.7.53、0.7.68、0.7.74 | 11-17 00:21 → 11-19 04:25 | 0.3 分 |
| border_detect | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:33 → 11-27 15:38 | 22.0 分 |
| border_detect_gate | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:38 → 11-27 15:39 | 1.9 分 |
| seal_detect | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:39 → 11-27 15:39 | 1.5 分 |
| column_warp | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:39 → 11-27 15:44 | 20.4 分 |
| column_band | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:45 → 11-27 15:45 | 1.0 分 |
| column_end | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:45 → 11-27 15:45 | 1.6 分 |
| column_geometry | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:45 → 11-27 15:46 | 0.5 分 |
| row_segment | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 15:46 → 11-27 16:06 | 19.4 分 |
| cell_shrink | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:06 → 11-27 16:08 | 8.6 分 |
| cut_gate | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:08 → 11-27 16:08 | 0.5 分 |
| glyph_match | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:09 → 11-27 16:23 | 37.2 分 |
| rare_candidates | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:23 → 11-27 16:24 | 4.9 分 |
| align_ref | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:24 → 11-27 16:24 | 0.4 分 |
| context_decide | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:24 → 11-27 16:25 | 0.6 分 |
| seed_admit | 194 | 0.9.11.dev55+g766651e1d5ef | 11-27 16:25 → 11-27 16:30 | 14.5 分 |

## 基本信息

- 册：030
- 存包：2026-11-28T00:30:56Z；说明：CV0 参校本准确度分档：全唐文 030 基线（分支开关关）（任务 #18272）
- 基线（存包时该册的 main）：`cv0.7.104-c82-g-640c04-k11-qtw030-vj1-a4`
- 包：`products/995ejelvk0/030/cv0.9.11.dev55pg766651e1d5ef-c82-g-24e36b-k13-a20-refacc-base`（3708 个文件，15.4 MB）；取回 `guji products pack fetch 030 --label cv0.9.11.dev55pg766651e1d5ef-c82-g-24e36b-k13-a20-refacc-base --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.9.11.dev55+g766651e1d5ef | 766651e1d5ef | 82 | 27 | — | h1:10735:24e36b80fd192b9a | 995ejelvk0@main:1564467 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 30 册＝清華 CADAL 卷107-108＋卷109-110（2 件，去封面封底，共 194 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/30。
id: "030"
title: 欽定全唐文（卷107–110）
edition: keben
corpus: 82             # 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v86＋底库 b30（切分线 11-18）；之前 语料总号：书库 v78＋底库 b27（切分线 11-16：右半小字标半格 R031；v77 002:33:9 表行；v76 闕；钉子账 corpus-pack/pins/）
code: 13               # 11-25：k13（cv#1914 起与 k11 全 27 步指纹相同、不过期，CV4；cv dev 不再认 k11，网站精校要用）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
raw_dir: data_full/030
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 194]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
iron_gate: true
params:
  # 2026-11-10 切分线（016–030 开工）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      7: [{kind: crisp, bbox: [618, 2832, 1241, 3483]}, {kind: crisp, bbox: [537, 3799, 1262, 4553]}, {kind: crisp, bbox: [460, 4643, 1240, 5434]}]
      90: [{kind: crisp, bbox: [3023, 4687, 3793, 5491]}]
      99: [{kind: crisp, bbox: [565, 3033, 1191, 3688]}, {kind: crisp, bbox: [497, 3839, 1233, 4593]}, {kind: crisp, bbox: [466, 4737, 1246, 5571]}]
      194: [{kind: crisp, bbox: [2983, 4692, 3786, 5500]}]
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

