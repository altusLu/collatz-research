# XXIV　T546　几个不重叠区间的有符号累计，过冲快于任意负幂

[总览](README.md) · [移动区间](terminal-strip.md) · [有理展开](center-tail.md) · [消项误差](center-cancel.md) · [代回原量](center-short.md)

设正整数 $M,r$ 满足 $1,\ldots,r$ 均整除 $M$，$r\le(\ln M)/128$，以下取 $M$ 充分大。选定 $1\le\theta\le4/3$，可随 $M$ 改变，同一次累计中的各个区间共用它。令
$$
 \boxed{\begin{aligned}
 Y_m(\theta)
 &=\frac1{2p_{2m}(0)}
       \sum_{x\in I_{m-4,\theta}}\frac{1_{\{a_{4m-16}(x)=2m-8\}}}{x},
 \qquad
 A=\sum_{i=1}^r(-1)^{i-1}\binom ri Y_{M/i}(\theta),\\
 F&=\sum_{b\in B}\nu(b)
           \big(1-e^{-H(b)^2/(4\kappa^2 M)}\big)^r,\\
 |d_0-A-F|&\ll M^{-1/10}(F-z)+M^{-r/4}+e^{-c\ln^2 M}.
 \end{aligned}}\tag{1472}
$$
$Y_m$ 有意把分母改为 $p_{2m}(0)$，没有直接沿用 (1463)。时差 8 保证下面所有被减去的格点都能用有理乘积统一展开。

## 1　硬端点下的卷积

沿用 (1465) 的 $e,l,h,s$ 和 $J=J_{e,l}(b)$。设 $\epsilon_{j,b}(u;J)$ 为 (1460) 绝对值内部的差，$j=0$ 时取 $1_{\{0\in J,\ u=0\}}/b$。固定 $b,e,l$ 后，$J$ 完全不随 $m$ 变化。用 (912) 的 $K_m$，得
$$
 \boxed{\begin{aligned}
 2Y_m&=\sum_{b:\,h<\infty}\sum_{e,l}\sum_{j,u}
 \epsilon_{j,b}(u;J)\,K_m(h+j+8-2l-e,s+u+e),\\
 \sum_{j,u}\epsilon_{j,b}(u;J)&=\Lambda_b(J),\qquad
 \sum_{e,l,j,u}\epsilon_{j,b}(u;J)=2\nu(b).
 \end{aligned}}\tag{1473}
$$
第一行按 (1465) 将 $\tau=2m-h-8+2l+e$ 的核逐层拆开。$8-2l-e\ge e$，故核的两个参数同奇偶，且第一个至少是第二个的绝对值。后两项由 (1460)–(1461)、(1465) 得到，区间端点不需要平滑。

## 2　哪些估计可以逐项沿用

对 (1473) 使用 (915) 的证明。非单位先在原和上处理，$\ln b\le M^{1/32}$ 且实际有贡献时 $\tau\gg M/i$，全偶前驱的和指数小。对其余项，$\ln b>M^{1/32}$ 或 $j>M^{1/32}$ 的尾仍用 $K_m\ll\sqrt m$、(663) 和 (1460) 处理，乘 $2^r$ 后仍为 $O(e^{-c\ln^2 M})$。小尾以外，两个核参数分别为
$h+O(1+M^{1/32}),\ h/\kappa+O(1+M^{1/32})$。当 $h\le M^{1/4}$、$M^{1/4}<h\le\sqrt M$ 时分别用 (916) 后的两个半径 $M^{-2/3}$ 和 $2r/h^2$。当 $h>\sqrt M$，核的时间或高度若越界，拟填的指数项也指数小，否则同 (915) 第 3 节估计。所有单位有 $\sum_{j,u}|\epsilon_{j,b}(u;J)|\ll1/b\ll\nu(b)$，故均匀平移没有改变相对误差。最后按 (1473) 恢复两份质量，再除以 2，得到 (1472)。

## 3　代回式 (221)

取 $M,r$ 如 (918) 的 $M,k$，$D=(d_0-A)_+$。则 $M=n^{o(1)}$，每个起点只需计数一次，且
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
  &\le (1+CM^{-1/10})D^2+
        \frac{C(1+\sqrt M\ln M)}n+
       \min\!\left\{\frac{(nD+C)^2}{\ell_* n},\,CnD^{21/10}\right\},\\
 \lim_{n\to\infty} A&=d_0p,\qquad
 (A-d_0p)_+\ll_J n^{-J}\quad(J>0).
 \end{aligned}}\tag{1474}
$$
(917) 的证明只使用 (915) 的形式及同一个 $F$，可以直接代入 (1472)。有限质量和逐点收敛给极限，两种纯误差已经快过任意 $n$ 的负幂。相邻参数 $M/i$ 至少相隔 $M/r^2$，所以参与的区间确实不重叠。

还可以对每个 $M$ 取使 $A$ 最大的 $\theta$。各起点的进出只发生在有限个有理端点，且误差一致。若给每个 $i$ 各选一个最大化 $Y_{M/i}$ 的位置，则 (1473) 的系数会随 $i$ 变化，(916) 不再直接适用。过冲的上界也没有给出 $A$ 从下方接近 $d_0$ 的估计。
