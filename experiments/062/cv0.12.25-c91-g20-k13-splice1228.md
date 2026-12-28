# cv0.12.25-c91-g20-k13-splice1228

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 190 | 0.10.32、0.12.25 | 12-04 08:41 → 12-28 11:41 | 0.2 分 |
| invert_detect | 190 | 0.10.32、0.12.25 | 12-04 08:41 → 12-28 11:41 | 1.6 分 |
| border_detect | 190 | 0.10.32、0.12.25 | 12-04 08:41 → 12-28 11:41 | 29.5 分 |
| border_detect_gate | 190 | 0.10.32、0.12.25 | 12-04 08:49 → 12-28 11:41 | 2.6 分 |
| seal_detect | 190 | 0.10.36、0.12.25 | 12-07 16:33 → 12-28 11:42 | 5.4 分 |
| column_warp | 190 | 0.10.36、0.12.25 | 12-07 16:34 → 12-28 11:42 | 21.8 分 |
| column_band | 190 | 0.10.36、0.12.25 | 12-07 16:40 → 12-28 11:42 | 1.0 分 |
| column_end | 190 | 0.10.36、0.12.25 | 12-07 16:40 → 12-28 11:42 | 1.6 分 |
| column_geometry | 190 | 0.10.36、0.12.25 | 12-07 16:41 → 12-28 11:42 | 0.5 分 |
| row_segment | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-07 16:41 → 12-28 11:44 | 31.3 分 |
| cell_shrink | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-07 17:10 → 12-28 11:44 | 9.9 分 |
| cut_gate | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-07 17:12 → 12-28 11:44 | 16.8 分 |
| glyph_match | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-08 02:06 → 12-28 11:46 | 77.2 分 |
| glyph_near | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-08 02:30 → 12-28 11:47 | 10.3 分 |
| rare_candidates | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-08 02:40 → 12-28 11:47 | 8.4 分 |
| cell_traits | 5 | 0.10.58、0.10.67、0.12.25 | 12-10 14:47 → 12-28 11:47 | 0.1 分 |
| glyph_analyzer | 190 | 0.10.36、0.10.58、0.10.67、0.12.25 | 12-08 02:43 → 12-28 11:47 | 0.4 分 |
| align_ref | 190 | 0.10.67、0.11.20、0.11.22、0.12.25 | 12-12 12:34 → 12-28 11:48 | 1.2 分 |
| context_decide | 190 | 0.10.67、0.11.20、0.11.22、0.12.25 | 12-12 12:35 → 12-28 11:49 | 2.9 分 |
| cell_state | 190 | 0.10.74、0.11.20、0.11.22、0.11.29、0.12.25 | 12-16 13:37 → 12-28 11:50 | 0.5 分 |
| group_decision | 190 | 0.10.74、0.11.20、0.11.22、0.11.29、0.12.25 | 12-16 13:38 → 12-28 11:50 | 0.1 分 |
| char_decide | 190 | 0.10.74、0.11.20、0.11.22、0.11.29、0.12.25 | 12-16 13:39 → 12-28 11:57 | 30.6 分 |
| decide_gate | 190 | 0.10.74、0.11.20、0.11.22、0.11.29、0.12.25 | 12-16 13:44 → 12-28 11:57 | 0.1 分 |
| glyph_candidate_late | 2 | 0.12.25 | 12-24 16:21 → 12-28 11:57 | 1.7 分 |
| glyph_final | 2 | 0.12.25 | 12-24 16:22 → 12-28 11:58 | 0.0 分 |

## 基本信息

- 册：062
- 存包：2026-12-28T20:27:26Z；说明：QTW 12-28：062 拼接 p189（候选）＋p115（带中心库 12-26 整列钉重放，保 u22721）；页外与现 main 逐字节同；未标 main
- 基线（存包时该册的 main）：`cv0.11.29-c91-g-731744-k13-qtw062-w50`
- 包：`products/995ejelvk0/062/cv0.12.25-c91-g20-k13-splice1228`（4219 个文件，29.4 MB）；取回 `guji products pack fetch 062 --label cv0.12.25-c91-g20-k13-splice1228 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.25 | bd4ba04fe613 | 91 | 35 | 20 | — | 995ejelvk0@main:3816381 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 62 册＝清華 CADAL 卷235-236＋卷237-238（2 件，去封面封底，共 190 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/62。
id: "062"
title: 欽定全唐文（卷235–238）
edition: keben
corpus: 91             # 底库 b37→b38（12-06 统一升 cv 0.10.34，协调者经 Book 令）；之前 corpus 80：书库 v97＋底库 b37（切分线 12-04：cv v0.10.32 带 卜↔⺊）；之前 corpus 79 书库 v92（--same-output-as 77，只加别册目录页）；之前 书库 v91＋底库 b35（切分线 11-29：Kanripo 半叶分界挪正 618 处，book-text #538）；之前 W1 书库 v89＋底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v73＋底库 b27（切分线 11-15 改钉，--same-output-as 73；本册 74≠001–030 的 74，总号按册钉子账解释）
code: 13               # W1：k13（之前随基础配置 k9；执行机书仓检出 HEAD=k13，旧 k 自检拒跑；CV4 11-25 确认无 book_lanes 时与 k11 等价）
glyph_pin: 20   # 2026-12-28 升钉 g20（glyph-e3f8c497b73e8400，78,143 例，替代 g18；g19 已作废）
cv_version: "0.11.22"      # 12-17 QTW：page_fill:2 改钉（CV0 v0.11.22）      # 12-15 总览（CV3 v0.11.9 修 font_rerank）（Sheldon 12-15：全部册升钉，不重跑；CV3 font_rerank）；之前 0.10.61   # 12-11 GM2 统一重标 cv0.10.60＋底库 b39（总览）；之前 见下   # 12-07 协调者升 cv 0.10.36（#2708 seal_detect.stain_fit 缺省 false），061–120 第二遍 seal_detect 起；之前 0.10.35：12-06 13:4x 协调者定统一升 cv 0.10.35（consensus_as_unsure／coord_consensus_not_same 缺省开）；之前 0.10.34： 12-06 统一升 v0.10.34（＋manager 0.7.101，底库 b38；总览，协调者经 Book 令）；之前 0.10.32：切分线 12-04：061–120 钉 cv v0.10.32（tag main 9d46a2b2；底库 b37、书库 v97 号不动；缺省关的新开关除 side_clip_min（只打旗）外一律不开），cut_gate 加旗（cellq_v2 组）、#2511 叠字护栏、放行闸刻形字对表（Sheldon 12-04 放行 061–120，总览令）；之前 2026-12-01 切分线：061–248 钉 v0.10.15（CV0／总览 14:42 PST 令：jiazhu_net v3、#2456 列端补格）；之前 0.10.14
raw_dir: data_full/062
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 190]

# 2026-12-23 QTW：189 是册末短页（右起 3 列祭文末段，其余空界栏），border_detect_gate 误判页型 label 整页跳过、书文 0 字；
# 按正文切（页型规则判错，GM2 0 字页清单；根因归问题归类表 D13）。只有 cv≥0.11.26 的页级开关表按页判过期，062 现役主包 0.11.29。
page_kinds:
  body: [189]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid19.txt
    quality: best
    label: Kanripo KR4h0168
    line_is_column: true
    form: column
    script: trad
    accuracy: high
    accuracy_evidence: "CV0 11-27 全唐文 030/050/070/090 一致 99.57–99.96%，下限 99.52%；码位异体差 1.36%（已归一）"
iron_gate: true
params:
  # 2026-12-01 切分线（061 起钉 cv v0.10.14，总览 01:02／01:13、03:20、05:10 令；键表与理由见书仓 经验/2026-12-01-061钉v0.10.13键表.md（含 0.10.14 增补））
  cell_shrink:
    speck_clean: {}   # 053 A/B 好转 33、变坏 0（11-30 定）
    ink_trim: false   # #2287 全唐文写 false（CHANGELOG 0.10.12 总表）
    end_dash_row: true
    manual_ink_fit: true   # 人定列按墨收框（CV2 Q9 12-01；031–060 同）
  cut_gate:
    foreign_hold_nb: 0.3   # CV0 12-01：全唐文继续拦（0.10.15 起缺省改 0，全唐文照旧写 0.3）
    end_ink_rows: 60   # #2456 列端有墨没进格出旗 cell_end_missing（CV2）
    cell_quality: cellq_v2   # #2538 格级质量 v2（只加旗）
    seam_mask: true   # #2538
    tall_cell_ratio: 1.25   # #2172 列级闸补判据
    jiazhu_lone: true   # #2172
    split_pair_ratio: 0.6   # #2172
    quality_hold_cell: 0   # 只打旗不拦（总览 12-02 17:37 PST 定）
    side_clip_min: 0.3   # cv #2595 side 截半新量法，只打旗不改放行（CV0 经总管 12-04 11:07Z 定）
  glyph_match:
    stages: {"route": {"table": "config/near_groups.json", "level": "all", "registry": false, "knn_min": 1.0}, "final": ["xb", "di", "qin", "yt", "js", "zhi", "jiao", "lih", "kou"], "shape": true, "pair": {"unsure": true, "final": false, "final_pairs": ["丈文", "井并", "井幷", "北此", "北比", "合含", "合舍", "含舍", "大太", "大犬", "大𤱶", "太犬", "太𤱶", "并幷", "户戸", "按探", "棘𣗥", "此比", "爪瓜", "遙遥"]}}   # 2026-12-10 形近字线：final_pairs＝本线训练过、留出 0 错的档3对（协调者转 Sheldon 授权；061–120 册层，001–060 不加）。回退：删 final_pairs 键
    open_set: {enforce: true, lead: 0.03}   # Sheldon 12-01 00:56 定 061 起开（CV3 Q2）；CV3 12-01 查过全唐文库无避讳缺笔形
  context_decide:
    open_set_ref: true   # 与 glyph_match.open_set 同开
  border_detect:
    outer_scale: true   # CV0 11-30 要 true（0.10.12 起缺省 true、进指纹；写明）
    outer_bar: false     # CV0/CV1 11-26：outer_bar 把直线页记成三段，人钉切格列整格下移（053:76:3:9 等）；关掉回单矩阵拉直
  # 2026-11-12 切分线（061–075 开工，照 016–060）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  # 2026-11-30 切分线：撤 cover 的件末印页，印框按图量（小墨点密度、去界行版框后取块，逐页看图核过；已有框的取旧框与新量的并），CV1 核出 seal_detect 认不出：90、190
  seal_detect:
    stain_fit: false   # 旧值；061 印页 1,5,50,82,102,120,173 开关 seal_detect 产物逐字同（印全靠 overrides、stain_pages 空），保旧
    overrides:
      5: [{kind: crisp, bbox: [718, 2975, 1334, 3616]}, {kind: crisp, bbox: [614, 3695, 1305, 4531]}, {kind: crisp, bbox: [511, 4625, 1298, 5416]}]
      90: [{kind: crisp, bbox: [2954, 4619, 3822, 5443]}]
      95: [{kind: crisp, bbox: [566, 2748, 1189, 3402]}, {kind: crisp, bbox: [499, 3631, 1237, 4381]}, {kind: crisp, bbox: [393, 4652, 1177, 5457]}]
      190: [{kind: crisp, bbox: [2930, 4646, 3817, 5489]}]
  # 2026-11-10 切分线：016 起不再离线两遍出格位表（make_qtw_layout），Step3 自动配页边跑边出（cv #1162 column_text；A22 005–015 原型：与离线表逐列同约 96%、正文页 1,800 多页配页 0 错）。
  # 人核改格写 corpus/qtw_pagemap_overrides.jsonl（page_map_overrides）；开着 page_map 时 layout_prior 不用。
  row_segment:
    body_slots_tol: 1.0   # #2405（12-01 切分线）
    page_map_expect: false   # #2405 要配作者行 <一> 的新 grid；总览 12-01 12:17 定 grid 暂不换，先 false
    jiazhu_net: "jiazhu_net_v3"   # #2308 格类型 CNN（CV2：031–058 12 册 cut-2d 好转 11、变坏 0）
    grid_end_regrow: 60   # #2456 等距格网列端补格（22 字列只出 21 格、首／末字漏切）
    layout_off_tol: 1
    layout_off_always: true
    frame_edge_near: 0.3
    jiazhu_edge_trim: 0.15
    page_map: strict
    page_map_ref: column_text
    page_map_ref_file: qtw_kanripo_grid19.txt
    page_map_pins: page_pins_seg.jsonl   # 2026-11-12 切分线：去掉 reference_profile text 页的钉（v0.7.10 不许两处同说），align_ref 仍用全表 page_pins.jsonl 锚页
    page_map_overrides: qtw_pagemap_overrides.jsonl
  align_ref:
    page_fill: 2     # 12-17 QTW/CV2：整半叶文字流对位（CV0 v0.11.22，GUJI-794）
    page_pins: page_pins.jsonl
  char_decide:   # 0.10.x 收尾步改名（原 seed_admit，CV4 P3a 迁名：同层不新旧混写）
    occluded_manual_seal_blank: true   # 2026-12-07 总览（CV2 查因：061–120 册层漏了，001–060 自 11-21 全开）：人定印框压着、无坐标对位字的遮挡格判非字
    occluded_seal_align_yield: true    # 同上（印框下对位字让位）；保险 occluded_seal_keep_cov 缺省 0.93
    solo_5b_scope: no_ref
    lane_lib_veto_pairs: ["寇𡨥", "奧奥", "遙遥", "皐臯", "冑胄", "冊𠕋", "稟禀", "污汚", "并幷", "祆祅", "裨禆", "汜氾", "曡疊", "㮣槩", "場塲", "望朢", "襃裦", "豎䜿", "圯圮", "冗宂", "剿勦", "協恊", "柳栁", "類𩔖"]   # 同 031–060 册层
    ruling_anchor_loose: true   # 同 031–060 册层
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
    group_flow_pair_same_skip: true   # #2511 叠字不套干支（CV4，QTW 先开）
    ruling_carve_pairs: 全唐文   # cv v0.10.32 放行闸刻形字对表（CV0 12-04：只写 061–120 册层，001–060 永不加）

# 2026-11-12 切分线（061–075 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，推第二卷卷首，看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc_build 补 QTW_TOC 段、改钉后撤掉目录页。
# 2026-11-12 切分线 g4 后：目录页 7 页建 QTW_TOC 段（toc_match/toc_build，i1 识别串配本卷篇题，长题跨页取尾段）并钉上：1,4,44,91,92,133,134；配不齐的页仍 none
reference_profile:
  default: column
  segments:
    - pages: ["42", "45", "46", "90", "93", "94", "132", "190"]
      kind: none
      note: 卷前目录页与件末空白页、藏书印页（首跑前未建 QTW_TOC）
    - pages: ["62", "63", "64", "65", "66", "67", "68", "71", "73", "76", "77", "108", "109", "110", "111", "112", "113", "114", "115", "116", "117", "158", "159", "178"]
      kind: text
      note: 碑誌「闕N字」小注密集页（半叶 ≥2 处），Kanripo 分行与书影列不对，逐列格位表会把夹注排错位；按不分行全文对、纯几何切（2026-11-12 切分线，照 046–060）

# 2026-11-12 切分线 g4 层 1（总览同意）：件末只有藏书印、无正文的空白页整页跳过（印内墨被切成格、无参照只能人审；39 页逐页看图核过）
# 2026-11-30 切分线：页型口径（Sheldon 11-29）有界行无字算正文，原件末藏书印页逐页看图都有界行，撤出 cover（印交 seal_detect.overrides）：90、190
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-28T22:40:36Z ★ 标为 main
