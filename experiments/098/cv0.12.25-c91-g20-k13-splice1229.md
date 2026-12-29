# cv0.12.25-c91-g20-k13-splice1229

## 摘要

（存包时没给 `--summary`）

**各步运行**（产物 manifest，最近一轮先后）：

| 步 | 页 | cv | 最后一轮起 → 止（洛杉矶） | 耗时合计 |
|---|---|---|---|---|
| page_survey | 184 | 0.10.32 | 12-04 09:39 → 12-04 09:39 | 0.0 分 |
| invert_detect | 184 | 0.10.32 | 12-04 09:39 → 12-04 09:39 | 1.3 分 |
| border_detect | 184 | 0.10.35 | 12-06 13:30 → 12-06 13:37 | 27.8 分 |
| border_detect_gate | 184 | 0.10.35 | 12-06 13:37 → 12-06 13:37 | 2.4 分 |
| seal_detect | 184 | 0.10.36 | 12-07 19:25 → 12-07 19:26 | 4.9 分 |
| column_warp | 184 | 0.10.36 | 12-07 19:26 → 12-07 19:30 | 17.2 分 |
| column_band | 184 | 0.10.36 | 12-07 19:30 → 12-07 19:30 | 0.9 分 |
| column_end | 184 | 0.10.36 | 12-07 19:30 → 12-07 19:31 | 1.3 分 |
| column_geometry | 184 | 0.10.36 | 12-07 19:31 → 12-07 19:31 | 0.4 分 |
| row_segment | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-07 19:32 → 12-28 17:15 | 21.6 分 |
| cell_shrink | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-07 19:42 → 12-28 17:15 | 8.4 分 |
| cut_gate | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-07 19:44 → 12-28 17:15 | 14.3 分 |
| glyph_match | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-08 02:44 → 12-28 17:16 | 58.0 分 |
| glyph_near | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-08 02:59 → 12-28 17:17 | 6.0 分 |
| rare_candidates | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-08 03:05 → 12-28 17:17 | 5.2 分 |
| cell_traits | 5 | 0.10.57、0.10.67、0.12.25 | 12-10 15:53 → 12-28 17:17 | 0.1 分 |
| glyph_analyzer | 184 | 0.10.36、0.10.57、0.10.67、0.12.25 | 12-08 03:06 → 12-28 17:17 | 0.3 分 |
| align_ref | 184 | 0.10.36、0.10.57、0.10.67、0.11.22、0.12.25 | 12-08 03:07 → 12-28 17:18 | 1.9 分 |
| context_decide | 184 | 0.10.36、0.10.57、0.10.67、0.11.22、0.12.25 | 12-08 03:07 → 12-28 17:18 | 1.2 分 |
| cell_state | 184 | 0.10.74、0.11.22、0.11.29、0.12.25 | 12-16 06:50 → 12-28 17:19 | 0.5 分 |
| group_decision | 184 | 0.10.74、0.11.22、0.11.29、0.12.25 | 12-16 06:50 → 12-28 17:19 | 0.2 分 |
| char_decide | 184 | 0.10.74、0.11.22、0.11.29、0.12.25 | 12-16 06:51 → 12-28 17:21 | 25.5 分 |
| decide_gate | 184 | 0.10.74、0.11.22、0.11.29、0.12.25 | 12-16 06:58 → 12-28 17:21 | 0.0 分 |
| glyph_candidate_late | 2 | 0.12.25 | 12-28 17:21 → 12-28 17:21 | 0.6 分 |
| glyph_final | 2 | 0.12.25 | 12-28 17:22 → 12-28 17:22 | 0.0 分 |

## 基本信息

- 册：098
- 存包：2026-12-29T01:26:31Z；说明：QTW 12-29 退号 u36627：拼 93、180 两页（候选 qtw098p93p180cand1229），底包现 main
- 基线（存包时该册的 main）：`cv0.11.29-c91-g-731744-k13-qtw098-w50-a2`
- 包：`products/995ejelvk0/098/cv0.12.25-c91-g20-k13-splice1229`（4087 个文件，28.2 MB）；取回 `guji products pack fetch 098 --label cv0.12.25-c91-g20-k13-splice1229 --to <目录>`

## 版本

| cv | cv commit | 语料库 | 底库 | 字形库钉号 | 人裁指纹 | 中心库 rev（seed_admit 跑时） |
|---|---|---|---|---|---|---|
| 0.12.25 | bd4ba04fe613 | 91 | 35 | 20 | — | 995ejelvk0@main:3816381 |

## 册配置（存包时）

```yaml
# 《欽定全唐文》嘉慶內府本 第 98 册＝清華 CADAL 卷379-380＋卷381-382（2 件，去封面封底，共 184 页），一页一半叶。
# 页序＝物理叶序；页表 R2 995ejelvk0/98。
id: "098"
title: 欽定全唐文（卷379–382）
edition: keben
corpus: 91             # 底库 b37→b38（12-06 统一升 cv 0.10.34，协调者经 Book 令）；之前 corpus 79：书库 v97＋底库 b37（切分线 12-04：cv v0.10.32 带 卜↔⺊）；之前 corpus 78 书库 v92＋底库 b35（切分线 12-01：061 起钉 cv v0.10.14，grid 暂不换 <一> 版，总览定）；之前 W1 书库 v89＋底库 b35（Sheldon 11-25：031 起新包重跑，cv v0.9.4）；之前 语料总号（本册钉子账）：书库 v73＋底库 b27（切分线 11-15 改钉，--same-output-as 73；本册 74≠001–030 的 74，总号按册钉子账解释）
code: 13               # W1：k13（之前随基础配置 k9；执行机书仓检出 HEAD=k13，旧 k 自检拒跑；CV4 11-25 确认无 book_lanes 时与 k11 等价）
glyph_pin: 20   # 2026-12-28 升钉 g20（glyph-e3f8c497b73e8400，78,143 例，替代 g18；g19 已作废）
cv_version: "0.11.22"      # 12-17 QTW：page_fill:2 改钉（CV0 v0.11.22）      # 12-15 总览（CV3 v0.11.9 修 font_rerank）（Sheldon 12-15：全部册升钉，不重跑；CV3 font_rerank）；之前 0.10.61   # 12-11 GM2 统一重标 cv0.10.60＋底库 b39（总览）；之前 见下   # 12-07 协调者升 cv 0.10.36（#2708 seal_detect.stain_fit 缺省 false），061–120 第二遍 seal_detect 起；之前 0.10.35：12-06 13:4x 协调者定统一升 cv 0.10.35（consensus_as_unsure／coord_consensus_not_same 缺省开）；之前 0.10.34： 12-06 统一升 v0.10.34（＋manager 0.7.101，底库 b38；总览，协调者经 Book 令）；之前 0.10.32：切分线 12-04：061–120 钉 cv v0.10.32（tag main 9d46a2b2；底库 b37、书库 v97 号不动；缺省关的新开关除 side_clip_min（只打旗）外一律不开），cut_gate 加旗（cellq_v2 组）、#2511 叠字护栏、放行闸刻形字对表（Sheldon 12-04 放行 061–120，总览令）；之前 2026-12-01 切分线：061–248 钉 v0.10.15（CV0／总览 14:42 PST 令：jiazhu_net v3、#2456 列端补格）；之前 0.10.14
raw_dir: data_full/098
raw_pattern: "{page}.png"
# 每半叶九行、每行 22 字，大字正文夹双行小注（册 04 实测）
expected_cols: 9
chars_per_line: 22
dev_set: [1, 2, 20, 50, 51, 100, 101, 150, 184]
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
  # 2026-11-13 切分线：k1 首跑后逐页量上版框（原图中段横投影，粗框条下细线 y），与 border_detect 顶线差 >30px 的页补 hline_hints（同 076–090）
  border_detect:
    vline_overrides: {104: [701, 1050, 1406, 1761, 2120, 2478, 2832, 3183, 3534, 3886]}   # 2026-12-06 切分线：折口复核看图，p104 右缘版心被认成第1列、末列漏切（右起 x，按原图与列距核；补跑须从 border_detect 起）
    outer_scale: true   # CV0 11-30 要 true（0.10.12 起缺省 true、进指纹；写明）
    outer_bar: false     # CV0/CV1 11-26：outer_bar 把直线页记成三段，人钉切格列整格下移（053:76:3:9 等）；关掉回单矩阵拉直
    hline_hints: {1: {top: 941}, 3: {top: 929}, 5: {top: 960}, 6: {top: 931}, 10: {top: 928}, 14: {top: 1085}, 15: {top: 1034}, 16: {top: 1053}, 19: {top: 1135}, 20: {top: 1159}, 23: {top: 1039}, 25: {top: 1034}, 26: {top: 1053}, 27: {top: 1047}, 28: {top: 1073}, 29: {top: 1058}, 30: {top: 1087}, 44: {top: 956}, 47: {top: 971}, 51: {top: 955}, 54: {top: 957}, 58: {top: 1063}, 65: {top: 979}, 71: {top: 945}, 74: {top: 947}, 76: {top: 934}, 77: {top: 964}, 79: {top: 970}, 80: {top: 931}, 89: {top: 1071}, 90: {top: 1062}, 94: {top: 936}, 96: {top: 932}, 99: {top: 1048}, 103: {top: 1082}, 108: {top: 978}, 111: {top: 1120}, 112: {top: 1051}, 113: {top: 1086}, 114: {top: 1045}, 115: {top: 977}, 116: {top: 941}, 121: {top: 973}, 122: {top: 944}, 123: {top: 1213}, 125: {top: 1105}, 126: {top: 1103}, 127: {top: 1048}, 129: {top: 932}, 135: {top: 949}, 139: {top: 965}, 140: {top: 937}, 141: {top: 974}, 145: {top: 965}, 146: {top: 936}, 148: {top: 962}, 150: {top: 970}, 152: {top: 1065}, 153: {top: 1132}, 154: {top: 1129}, 156: {top: 961}, 157: {top: 1029}, 160: {top: 960}, 161: {top: 1025}, 162: {top: 1043}, 163: {top: 1165}, 165: {top: 1032}, 166: {top: 1067}, 167: {top: 1005}, 172: {top: 974}, 174: {top: 957}, 176: {top: 1091}, 177: {top: 1093}, 178: {top: 1097}, 179: {top: 1013}, 182: {top: 929}, 183: {top: 963}, 124: {top: 1078}, 164: {top: 1101}}  # n1/k2 后补列首版框粗条页（11-13 切分线）
  # 2026-11-13 切分线（091–105 开工，照 016–090）：藏书印（網点印，seal_detect 模板认不出）按小墨点密度找框、看图核过，人定外框（右上原点），印里的墨记空、不切成字
  # 2026-11-30 切分线：撤 cover 的件末印页，印框按图量（小墨点密度、去界行版框后取块，逐页看图核过；已有框的取旧框与新量的并），CV1 核出 seal_detect 认不出：184
  seal_detect:
    stain_fit: false   # 旧值；061 印页 1,5,50,82,102,120,173 开关 seal_detect 产物逐字同（印全靠 overrides、stain_pages 空），保旧
    overrides:
      5: [{kind: crisp, bbox: [621, 2899, 1246, 3544]}, {kind: crisp, bbox: [564, 3830, 1298, 4574]}, {kind: crisp, bbox: [492, 4666, 1290, 5510]}]
      92: [{kind: crisp, bbox: [2989, 4647, 3740, 5424]}]
      97: [{kind: crisp, bbox: [574, 2662, 1208, 3308]}, {kind: crisp, bbox: [542, 3672, 1292, 4415]}, {kind: crisp, bbox: [521, 4679, 1386, 5468]}]
      184: [{kind: crisp, bbox: [3079, 4676, 3839, 5465]}]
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

# 2026-11-13 切分线（091–105 开工）：正文页按卷全册逐页钉（page_pins.jsonl，印页定件首卷首与件末，缩略图列长×Kanripo 行长 DP 对齐、卷界看图核）。
# 目录页与空白页、印页参照里还没有目录段，先声明无逐列参照；首跑后 toc 补 QTW_TOC 段、改钉后撤掉目录页。
reference_profile:
  default: column
  segments:
    - pages: ["4", "54", "96", "136", "184"]
      kind: none
      note: 空白页、藏书印页、没配上的目录页（11-13 切分线按 k1 识别串建 QTW_TOC，配上的目录页已撤出改钉）

# 件末藏书印空白页：不切字
# 2026-11-30 切分线：页型口径（Sheldon 11-29）有界行无字算正文，原件末藏书印页逐页看图都有界行，撤出 cover（印交 seal_detect.overrides）：184
```

## 前后对比

（存包时没给 `--report <diff 目录>`）

## 记事

- 2026-12-29T01:29:38Z ★ 标为 main
