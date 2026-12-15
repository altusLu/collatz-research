# 首次到 1 的实修正

53 位覆盖、三进制势差表和严格小于主环一圈的上界。

[离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv)

本地研究截面 2026-12-15。6 个主线编号，8 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 首次到达为何要单列

令 $\Delta_j(x)$ 为正号快捷映射前 $j$ 步中奇输入位置所付的对数修正之和，即 $\sum_{0\le i<j,\ x_i\ {\rm 奇}}\ln(1+1/(3x_i))$。在互异输入全高于 $2^{53}$ 的连续段 $I$ 上，[T552](assets/24-Occupation/history-gap.md) 给出 $\Delta(I)<0.055703$。若 $T^jx=y$ 是首次到达，且 $y=1$ 或 $y\ge3$，则

$$
\Delta_j(x)<0.285664<\ln(4/3).
$$

主环每绕一圈额外增加 $\ln(4/3)$。这条界不能对多圈回访只收一次。

## 证据链

- [T127](assets/24-Occupation/cycles.md)、[T144](assets/24-Occupation/primary.md)、[T256](assets/24-Occupation/clock48.md) 到 [T547](assets/24-Occupation/dual-clock.md)、[T548](assets/24-Occupation/dual-sweep.md) 连接低区修正、分段下降与 53 位覆盖。保留小表、追踪和独立计数的原始摘要与生成源码。
- [T549](assets/24-Occupation/history-potential.md) 建势，[T550](assets/24-Occupation/history-phase.md) 作移动分档，[T551](assets/24-Occupation/history-grid.md) 在互异条件下估计字权，[T552](assets/24-Occupation/history-gap.md) 用有理数合并误差。脚本核对第 14、15 层表与低区输入。
- 这组严格常数在正号的同窗时钟排除中有用。对 $3x+7237$，奇输入的修正换成 $\ln(1+7237/(3x_i))$，不能沿用该上界。

**可复核范围。** 日常检查复算不等式和归档摘要，包含选定轨道的直接核验。$2^{53}$ 的完备性另依赖原程序的全域运行记录。未完成的加长扫描与外部覆盖均未作为本库前提。

## 本库的正文入口

- [T552　XXIV 首次到达严格小于一圈](assets/24-Occupation/history-gap.md)
- [T549　XXIV 奇输入的三进制势](assets/24-Occupation/history-potential.md)
- [T550　XXIV 连续移动分档](assets/24-Occupation/history-phase.md)
- [T551　XXIV 势差和未来倒数](assets/24-Occupation/history-grid.md)
- [T547　XXIV 用相交抵偿时限](assets/24-Occupation/dual-clock.md)
- [T548　XXIV 53 位全量核验](assets/24-Occupation/dual-sweep.md)

直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
