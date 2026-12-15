# XXIV　T363　只读一个末点奇偶位，消掉所有尚未入门的累计偏差

[总览](README.md) · [标记一位](marked-trit.md) · [时间核](shell-profile.md) · [直接代入](marked-energy.md) · [先前的时间平均](critical-finite.md)

记 $\sigma(y)=2\,1_{\{y\ {\rm 奇}\}}-1$，$\omega(y)=1_{\{y\equiv3\bmod4\}}-1_{\{y\equiv0\bmod4\}}$。在正号下 $\omega=(\sigma+\sigma\circ T)/2$。取 $X=(4/3)^{m^2}, N=2m^2,\ W$ 如 (928)。定义两个有限有理数
$$
 \boxed{\begin{aligned}
 B_m&=\sum_{X<x<9X}\frac{W(x/X)}x\,\sigma(T^N x),\\
 D_m&=\sum_{X<x<9X}\frac{W(x/X)}x\,\omega(T^N x).
 \end{aligned}}\tag{936}
$$
只需同一时刻的最低一位或两位，不检查中间任何一步是否到过主环。以下 $B_m$ 是符号和，不表示前页的末点表。令 $g(v)=\pi^{-1/2}\exp(-v^2/(4\kappa^2))$。对 $Z_m=B_m,D_m$ 都有
$$
 \boxed{\begin{aligned}
 Z_m&=\frac1m\sum_{j\ge1}g(j/m)\sum_b\nu(b)\,\omega(T^j b)+O(1/m),\\
 |B_m-D_m|&\ll1/m .
 \end{aligned}}\tag{937}
$$
这里的 $O(1/m)$ 是与右侧未知时间平均的差，没有把未知平均消去。

## 1　入口以前的最低一位

固定 $i=0$ 或 1。考察 $m$ 倍权，先按实际 $\tau(x)=t\ge N$ 与入口 $b$ 分类。由 (662)，在样本上 $N\le t\le C m^2$。若 $t\le N+i$，至多两个时刻。由 (667)，每个 $b,t$ 只有常数个可贡献的 $S_t$ 格。每格用 (899) 的卷积或 (927) 证明的峰值上界 $C/(b\sqrt t)$，乘 $m$ 后对 $b$ 求和为 $O(1)$。

若 $t>N+i$，令 $r=t-N-i$。正向从第 $N+i$ 步的状态出发所用的符号，是从 $b$ 逆读的第 $r$ 位。这里要取输入的奇偶性。对可能的格 $s$，由 (667) 有
$$
 s=\frac{t-N}{\kappa}+\frac{\ln b}{a}+O(1)
           \ge \frac r\kappa-O(1),\qquad a=\tfrac12\ln3 .
$$
取 $k=\min(\lfloor r/4\rfloor,\lfloor\sqrt t\rfloor)$。在 (928) 证明中用头部决定的 $W_k$ 代替 $W_t$，逐字误差 $\ll2^{-k/128}/b$，不改变真实末位。对 $W_k$ 用 (935) 取所有头部的绝对和，对误差用无标记格的峰值。因 $t\asymp m^2$，对该 $b,t$ 的 $m$ 倍总贡献绝对值至多
$$
 \frac C b\left(m^{-1}e^{-c(r/m)^2}
               +\eta(r)+m\eta(t)+2^{-k/128}\right).
$$
四项对 $1\le r\le C m^2$ 的总和都为 $O(1)$。最后一项先按 $r/4$ 的几何尾再按 $m^2 2^{-cm}$ 估计。由 (663)，$\sum_{b\in B}1/b<\infty$。故
$$
 \boxed{\displaystyle
 \left|\sum_{\tau(x)\ge N}\frac{W(x/X)}x\,\sigma(T^{N+i}x)\right|
                   \le C/m \qquad (i=0,1).}\tag{938}
$$
在 (923) 只对末点表有二范数估计，不能对无穷多个符号取内积后仍沿用。这里需要 (935) 和符号本身。

## 2　入口之后

对 $\tau(x)<N$ 用 (930) 的一次误差，把每个 $j$ 的入口质量替换成 $g(j/m)\nu$。推送后可以检验任何有界函数，包括上面两个符号。除 $m$ 后误差为 $O(1/m)$。结合 (938) 得 (937) 中 $D_m$ 的式子。对 $B_m$ 起初得到 $\sigma$ 而非 $\omega$。两者之差是 $(\sigma-\sigma\circ T)/2$，沿轨道对不增的 $g(j/m)$ 求和，绝对值至多 $g(1/m)$。乘入口总权并除 $m$ 即得两式。

以上比较只允许删除**已经对全部候选相加之后**的误差。若在每条轨道上把入口前的奇偶位作一次独立随机试验，则既得不到 (934) 的差分项，也无法控制 (938) 的符号格和。
