# XXIV　T382　任意奇步权和任意大于一的矩，完整三进制列的指数精确可求

[总览](README.md) · [卷积逆推](digit-convolution.md) · [混合范数](digit-norms.md) · [原平方和的高源](pair-exponent.md) · [指定奇步数](digit-maximum.md)

用 (989) 所定义的 $D_n(p,r)$。对所有 $0<p<1,\ q=1-p,\ 1<r<\infty$ 有
$$
 \boxed{\displaystyle
 \rho=\lim_{n\to\infty}\frac{\ln D_n(p,r)}n
       =\max\left(0,\frac1r\ln(q^r+3^{r-1}p^r)\right).}\tag{991}
$$
也即在完整周期均值 $\langle\cdot\rangle$ 上，对
$\mathscr H_{n,p}(y)=\sum_{a=0}^n 3^a f_{n,a}(y)$，有
$$
 \boxed{\displaystyle
 \lim_n\langle\mathscr H_{n,p}^{\,r}\rangle^{1/n}
        =\max(1,q^r+3^{r-1}p^r).}\tag{992}
$$
因为每个非负分项的均值 $r$ 范数正是 $N_r(f_{n,a})$，取和的范数介于 $D_n/(n+1)$ 与 $D_n$ 之间。这里不宣称指数为 1 时矩一致有界。

## 1　低位上必须留下很多不同的字

写 $R=q^r+3^{r-1}p^r$。下界来自 (989) 及 $m^r\ge m$ 对每个非负整数重数成立，故
$$
 D_n^r\ge\sum_a 3^{(r-1)a}\|f_{n,a}\|_r^r
       \ge\sum_a 3^{(r-1)a}p^{ra}q^{r(n-a)}\binom na=R^n .
$$
反设 $\rho>\max(0,\ln R/r)$。选充分小的固定 $\theta>0$，取 $s=\lfloor\theta n\rfloor,\ t=n-s$。把 $n$ 步逆字分为前 $s$ 步、后 $t$ 步。在所有 $(a,b)$ 中可取一组，使按 (988) 组成的非负向量 $F$ 满足
$$
 e^{\rho n}/(n+1)^2\le N_r(F)
       \le N_r(f_{s,a})N_r(f_{t,b})\le D_sD_t=e^{\rho n+o(n)} .
$$
第一步是 (989) 和三角不等式。特别地，
$$
 \ln N_r(f_{s,a})=\rho s+o(n),\qquad
 \ln N_r(f_{t,b})=\rho t+o(n).
$$
因 $\|f_{t,b}\|_r\le1$，有 $b(1-1/r)\ln3\ge\rho t-o(n)$。可事先令 $\theta$ 小到 $b\ge s$ 且 $b\ge c_0 t$，$c_0>0$ 固定。此选择不使用下文的块长 $h$。

按低 $a$ 位 $u$ 分解，记 $M_u=m_{s,a}(u)$。取 $\eta>0$ 使 $\ln R+(r-1)\eta<r\rho$。则
$$
 \boxed{\displaystyle
 \sum_{u:\,M_u<e^{\eta s}}3^{(r-1)a}f_{s,a}(u)^r
       \le e^{(r-1)\eta s}R^s
       \le e^{-c_1s}N_r(f_{s,a})^r .}\tag{993}
$$
确实每个小重数的 $r$ 次幂至多为自身乘 $e^{(r-1)\eta s}$，再用下界证明中的单个二项分量。$s$ 是 $n$ 的固定正比例，故最后可取 $c_1>0$。只在未加重的普通低位上说大多数重数多或少都不够。

## 2　所有平移都能在后段分开

对 $M_u>0$，把 (988) 里 $B_w$ 的等权分布视为 $G_b$ 上的 $\mu_u$。同一奇步数 $a$ 下，分子 $C_w$ 两两不同，否则模 $2^s$ 反解出的正代表相同，与字双射矛盾。且
$$
 0\le C_w<2^s 3^a,\qquad
 |B_w-B_{w'}|<2^s\le3^b .
$$
第一式直接由 $C_w$ 是不同二进制位乘不超过 $3^a$ 的系数相加得到。故 $\mu_u$ 恰是 $M_u$ 个不同余数上的均匀律。后段换元 $v\mapsto2^s v$ 是排列，(988) 给出精确比值
$$
 \boxed{\displaystyle
 \frac{N_r(F)^r}{N_r(f_{s,a})^r N_r(f_{t,b})^r}
 =\sum_{u:\,M_u>0}\frac{f_{s,a}(u)^r}{\|f_{s,a}\|_r^r}
       \frac{\|f_{t,b}*\mu_u\|_r^r}{\|f_{t,b}\|_r^r}.}\tag{994}
$$
末个比值至多 1，左边至少为 $e^{-o(n)}$。由 (993) 可选一项 $M_u\ge e^{\eta s}$ 且末个比值至少为 $e^{-o(n)}$。此时 $\ln M_u\ge\delta b$，可取固定 $\delta>0$，因为 $s\asymp b\asymp n$。

## 3　以正比例的满熵块反驳正的额外指数

对 $f=f_{t,b}$ 与这一个 $\mu_u$ 使用 (984)，再用 (987)，得到对每个预先固定的 $h$，存在不相交长 $h$ 的块并 $I$ 使
$$
 |I|\ge c b\ge c c_0 t,\qquad
 \ln N_I(f_{t,b})\ge \rho t-o(t).
$$
取 $\epsilon<\rho c c_0/4$，再固定足够大的 $h$，使 (990) 前两因子的对数至多 $\rho c c_0 t/4$，对所有充分大 $t$ 成立。此时 (990) 给 $\ln N_I(f_{t,b})\le \rho t-\rho c c_0 t/2$，矛盾。$c,c_0$ 都不随 $h$ 改变，故没有倒用极限。证得 (991)。

**结论的适用域。** 这里对完整三进制周期取平均，全部论证只涉及有限整数、概率和极限。它不把小正整数目标当作随机三进制整数，也不控制深度为 $n$ 而只取最前 $2^{0.21n}$ 个二进制源的实验。下一页说明这项精确指数怎样进入式 (221) 的一部分上界。
