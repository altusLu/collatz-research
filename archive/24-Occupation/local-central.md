# XXIV　T337　固定总时间和奇步数的逆字下界覆盖每个三进制单位

[总览](README.md) · [局部限制](local-slope.md) · [旧式 (252)](../23-Internal/blocks.md) · [首次入口](local-floor.md)

令 $p_n(a)=2^{-n}\binom na$，$D=|a-n/2|$。对 [T336](local-slope.md) 的限制字，不需预选固定好类。在 $D\le c_1\sqrt n\ln(n+2)$、$c_1>0$ 为充分小的绝对常数时，有对每个 $z$ 一致的估计
$$
 \boxed{\begin{aligned}
 M_n(z,a)&=p_n(a)\left(F(z)+O((1+D)/n)\right),\\
 M_n^1(z,a)&=2^{-n}\binom{n-1}{a-1}
                        \left(F(z)+O((1+D)/n)\right).
 \end{aligned}}\tag{866}
$$
第二行保留逆字最后的 1，即正向起点为奇数。不能把第二行的二项式换成第一行而忽略倍率 $a/n$。

## 1　控制误差的相对大小

设 $\epsilon_j(z,l)=M_j(z,l)-(M_{j-1}(z,l)+M_{j-1}(z,l-1))/2$，$j\ge1$。递推给
$$
 M_n(z,a)=p_n(a)+\sum_{j=1}^n\sum_{l=0}^j
                    \epsilon_j(z,l)p_{n-j}(a-l),\qquad
 F(z)=1+\sum_{j\ge1}\sum_l\epsilon_j(z,l).
$$
对 $j\le n^{1/3}$，用下降阶乘 $(u)_l$ 有
$$
 \frac{p_{n-j}(a-l)}{p_n(a)}
     =2^j\frac{(a)_l(n-a)_{j-l}}{(n)_j}
     =1+O((jD+j^2)/n).
$$
逐因子取对数，误差总和为 $o(1)$，故还原指数的常数一致。乘 (864) 的绝对误差，因 $\sum j^2\eta(j)<\infty$，这些项给出所需的相对误差。对于 $j>n^{1/3}$，仅用 $p_{n-j}\le1$，绝对和 $\ll e^{-c_2\ln^2(n+2)}$。而由中心项及相邻比，$p_n(a)\gg n^{-1/2}\exp(-C D^2/n)$。取 $c_1$ 充分小使尾和除以 $p_n(a)$ 仍比 $n^{-2}$ 小，得首行。次行用 (864) 的第二行和 $p_{n-1}(a-1)/2$。若在窗口边缘，预先把首行允许的 $c_1$ 减半供次行使用。

## 2　同一条字还带实数下降

把最后一位为 1 的逆字写成 $a$ 个几何间隔，$D_a=n$。每个字的几何权为 $2^{-n}$。故
$$
 \boxed{\displaystyle
 3^a\Pr_{\rm 字}\{D_a=n,\ R_n\equiv z\bmod3^a,\ e\in\mathcal L_n\}
    =\pi_a(n)\big(F(z)+O((1+D)/n)\big),\qquad
       \pi_a(n)=2^{-n}\binom{n-1}{a-1}.}\tag{867}
$$
$\mathcal L_n$ 自动有各前缀乘子小于 1、实偏移小于 8。由 (865)，对所有充分大的 $a$、$|n-2a|\le2\sqrt a$ 和**全部** $3\nmid z$，右侧至少 $c_0\pi_a(n)/2$。这证明 (252) 所需下界，且允许任一单位目标、同一对实数上限 $(1,8)$，并给出这族受限字的相对主项。没有声称旧式 (252) 中全部满足宽松实数条件的字也具有同一个 $F$。

这一推导只用最高一位的完整列消项与乘子计数。对下一页实际入口的下界，连 (866) 也不必用，只用 (865) 的总量即可。
