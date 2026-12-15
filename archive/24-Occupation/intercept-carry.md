# XXIV　T518　同一个奇偶字在四个偏移中的代表，低处原始轨道不能重合

[总览](README.md) · [正代表](fibres.md) · [偏移重排](rate-offset.md) · [实截距检验](intercept.md) · [两个对照环](power-control.md) · [核验](intercept-test.md)

对同一个 $N$ 位形式字，保留 (1379) 的 $a,C$，令 $c_b$ 是 $T_b$ 下的首个正代表，$u_b=T_b^N c_b$，$b\in\{1,-1,5,7237\}$。称与 $|b|$ 互素的点为原始点。在全部这些系统中奇步与偶步都保持这一条件。这一页不要求偏移系统在小目标上有和正号相同的逆树。

## 1　一个商同时决定两端

$2^N u_b=3^a c_b+b C$ 和 $1\le c_b\le2^N$ 给出
$$
 \boxed{\begin{aligned}
 k_b&=\left\lfloor\frac{b c_1-1}{2^N}\right\rfloor,\qquad
 c_b=b c_1-k_b2^N,\qquad u_b=b u_1-k_b3^a,\\
 (c_b,|b|)&=(u_b,|b|)=(k_b,|b|).
 \end{aligned}}\tag{1388}
$$
第一步先由奇偶字解出 $c_b$ 的唯一同余类，再用等式恢复 $u_b$。最后的括号为最大公因数。对负号且 $a>0$，$c_1<2^N$，所以 $k_{-1}=-1$，$u_1+u_{-1}=3^a$。对 $b=5,7237$，若 $3^a>b u_1$，因正末点 $u_b>0$，非负商 $k_b$ 被迫为零，故 $c_b=b c_1$，不是原始点。两个端点看似不同的进位实际是同一个整数。

更一般地，若该字在偏移 $b,d$ 下各有一条原始路径，末点 $y_b,y_d$ 允许任意提升，则 $3^a\mid d y_b-b y_d$。故
$$
 \boxed{\displaystyle
 3^a>|d|y_b+|b|y_d\quad\Longrightarrow\quad
        b=d,\quad y_b=y_d .}\tag{1389}
$$
绝对值小于模数迫使整数为零。若异号立即矛盾，同号时两个既约分数相同。这是逐字而非逐层分布的互斥。

## 2　截距门槛恰在无进位一侧

$b=5,7237$ 时，
$$
 \boxed{\begin{aligned}
 c_1\in\mathcal A_N,\quad 2^a\ge b
   &\quad\Longrightarrow\quad k_b=0,\\
 (c_b,b)=1&\quad\Longrightarrow\quad
 \frac C{2^N u_1}
 =\frac C{3^a c_1+C}<\frac b{2^a+b}.
 \end{aligned}}\tag{1390}
$$
首行由 (1379) 的 $c_1<2^{N-a}$。次行中 $k_b\ge1$，$c_1>2^N/b$，用 $C<2^{N-a}3^a$。因此 $a\ge13$ 时，两个正偏移中的任何原始字都不能直接给正号提供超过一半的截距。若 $a\le12$，正号只用这个不等式尚不够，但 (1380) 已要求末点处在额外环上，故 $u_1>2^{48}$，与 $u_1<2(3/2)^{12}$ 矛盾。

对 (1386) 的窄区间，若 $3^a>7237(3n+1)/2$，正号每条合法逆字在两正偏移下都只能从非原始代表开始。确实任意提升的正末点 $y$ 满足 $u_1\le y$，可用 (1388)。余下的 $a$ 只有 $O(\log n)$，对 $N\ge n$，这些字对每个 $G_N(y)$ 的贡献至多
$2^{-N}\sum_{a\le \log_3(7237(3n+1)/2)}{N\choose a}3^a
\le 2^{-N+O(\log^2 N)}$。因此即使去掉两个对照系统的全部原始字，仍须对无进位的正号字作进一步估计。互斥并不能单独给出高处最大值上界。
