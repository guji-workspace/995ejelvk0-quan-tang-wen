# cv0.7.37-c71-g-b4081c-k8-qtw106-u1

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 158 | 0.7.31 | 11-13 13:33 → 11-13 13:33 | 0.0 分 |
| invert_detect | 158 | 0.7.31 | 11-13 13:33 → 11-13 13:33 | 1.2 分 |
| border_detect | 158 | 0.7.36 | 11-14 07:34 → 11-14 07:37 | 11.4 分 |
| border_detect_gate | 158 | 0.7.36 | 11-14 07:37 → 11-14 07:37 | 1.9 分 |
| seal_detect | 158 | 0.7.36 | 11-14 07:37 → 11-14 07:37 | 1.4 分 |
| column_warp | 158 | 0.7.36 | 11-14 07:38 → 11-14 07:42 | 17.2 分 |
| column_gate | 158 | 0.7.36 | 11-14 07:42 → 11-14 07:42 | 0.4 分 |
| row_segment | 158 | 0.7.36 | 11-14 07:43 → 11-14 07:46 | 14.4 分 |
| row_segment_gate | 158 | 0.7.36 | 11-14 07:46 → 11-14 07:46 | 0.2 分 |
| cell_shrink | 158 | 0.7.36 | 11-14 07:46 → 11-14 07:48 | 7.6 分 |
| glyph_match | 158 | 0.7.36 | 11-14 07:48 → 11-14 07:53 | 17.2 分 |
| rare_candidates | 158 | 0.7.36 | 11-14 07:53 → 11-14 07:54 | 4.3 分 |
| align_ref | 158 | 0.7.36 | 11-14 07:54 → 11-14 07:54 | 0.4 分 |
| context_decide | 158 | 0.7.36 | 11-14 07:55 → 11-14 07:55 | 0.1 分 |
| seed_admit | 158 | 0.7.37 | 11-14 12:00 → 11-14 12:11 | 40.1 分 |

## 基本信息

- 册：106
- 存包：2026-11-14T20:11:51Z；说明：QTW 全唐文册 106 合轮 u1（031–120）：中心库 ≥1004776（s1L3 裁定 2,086 条：己已巳两路同字 2,080）；cv v0.7.37（wu_shape 只判库首位，#1548）；base cv0.7.36-c71-g-b4081c-k8-qtw106-t1-a2，从 seed_admit 起；k8；GUJI-749（任务 #4080）
- 基线（存包时该册的 main）：`cv0.7.36-c71-g-b4081c-k8-qtw106-t1-a2`
- 包：`products/995ejelvk0/106/cv0.7.37-c71-g-b4081c-k8-qtw106-u1`（2388 个文件，9.7 MB）；取回 `guji products pack fetch 106 --label cv0.7.37-c71-g-b4081c-k8-qtw106-u1 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.7.37 | 704d10eebb56 | 71 | 24 | — | h1:7345:b4081c34a5de0783 | 995ejelvk0@main:1004867 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 106 册＝清華 CADAL 卷411-412＋卷413-414（2 件，去封面封底，共 158 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/106。
id: "106"
title: 欽定全唐文（卷411–414）
edition: keben
raw_dir: data_full/106
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 158]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
iron_gate: true
params:
  # 2026-11-13 切分线：p1 首跑后逐页量上版框（原图中段横投影，粗框条下细线 y），与 border_detect 顶线差 >30px 的页补 hline_hints（同 076–105；列首粗条页细线贴粗条时取细线）
  border_detect:
    hline_hints: {2: {top: 955}, 5: {top: 960}, 6: {top: 946}, 7: {top: 964}, 10: {top: 981}, 11: {top: 935}, 13: {top: 1104}, 17: {top: 931}, 19: {top: 955}, 21: {top: 935}, 23: {top: 1108}, 26: {top: 931}, 27: {top: 1083}, 28: {top: 1045}, 30: {top: 942}, 31: {top: 931}, 35: {top: 1073}, 38: {top: 958}, 39: {top: 945}, 41: {top: 945}, 44: {top: 931}, 46: {top: 946}, 47: {top: 953}, 49: {top: 1057}, 53: {top: 1112}, 54: {top: 1097}, 55: {top: 1055}, 56: {top: 1055}, 58: {top: 970}, 62: {top: 933}, 65: {top: 991}, 68: {top: 949}, 70: {top: 959}, 72: {top: 923}, 73: {top: 950}, 74: {top: 930}, 75: {top: 953}, 78: {top: 969}, 79: {top: 958}, 81: {top: 935}, 82: {top: 932}, 84: {top: 954}, 85: {top: 960}, 86: {top: 953}, 87: {top: 1044}, 93: {top: 941}, 94: {top: 934}, 95: {top: 1065}, 99: {top: 948}, 101: {top: 939}, 102: {top: 929}, 105: {top: 1027}, 109: {top: 947}, 110: {top: 939}, 111: {top: 940}, 112: {top: 942}, 113: {top: 932}, 115: {top: 930}, 121: {top: 948}, 128: {top: 954}, 129: {top: 1043}, 133: {top: 956}, 135: {top: 950}, 140: {top: 980}, 143: {top: 971}, 146: {top: 938}, 147: {top: 945}, 148: {top: 967}, 152: {top: 975}, 156: {top: 936}, 157: {top: 942}}
  # 2026-11-13 切分线（106–120 开工，照 016–105）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      7: [{kind: crisp, bbox: [488, 2622, 1266, 3284]}, {kind: crisp, bbox: [480, 4637, 1326, 5422]}]
      78: [{kind: crisp, bbox: [2972, 4585, 3753, 5467]}]
      83: [{kind: crisp, bbox: [647, 2764, 1266, 3412]}, {kind: crisp, bbox: [626, 3813, 1356, 4553]}, {kind: crisp, bbox: [513, 4653, 1296, 5438]}]
      158: [{kind: crisp, bbox: [3062, 4739, 3812, 5433]}]
  # 2026-11-10 切分线：016 起不再离线两遍出格位表（make_qtw_layout），Step3 自动配页边跑边出（cv #1162 column_text；A22 005–015 原型：与离线表逐列同约 96%、正文页 1,800 多页配页 0 错）。
  # 人核改格写 corpus/qtw_pagemap_overrides.jsonl（page_map_overrides）；开着 page_map 时 layout_prior 不用。
  row_segment:
    page_map: strict
    page_map_ref: column_text
    page_map_ref_file: qtw_kanripo_grid.txt
    page_map_pins: page_pins_seg.jsonl   # 2026-11-12 切分线：去掉 reference_profile text 页的钉（v0.7.10 不许两处同说），align_ref 仍用全表 page_pins.jsonl 锚页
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

# 2026-11-13 切分线（106–120 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，缩略图列长×Kanripo 行长 DP 对齐、卷界看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc 补 QTW_TOC 段、改钉后撤掉目录页。
reference_profile:
  default: column
  segments:
    - pages: ["6", "44", "124"]
      kind: none
      note: 空白页、藏书印页、没配上的目录页（11-13 切分线按 p1 识别串建 QTW_TOC，配上的目录页已撤出改钉）
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

