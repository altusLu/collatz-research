# XXIV　T304　截停前每个高区间的总质量和三进制近似

[总览](README.md) · [截停前推送](stopped.md) · [速率](rate-gate.md) · [熵](ternary-entropy.md) · [超额质量](excess.md)

选择 (662)–(665) 的任一组参数。写 $Q_n=V_\mu^n v,\ h_i=1_{B_\mu}Q_i$，$v(x)=1/x$。$h_i$ 在本页指向量。记
$$
 r(Y)=\lfloor (\log_2 Y)/128\rfloor,\quad
 j=\min(n,r(Y)),\quad
 \eta(u)=\exp[-c\ln^2(2+u)] .
$$
常数 $c>0$ 必要时减小。取 $Y\ge2$ 为任意实数。对所有 $n\ge0$ 一致有
$$
 \boxed{\begin{aligned}
 \sum_{Y<y\le2Y}|Q_n(y)-\mathscr H_j(y)/y|
                    &\ll \eta(\ln Y),\\
 \sum_{y\le Y}Q_n(y)
       &=\ln Y+\gamma_{\rm E}+nd_0-\sum_{i<n}\|h_i\|_1
                           +O(\eta(\ln Y)).
 \end{aligned}}\tag{786}
$$
$\gamma_{\rm E}$ 为欧拉常数。第二行的 $nd_0-\sum\|h_i\|_1$ 一致有界，由 (665) 的绝对可和增量尾和 $\sum_{B_\mu}1/b<\infty$ 即得。最后的常数项须在同一层 $n$ 计算。

## 1　短时间真整数的近似

只算 $j$ 步时，每个合法逆字给 $x=(y-R_j)/A_j$，正整数性由 (672) 前面的条件保证。因 $0\le R_j\le3^j$，在 $y>Y$ 用 $A_j/y$ 代替 $1/x$ 的相对误差为 $O(3^j/Y)$。$\mathscr H_j$ 均值 1，周期 $3^j$，所以 $\sum_{Y<y\le2Y}\mathscr H_j(y)/y\ll1$。

若途中在第 $i<j$ 步先到了 $b\in B_\mu$，则 $b\le2^{j+1}Y$，每个 $b$ 至多有 $2^i$ 个源，源又满足 $x+1\ge (2/3)^jY$。由 (663) 提前截停的倒数和至多
$$
 C(j+1)Y^{-g} 2^{(2+\log_2(3/2))j}\ll Y^{-c_0}.
$$
取任一允许的 $g$ 都有 $c_0>0$。这给 $Q_j$ 的结论，未取满 $j$ 步的情形不在此处重复计数。

## 2　长时间不能在这里直接乘区间长度

若 $n>r=r(Y)$，要估计 $\sum_{Y<y\le2Y}|Q_n(y)-Q_r(y)|$。(623) 的全体二范数直接乘 $\sqrt Y$ 不够。用 (622)，按源档 $I_m=(2^{m-1},2^m]$ 分组，逐项估计 $i\ge r$ 的 $V_\mu^i\kappa_m$。非空时由 (662) 有 $i\le m/\mu$，故 $m\ge\mu r$。若 $m\le2\log_2 Y+6$，充分大的 $Y$ 给 $i\ge\lfloor\sqrt m\rfloor$。若 $m>2\log_2 Y+6$，源到本区间所需 $i\ge m-2-\log_2Y$ 也足够。

现在 [式 (624) 证明中第 3 节](stopped.md) 对 $i\ge\lfloor\sqrt m\rfloor$ 给的是**全空间一次范数** $\ll\eta(m)$，只需把 $B$ 换成 $B_\mu$，用 (663) 计算提前截停。故这批总误差 $\ll\sum_{m\ge\mu r}(1+m)\eta(m)\ll\eta(\ln Y)$。$V_\mu^i U v_{B_\mu}$ 则要求 $m+1\ge\mu r$，由幂次倒数尾求和即可。有限小尺度由 (623) 的二范数界调整常数。证得 (786) 首行。

## 3　固定 $n$ 认出常数，再一致估计尾部

在 $I\subset(Y,2Y]$，完整周期与至多两段余数给
$$
 \left|\sum_{y\in I}\mathscr H_j(y)-|I|\right|\le C3^j .
$$
由分部求和及 (786) 首行，$\sum_{Y<y\le 2Y}Q_n(y)=\ln2+O(\eta(\ln Y))$，误差对所有更高的倍增段求和后仍同形。

固定 $n$ 令 $Z\to\infty$。按起点的 $2^n$ 个低位字分别统计 $T^n x\le Z$。对奇输入数 $a$ 的一类，源上界从 $Z$ 变成 $(Z-R_n)2^n3^{-a}$，该类倒数和的变化趋于 $2^{-n}\ln(2^n3^{-a})$。总变化趋于 $n(\ln2-\ln3/2)=nd_0$。故 $\sum_{y\le Z}P_n(y)=\ln Z+\gamma_{\rm E}+nd_0+o_n(1)$。从 (664) 减去 $i<n$ 的完整可和源，得 $Q_n$ 的常数。最后取 $Z=2^kY$，让 $k\to\infty$，用上面的倍增段统一误差倒推到 $Y$。这里没有把固定 $n$ 的 $o_n(1)$ 当作一致误差。
