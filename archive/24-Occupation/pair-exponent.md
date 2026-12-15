# XXIV　T383　高起点配对的指数恰为下界

[总览](README.md) · [配对定义](fibres.md) · [旧的有限界](pressure.md) · [完整列矩](digit-pressure.md) · [实际低代表](record-pressure.md)

令 $C_n(a,b),F_n,D_n,\Lambda$ 如 (301)–(302)，本页无参数的 $D_n$ 是 $\sum_a\sqrt{C_n(a,a)}$。以下确定的是 $n$ 次方根的极限。
$$
 \boxed{\displaystyle
 \Lambda=\lim_{n\to\infty}(F_n/2^n)^{1/n}
     =\frac12(1+1/\sqrt3)^2=\frac23+\frac1{\sqrt3}
     =1.2440169358\ldots .}\tag{995}
$$
特别地，先前的 $1.24493$ 可换为右端加**任意**正余量，若这样换，(303) 中前面的 20 也须换为依余量而定的常数。

取 $p=1/(1+\sqrt3),\ q=1-p,\ r=2$。此时 $3^a p^{2a}q^{2n-2a}=q^{2n}$，故按 (989)
$$
 D_n(p,2)=q^n D_n,\qquad q^2+3p^2<1 .
$$
于是 (991) 给 $D_n=q^{-n}\exp(o(n))$。用 (302) 的 $D_n^2/(n+1)\le F_n\le D_n^2$，即得 (995)。这没有求出 $\sqrt n F_n/(2\Lambda)^n$ 的极限。

## 1　直接作用到式 (221) 的高源

若 $X=2^n H$，$H\ge1$ 为整数，记 $P_{n,>X}$ 只计 $x>X$ 的原像。即使把所有 $y\ge1$ 都计入，也有
$$
 \boxed{\displaystyle
 \sum_{y\ge1}P_{n,>X}(y)^2=\frac{\Lambda^n}{X}\exp(o(n)),
          \qquad H\ge1\text{ 一致}.}\tag{996}
$$
用 (301) 及其下界，夹在 $4^{-n}F_n\sum_{j\ge H+1}j^{-2}$ 和 $4^{-n}F_n\sum_{j\ge H}j^{-2}$ 之间，两列均与 $1/H$ 同阶。此处 $x>2^n$ 时 $T^nx>1$。若末点为 2，去掉它也不改变指数。例如只取 $x>2^{n+1}H$ 即可得所需下界。

## 2　任一深度的最大原像数

令 $M_n=\max_y\#\{x:T^n x=y\}$。有
$$
 \boxed{\displaystyle
 \lim_n M_n^{1/n}=4/3.}\tag{997}
$$
取 $p=1/4$，则 $\mathscr H_{n,p}(y)=(3/4)^n\sum_a m_{n,a}(y)$。对任意固定 $r>1$，$q^r+3^{r-1}p^r=(3/4)^{r-1}<1$，由 (992) 得其均值 $r$ 范数为 $\exp(o_r(n))$。整个模 $3^n$ 的最大值至多再乘 $3^{n/r}$。先取 $n$ 次方根上极限，再令 $r\to\infty$。反向用完整周期上平均原像数 $\sum_a\binom na3^{-a}=(4/3)^n$。

对任意 $0\le b\le n,\ X\ge2^b$，用 (301) 和 $M_{n-b}$ 推送，得到
$$
 \sum_{y\ge1}P_{n,>X}(y)^2
 \le \frac{\exp(o(n))}X (4/3)^{n-b}\Lambda^b .
$$
非整比的 $X$ 可下取整到 $2^b$ 的倍数。这个插值还达不到临界高度 $e^{d_0n}$。后面转为在真实路径的最低点切开，避开在整个后段乘上 $M_{n-b}$。
