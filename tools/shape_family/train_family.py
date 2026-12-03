#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""刻形字族多类分类器（含「组外」类）：把 pair_clf 的两类扩成 K 类＋他，按册留出，并审标签。

用法：
  python train_family.py --emb out/emb_v2.npz [--emb out2/emb_v2.npz ...] --spec spec.json --out outdir

spec.json:
  {"family": "寇𡨥冠",
   "labels":   {"<格>": "寇|𡨥|冠", ...}           # 独立证据定的标签（人裁／聚类人点名／文意与整理本两路一致）
   "outsiders": ["<格>", ...]                      # 已知不是本族的格（库 same＋整理本一致的他字），训「他」类
   "doubt": ["<格>", ...]                          # 已知存疑格：不参与训练，只出预测
   "merge": {"宼": "𡨥"}}                          # 口径归并（只对 labels 里出现的字生效）
输出：model.json（各类 w、b、sim_model、留出成绩）、heldout.tsv（逐格留出预测）、audit.tsv（留出与标签不一致的格）。
折按册：格 id 第一段册号 % 5。给字门槛 P_MIN 取不低于 0.98 且高过留出里最高的错 +1 对数几率。
"""
import argparse, json, math, collections
import numpy as np
from sklearn.linear_model import LogisticRegression

P_MIN = 0.98
import os
LR_C = float(os.environ.get("LR_C", "1.0"))

def load_emb(paths):
    ids, E = [], []
    for p in paths:
        z = np.load(p, allow_pickle=True); ids += [str(i) for i in z['ids']]; E.append(z['E'])
    return ids, np.concatenate(E)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--emb', action='append', required=True)
    ap.add_argument('--spec', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--sim-model', default='a6afa658f5f4')
    a = ap.parse_args()
    spec = json.load(open(a.spec)); import os; os.makedirs(a.out, exist_ok=True)
    ids, E = load_emb(a.emb); ix = {i: n for n, i in enumerate(ids)}
    merge = spec.get('merge', {}); doubt = set(spec.get('doubt', []))
    lab = {k: merge.get(v, v) for k, v in spec['labels'].items() if k in ix and k not in doubt}
    outs = [k for k in spec.get('outsiders', []) if k in ix and k not in doubt and k not in lab]
    classes = sorted(set(lab.values())) + ['他']
    cid = {c: n for n, c in enumerate(classes)}
    allid = list(lab) + outs
    y = np.array([cid[lab[k]] for k in lab] + [cid['他']] * len(outs))
    X = E[[ix[k] for k in allid]]; fold = np.array([int(k.split(':')[0]) for k in allid]) % 5
    P = np.zeros((len(y), len(classes)))
    for f in range(5):
        tr = fold != f; te = ~tr
        m = LogisticRegression(C=LR_C, max_iter=3000, class_weight='balanced').fit(X[tr], y[tr])
        pp = np.zeros((te.sum(), len(classes))); pp[:, m.classes_] = m.predict_proba(X[te]); P[te] = pp
    pred = P.argmax(1); conf = P.max(1)
    # 给字门槛：留出里最高的错
    wrong = pred != y
    worst = conf[wrong].max() if wrong.any() else 0.0
    lo = lambda p: math.log(p / (1 - p + 1e-12))
    p_min = max(P_MIN, 1 / (1 + math.exp(-(lo(min(worst, 1 - 1e-6)) + 1.0)))) if wrong.any() else P_MIN
    give = conf >= p_min
    held = {'n': int(len(y)), 'err': int(wrong.sum()), 'give': int(give.sum()), 'give_err': int((give & wrong).sum()), 'p_min': round(p_min, 4),
            'per_class': {c: {'n': int((y == cid[c]).sum()), 'recall': round(float(((pred == y) & (y == cid[c])).sum() / max(1, (y == cid[c]).sum())), 4),
                              'give': int(((y == cid[c]) & give).sum())} for c in classes}}
    with open(a.out + '/heldout.tsv', 'w') as f:
        f.write('格\t标签\t留出预测\t把握\t各类概率\n')
        for i, k in enumerate(allid):
            f.write(f"{k}\t{classes[y[i]]}\t{classes[pred[i]]}\t{conf[i]:.3f}\t{' '.join(f'{c}:{P[i][j]:.2f}' for j, c in enumerate(classes))}\n")
    with open(a.out + '/audit.tsv', 'w') as f:
        f.write('格\t标签\t留出预测\t把握\n')
        for i in np.where(wrong)[0]: f.write(f"{allid[i]}\t{classes[y[i]]}\t{classes[pred[i]]}\t{conf[i]:.3f}\n")
    m = LogisticRegression(C=LR_C, max_iter=3000, class_weight='balanced').fit(X, y)
    W = np.zeros((len(classes), X.shape[1])); B = np.zeros(len(classes))
    for r, c in enumerate(m.classes_): W[c] = m.coef_[r] if len(m.classes_) > 2 else m.coef_[0]; B[c] = m.intercept_[r] if len(m.classes_) > 2 else m.intercept_[0]
    model = {'schema': 'shape_family/1', 'family': spec['family'], 'classes': classes, 'sim_model': a.sim_model, 'p_min': round(p_min, 4),
             'merge': merge, 'held': held, 'w': W.round(5).tolist(), 'b': B.round(5).tolist(),
             'n_train': {c: int((y == cid[c]).sum()) for c in classes}}
    json.dump(model, open(a.out + '/model.json', 'w'), ensure_ascii=False)
    print(json.dumps(held, ensure_ascii=False, indent=1))

def judge(model, emb):
    """运行时：一个点积出各类概率；返回 (类, 概率, 是否过门槛)。K=2 时 sklearn 只存一行，这里统一用多类 softmax 近似。"""
    z = np.array(model['w']) @ np.asarray(emb, dtype=np.float32) + np.array(model['b'])
    p = np.exp(z - z.max()); p /= p.sum(); k = int(p.argmax())
    return model['classes'][k], float(p[k]), bool(p[k] >= model['p_min'])

if __name__ == '__main__':
    main()
