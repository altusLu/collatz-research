# XXIV　T556　一个最近整数有符号和，直接上界式 (221)

[总览](README.md) · [有限字定义](nearest-row.md) · [周期负项](nearest-weight.md) · [平方和](terminal-bound.md) · [极限的分量公式](nearest-limit.md) · [原式](../22-Balance/limits.md)

只用 $3x+1$ 快捷步。给定 $k\ge2$，记 $X=(4/3)^k,\ p_{2k}(0)=4^{-k}\binom{2k}k$。用下面的有理和，或用完全相同的 (1494) 纯截距和，
$$
 \boxed{\begin{aligned}
 J_k&=\frac1{p_{2k}(0)}
  \sum_{\substack{3X/2\le x<5X/2\\a_{2k}(x)=k}}\frac{(-1)^{T^{2k}x}}x,\\
 D_k&=\min\{d_0,(d_0-J_k)_+\},\\
 z+\tfrac12(F_k^*-z)+\tfrac1{100}O_k
       &\le d_0-J_k+C/k
       \le z+\tfrac32(F_k^*-z)+O_k+2C/k .
 \end{aligned}}\tag{1502}
$$
$d_0=\ln(4/3)/2$，$F_k^*$ 如 (1463)，$z=d_0(1-p)$，$O_k$ 为区间内奇末点一侧的归一化倒数和。最后一行左边的三个量都非负。由 (1495) 吸收半个有限时钟尾，(1499) 取 $A=2$，另用 $E_k\ge0$ 即得。对有限个较小的 $k$ 可以调大 $C$。切到 $d_0$ 是因为 $J_k$ 可能很负，而 $F_k^*\le d_0$。

## 1　保留环均值

取 $n\ge5,\ k=\lfloor(n-1)/2\rfloor$，所测输入不超过 $n$ 位奇偶字的预算。令 $\ell_*=272500658$，或只取 1。对任意 $n$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n&\le\frac{\mathcal E_n}n\\
 &\le D_k^2+C\left(\frac1n+\sqrt{\frac{D_k}{n}}\right)
        +\min\left\{\frac{(nD_k+C)^2}{n\ell_*},
                          CnD_k^{21/10}+C/n\right\}.
 \end{aligned}}\tag{1503}
$$
由 (1502) 先得 $F_k^*-z\le2D_k+C/k$，再把它代回 (1495) 的平方根项，用 (1499) 有 $C_k^{(1)}\ge J_k-C/k$，得到
$$
 F_k^*\le D_k+C\big(k^{-1}+\sqrt{D_k/k}\big),
 \qquad z\le D_k+C/k .
$$
$D_k=d_0$ 时两式本就成立。按 (908) 计非周期访问和环上余段，除 $n$ 后主项是 $(F_k^*)^2$，其余至多 $C(1+\sqrt{k(F_k^*-z)})/n$。对环均值项用 (682)、(683)，即得 (1503)。只用第一项环估计时不需要对数间距 (527)。

## 2　尚未闭合的方向

$$
 \boxed{\begin{aligned}
 \limsup_k J_k&\le d_0p,\qquad
 \liminf_n\mathcal E_n(2^n)/n=0
 \quad\Longleftrightarrow\quad \limsup_k J_k\ge d_0 .
 \end{aligned}}\tag{1504}
$$
由 (1502)，一旦有子列达到右端门槛，必有 $z=0$。每个额外环分量质量严格为正，故环均值项此时恒为零，再由 (908) 和 $F_k^*\to0$ 得原式消失。反向用 T110，此时 $J_k=C_k^{(1)}\to d_0$。不能只把 $D_k\to0$ 代入带 $n$ 的最后一项就直接宣布消失。

这个上界中的周期非主正项已有带余量的负项支付。这样的符号正好使**下界**更难。还没有证明 $J_k$ 在无穷多层接近 $d_0$，也没有把见到的有限层负项为零推广给全体整数。
