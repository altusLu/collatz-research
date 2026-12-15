# 固定奇步数的逆树矩谱

一般奇素数乘子下的实阶矩、极大列与近极大列计数。

[独立审阅与文献对照](REVIEW.md) · [离线阅读](index.html) · [清单与边界](TRACKS.md) · [复核说明](CHECKS.md) · [来源与指纹](library/sources.csv) · [English research note](NOTE.en.md)

剪枝阈值已校正，固定奇步数的线性区与大列计数仍是本稿重点。另有 [普通 Bergman 商空间的谱半径推论](BERGMAN.md)。

研究截面 2026-12-15。2 个主线编号，5 个配套或同页编号。整份目录可独立移动。原编号沿用全库，文内的外部链接用于查考。

## 先把列的对象固定

在奇素数 $d\ge3$ 的快捷映射中，固定总步数 $n$ 和奇输入数 $a$。记 $m_{n,a}(y)$ 为正整数前驱数，$m^*$ 再限来源不被 $d$ 整除。[T564](assets/25-Inverse/moments.md) 对完整周期的实阶非负矩取指数。零阶按正支撑计。[T565](assets/25-Inverse/moments.md) 问有多少列能接近最大指数。

若 $a/n\to\alpha$，写 $D(\alpha)=H(\alpha)-\alpha\ln d$，$H$ 为自然对数下的二元熵。最大列的对数除以 $n$ 趋于

$$
M(\alpha)=
\begin{cases}
D(\alpha), & 0\le\alpha\le1/d,\\
(1-\alpha)\ln(d/(d-1)), & 1/d\le\alpha\le1 .
\end{cases}
$$

门槛取 $\exp(n(M-\epsilon))$，先对 $n$ 取上下极限，再令 $\epsilon\downarrow0$。超过门槛的列数的对数指数为 $\min\{\alpha,(1-\alpha)/(d-1)\}\ln d$。容差次序属于结论的一部分。

## 怎么审阅

1. 先查完整周期均值 $\binom na/d^a$。剪枝多读一个 $d$ 进制位。
2. 读正文第 2 至 4 节的有限群估计、几何间隔换元与线性区拼接。均值本身给不出高阶矩的分段公式。
3. 看第 5 节的极值与上尾。三进制旧推导 [T380](assets/24-Occupation/digit-convolution.md)、[T382](assets/24-Occupation/digit-pressure.md) 只作比较。参见 [Garcia-Labiad 的前篇](https://zenodo.org/records/24295035)。

**可检验的分界。** 附带程序逐层比较 $d=3,5,7$ 的奇偶字、前驱和剪枝。Lean 只核其中列出的有限命题。正整数目标、完整周期平均与单个目标下界不可互换。已有三进制结果不作首发主张。

## 本库的正文入口

- [T564、T565　XXV 固定奇步数矩谱](assets/25-Inverse/moments.md)

直接用浏览器打开 `index.html`。命令行可在本目录执行 `python -B -X utf8 verify.py`。数学推导的“库内已推”沿用原清单，未经同行评议或整体形式化。式 (221) 的消失上界与考拉兹猜想仍未解决。
