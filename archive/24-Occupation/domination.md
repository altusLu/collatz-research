# XXIV　T175　用各末点自己的极限权重支配全部首达层

[总览](README.md) · [统一前驱下界](../23-Internal/bridge.md) · [单点极限](../22-Balance/limits.md) · [两支乘积](mergers.md)

对任意正整数 $y$，令 $H_y(x)=\inf\{j\ge0:T^j x=y\}$，未命中取无穷。记
$$
 B_y=\{x:H_y(x)<\infty\},\qquad
 f_n(y)=\sum_{H_y(x)=n}\frac1x,\qquad
 m(y)=\lim_{n\to\infty} f_n(y).
$$
这里 $B_y$ 可以是一个非周期点的全部前驱，或一个周期点的整个吸引域。在本页 $m$ 不是位数。对全体 $y$ 同时有
$$
 \boxed{\begin{aligned}
 m(y)&=d_0\,d(B_y),\\
 m(y)&\ge c/y &&(3\nmid y),\\
 f_n(y)&\le C m(y) &&(3\nmid y,\ n\ge0),\\
 f_n(y)&=P_n(y)=2^{-n}/y,\quad m(y)=0 &&(3\mid y).
 \end{aligned}}\tag{460}
$$
$c,C>0$ 为绝对常数。若 $y$ 非周期，$P_n=f_n$。若 $y$ 在长度 $\ell$ 的环上，$P_n(y)=\sum_{0\le j\le n/\ell} f_{n-j\ell}(y)$。所以
$$
 \boxed{\displaystyle
 P_n(y)\le C(1+n/\ell_y)m(y)\quad(3\nmid y),}\tag{461}
$$
非周期时 $\ell_y=\infty$。这比对每个非周期末点分别给一个绝对常数更适合控制无穷乘积和。

## 1　密度解释

$1_{B_y}$ 在一步前移后至多在 $y$ 处改变。由 [T79](../21-Clock/renewal.md) 的证明有自然密度。具体地，$y$ 固定时，替换 $1_{B_y}(x)$ 为 $1_{B_y}(T^j x)$ 只漏至多 $2^j$ 个源。对 (167) 两边用 $j\le1+\lfloor u/4\rfloor$，均值误差指数小，故 (170)–(172) 的推导相同。也可用 [式 (335)](phase.md) 的近似不变函数论证。

若 $y$ 在周期上，(219) 之前的推导给 $m(y)=d_0 q_{C(y)}$。若 $y$ 非周期，由 [式 (212)](../22-Balance/transport.md) 先截断再放大，有
$$
 m(y)=\frac1y+\sum_x\kappa(x)1_{B_y}(x).
$$
单点初始项不能丢掉。把右边有符号和按 $x\le R$ 截断并用 $\kappa=Uv-v$ 换元。$1_{B_y}(Tx)-1_{B_y}(x)=-1_{\{x=y\}}$，所以大 $R$ 时正好扣去 $1/y$，留下
$$
 \sum_x (1_{\{Tx\le R\}}-1_{\{x\le R\}})1_{B_y}(x)/x.
$$
又 $1_{B_y}(2x)=1_{B_y}(x)$ 除至多一处例外，偶、奇两类各有总密度的一半。和 [式 (362)](loss-limit.md) 相同的两个边界区间给极限 $d_0d(B_y)$。

对奇数且 $3\nmid y$，[T110 证明第 1 节](../23-Internal/bridge.md) 的单档计数取目标 $a=y$，得 $d(B_y)\gg1/y$，常数与目标无关。对任意模 3 单位 $y$，可取 $1\le e\le6$ 使 $2^e y\equiv4\bmod9$，因 2 的幂遍历这些单位。于是 $z=(2^e y-1)/3$ 为正奇单位，$z\le 64y/3$，$T^e z=y$。$B_z\subseteq B_y$ 给同样的绝对下界。若 $3\mid y$，只有偶原像，反向不断乘 2，无回返，故有最后一行。

## 2　同一首达层内的单位源

若 $x$ 非周期且 $H_y(x)=n$，$B_x\subseteq B_y$。同层内不同的非周期 $x$ 的前驱集两两不交。否则某轨道先后经过这两个点。若较早者到较晚者用时 $0<t\le n$，后者到 $y$ 的首达时间至多 $n-t<n$。若 $t>n$，则较晚者在 $y$ 的正向轨道上且还能回到 $y$，必为周期点。两者都矛盾。

该层为有限集。由密度相加，所有非周期源的 $m(x)$ 之和至多 $m(y)$。另有至多一个周期源，它只可能在 $y$ 所在的环上，$m(x)=m(y)$。因此
$$
 \sum_{\substack{H_y(x)=n\\3\nmid x}}\frac1x\le (2/c)m(y).
$$
不需要对无穷多个前驱集主张密度可数可加。

## 3　被 3 整除的源不能按上式计费

固定 $3\nmid y$。令 $a_n,b_n$ 为首达层的单位源、非单位源倒数和。$b_0=0$。非单位偶源走一步仍被 3 整除，倒数至多贡献 $b_{n-1}/2$。非单位奇源则一步成为单位，奇分支单射，且 $Tx/x\le2$。故
$$
 b_n\le b_{n-1}/2+2a_{n-1},\qquad
 f_n(y)=a_n+b_n\le5\sup_j a_j .
$$
这就证得 (460)，例如可取 $C=10/c$。对非单位源直接用 $1/x\ll m(x)$ 是错误的。

**一个应用。** 只对全部非周期点 $\mathcal N$ 求和，若 $\sum_{\mathcal N}m(y)^2<\infty$，则由 (460) 支配收敛有 $\mathcal E_n^{\rm off}\to\sum_{\mathcal N}m(y)^2$。若该级数无穷，任意有限截断取极限已迫使 $\mathcal E_n^{\rm off}\to+\infty$。这两种情形均未据此确定增长是否低于线性。下一步无需假定这个平方级数有限，只用分叉点处两个**不同**前驱的乘积。
