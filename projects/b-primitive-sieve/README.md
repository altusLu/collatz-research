# 两端同余与本原频率筛

固定同一时限，比较四块与十四块坏点计数的适用范围。

[独立审阅与文献对照](REVIEW.md) · [离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv) · [English research note](NOTE.en.md)

四个整数表均已从源码重算。审阅另给十块证书，在快捷时限 $m+\lfloor m/10\rfloor$ 得到节省 $0.05504$。

研究截面 2026-12-15。5 个主线编号，5 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 先固定什么叫坏点

固定 $\gcd(b,6)=1$，令 $T_b$ 的奇步为 $(3x+b)/2$。$A_i$ 计前 $i$ 个输入中奇数的个数。在长至多 $2^m$ 的任意区间内，要求每个 $0\le i\le L$ 都有 $(\log_2 3)A_i-i\ge-D$。[T570](assets/25-Inverse/sieve.md) 的上界写为 $O(2^{(1-\eta)m})$。

|时限 $L$|容差|节省 $\eta$|
|---|---|---|
|$m+\lfloor m/14\rfloor$|$0\le D\le m/10^6+3$|0.0536184|
|$m+\lfloor m/3\rfloor$|$0\le D\le L/65536+2$|0.06603|
|$m+\lfloor m/3\rfloor$|固定非负次线性包络|0.066048|

## 核验顺序

- [T503](assets/24-Occupation/primitive.md) 至 [T506](assets/24-Occupation/primitive-test.md) 给出本原频率分层、整数卷积、四块组合与指数。十四块的有理估计在主稿第 4 节，有限程序核验 81 格。两端共用一个整数差，需同时保留停止位置与总奇步数。
- [T154](assets/24-Occupation/index-lemma.md)、[T155](assets/24-Occupation/two-primes.md) 与主稿附录提供所用双素数间距的证明。该推导没有算出“充分大”的起始阶，不能直接对接一张有限枚举表。
- 正号在相同时限和相同下降门槛下才与 [rStation 102，式 (5)–(7)](https://rstation.ai/problems/collatz/papers/102) 比较。其节省约为 0.05289348。长时限的 0.066048 另列。后续首次落点指数须另行证明。

**复核范围。** 原整数程序、四张卷积摘要和有理数脚本随库提供。默认只重算短阶并检查归档证书，完整大阶生成器须另行编译。

## 本库的正文入口

- [T570　XXV 两种时限的筛法](assets/25-Inverse/sieve.md)
- [T503　XXIV 只计单位频率](assets/24-Occupation/primitive.md)
- [T504　XXIV 整数卷积](assets/24-Occupation/primitive-ring.md)
- [T505　XXIV 短前缀分成四块](assets/24-Occupation/primitive-cut.md)
- [T506　XXIV 新四块指数](assets/24-Occupation/primitive-test.md)

直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
