# XXIV　T465　48 位时限下把完整归一化平方和压到十万分之三点五以下

[总览](README.md) · [上界](changing-radius.md) · [扣除与换序](arrival-budget.md) · [反馈](arrival-feedback.md) · [三进制表](checks/harmonic19.csv) · [数值表](checks/feedback.csv) · [生成](checks/feedback.py) · [独立复核](checks/feedback_check.py)

令 $N(r;A,B)=\#\{A\le n\le B:\mathcal E_n/n<r\}$。不需要超过 $2^{48}$ 的有限时限，有
$$
 \boxed{\begin{aligned}
 N(0.000035;100000,4867999)&\ge1,\\
 N(0.000037;100000,3933999)&\ge5000,\\
 N(0.000040;100000,3573999)&\ge50000,\\
 N(0.000050;100000,3277999)&\ge235000,\\
 N(0.000075;100000,4145999)&\ge870000,\\
 N(0.000100;100000,5457999)&\ge1540000 .
 \end{aligned}}\tag{1229}
$$
这里没有截掉任何主环外末点，起点也无上限。故同样的层数下界适用于式 (221) 中的 $\mathcal E_n(2^n)/n$。每行是单独论证，见证集未必互斥。第一行是存在性结论，未算出该见证的确切下标。

## 1　输入和向外取整

$H_*=2331,\ R=2^{48}$ 用 [T256](clock48.md)。按 (1206) 及 [42 位首次到达表](square-test.md) 取各 $R_s$，只在 $s>h$ 时使用。$d=19$，节点评估 (1223) 使用 $20,64,128,\ldots,K$，其中由 (1191)–(1192) 同一算法所得
$$
 \boxed{\displaystyle U_{19,320}<0.0052473833,\qquad
 U_{19,384}<0.0048215731,\qquad U_{19,640}<0.0040939029 .}\tag{1230}
$$
实际程序使用分母 $3^{19}2^{67}$ 的原始分数。层数统计按 (1229) 各行依次取
$(h,K)=(424,320),(417,384),(417,384),(408,384),(408,384),(408,320)$。分段每次 2000 个下标。

在 (1226) 中取允许的非负 $q$，向下舍入到百万分之一。将 (1227) 中 $X,\gamma,B_0(T')$ 向上取到 $10^{-12}$ 的格点。每次检验 $Y-\widehat Xz>0$ 后才平方，以整数比较检验 $Y>\widehat\Phi_N(z)$。在区间 $[0,\lceil S^+(T')\rceil]$ 中寻找可通过的最大整数。若 $Y\le0$，本次不提供额外下界。第一行的末段有
$$
 \boxed{\displaystyle
 T'=4870330,\qquad S(T')>758763,\qquad
 S(T')\le S^+(T')\le758763 .}\tag{1231}
$$
第一条严格不等式只在整段无合格层的假设下推出。最后两项矛盾，因此无合格层的假设错误。其余各行把假设换成至多 $g-1$ 个合格。这里的计数是一个上界证明的输出，未对数百万步的各个 $P_n(y)$ 逐条枚举。

## 2　如何复核

从已经保存的整数表开始，依次运行

~~~powershell
python -B -X utf8 24-Occupation/checks/histogram.py
python -B -X utf8 24-Occupation/checks/clock48.py
python -B -X utf8 24-Occupation/checks/harmonic.py --report
python -B -X utf8 24-Occupation/checks/span_check.py
python -B -X utf8 24-Occupation/checks/feedback.py
python -B -X utf8 24-Occupation/checks/feedback_check.py
~~~

前面三项检查输入表和算术约束，重跑大规模生成还要用相应的 --replay。第四项用独立的时间表和整数求和重新推出 [T457](span-test.md) 的四个原计数。最后一项读取生成器逐段提出的 $q$ 和 $z'$，从原始表另算半径、延迟、累计时钟、费用和允许起用的时间，用有理数逐项代回 (1226)–(1228)。它不采信二分搜索和根号的输出。首行检查了 2383 个严格下界。把需求擅自调高的反例也要被拒绝。

**极限仍待证。** 这里 $R$ 和一次区间的右端都是有限数。即使所有这些计数成立，也允许在更大尺度上出现正的下极限。
