# Collatz 主线　考拉兹研究精简库

从无条件核心读到式 (221)，沿结论、证据和开放问题三条线查阅。

[离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv)

本地研究截面 2026-12-15。103 个主线编号，139 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 三条最短阅读路线

**第一次读。** 先读 [C01](assets/11-Foundations/core.md) 至 [C08](assets/11-Foundations/core.md)。然后读 [T79](assets/21-Clock/renewal.md) 的密度、[T92](assets/22-Balance/energy.md) 的占有能量、[T94](assets/22-Balance/limits.md) 的增长分解和 [T95](assets/22-Balance/limits.md) 的式 (221)。若只问进度，到这里已能看到未证目标。[T07](assets/TRACKS.md)、[T11](assets/11-Foundations/experiment.md)、[T17](assets/12-Diagnostics/criterion.md)、[T18](assets/12-Diagnostics/escape.md)、[T36](assets/14-Variance/bit.md) 是原清单上的五项待证目标。

**追查依赖。** 早期稿的外部输入名称沿用原记法。Q 见 [T100](assets/23-Internal/fourier.md)、[T101](assets/23-Internal/mixing.md)，S 见 [T102](assets/23-Internal/sync.md)，J 与 P 见 [T103](assets/23-Internal/blocks.md)、[T104](assets/23-Internal/blocks.md)，下降与首次落点见 [T105](assets/23-Internal/descent.md) 至 [T107](assets/23-Internal/descent.md)。[T109](assets/23-Internal/separation.md) 所用间距 X 回查 [T154](assets/24-Occupation/index-lemma.md)、[T155](assets/24-Occupation/two-primes.md)。结论的“库内已推”仍须独立复核。内化后的间距没有给出可计算生效门槛。

**只读新成果。** [T205](assets/24-Occupation/prefix-labels.md)、[T206](assets/24-Occupation/one-scale.md) 解释同前缀共存，[T54](assets/18-Front/control.md)、[T60](assets/19-Alternation/control.md) 给出偏移 7237 的压力测试。[T552](assets/24-Occupation/history-gap.md) 给首次到达的实修正。[T564](assets/25-Inverse/moments.md)、[T570](assets/25-Inverse/sieve.md)、[T566](assets/25-Inverse/carry.md)、[T572](assets/25-Inverse/window.md) 分别进入矩谱、筛法、进位、窄窗。[T573](assets/25-Inverse/window.md) 的同钟排除与错位下界必须连读。

## 只保留改变估计任务的代表

|问题|入口|作用和缺口|
|---|---|---|
|完整有符号和|[T87](assets/21-Clock/trace.md) → [T92](assets/22-Balance/energy.md) → [T95](assets/22-Balance/limits.md)|归结到 $\liminf_n\mathcal E_n(2^n)/n=0$，仍未证|
|碰撞与首达|[T116](assets/24-Occupation/overlap.md)、[T178](assets/24-Occupation/first-pairs.md)、[T307](assets/24-Occupation/clipped.md)|挑出共同访问、首达乘积和截断测量，仍需消失上界|
|长期共存|[T205](assets/24-Occupation/prefix-labels.md)、[T206](assets/24-Occupation/one-scale.md)|合并方差、联合事件和第三档，不能从跨类方差消失推出 $p=1$|
|尖峰与截停|[T255](assets/24-Occupation/entrance-spikes.md)、[T257](assets/24-Occupation/rate-gate.md) 至 [T259](assets/24-Occupation/rate-sum.md)|记录按速率选择截点的收益，正尾消失另需证明|
|递推与时限|[T464](assets/24-Occupation/arrival-feedback.md)、[T491](assets/24-Occupation/quarter.md)、[T495](assets/24-Occupation/endpoint.md)|保留反馈与可变时间权的组合，固定预算仍有上限|
|周期与逃逸|[T559](assets/24-Occupation/discount-pairs.md) 至 [T562](assets/24-Occupation/discount-pairs.md)|一支看非周期，另一支识别回访。单独一支不能结案|

**最容易混淆的编号。** 式 (221) 见 [T95](assets/22-Balance/limits.md)。编号 T221 是 XXIV 的临界碰撞结果。式 (221) 的截断上界、额外周期二次项和逃逸线性项均未解决。

## 如何读删减记录

[逐项去向](decisions.csv) 保留全库每个编号的原路径、摘要、判据类型和处置。主线、证明资料、同页附带和仅存索引分列。正文中原有的旧稿外链与依赖说法反映当时状态。库外历史页用文字和来源表定位，不会尝试访问原机目录。

**文献修订。** [Garcia-Labiad 的 v1](https://zenodo.org/records/24352663) 已含普通映射增长底数及相邻两位模 9 分析。读 [T567](assets/25-Inverse/carry.md) 请区分首次到 1 与精确时长、整体与固定奇步数。式 (1535) 的原上限有效。两枚相差 363 的 430 步根奇偶不同，[T572](assets/25-Inverse/window.md) 的同前缀是向前拉回后得到。

## 取舍与证据

[删减统计与保留理由](SELECTION.md) · [库内九个阅读单元](TRACKS.md) · [原库编号逐项核对](decisions.csv)


直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
