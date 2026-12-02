# segcheck2：全唐文 001–060 切分收口体检（2026-12-02 切分线）

Sheldon 12-01 23:00 PST：061 之后暂停，先把 001–060 做成整套。计划 /mnt/project-files/qtw-tools/总览/001-060-整套收尾计划-1202.md 第 1 项。

- 60 单，kind=command，只读、不出包：取各册现行 main（12-02 07:20 PST `pack list` 的 ★）→ `cache warm` → `guji seg check <册> --job`。
- cv 按包：001–030 钉 v0.7.104，031–060 钉 v0.9.4（与 main 包同版，列图坐标一致）。
- 结果看每单 run 第 3 步输出尾巴。切分线另在本机跑全列列端扫描（tailscan），两者合起来看图定钉。
