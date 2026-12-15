# 长前缀与分量标签

跨类波动与类内分歧，单尺度极限和三组偏移对照。

[离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv)

本地研究截面 2026-12-15。4 个主线编号，85 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 乘积律究竟对什么成立

在 $[1,2^N]$ 先均匀选低位 $c\in[1,2^k]$，然后同类有放回地独立抽取两个商。固定 $\epsilon>0$，要求 $k\le(1-\epsilon)N$。[T205](assets/24-Occupation/prefix-labels.md) 的式 (530) 在分量标签上得到平均总变差界，未声称逐个前缀都好，也未假设两条实际轨道后续的奇偶位相互独立。

记 $u_c$ 为该类主分量比例，$\bar u=\mathbb E_c u_c$。有限等式为

$$
\mathbb E_c[u_c(1-u_c)]=\bar u(1-\bar u)-\operatorname{Var}_c(u_c).
$$

右侧减掉的跨类方差趋零，左侧类内有向分歧仍趋于 $p(1-p)$，其中 $p=d(C_1)$。[T206](assets/24-Occupation/one-scale.md) 将同一极限传给原方差、T58 单尺度事件及 T77 第三档。两尺度和为 $2p(1-p)$，窗口长度与阈值条件见 (533)。令极限为零仍需解决主分量问题。

## 复核路线

- 从 [T191](assets/24-Occupation/calendar.md)、[T199](assets/24-Occupation/mesh.md) 至 [T203](assets/24-Occupation/prefix-limit.md) 核查共用低位下的平移、缩短步长和联合极限。指定余数输入见 [T149](assets/24-Occupation/progressions.md)。
- [T204](assets/24-Occupation/density-rate.md) 控制可数标签的尾部，[T110](assets/23-Internal/bridge.md) 提供非空分量的正性。有限标签极限不可直接对可数集合交换求和。
- [T208](assets/24-Occupation/prefix-control.md) 和 [T209](assets/24-Occupation/prefix-data.md) 限定偏移对照的单位部分。有限脚本逐项读表，并对一部分配对直接追踪。新增短程检验把未决点单列，核对总方差公式及自配对的归一化。

**不能推出的结论。** 长前缀造成的路径相关性没有消失。这里的标签乘积律在存在固定额外分量时支持长期共存。

## 本库的正文入口

- [T205　XXIV 分量乘积](assets/24-Occupation/prefix-labels.md)
- [T206　XXIV 单尺度极限](assets/24-Occupation/one-scale.md)
- [T208　XXIV 单位部分](assets/24-Occupation/prefix-control.md)
- [T209　XXIV 前缀实测](assets/24-Occupation/prefix-data.md)

直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
