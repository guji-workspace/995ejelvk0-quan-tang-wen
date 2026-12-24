# cv0.12.24-c84-g-d33902-k13-qtw032p33candv01224

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| column_gate | 146 | 0.7.53、0.7.68 | 11-17 00:15 → 11-18 07:57 | 0.4 分 |
| row_segment_gate | 146 | 0.7.60、0.7.68 | 11-18 00:10 → 11-18 07:57 | 0.2 分 |
| seed_admit | 146 | 0.9.4 | 11-26 15:27 → 12-06 14:27 | 7.8 分 |
| page_survey | 146 | 0.12.24、0.7.10 | 11-12 16:59 → 12-24 08:39 | 0.0 分 |
| invert_detect | 146 | 0.12.24、0.7.10 | 11-12 16:59 → 12-24 08:39 | 0.9 分 |
| border_detect | 146 | 0.12.24、0.9.4 | 11-26 14:54 → 12-24 08:40 | 10.1 分 |
| border_detect_gate | 146 | 0.12.24、0.9.4 | 11-26 14:56 → 12-24 08:40 | 1.3 分 |
| seal_detect | 146 | 0.12.24、0.9.4 | 11-26 14:57 → 12-24 08:40 | 1.0 分 |
| column_warp | 146 | 0.12.24、0.9.4 | 11-26 14:57 → 12-24 08:40 | 14.1 分 |
| column_band | 146 | 0.12.24、0.9.4 | 11-26 15:01 → 12-24 08:40 | 0.6 分 |
| column_end | 146 | 0.12.24、0.9.4 | 11-26 15:01 → 12-24 08:40 | 1.0 分 |
| column_geometry | 146 | 0.12.24、0.9.4 | 11-26 15:01 → 12-24 08:40 | 0.3 分 |
| row_segment | 146 | 0.12.24、0.9.4 | 11-26 15:02 → 12-24 08:41 | 12.8 分 |
| cell_shrink | 146 | 0.12.24、0.9.4 | 11-26 15:13 → 12-24 08:41 | 6.0 分 |
| cut_gate | 146 | 0.12.24、0.9.4 | 11-26 15:14 → 12-24 08:41 | 0.3 分 |
| glyph_match | 146 | 0.12.24、0.9.4 | 11-26 15:20 → 12-24 08:42 | 41.0 分 |
| glyph_near | 1 | 0.12.24 | 12-24 08:42 → 12-24 08:42 | 0.1 分 |
| rare_candidates | 146 | 0.12.24、0.9.4 | 11-26 15:25 → 12-24 08:42 | 3.7 分 |
| cell_traits | 1 | 0.12.24 | 12-24 08:42 → 12-24 08:42 | 0.0 分 |
| glyph_analyzer | 1 | 0.12.24 | 12-24 08:42 → 12-24 08:42 | 0.0 分 |
| align_ref | 146 | 0.12.24、0.9.4 | 11-26 15:26 → 12-24 08:43 | 1.5 分 |
| context_decide | 146 | 0.12.24、0.9.4 | 11-26 15:27 → 12-24 08:43 | 1.3 分 |
| cell_state | 1 | 0.12.24 | 12-24 08:43 → 12-24 08:43 | 0.0 分 |
| group_decision | 1 | 0.12.24 | 12-24 08:43 → 12-24 08:43 | 0.0 分 |
| char_decide | 1 | 0.12.24 | 12-24 08:43 → 12-24 08:44 | 0.5 分 |
| decide_gate | 1 | 0.12.24 | 12-24 08:44 → 12-24 08:44 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.24 | 12-24 08:44 → 12-24 08:44 | 0.0 分 |
| glyph_final | 1 | 0.12.24 | 12-24 08:44 → 12-24 08:44 | 0.0 分 |

## 基本信息

- 册：032
- 存包：2026-12-24T16:45:11Z；说明：QTW 补漏字页候选包（cv v0.12.24，只含 032 第33页重出；不标 main、未换包，供 CV4 只读验 scratch_suspect 闸）
- 基线（存包时该册的 main）：`cv0.9.4-c83-g-13cb83-k13-qtw032-v99b`
- 包：`products/995ejelvk0/032/cv0.12.24-c84-g-d33902-k13-qtw032p33candv01224`（2816 个文件，11.6 MB）；取回 `guji products pack fetch 032 --label cv0.12.24-c84-g-d33902-k13-qtw032p33candv01224 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.24 | d2211a942135 | 84 | 27 | — | h1:12457:d33902f4d80a51a3 | 995ejelvk0@main:3369710 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 32 册＝清華 CADAL 卷115-116＋卷117-118（2 件，去封面封底，共 146 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/32。
id: "032"
title: 欽定全唐文（卷115–118）
edition: keben
corpus: 84             # 12-08 总览：底库 b35→b38（书库 v99 不变；cv≥0.10.36 变体表配 b38，供 decide-bench，CV0 建议）；之前 corpus 83 书库 v92（--same-output-as 80，只加别册目录页）；之前 书库 v91＋底库 b35（切分线 11-29：Kanripo 半叶分界挪正 618 处，book-text #538）；之前 W1 底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v85＋底库 b30（d1 换底，切分线 11-18）；之前 书库 v82＋底库 b27（切分线 11-18：b2 层1 覆盖行 73 列）
code: 13               # W1：k13（=k11＋admit_lanes 钩子，无 book_lanes 时与 k11 等价，CV4 11-25）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
cv_version: "0.11.9"      # 12-15 总览（CV3 v0.11.9 修 font_rerank）（Sheldon 12-15：全部册升钉，不重跑；CV3 font_rerank）；之前 0.9.4      # W1（CV0 11-25 发版）
raw_dir: data_full/032
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 146]

# 2026-12-23 QTW：68 是册末/卷末短页（正文 2–3 列），border_detect_gate 误判页型 label 整页跳过、书文 0 字；按正文切（根因归问题归类表 D13，CV0/CV1 12-23 定书线写页级 body）。本册现役主包 cv 较旧，不识页级开关表，写后只补跑这一页（--pages），不整册重跑。
page_kinds:
  body: [68]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid7.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
    form: column
    script: trad
    accuracy: high
    accuracy_evidence: "CV0 11-27 全唐文 030/050/070/090 一致 99.57–99.96%，下限 99.52%；码位异体差 1.36%（已归一）"
iron_gate: true
params:
  # 2026-12-01 总览（CV0 定，GM2 核）：人定列的格按墨收紧框（cv 0.9.4 起认；只动带 manual_cells 的列）；写册层不写书层。本册已出 v0.1：只标过期、不整册重跑；切分尾巴第二批（#20150–#20176）已按此补跑
  cell_shrink:
    manual_ink_fit: true
  # 2026-11-12 切分线（031–045 开工，照 016–030）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  # 2026-11-12 切分线（g1 待审）：漏探一条界行、两列并成一列（版心窄条当末列），人核界行（右上原点 x）
  # 2026-11-12 切分线（列首两格成片）：上版框没认出时退回先验 y≈909（或挑了假斜线），真框条约在 1040、各列首格错相位劈字；
  # 按原图页中段横投影量粗框条下那道细线的 y（左上原点，框条内沿约定），点名的页给 hline_hints。与自动探到的差 >30px 才写
  border_detect:
    vline_track: false   # W1（CV0/CV1/CV2 11-25）：#1892 五开关里只有它动下游（046 120:4 layout_off 翻掉切坏）；其余四个照开；只写 031 起新册（001–030 旧 cv 不认）
    outer_bar: false     # CV0/CV1 11-26：outer_bar 把直线页记成三段，人钉切格列整格下移（053:76:3:9 等）；关掉回单矩阵拉直
    hline_hints: {22: {top: 953}, 64: {top: 959}, 77: {top: 967}, 81: {top: 948}, 85: {top: 948}, 118: {top: 966}, 119: {top: 1052}}
    vline_overrides:
      # 2026-12-06 切分线：折口复核看图，p88 首列（上页末列折过来的那列）漏切、末列落到版外，列网右移一列；p118 首列（上页末列折过来的那列）漏切、末列落到版外，列网右移一列（右起 x；补跑须从 border_detect 起）
      88: [513, 866, 1219, 1580, 1934, 2292, 2647, 3001, 3356, 3710]
      118: [460, 811, 1162, 1521, 1881, 2239, 2589, 2946, 3302, 3659]
      21: [502, 847, 1182, 1520, 1872, 2237, 2585, 2932, 3288, 3644]
  # 2026-11-30 切分线：撤 cover 的件末印页，印框按图重量（小墨点密度、去界行版框后取块，逐页看图核过），取旧框与新量的并：146
  seal_detect:
    overrides:
      5: [{kind: crisp, bbox: [582, 2882, 1196, 3533]}, {kind: crisp, bbox: [493, 3736, 1222, 4490]}, {kind: crisp, bbox: [468, 4664, 1260, 5459]}]
      68: [{kind: crisp, bbox: [2997, 4695, 3797, 5499]}]
      71: [{kind: crisp, bbox: [577, 2971, 1194, 3621]}, {kind: crisp, bbox: [517, 3832, 1244, 4580]}, {kind: crisp, bbox: [489, 4698, 1265, 5495]}]
      146: [{kind: crisp, bbox: [3042, 4597, 3895, 5403]}]
  # 2026-11-10 切分线：016 起不再离线两遍出格位表（make_qtw_layout），Step3 自动配页边跑边出（cv #1162 column_text；A22 005–015 原型：与离线表逐列同约 96%、正文页 1,800 多页配页 0 错）。
  # 人核改格写 corpus/qtw_pagemap_overrides.jsonl（page_map_overrides）；开着 page_map 时 layout_prior 不用。
  row_segment:
    page_map: strict
    page_map_ref: column_text
    page_map_ref_file: qtw_kanripo_grid7.txt
    page_map_pins: page_pins.jsonl
    page_map_overrides: qtw_pagemap_overrides.jsonl
  align_ref:
    page_pins: page_pins.jsonl
  seed_admit:
    # 2026-12-01 总览（任务库提醒＋CV0 要求书层能复现）：下面三键自 ms7 起一直写在任务单 params、031–060 现 main 包都按它出（seed_admit/_manifest 可证），补进册层，值与单子相同；只对齐配置，不重跑
    group_flow_ref_alias: {"間": "閒"}
    lane_lib_veto_pairs: ["寇𡨥", "奧奥", "遙遥", "皐臯", "冑胄", "冊𠕋", "稟禀", "污汚", "并幷", "祆祅", "裨禆", "汜氾", "曡疊", "㮣槩", "場塲", "望朢", "襃裦", "豎䜿", "圯圮", "冗宂", "剿勦", "協恊", "柳栁", "類𩔖"]
    ruling_anchor_loose: true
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

# 2026-11-12 切分线（031–045 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，推第二卷卷首，看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc_build 补 QTW_TOC 段、改钉后撤掉目录页。
reference_profile:
  default: column
  segments:
    - pages: ["38", "110", "146"]
      kind: none
      note: 卷前目录页与件末空白页、藏书印页（首跑前未建 QTW_TOC）
# 2026-11-12 切分线：目录页 15 页建 QTW_TOC 段（toc_match/toc_build，逐列与首跑识别串核过，配不齐的页仍 none）并钉上：1,2,3,4,33,34,35,36,37,69,70,111,112,113,114

# 2026-11-12 切分线 g4 层 1（总览同意）：件末只有藏书印、无正文的空白页整页跳过（印内墨被切成格、无参照只能人审；39 页逐页看图核过）
# 2026-11-30 切分线：页型口径（Sheldon 11-29）有界行无字算正文，原件末藏书印页逐页看图都有界行，撤出 cover（印交 seal_detect.overrides）：146
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

