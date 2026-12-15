# XXIV　T238　用每一圈的环外入口再压低正源范围

[本轮总览](README.md) · [首次入口](gate-floor.md) · [正向夹逼](forward-only.md) · [两对数间距](logarithms.md)

[式 (610)](forward-only.md) 中的大源失败者给 $nR^{-g_6}$。这需要许多次回访才可能达到。若真有这种回访，则同一环上还有来自其他整数的首次入口。可用它们把失败权重的一部分吸收掉。

## 1　每圈的下界不必等到极限

设 $O$ 为任何最小周期轨道，长 $\ell$，一圈奇输入数 $a$，令 $\Delta_O=\ell\ln2-a\ln3$。对任意 $y\in O$，
$$
 \boxed{\displaystyle P_n(y)\ge c\left\lfloor\frac n\ell\right\rfloor
      \sum_{x\in O,\ x\ {\rm 奇}}\frac1{3x+1}
       \ge c'\left\lfloor\frac n\ell\right\rfloor\Delta_O.}\tag{613}
$$
对每个奇数 $x\in O$，取 $z=3x+1$。这是单位，$Tz=Tx$，而 $z$ 不能在 $O$ 内，因 $T$ 在 $O$ 上是单射。对 $1\le t\le n$，用 [式 (607)](gate-floor.md) 在门槛 $z$、时刻 $t-1$ 给 $z$ 的首次到达原像。这些源首次入环恰在时刻 $t$，所经环外最后一点恰为 $z$，不同 $(t,x)$ 的源不交。要在第 $n$ 步到达 $y$，每个 $x$ 至少有 $\lfloor n/\ell\rfloor$ 个可用 $t$。所得倒数和给首式。次式因 $\ln(1+1/(3x))\le 1/(3x)\le4/[3(3x+1)]$。这条估计比对每个环只取一个最小点省掉了长度损失。

## 2　把未知周期保留在证明内

仍写 $W_{n,R}=K_n\lambda_R$，$A_F,B_F$ 如 (611)。令 $M=R^{-g_6}$。给定 $1\le L\le n$，设 $\delta>0$ 是所有长度不超过 $L$ 的周期共有的 $\Delta_O$ 下界。则
$$
 \boxed{\displaystyle
 |A_F-B_F|\ll(\eta(R)+M/\delta)A_F+
 \frac{\ln(2R)}{\sqrt n}+M\sqrt{1+n/L}.}\tag{614}
$$
事实上，(610) 中只有整批未下降的绝对源 $\nu$ 使用了 $nM$，$\|\nu\|_1\ll M$。在 $y\in O,\ \ell\le L$ 上，
$$
 (K_n\nu)(y)\le \lceil n/\ell\rceil\|\nu\|_1
 \ll (M/\delta)P_n(y)
$$
由 (613) 即可。在其余点用 [式 (276)](vector.md) 的普通范数形式。另有 $n/R$ 的 $e_R$ 项，将 $e_R$ 并入 $\nu$，仍有相同质量界。其余误差照旧。这一步不需要事先知道哪些点在环上。

## 3　全层与一条子列

令 $A$ 取 $\mathcal E_n/n$ 或 $\mathcal E_n(2^n)/n$。对下表任一组参数，都有
$$
 \boxed{\displaystyle |A-Z_{n,R}|
 \ll e^{-c\ln^2(2+\ln n)}(1+Z_{n,R}).}\tag{615}
$$

| 范围 | $n$ | $R$ | $L$ | 可用 $\delta$ |
|---|---|---|---|---|
| 所有充分大层 | 任意 | $\lceil n^{8.34}\rceil$ | $R^{s}$，$s=0.005706$ | $c_1 L^{-10}$ |
| 指定子列 | $v^3$ | $\lceil n^{5.84}\rceil$ | $v/2$ | $(\ln2)/(2v)$ |

第一行用 [T164](logarithms.md)，$\ell>2a$ 时直接用 $\ell\ln2-a\ln3\gg\ell$。所需严格不等式为 $10s<g_6$ 且 $8.34(2g_6+s)>1$。因此 $M/\delta$ 和 $M\sqrt{1+n/L}$ 都随 $n$ 按幂下降，按 (612) 的证明即得。可行指数一般为 $1/(2.1g_6)$ 以上。

第二行取 [T157](cutoff.md) 的约分分母 $v\to\infty$，$|u/v-\log_2 3|<1/v^2$。若 $a\le\ell\le v/2$ 则 $|v\ell-au|\ge1$，故 $\Delta_O\ge(\ln2)(1/v-a/v^2)$。现在 $3\cdot5.84\cdot g_6>1$，已使 $M/\delta$ 幂次下降，且 $n/L=2v^2$，其余项也成立。一般可取 $1/(3g_6)$ 以上，取 $n=v^3$。

子列是先给定对数逼近分母再构造的，无须看 $Z$ 的结果择优。两行都夹住原始平方和，含可能的长环与短环。两行都没有给出 $Z\to0$。
