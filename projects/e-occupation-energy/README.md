# 真实整数的占有能量

从逆像倒数平方和到周期与非周期两项，保留式 (221) 的截断。

[离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv)

本地研究截面 2026-12-15。9 个主线编号，124 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 原问题落在什么量上

正号快捷映射为 $T$。[T92](assets/22-Balance/energy.md) 定义 $P_n(y)=\sum_{T^nx=y}1/x$，$\mathcal E_n(M)=\sum_{3\le y\le M}P_n(y)^2$，去掉截断记为 $\mathcal E_n$。这里计入所有真实整数前驱。主环两点 1、2 被排除。

[T94](assets/22-Balance/limits.md) 的两种增长不同。若 $q_C$ 为分量密度、$\ell_C$ 为环长，$d_0$ 依正文归一化，则

$$
\lim_n \mathcal E_n^{\rm cyc}/n^2
=d_0^2\sum_{C\ne C_1,\ C\ {\rm 周期}}\frac{q_C^2}{\ell_C},
\qquad
\lim_n \mathcal E_n^{\rm off}/n
=d_0^2\sum_{C\ {\rm 逃逸}}q_C^2 .
$$

第一项只对额外环上的点求和。第二项计入全部非周期点，包括后来进环的点。[T95](assets/22-Balance/limits.md) 式 (221) 证明完整有符号和的上极限非正、$\liminf_n\mathcal E_n(2^n)/n=0$ 与 $\mathcal E_n=o(n)$ 等价。没有证明三个断言成立。

## 两项怎样拆开核查

1. 先看 [T79](assets/21-Clock/renewal.md)、[T90](assets/22-Balance/transport.md)、[T93](assets/22-Balance/limits.md) 中的不变标签密度、可加性与移动逆像。Q 的库内证明见 [T101](assets/23-Internal/mixing.md)。每个非空分量有正密度还要用 [T104](assets/23-Internal/blocks.md) 与 [T110](assets/23-Internal/bridge.md)。
2. 式 (216) 的两支乘积必须扣掉 $P_n(4)^2$。随库有限检查从真实正整数权重出发，同时用前推和逆像重构比对该增量。
3. [T559](assets/24-Occupation/discount-pairs.md) 至 [T562](assets/24-Occupation/discount-pairs.md) 的有符号和对重复回访与逃逸的响应不同。只判逃逸时会漏掉周期。[T563](assets/24-Occupation/discount-pairs.md) 保留作回代检查。精简阅读到 T562 即可。

**仍缺的一步。** 必须排除固定额外周期及固定逃逸分量对两项的贡献。即使压低所有最小元大于可变门槛的尾和，仍不能去掉一个固定的高分量。

## 本库的正文入口

- [T92　XXII 完整有符号和上界](assets/22-Balance/energy.md)
- [T93、T94、T95　XXII 移动逆像](assets/22-Balance/limits.md)
- [T559、T560、T561、T562、T563　XXIV 两支合并与折损](assets/24-Occupation/discount-pairs.md)

直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
