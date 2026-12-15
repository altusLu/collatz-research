# XXIV　T384　指定奇步总数时，最重完整余数的两个区间

[总览](README.md) · [列的矩](digit-pressure.md) · [总原像数](pair-exponent.md) · [最低点限制](record-pressure.md)

用自然对数 $H(u)=-u\ln u-(1-u)\ln(1-u)$，两端连续延拓。对任意 $a=a(n)$ 满足 $0\le a\le n,\ a/n\to\alpha$，有
$$
 \boxed{\displaystyle
 \lim_n\frac1n\ln\max_y m_{n,a}(y)=
 \begin{cases}
 H(\alpha)-\alpha\ln3,&0\le\alpha\le1/3,\\
 (1-\alpha)\ln(3/2),&1/3\le\alpha\le1 .
 \end{cases}}\tag{998}
$$
最大值在全体正整数或全体模 $3^a$ 余数上相同。特别在 $a/n\to1/2$ 时最大列与平均列的指数不同。

## 1　上界

若 $0<p\le1/3$，则 $q^r+3^{r-1}p^r=q q^{r-1}+p(3p)^{r-1}\le1$。同 (997) 的取大矩方法，由 (992)
$$
 \boxed{\displaystyle
 \max_y\sum_{a=0}^n (3p)^a q^{n-a}m_{n,a}(y)\le \exp(o_p(n)).}\tag{999}
$$
在固定 $\alpha$ 上，取 $p=\min(\alpha,1/3)$，若 $\alpha=0$ 则先固定任意小的正 $p$，最后令 $p\downarrow0$。只保留一个非负分项即得 (998) 的上界。

## 2　下界与不能直接用于小正整数的理由

完整周期的平均值为 $\binom na3^{-a}$，由二项式的熵估计得第一段下界。对 $\alpha>1/3$，记 $e=n-a,\ b=\lfloor e/2\rfloor,\ l=a-b\ge0$。先挑出 $e+b$ 步、$b$ 个奇输入的最大一列，写目标为 $z\bmod3^b$。可在该列中另取一正代表 $z$ 满足 $z\equiv-1\bmod2^l$，两模数互素。于是 $z$ 连续走 $l$ 个奇步到达
$$
 y=3^l(z+1)/2^l-1.
$$
给所选列的每个前驱接上同一段，得到
$$
 \max_y m_{n,a}(y)\ge\binom{e+b}b 3^{-b}.
$$
若 $e$ 趋于无穷，右边的对数为 $e\ln(3/2)+O(\ln(e+2))$，有界时下界 1 足够。这就达到第二段指数。构造出的 $y$ 满足 $y\equiv-1\bmod3^l$ 且 $y\ge3^l-1$。它通常不是式 (221) 要处理的低处目标，且最后一段从小处向大处上升。若在首次最低处切开，这个造成最坏指数的连续奇步构造便不再合法。
