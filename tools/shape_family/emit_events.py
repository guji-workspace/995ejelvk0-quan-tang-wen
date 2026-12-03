#!/usr/bin/env python3
"""把「标签＝人点名／分类器留出一致」的格写成裁定事件（confirm，shape），批次名 H- 开头，级别按来源如实写。
用法：python emit_events.py --cells need.json --shape 𡨥 --batch H-sheldon-qtw-kou-20261203 --out feedback/events/<批>.jsonl \
        --by sheldon --channel pair_cluster_page --why "说明"
目标带 key/book/page/col/slot＋anchor.u（收单认 u，缺 u 会报 unanchored，11-27 的教训）。
"""
import argparse, json, datetime
from guji_manager.cell_ref import cell_ref
ap = argparse.ArgumentParser()
for k in ('cells', 'shape', 'batch', 'out', 'by', 'channel', 'why', 'root'): ap.add_argument('--' + k, required=True)
ap.add_argument('--level', default='human'); ap.add_argument('--source', default='sheldon_pair_label')
a = ap.parse_args()
ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
with open(a.out, 'w') as f:
    for n, k in enumerate(json.load(open(a.cells)), 1):
        b, pg, col, sl = k.split(':')
        u = cell_ref(k, root=a.root + "/feedback/uid"); assert isinstance(u, int), (k, u)
        ev = {'actor': 'user', 'batch': a.batch, 'id': f'evt_{a.batch}_{n:06d}', 'kind': 'confirm',
              'payload': {'by': a.by, 'channel': a.channel, 'level': a.level, 'shape': a.shape, 'source': a.source, 'v': 'confirm', 'why': a.why},
              'reviewer': a.by if a.level == 'human' else None, 'seq': n, 'source_format': None,
              'target': {'anchor': {'u': u}, 'book': b, 'col': int(col), 'key': k, 'page': int(pg), 'slot': int(sl), 'step': 'seed_admit', 'unit': 'cell'}, 'ts': ts}
        f.write(json.dumps(ev, ensure_ascii=False) + '\n')
print('wrote', n)
