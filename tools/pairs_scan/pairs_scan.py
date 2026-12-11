#!/usr/bin/env python3
"""改了判字名单（如 3a final_pairs）后，只对「现开着的待审格」单跑，不整册重算。12-11 全唐文形近字线。

三步（人眼看图那步不在脚本里）：
  scan   中心库本机副本里的待审条目 → 属于给定字对的开着格 → rows.json（格、u、机器首选、整理本字、AI字）
  crops  按 rows.json 裁大图（380px，5 格一张 F00.png…）；先 `guji products pack fetch <册> --steps cell_shrink`
  events 人看图后给出 {行号: 字}，生成放行闸通过的 AI confirm 事件 jsonl（B 档＝字等于机器首选）

用法：
  GUJI_WORKSPACE=<书仓> python pairs_scan.py scan 丈文 按探 爪瓜 ... --out rows.json
  GUJI_WORKSPACE=<书仓> python pairs_scan.py crops rows.json --out-dir crops/
  GUJI_WORKSPACE=<书仓> python pairs_scan.py events rows.json picks.json --batch QTW-xxx --out ev.jsonl
picks.json：{"行号": "字"}（只写看图高把握、且等于机器首选的格；其余留网站待审）。
前提：`guji db pull -w <书仓> --no-glyph --force` 已拉过；推库走 pull→dry-run→push→读回，避开全唐文 :45–:05 窗口；
放完 `guji pending-settle -w <书仓> --apply --sync`。
注意：按 (册, u) 匹配旧事件，不能只按 u（u 每册各自编号）。
"""
import argparse, datetime, glob, json, os, sys


def _pending_dir(book):
    home = os.environ.get('GUJI_DATA_HOME', '/root/.guji-data') + '/main'
    return f'{home}/{book}/feedback/lists/pending/{book}'


def scan(a):
    pairs = [p for p in a.pairs if len(p) == 2]
    cur = {}
    for f in sorted(glob.glob(_pending_dir(a.book) + '/*.items.jsonl')):
        vol = os.path.basename(f).split('.')[0]
        for l in open(f, encoding='utf-8'):
            d = json.loads(l); cur[d['id']] = (vol, d)          # 追加日志，后者为现状
    out = []
    for vol, d in cur.values():
        if d.get('state') != 'open': continue
        doc = d.get('doc') or {}
        S = {doc.get('refc'), doc.get('char')} | {x['c'] for x in (doc.get('lib_top') or [])[:2]} | {x['c'] for x in (doc.get('alt') or [])[:2]}
        for p in pairs:
            if all(c in S for c in p):
                lt = (doc.get('lib_top') or [{}])[0]; ai = doc.get('ai') or {}
                out.append(dict(pair=p, vol=vol, cell=d['cell'], u=d['u'], reason=doc.get('pending_reason'),
                                lib=lt.get('c'), libs=lt.get('s'), ref=doc.get('refc'), ai=ai.get('c'), aik=ai.get('k')))
                break
    json.dump(out, open(a.out, 'w'), ensure_ascii=False, indent=0)
    print(len(out), '格 →', a.out)


def crops(a):
    import numpy as np
    from PIL import Image, ImageDraw
    from guji_manager._cv import load_book, sources as S
    from guji_manager.cli_source import _src, _locate
    rows = json.load(open(a.rows)); ws = os.environ['GUJI_WORKSPACE']; os.makedirs(a.out_dir, exist_ok=True)
    src = _src(); seen = set(); byv = {}
    for i, r in enumerate(rows):
        k = r['vol'] + ':' + r['cell']
        if k in seen: continue
        seen.add(k); byv.setdefault((r['vol'], int(r['cell'].split(':')[0])), []).append(i)
    tl = {}
    for (v, pg), lst in sorted(byv.items()):
        book = load_book(v); bid, vol = _locate(src, S, v)
        t = S.read_table(src, bid, vol, book.source_rev); sub = dict(t); sub['pages'] = [p for p in t['pages'] if int(p['page']) == pg]
        S.pull(src, sub, book.raw_path); im = np.array(Image.open(book.raw_path(pg)).convert('L')); W = im.shape[1]
        d = json.load(open(f'{ws}/products/{v}/cell_shrink/p{pg:04d}.json'))
        bb = {x['id']: x for col in d['char_index']['columns'] for x in col['chars']}
        for i in lst:
            cid = f"{v}:{rows[i]['cell']}"; c = bb.get(cid)
            if not c: print('nocell', cid); continue
            x0, y0, x1, y1 = [int(round(q)) for q in c['bbox_page']]
            p = im[max(y0 - 3, 0):y1 + 3, max(W - 1 - x1 - 3, 0):W - 1 - x0 + 3]
            s = 330 / p.shape[0]; I = Image.fromarray(p).resize((max(1, int(p.shape[1] * s)), 330))
            T = Image.new('L', (max(I.width, 80), 350), 255); T.paste(I, (0, 20)); ImageDraw.Draw(T).text((2, 3), f'#{i}', fill=0); tl[i] = T
        try: book.raw_path(pg).unlink()
        except Exception: pass
    ids = sorted(tl)
    for n in range(0, len(ids), 5):
        ts = [tl[i] for i in ids[n:n + 5]]; w = sum(t.width + 8 for t in ts); C = Image.new('L', (w, 350), 255); x = 0
        for t in ts: C.paste(t, (x, 0)); x += t.width + 8
        C.save(f'{a.out_dir}/F{n // 5:02d}.png')
    print(len(ids), '格裁图 →', a.out_dir)


def events(a):
    from guji_manager import collect as C
    from guji_manager._cv import sources as S
    from guji_manager.cli_source import _src, _locate
    rows = json.load(open(a.rows)); picks = json.load(open(a.picks)); src = _src(); ev = []
    for k, ch in picks.items():
        r = rows[int(k)]; v = r['vol']; pg, col, slot = [int(x) for x in r['cell'].split(':')[:3]] if r['cell'].count(':') == 2 else (0, 0, 0)
        if ch != r['lib']: print('跳过（字≠机器首选，非 B 档）', v, r['cell']); continue
        why = C.release_gate(ch, r['lib'], r['ref'] or '', {'conf': 'high'}, {}, None, C.carve_pairs_env(), None, None)
        if why: print('闸拦', v, r['cell'], why); continue
        rev = S.read_table(src, *_locate(src, S, v), None).get('rev')
        n = len(ev) + 1
        ev.append({"actor": "model", "batch": a.batch, "id": f"evt_{a.batch}_{n:06d}", "kind": "confirm",
                   "payload": {"by": "claude-session", "channel": "llm", "label_origin": a.origin, "level": "ai", "shape": ch, "v": "confirm"},
                   "reviewer": None, "seq": n, "source_format": None,
                   "target": {"anchor": {"u": r['u'], "source_rev": rev}, "book": v, "col": col, "key": f"{v}:{r['cell']}",
                              "page": pg, "slot": slot, "step": "seed_admit", "unit": "cell"},
                   "ts": datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')})
    open(a.out, 'w', encoding='utf-8').write(''.join(json.dumps(e, ensure_ascii=False) + '\n' for e in ev))
    print(len(ev), '条事件 →', a.out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('scan'); s.add_argument('pairs', nargs='+'); s.add_argument('--book', default='995ejelvk0'); s.add_argument('--out', default='rows.json'); s.set_defaults(f=scan)
    c = sp.add_parser('crops'); c.add_argument('rows'); c.add_argument('--out-dir', default='crops'); c.set_defaults(f=crops)
    e = sp.add_parser('events'); e.add_argument('rows'); e.add_argument('picks'); e.add_argument('--batch', required=True); e.add_argument('--out', required=True)
    e.add_argument('--origin', default='路一：pair_clf 机器首选；路二：看原图大图盲判高把握同字；B 档'); e.set_defaults(f=events)
    a = ap.parse_args(); a.f(a)
