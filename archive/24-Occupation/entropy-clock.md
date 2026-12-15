# XXIV　T313　用一列单调的相对对数直接上界式 (221)

[总览](README.md) · [常数公式](entropy-constant.md) · [未达尾](deficit-square.md) · [有限前缀检验](prefix-entropy.md)

沿用 (798) 的 $\nu,m$，$s_i=\nu\{H>i+1\}$，$H$ 表示首次到 1。定义
$$
 V_j=\sum_{b:\nu(b)>0}\nu(b)\ln\frac{d_0}{m(T^j b)},\qquad
 c_*=-\ln\big(1-\min\{m(5),m(16)\}/d_0\big)>0 .
$$
这里 $V_j$ 是标量。$5,16$ 的两个到达集不交，二者都是模 3 单位且都通往 1。严格正性用 (460)。由 (802) 有
$$
 \boxed{\begin{aligned}
 V_j&=d_0\mathbf H+\sum_b\nu(b)\ln\frac{w_{C(b)}}{m(T^j b)}
                              \downarrow d_0\mathbf H,\\
 V_j-V_{j+1}
   &=\sum_b\nu(b)\ln\frac{m(T^{j+1}b)}{m(T^jb)}\ge0,\\
 c_*\,s_{j+2}&\le V_j\le C\,s_{j+2}\ln(e d_0/s_{j+2})+C z .
 \end{aligned}}\tag{805}
$$
零权项省略，零乘对数按极限取值。下界用 $H(b)>j+3$。此时 $y=T^j b$ 的到达集至少与 5、16 的一个到达集不交。事实上 $H(8)=3$，恰有两个直接前驱 5 和 16，二者首次到达 1 均需 4 步。$H(y)>3$ 时 $y$ 不在两支会合后的公共尾上。若 $y$ 属于另一分量则两支均不能通往它。因此 $m(y)\le d_0-\min(m(5),m(16))$。注意 4 和 8 自己不能使用这一界。

上界中，$H(b)\le j+3$ 则 $T^j b$ 在 $1,2,4,8$ 之内，这四点的 $m$ 都是 $d_0p$，故这部分至多 $d_0p\ln(1/p)\le z$。对余下的用 $m(T^jb)\ge\nu(b)$。任意总权为 $s$ 的入口子集，其 $\sum\nu\ln(d_0/\nu)\ll s\ln(e d_0/s)$。当 $s>0$ 时在 $R=(e d_0/s)^{24}$ 分段，小于 $R$ 的至多 $R$ 个原子用熵的凹性。大于 $R$ 的按 (663)、(665) 所得 $O(R^{-0.046}\ln(2R))$ 即可。

## 1　保留有限层的原上界

由 (681)–(683) 有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+c_*^{-2}\sum_{j=0}^{n-1} V_j^2\\
 &\quad+\min\left\{\frac{(n V_n/c_*+C)^2}{102225496},
                            Cn^2 V_n^{21/10}\right\},\\
 \mathcal E_n &\le C(1+j)+nc_*^{-2} V_j^2+
       \min\left\{\frac{(n V_j/c_*+C)^2}{102225496},
                           Cn^2 V_j^{21/10}\right\}
                   \quad(j\ge0).
 \end{aligned}}\tag{806}
$$
先单列 $s_1$，用 (805)；环项只需 $z\le s_{j+2}\le V_j/c_*$。第二行估计用 $V$ 单调。数值常数 $c_*$ 未有效计算。

## 2　不计算未截断的 $m$ 也能给上界

对 $\nu(b)>0$，$T^j b$ 的每个非周期到达只计一次，(798) 给
$$
 \boxed{\displaystyle
 m(T^j b)\ge
 \sum_{\substack{u\in B,\ u\le R\\
                T^i u=T^j b\ \text{对某个 }0\le i\le 2j}}\nu(u) .
 }\tag{807}
$$
若目标在环上，仍有同一不等式。对 $b\le R$ 右边包含自己，且可用它替换 (805) 分母得到上界。遗漏的 $b>R$ 整体只需 $O(R^{-0.046}\ln(2R))$。固定 $R$ 下 $\nu$ 仍用 (665) 的极限定义；下文将把对数比较本身改成完全等权的有限轨道计数。这里的窗口包含异时合流，不要求两条轨道在同一时刻到达。
