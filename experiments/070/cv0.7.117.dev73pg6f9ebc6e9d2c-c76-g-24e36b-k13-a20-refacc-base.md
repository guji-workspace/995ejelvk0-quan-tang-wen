# cv0.7.117.dev73pg6f9ebc6e9d2c-c76-g-24e36b-k13-a20-refacc-base

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 198 | 0.7.10 | 11-12 17:33 → 11-12 17:33 | 0.0 分 |
| invert_detect | 198 | 0.7.10 | 11-12 17:33 → 11-12 17:33 | 1.5 分 |
| column_gate | 198 | 0.7.10 | 11-12 17:45 → 11-12 17:45 | 0.6 分 |
| row_segment_gate | 198 | 0.7.36 | 11-14 03:36 → 11-14 03:37 | 0.3 分 |
| border_detect | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:39 → 11-27 17:45 | 22.5 分 |
| border_detect_gate | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:45 → 11-27 17:45 | 2.0 分 |
| seal_detect | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:45 → 11-27 17:46 | 1.6 分 |
| column_warp | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:46 → 11-27 17:51 | 22.7 分 |
| column_band | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:51 → 11-27 17:52 | 1.0 分 |
| column_end | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:52 → 11-27 17:52 | 1.6 分 |
| column_geometry | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:52 → 11-27 17:53 | 0.5 分 |
| row_segment | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 17:53 → 11-27 18:19 | 25.2 分 |
| cell_shrink | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:19 → 11-27 18:21 | 9.5 分 |
| cut_gate | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:21 → 11-27 18:22 | 0.5 分 |
| glyph_match | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:22 → 11-27 18:38 | 47.0 分 |
| rare_candidates | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:38 → 11-27 18:40 | 6.0 分 |
| align_ref | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:40 → 11-27 18:40 | 0.4 分 |
| context_decide | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:40 → 11-27 18:40 | 0.2 分 |
| seed_admit | 198 | 0.7.117.dev73+g6f9ebc6e9d2c | 11-27 18:40 → 11-27 18:44 | 13.9 分 |

## 基本信息

- 册：070
- 存包：2026-11-28T02:45:11Z；说明：CV0 参校本准确度分档：全唐文 070 基线（开关关）（任务 #18282）
- 基线（存包时该册的 main）：`cv0.7.37-c71-g-b4081c-k8-qtw070-u1`
- 包：`products/995ejelvk0/070/cv0.7.117.dev73pg6f9ebc6e9d2c-c76-g-24e36b-k13-a20-refacc-base`（3784 个文件，13.8 MB）；取回 `guji products pack fetch 070 --label cv0.7.117.dev73pg6f9ebc6e9d2c-c76-g-24e36b-k13-a20-refacc-base --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.7.117.dev73+g6f9ebc6e9d2c | 6f9ebc6e9d2c | 76 | 27 | — | h1:10735:24e36b80fd192b9a | 995ejelvk0@main:1567693 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 70 册＝清華 CADAL 卷267-268＋卷269-270（2 件，去封面封底，共 198 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/70。
id: "070"
title: 欽定全唐文（卷267–270）
edition: keben
corpus: 76             # W1 书库 v89＋底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v73＋底库 b27（切分线 11-15 改钉，--same-output-as 73；本册 74≠001–030 的 74，总号按册钉子账解释）
code: 13               # W1：k13（之前随基础配置 k9；执行机书仓检出 HEAD=k13，旧 k 自检拒跑；CV4 11-25 确认无 book_lanes 时与 k11 等价）
cv_version: "0.9.4"      # W1（CV0 11-25 发版）
raw_dir: data_full/070
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 198]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
iron_gate: true
params:
  # 2026-11-13 切分线：体检（segcheck1）查出列首版框横条被切成首格的页，补上版框细线 y（同 push-hline 量法）
  border_detect:
    outer_bar: false     # CV0/CV1 11-26：outer_bar 把直线页记成三段，人钉切格列整格下移（053:76:3:9 等）；关掉回单矩阵拉直
    hline_hints: {2: {top: 1145}, 6: {top: 1101}, 10: {top: 1078}, 14: {top: 1065}, 16: {top: 1092}, 26: {top: 1064}}
  # 2026-11-12 切分线（061–075 开工，照 016–060）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  seal_detect:
    overrides:
      5: [{kind: crisp, bbox: [597, 2797, 1235, 3443]}, {kind: crisp, bbox: [517, 3680, 1275, 4435]}, {kind: crisp, bbox: [511, 4663, 1306, 5440]}]
      112: [{kind: crisp, bbox: [2981, 4561, 3773, 5350]}]
      115: [{kind: crisp, bbox: [664, 2787, 1235, 3426]}, {kind: crisp, bbox: [524, 3690, 1247, 4430]}, {kind: crisp, bbox: [510, 4606, 1309, 5391]}]
      198: [{kind: crisp, bbox: [2944, 4631, 3762, 5430]}]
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

# 2026-11-12 切分线（061–075 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，推第二卷卷首，看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc_build 补 QTW_TOC 段、改钉后撤掉目录页。
# 2026-11-12 切分线 g4 后：目录页 10 页建 QTW_TOC 段（toc_match/toc_build，i1 识别串配本卷篇题，长题跨页取尾段）并钉上：1,2,3,63,64,65,113,114,151,152；配不齐的页仍 none
reference_profile:
  default: column
  segments:
    - pages: ["4", "62", "66", "112", "153", "154", "198"]
      kind: none
      note: 卷前目录页与件末空白页、藏书印页（首跑前未建 QTW_TOC）
    - pages: ["23", "24", "149"]
      kind: text
      note: 碑誌「闕N字」小注密集页（半叶 ≥2 处），Kanripo 分行与书影列不对，逐列格位表会把夹注排错位；按不分行全文对、纯几何切（2026-11-12 切分线，照 046–060）

# 2026-11-12 切分线 g4 层 1（总览同意）：件末只有藏书印、无正文的空白页整页跳过（印内墨被切成格、无参照只能人审；39 页逐页看图核过）
page_kinds:
  cover: [112, 198]
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

