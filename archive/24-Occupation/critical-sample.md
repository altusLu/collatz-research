# XXIV　T347　一次临界样本的迟到比例直接给式 (221) 上界

[总览](README.md) · [临界点数](critical-density.md) · [只含临界点的入口](critical-gate.md) · [压缩时钟](critical-time.md) · [有限判定](critical-truncation.md) · [原量](deficit-square.md)

令 $X=2^N,\ T_X=\ln X/d_0,\ L=\lfloor u\sqrt{T_X}\rfloor$，其中 $u>0$ 固定。用 (886) 只取
$$
 \mathcal S_X=\{X<x\le 2X:\ x\in\mathcal P,\ r^*(x)\le L\},
 \qquad
 D_X=\frac{\#\{x\in\mathcal S_X:V(x)>L\}}{\#\mathcal S_X}.
$$
只在 $X$ 足够大时讨论比例。可以用整数阈值 $L=\lfloor\sqrt{5N}\rfloor$，此时 $u=\sqrt{5d_0/\ln2}$。两个测试分别只需 (886) 的有限第一次入口和 (760) 的固定长度字。记 $c_u=1-e^{-u^2/2}$。有
$$
 \boxed{\begin{aligned}
 \#\mathcal S_X&=c_u X\sqrt{\frac{d_0}{2\pi\ln X}}
                         \big(1+O_u((\ln X)^{-1/22})\big),\\
 D_X&\longrightarrow 1-p,\\
 B^*(L):=\nu^*\{V>L\}&\le
     d_0(1+C_u(\ln X)^{-1/22})D_X+C_u X^{-0.0414}.
 \end{aligned}}\tag{889}
$$
指标取的是 $r^*(x)\le L<V(x)$。把两个比例分别用绝对误差近似再相减，所得误差一般不能承受环均值放大。末行把主要的统计误差放到小比例的乘数中。

## 1　逐入口单侧比较

首行按 (885) 的新入口版本。确实 $r^*(x)=S_{\tau^*}(x)$ 在 $\mathcal P$ 上成立，故对 $b\le X^{9/10}$，置 $v=\ln(X/b)$，有
$$
 \frac{\sqrt{2\pi d_0\ln X}}X\#\{x\in\mathcal S_X:\psi^*(x)=b\}
 =\sqrt{\frac{\ln X}v}\big(1-e^{-d_0 L^2/(2v)}\big)\nu^*(b)
         +O_u(b^{-1}(\ln X)^{-1/22}).
$$
对单位 $b$，由 (887) 右边至少 $(c_u-C_u(\ln X)^{-1/22})\nu^*(b)$，因 $v\le\ln X$，阈值取整只损失 $O_u((\ln X)^{-1/2})$。非单位右侧要求的下界为零。求总量时，系数相对 $c_u$ 的变化为 $O_u((1+\ln b)/\ln X+(\ln X)^{-1/2})$。利用 (663) 与 [T346 第 2 节](critical-gate.md) 的大目标上界，得首行。

凡 $V(b)>L$，落在该入口的全部入选样本都满足 $V(x)>L$。把这些单点下界相加，另付 $\nu^*\{b>X^{9/10}\}\ll X^{-0.9\cdot0.046}$，再用首行，得末行。此处大目标付的是极限入口尾，无须乘所有时刻数。

对固定 $b$ 若 $V(b)<\infty$，能迟到的样本只有 $L-V(b)<r^*(x)\le L$，它在上述归一化下趋零，用相邻两个阈值的 (885) 即可。若 $V(b)=\infty$，所有入选样本都迟到。对 $b\le X^{9/10}$ 右侧有可和控制 $C_u/b$，其余样本总量趋零，故比例趋于 $z/d_0=1-p$。

## 2　保留额外环的放大代价

由 (758) 对 $\nu^*$ 同一证明，$\sum_j|s_j^*-B^*(\lfloor(j+1)/\kappa\rfloor)|<\infty$。结合 (888)，$z\le B^*(L)$ 且 $\sum_{j=1}^n s_j^2\le n B^*(L)^2+C(1+L)$。故令 $D_X'=d_0(1+C_u(\ln X)^{-1/22})D_X+C_uX^{-0.0414}$，有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \le (D_X')^2+\frac{C(1+L)}n+
   \min\left\{\frac{(nD_X'+C)^2}{102225496\,n},\
                             Cn(D_X')^{21/10}\right\}.}\tag{890}
$$
例如 $N=\lceil12\log_2(n+2)\rceil$，由 $12\cdot0.0414\cdot 2.1=1.04328$，有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)/n
   &\le d_0^2(1+C_u(\ln n)^{-1/22})D_X^2
                   +C_u nD_X^{21/10}+C_u n^{-0.04328},\\
 [\text{式 (221) 消失}]&\quad\Longleftrightarrow\quad
                                \liminf_{N\to\infty}D_{2^N}=0 .
 \end{aligned}}\tag{891}
$$
末行用 (889) 先排除非主分量，故此时 (890) 中最小值整项可删。首行单独作为速率充分条件时仍需 $D_X=o(n^{-10/21})$。未使用 (527) 时，可在 (890) 用第一种环上界、把相对误差换成 $o(1)$，分母也可降至 1。只有首行带具体幂次和对数速率的版本用到这些改进。

**余下问题。** 在 $\mathcal S_X$ 中，终点 $b$ 判定完成后只余 $L-r^*(x)$ 个压缩步。若有固定非主入口，它将以严格正比例出现在 $\mathcal S_X$ 内。仍需证明这类迟到质量不可能持续。
