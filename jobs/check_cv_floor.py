#!/usr/bin/env python3
"""交单前检查：全唐文任何单（jobs/**/*.json）用的 cv 版本不得低于 0.12.21。
用法：交单前 python3 jobs/check_cv_floor.py <单文件...>（必须给文件；历史单不查）。低于下限退出码 1。
依据：ai-team domain/全唐文/书线同意/局部重算用v0.12.21或更新-1224.md（书线对 CV4/GM2 的书面答应）。"""
import json, re, sys, glob
FLOOR = (0, 12, 21)
def ver(s):
    m = re.match(r"v?(\d+)\.(\d+)\.(\d+)", str(s)); return tuple(map(int, m.groups())) if m else None
def versions(d, path=""):
    if isinstance(d, dict):
        for k, v in d.items():
            if k in ("cv_version", "cv") and isinstance(v, (str, int, float)): yield path + "/" + k, v
            yield from versions(v, path + "/" + k)
    elif isinstance(d, list):
        for i, v in enumerate(d): yield from versions(v, f"{path}[{i}]")
bad = 0
files = sys.argv[1:]
if not files:
    print("用法：python3 jobs/check_cv_floor.py <单文件...>"); sys.exit(2)
for f in files:
    try: d = json.load(open(f, encoding="utf-8"))
    except Exception: continue
    for p, v in versions(d):
        t = ver(v)
        if t is not None and t < FLOOR:
            print(f"✗ {f} {p}={v} 低于 0.12.21"); bad += 1
print("cv 版本下限检查：" + ("不通过 %d 处" % bad if bad else "通过"))
sys.exit(1 if bad else 0)
