# Collatz Research · 考拉兹研究

本库为Aiformath娱乐项目，利用Astra和neon研究具有相同长奇偶前缀的整数能否在后续轨道中充分汇合。**考拉兹猜想尚未解决。** 下列子项目各有自己的手稿、数据、核验程序与离线阅读器。

[主线导读](projects/collatz-main/README.md) · [式（221）原文](projects/collatz-main/assets/22-Balance/limits.md) · [历史双轨清单](archive/TRACKS.md) · [复核与打包](scripts/README.md) · [公开范围与安全检查](SECURITY.md)

## 阅读路线

从 **[Collatz 主线](projects/collatz-main/README.md)** 的无条件核心读起，再检查条件推进中的外部输入、部分估计和未决问题。精简版收录 103 个主线编号、139 个证明资料编号。另有 339 个编号保留[索引与取舍理由](projects/collatz-main/decisions.csv)。[历史归档](archive/LIBRARY.md)按 I–XXV 保存原有数学脉络，支持回查 581 项记录。历史稿里的研究状态与本轮审阅分列。

在线浏览可直接打开 Markdown。下载仓库并解压后，用浏览器打开根目录的 `index.html`，可按公式、阶段或编号查阅。每个项目均可单独复制，项目内的 `index.html` 无需服务器或联网。全库的 T 编号指历次命题，专题字母只表示研究分支。

## 副产品项目

八个专题与主线都位于 `projects/` 的下一层。研究重合处各自保留所需的最小证明材料，避免复制单个项目后丢失依赖。

|项目|研究问题|入口|
|---|---|---|
|[A · 固定奇步数的逆树矩谱](projects/a-inverse-moments/README.md)|一般奇素数、三段矩谱、近极大列数|[独立审阅](projects/a-inverse-moments/REVIEW.md) · [谱半径推论](projects/a-inverse-moments/BERGMAN.md) · [English](projects/a-inverse-moments/NOTE.en.md)|
|[B · 两端同余与本原频率筛](projects/b-primitive-sieve/README.md)|在给定时限内持续未下降的整数有多少|[独立审阅与十块复算](projects/b-primitive-sieve/REVIEW.md) · [English](projects/b-primitive-sieve/NOTE.en.md)|
|[C · 模 9 进位与固定奇步列](projects/c-ternary-carry/README.md)|相邻数字的进位、条件熵及单位目标的一致下界|[独立审阅与衰减指数](projects/c-ternary-carry/REVIEW.md) · [English](projects/c-ternary-carry/NOTE.en.md)|
|[D · 同窗首次进环与时钟差](projects/d-first-entry/README.md)|同一窄区间的进环时差与错位配对|[主张与边界](projects/d-first-entry/TRACKS.md)|
|[E · 真实整数的占有能量](projects/e-occupation-energy/README.md)|逆像平方和的截断、周期与非周期项|[主张与边界](projects/e-occupation-energy/TRACKS.md)|
|[F · 长前缀与分量标签](projects/f-prefix-labels/README.md)|完整前缀类中的分量混合与类间差异|[主张与边界](projects/f-prefix-labels/TRACKS.md)|
|[G · 正偏移 7237 的对照系统](projects/g-offset-7237/README.md)|两条实际周期与交替结构的限制|[主张与边界](projects/g-offset-7237/TRACKS.md)|
|[H · 首次到 1 的实修正](projects/h-real-correction/README.md)|53 位覆盖、三进制势差表及其依赖|[主张与边界](projects/h-real-correction/TRACKS.md)|

## 2026-12-15 的三项专题审阅

- **A**　修正剪枝前后的有限阈值比较。精确奇步数的分段下界与近最大列注入值得继续审查。几何间隔的三进制正矩已有[直接先例](https://zenodo.org/records/24295035)。另将其与 [Béhani 的幂范数公式](https://arxiv.org/abs/2303.03203) 相接，给出普通 Bergman 商空间上谱半径 $\sqrt{20/9}$ 的研究推论。
- **B**　已从源码重算四张整数变换表。四阶递推与 [Jha 引理 4](https://zenodo.org/records/25202943) 的二阶差分密度情形重合。另在 [rStation 110](https://rstation.ai/problems/collatz/papers/110) 的相同减半时限下，十块计算给出 $0.05504$ 的指数节省。充分大门槛未有效化。
- **C**　普通映射的展开树增长指数能从[外部引理 5.2 证明中的式 (12)](https://zenodo.org/records/24352663) 直接推出。审阅侧重式（1533）至（1534）的方向损失和式（1537）的固定步数结论，另给出逐位能量的明确衰减指数。

以上是对指定原文和证明的项目内复核。检索截面覆盖公开论文、预印本与研究平台，未作首发认定。有限计算和 Lean 的指定引理没有覆盖全部解析证明。主线不假定固定起点的后续奇偶位独立。

## 复核

在仓库根目录用 Python 3.10 或以上版本运行。第一条只检查清单、指纹、索引与本地文件链接，第二条还执行各库列出的有限测试。

~~~sh
python -B -X utf8 scripts/check.py --integrity
python -B -X utf8 scripts/check.py
~~~

[复现说明](scripts/README.md)列出 Lean、深层四阶重放、独立包生成、HTML 重建与离线安全扫描的方法。
