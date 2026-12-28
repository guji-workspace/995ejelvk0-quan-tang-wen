# cv0.12.25-c83-g-501113-k13-splice1228

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| column_gate | 196 | 0.7.53、0.7.68 | 11-17 00:37 → 11-18 08:01 | 0.6 分 |
| row_segment_gate | 196 | 0.7.53、0.7.68、0.7.87 | 11-17 00:44 → 11-20 20:25 | 0.3 分 |
| rare_candidates | 196 | 0.9.4 | 11-26 15:41 → 12-09 13:30 | 5.8 分 |
| seed_admit | 196 | 0.9.4 | 11-26 15:43 → 12-09 13:44 | 46.7 分 |
| page_survey | 196 | 0.12.25、0.7.10 | 11-12 16:59 → 12-24 16:58 | 0.1 分 |
| invert_detect | 196 | 0.12.25、0.7.10 | 11-12 16:59 → 12-24 16:58 | 1.5 分 |
| border_detect | 196 | 0.12.25、0.9.4 | 11-26 14:56 → 12-24 16:58 | 13.2 分 |
| border_detect_gate | 196 | 0.12.25、0.9.4 | 11-26 15:00 → 12-24 16:58 | 1.8 分 |
| seal_detect | 196 | 0.12.25、0.9.4 | 11-26 15:00 → 12-24 16:59 | 1.4 分 |
| column_warp | 196 | 0.12.25、0.9.4 | 11-26 15:00 → 12-24 16:59 | 26.1 分 |
| column_band | 196 | 0.12.25、0.9.4 | 11-26 15:07 → 12-24 16:59 | 0.8 分 |
| column_end | 196 | 0.12.25、0.9.4 | 11-26 15:07 → 12-24 16:59 | 1.5 分 |
| column_geometry | 196 | 0.12.25、0.9.4 | 11-26 15:08 → 12-24 16:59 | 0.4 分 |
| row_segment | 196 | 0.12.25、0.9.4 | 11-26 15:09 → 12-24 17:00 | 34.5 分 |
| cell_shrink | 196 | 0.12.25、0.9.4 | 11-26 15:25 → 12-24 17:00 | 9.1 分 |
| cut_gate | 196 | 0.12.25、0.9.4 | 11-26 15:27 → 12-24 17:00 | 0.5 分 |
| glyph_match | 196 | 0.12.25、0.9.4 | 11-26 15:28 → 12-24 17:02 | 70.2 分 |
| glyph_analyzer | 1 | 0.12.25 | 12-24 17:11 → 12-24 17:11 | 0.0 分 |
| align_ref | 196 | 0.12.25、0.9.4 | 11-26 15:42 → 12-24 17:11 | 1.9 分 |
| context_decide | 196 | 0.12.25、0.9.4 | 11-26 15:42 → 12-24 17:12 | 1.5 分 |
| cell_state | 1 | 0.12.25 | 12-24 17:12 → 12-24 17:12 | 0.0 分 |
| group_decision | 1 | 0.12.25 | 12-24 17:12 → 12-24 17:12 | 0.0 分 |
| char_decide | 1 | 0.12.25 | 12-24 17:12 → 12-24 17:13 | 0.9 分 |
| decide_gate | 1 | 0.12.25 | 12-24 17:13 → 12-24 17:13 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.25 | 12-24 17:13 → 12-24 17:14 | 0.5 分 |
| glyph_final | 1 | 0.12.25 | 12-24 17:14 → 12-24 17:14 | 0.0 分 |

## 基本信息

- 册：036
- 存包：2026-12-28T18:50:15Z；说明：QTW 12-28：036 拼接 p141（候选重放）+p142（只补 142:6:22「一」，保 u38698）；页外与现 main 逐字节同；GM2 12-28 窄例外，未标 main
- 基线（存包时该册的 main）：`cv0.9.4-c82-g-731744-k13-qtw036-w9`
- 包：`products/995ejelvk0/036/cv0.12.25-c83-g-501113-k13-splice1228`（3762 个文件，14.6 MB）；取回 `guji products pack fetch 036 --label cv0.12.25-c83-g-501113-k13-splice1228 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.25 | bd4ba04fe613 | 83 | 27 | — | h1:12446:5011138f89c963a0 | 995ejelvk0@main:3806330 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 36 册＝清華 CADAL 卷131-132＋卷133-134（2 件，去封面封底，共 196 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/36。
id: "036"
title: 欽定全唐文（卷131–134）
edition: keben
corpus: 83             # 12-08 总览：底库 b35→b38（书库 v96 不变；cv≥0.10.36 变体表配 b38，供 decide-bench，CV0 建议）；之前 corpus 82 书库 v92（--same-output-as 80，只加别册目录页）；之前 书库 v91＋底库 b35（切分线 11-29：Kanripo 半叶分界挪正 618 处，book-text #538）；之前 书库 v90＋底库 b35（切分线 11-26：Kanripo 半叶分界挪正，book-text #529）；之前 W1 底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v89＋底库 b32（切分线 11-21，cv v0.7.92 印框格记空）；之前 语料总号（本册钉子账）：书库 v85＋底库 b30（d1 换底，切分线 11-18）；之前 书库 v79＋底库 b27（切分线 11-16 w2：031–045 A1 修补 30 条覆盖行）
code: 13               # W1：k13（=k11＋admit_lanes 钩子，无 book_lanes 时与 k11 等价，CV4 11-25）；之前 书级代码 k11（书仓 33f4bb8：k10 右半小字＋孤立一行并排两字每侧墨框 ≥0.31 格宽，孔／則不再劈成小注，台账 R032，切分线 11-16；001–045 先用，046–120 冻结仍 k9）
cv_version: "0.11.9"      # 12-15 总览（CV3 v0.11.9 修 font_rerank）（Sheldon 12-15：全部册升钉，不重跑；CV3 font_rerank）；之前 0.9.4      # W1（CV0 11-25 发版）
raw_dir: data_full/036
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 196]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid5.txt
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
    hline_hints: {12: {top: 935}, 16: {top: 951}, 19: {top: 923}, 21: {top: 971}, 33: {top: 927}, 37: {top: 924}, 38: {top: 943}, 64: {top: 955}, 94: {top: 947}, 101: {top: 924}, 103: {top: 915}, 107: {top: 942}, 108: {top: 945}, 110: {top: 910}, 113: {top: 942}, 119: {top: 966}, 120: {top: 966}, 121: {top: 939}, 125: {top: 950}, 129: {top: 957}, 141: {top: 932}, 165: {top: 932}, 175: {top: 944}, 189: {top: 941}, 190: {top: 930}}
    vline_overrides:
      127: [507, 850, 1188, 1536, 1890, 2243, 2595, 2941, 3306, 3653]
      141: [478, 643, 822, 1005, 1167, 1357, 1527, 1711, 1884, 2064, 2238, 2419, 2581, 2777, 2950, 3133, 3309, 3494, 3664]   # 12-25 补漏字页 GUJI-868：p141 是 18 列密行页，上两列头是跨列大字题署（人核竖线，右上原点）
      142: [591, 749, 940, 1108, 1280, 1470, 1634, 1826, 1984, 2180, 2368, 2535, 2705, 2893, 3081, 3243, 3410, 3602, 3786]   # 12-09 切分线：p142 是 18 列密行页（字缝谷量线，右上原点），原按 9 列切、两列并一列成夹注 a/b
    expected_cols_pages: {141: 18, 142: 18}
  border_detect_gate:
    expected_cols_pages: {141: 18, 142: 18}
  column_geometry:   # 原写在旧名 column_gate: 下（开关清理 B0 12-23 改写）
    expected_cols_pages: {141: 18, 142: 18}
  cut_gate:
    expected_cols_pages: {141: 18, 142: 18}
  # 2026-11-30 切分线：撤 cover 的件末印页，印框按图重量（小墨点密度、去界行版框后取块，逐页看图核过），取旧框与新量的并：96、196
  seal_detect:
    overrides:
      3: [{kind: crisp, bbox: [630, 3075, 1278, 3759]}, {kind: crisp, bbox: [558, 3810, 1303, 4571]}, {kind: crisp, bbox: [523, 4751, 1328, 5468]}]
      96: [{kind: crisp, bbox: [3081, 4702, 3860, 5501]}]
      101: [{kind: crisp, bbox: [629, 2966, 1247, 3619]}, {kind: crisp, bbox: [584, 3787, 1327, 4541]}, {kind: crisp, bbox: [512, 4666, 1308, 5460]}]
      196: [{kind: crisp, bbox: [3044, 4675, 3829, 5476]}]
  # 2026-11-10 切分线：016 起不再离线两遍出格位表（make_qtw_layout），Step3 自动配页边跑边出（cv #1162 column_text；A22 005–015 原型：与离线表逐列同约 96%、正文页 1,800 多页配页 0 错）。
  # 人核改格写 corpus/qtw_pagemap_overrides.jsonl（page_map_overrides）；开着 page_map 时 layout_prior 不用。
  row_segment:
    page_map: strict
    page_map_ref: column_text
    page_map_ref_file: qtw_kanripo_grid5.txt
    page_map_pins: page_pins_seg.jsonl   # 2026-11-12 切分线：去掉 reference_profile text 页的钉（v0.7.10 不许两处同说），align_ref 仍用全表 page_pins.jsonl 锚页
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
    - pages: ["48", "96", "152", "196"]
      kind: none
      note: 卷前目录页与件末空白页、藏书印页（首跑前未建 QTW_TOC）
    - pages: ["21", "22"]
      kind: text
      note: 雙行小注密集页，Kanripo 分行与书影列对不上（坐标对位整页「列行对应不成立」），同上按不分行全文对、纯几何切（2026-11-12 切分线）
# 2026-11-12 切分线：目录页 12 页建 QTW_TOC 段（toc_match/toc_build，逐列与首跑识别串核过，配不齐的页仍 none）并钉上：1,2,50,51,52,97,98,99,100,149,150,151

# 2026-11-12 切分线 g4 层 1（总览同意）：件末只有藏书印、无正文的空白页整页跳过（印内墨被切成格、无参照只能人审；39 页逐页看图核过）
# 2026-11-30 切分线：页型口径（Sheldon 11-29）有界行无字算正文，原件末藏书印页逐页看图都有界行，撤出 cover（印交 seal_detect.overrides）：96、196
# 2026-11-13 切分线（体检③）：剩余目录页按最新包识别串重配（對认作封、作者行带卷次、长题跨列、判题长行取题头）建 QTW_TOC 并钉上，撤出 none：49
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-28T18:55:41Z ★ 标为 main：QTW 12-28：036 拼接包（p141 候选重放＋p142 补 142:6:22 保 u38698）标 main，GM2 12-28 窄例外
