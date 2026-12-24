# cv0.12.24-c86-g-d33902-k13-qtw107p1candv01224

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 148 | 0.10.32、0.12.24 | 12-04 15:17 → 12-24 08:45 | 0.0 分 |
| invert_detect | 148 | 0.10.32、0.12.24 | 12-04 15:17 → 12-24 08:45 | 0.9 分 |
| border_detect | 148 | 0.10.32、0.12.24 | 12-04 15:17 → 12-24 08:46 | 16.7 分 |
| border_detect_gate | 148 | 0.10.32、0.12.24 | 12-04 15:22 → 12-24 08:46 | 1.4 分 |
| seal_detect | 148 | 0.10.36、0.12.24 | 12-07 23:44 → 12-24 08:46 | 4.6 分 |
| column_warp | 148 | 0.10.36、0.12.24 | 12-07 23:46 → 12-24 08:46 | 12.9 分 |
| column_band | 148 | 0.10.36、0.12.24 | 12-07 23:49 → 12-24 08:46 | 0.9 分 |
| column_end | 148 | 0.10.36、0.12.24 | 12-07 23:49 → 12-24 08:46 | 1.3 分 |
| column_geometry | 148 | 0.10.36、0.12.24 | 12-07 23:50 → 12-24 08:46 | 0.4 分 |
| row_segment | 148 | 0.10.36、0.10.67、0.12.24 | 12-07 23:50 → 12-24 08:47 | 37.8 分 |
| cell_shrink | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 00:09 → 12-24 08:47 | 9.7 分 |
| cut_gate | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 00:12 → 12-24 08:47 | 16.5 分 |
| glyph_match | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 03:18 → 12-24 08:48 | 30.6 分 |
| glyph_near | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 03:25 → 12-24 08:48 | 3.8 分 |
| rare_candidates | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 03:29 → 12-24 08:48 | 3.6 分 |
| cell_traits | 2 | 0.10.67、0.12.24 | 12-15 18:12 → 12-24 08:48 | 0.0 分 |
| glyph_analyzer | 148 | 0.10.36、0.10.67、0.12.24 | 12-08 03:30 → 12-24 08:48 | 0.1 分 |
| align_ref | 148 | 0.10.67、0.12.24 | 12-12 13:09 → 12-24 08:49 | 0.9 分 |
| context_decide | 148 | 0.10.67、0.12.24 | 12-12 13:10 → 12-24 08:49 | 0.6 分 |
| cell_state | 148 | 0.10.74、0.12.24 | 12-15 22:30 → 12-24 08:50 | 0.4 分 |
| group_decision | 148 | 0.10.74、0.12.24 | 12-15 22:31 → 12-24 08:50 | 0.1 分 |
| char_decide | 148 | 0.10.74、0.12.24 | 12-15 22:31 → 12-24 08:51 | 23.7 分 |
| decide_gate | 148 | 0.10.74、0.12.24 | 12-15 22:38 → 12-24 08:51 | 0.0 分 |
| glyph_candidate_late | 1 | 0.12.24 | 12-24 08:51 → 12-24 08:51 | 0.2 分 |
| glyph_final | 1 | 0.12.24 | 12-24 08:51 → 12-24 08:51 | 0.0 分 |

## 基本信息

- 册：107
- 存包：2026-12-24T16:52:24Z；说明：QTW 补漏字页候选包（cv v0.12.24，只含 107 第1页重出；不标 main、未换包，供 CV4 只读验 scratch_suspect 闸）
- 基线（存包时该册的 main）：`cv0.10.74-c86-g-731744-k13-qtw107-w36-a2`
- 包：`products/995ejelvk0/107/cv0.12.24-c86-g-d33902-k13-qtw107p1candv01224`（3290 个文件，25.5 MB）；取回 `guji products pack fetch 107 --label cv0.12.24-c86-g-d33902-k13-qtw107p1candv01224 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.24 | d2211a942135 | 86 | 30 | — | h1:12457:d33902f4d80a51a3 | 995ejelvk0@main:3369710 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 107 册＝清華 CADAL 卷415-416＋卷417-418（2 件，去封面封底，共 148 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/107。
id: "107"
title: 欽定全唐文（卷415–418）
edition: keben
corpus: 86             # 底库 b37→b38（12-06 统一升 cv 0.10.34，协调者经 Book 令）；之前 corpus 79：书库 v97＋底库 b37（切分线 12-04：cv v0.10.32 带 卜↔⺊）；之前 corpus 78 书库 v92＋底库 b35（切分线 12-01：061 起钉 cv v0.10.14，grid 暂不换 <一> 版，总览定）；之前 W1 书库 v89＋底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v73＋底库 b27（切分线 11-15 改钉，--same-output-as 73；本册 74≠001–030 的 74，总号按册钉子账解释）
code: 13               # W1：k13（之前随基础配置 k9；执行机书仓检出 HEAD=k13，旧 k 自检拒跑；CV4 11-25 确认无 book_lanes 时与 k11 等价）
cv_version: "0.11.9"      # 12-15 总览（CV3 v0.11.9 修 font_rerank）（Sheldon 12-15：全部册升钉，不重跑；CV3 font_rerank）；之前 0.10.61   # 12-11 GM2 统一重标 cv0.10.60＋底库 b39（总览）；之前 见下   # 12-07 协调者升 cv 0.10.36（#2708 seal_detect.stain_fit 缺省 false），061–120 第二遍 seal_detect 起；之前 0.10.35：12-06 13:4x 协调者定统一升 cv 0.10.35（consensus_as_unsure／coord_consensus_not_same 缺省开）；之前 0.10.34： 12-06 统一升 v0.10.34（＋manager 0.7.101，底库 b38；总览，协调者经 Book 令）；之前 0.10.32：切分线 12-04：061–120 钉 cv v0.10.32（tag main 9d46a2b2；底库 b37、书库 v97 号不动；缺省关的新开关除 side_clip_min（只打旗）外一律不开），cut_gate 加旗（cellq_v2 组）、#2511 叠字护栏、放行闸刻形字对表（Sheldon 12-04 放行 061–120，总览令）；之前 2026-12-01 切分线：061–248 钉 v0.10.15（CV0／总览 14:42 PST 令：jiazhu_net v3、#2456 列端补格）；之前 0.10.14
raw_dir: data_full/107
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 148]
period_prior: 205        # 照册 04/05 实测真格距（自相关会估成 159）
frame_bar_strategy: border_line
references:
  - file: qtw_kanripo_grid15.txt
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
  # 2026-11-13 切分线：p1 首跑后逐页量上版框（原图中段横投影，粗框条下细线 y），与 border_detect 顶线差 >30px 的页补 hline_hints（同 076–105；列首粗条页细线贴粗条时取细线）
  border_detect:
    outer_scale: true   # CV0 11-30 要 true（0.10.12 起缺省 true、进指纹；写明）
    outer_bar: false     # CV0/CV1 11-26：outer_bar 把直线页记成三段，人钉切格列整格下移（053:76:3:9 等）；关掉回单矩阵拉直
    hline_hints: {1: {top: 967}, 4: {top: 941}, 6: {top: 936}, 8: {top: 945}, 9: {top: 971}, 12: {top: 959}, 14: {top: 963}, 15: {top: 1047}, 16: {top: 929}, 17: {top: 1031}, 18: {top: 945}, 19: {top: 927}, 21: {top: 953}, 26: {top: 956}, 28: {top: 935}, 30: {top: 964}, 32: {top: 946}, 34: {top: 964}, 36: {top: 961}, 39: {top: 954}, 47: {top: 1049}, 53: {top: 944}, 56: {top: 948}, 57: {top: 976}, 65: {top: 972}, 69: {top: 956}, 71: {top: 963}, 72: {top: 1054}, 78: {top: 944}, 82: {top: 1006}, 86: {top: 994}, 87: {top: 1079}, 89: {top: 1119}, 90: {top: 964}, 92: {top: 946}, 95: {top: 979}, 96: {top: 963}, 100: {top: 955}, 102: {top: 958}, 103: {top: 1043}, 104: {top: 979}, 105: {top: 1120}, 106: {top: 1118}, 110: {top: 948}, 111: {top: 1103}, 112: {top: 1070}, 113: {top: 964}, 114: {top: 935}, 116: {top: 970}, 119: {top: 1054}, 121: {top: 1051}, 126: {top: 958}, 130: {top: 931}, 132: {top: 963}, 133: {top: 939}, 135: {top: 939}, 136: {top: 932}, 138: {top: 955}, 139: {top: 948}, 145: {top: 927}, 146: {top: 942}, 147: {top: 956}, 148: {top: 930}}
  # 2026-11-13 切分线（106–120 开工，照 016–105）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  # 2026-11-30 切分线：撤 cover 的件末印页，印框按图量（小墨点密度、去界行版框后取块，逐页看图核过；已有框的取旧框与新量的并），CV1 核出 seal_detect 认不出：74
  seal_detect:
    stain_fit: false   # 旧值；061 印页 1,5,50,82,102,120,173 开关 seal_detect 产物逐字同（印全靠 overrides、stain_pages 空），保旧
    overrides:
      # 2026-12-01 切分线：淡印漏记（stamp_noise 筛＋看图，小墨点密度量框，右上原点；CV0 12-01 令），见 qtw-tools/卷末淡印核-1201
      79: [{kind: crisp, bbox: [564, 4639, 1338, 5453]}]
      5: [{kind: crisp, bbox: [551, 2683, 1196, 3320]}, {kind: crisp, bbox: [543, 3666, 1263, 4402]}, {kind: crisp, bbox: [576, 4668, 1377, 5459]}]
      74: [{kind: crisp, bbox: [2998, 4485, 3813, 5482]}]
      148: [{kind: crisp, bbox: [2966, 4661, 3803, 5440]}]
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
    page_map_ref_file: qtw_kanripo_grid15.txt
    page_map_pins: page_pins_seg.jsonl   # 2026-11-12 切分线：去掉 reference_profile text 页的钉（v0.7.10 不许两处同说），align_ref 仍用全表 page_pins.jsonl 锚页
    page_map_overrides: qtw_pagemap_overrides.jsonl
  align_ref:
    page_pins: page_pins.jsonl
  char_decide:   # 0.10.x 收尾步改名（原 seed_admit，CV4 P3a 迁名：同层不新旧混写）
    hold_keep_ref_agree: 0.95   # 12-11 总览：w18 起各册书层写入（CV4 hold 闸）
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

# 2026-11-13 切分线（106–120 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，缩略图列长×Kanripo 行长 DP 对齐、卷界看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc 补 QTW_TOC 段、改钉后撤掉目录页。
reference_profile:
  default: column
  segments:
    - pages: ["4", "44", "74", "78", "110"]
      kind: none
      note: 空白页、藏书印页、没配上的目录页（11-13 切分线按 p1 识别串建 QTW_TOC，配上的目录页已撤出改钉）

# 件末藏书印空白页：不切字
# 2026-11-30 切分线：页型口径（Sheldon 11-29）有界行无字算正文，原件末藏书印页逐页看图都有界行，撤出 cover（印交 seal_detect.overrides）：74
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

