# XXIV　T269　一个比原时钟短得多的逆像层就能上界原平方和

[总览](README.md) · [下降速率的极限](barrier.md) · [两参数误差](barrier-error.md) · [直接筛选](filtered.md) · [回访项](deficit-square.md)

用 $\nu=w_{1/128}$，$s_j=\sum_{H(b)>j+1}\nu(b)$，$z=d_0(1-p)$。对 $R\ge128$ 置
$$
 Z(R)=d_0-u_R(1),\qquad
 Z_R(m)=\left(d_0-
   \sum_{\substack{H(x)=m\\T^{m-j}x\ge 2^{j/R}\ (1\le j\le m)}}\frac1x
              \right)_+ .
$$
第二个量只读一层逆像。$R$ 取整数时可以通过整数幂筛选，$d_0$ 可用有理区间夹逼。$Z_R(m)$ 在有限层未必单调。

## 1　被延迟的权重

有绝对常数 $c,C>0$ 使
$$
 \boxed{\begin{aligned}
 Z(R)&=\nu\{b:\psi_R(b)\ne1\}\downarrow z,\\
 Z(R)&\le s_{\lfloor R\rfloor-1},\qquad
 s_j\le Z(R)+C2^{-0.046(j+1)/R}\quad(j\ge0),\\
 |Z_R(m)-Z(R)|&\le C R^3 e^{-c\ln^2(2+m/R)} .
 \end{aligned}}\tag{695}
$$
首末两项用 (691)–(693) 和正部的一次 Lipschitz 性。若 $H(b)\le R$，到 1 以前均为至少 2 的整数，故反向每个位置都达到 $2^{j/R}$，即 $\psi_R(b)=1$。反过来若 $\psi_R(b)=1$，则 $H(b)=\tau_R(b)\le R\log_2 b$。因而这部分在 $j+1$ 步以后仍未到的起点必大于 $2^{(j+1)/R}$，由 (691) 的倒数尾即得中间两式。上界不需要预知哪一条轨道最终到达。

## 2　只付一次 $O(R)$ 的时间成本

由 (695) 得 $\sum_{j=1}^n s_j^2\le n Z(R)^2+C R$，因为几何尾及其平方都可和。结合 (681)–(683) 对速率截停权的同一证明，对任意 $n\ge1,\ R\ge128$ 有
$$
 \boxed{\displaystyle
 \mathcal E_n \le n Z(R)^2+C(1+R)+
 \min\left\{\frac{(n Z(R)+C)^2}{102225496},
                  C n^2 Z(R)^{21/10}\right\}.}\tag{696}
$$
(683) 的常数项已放入 $C(1+R)$。式 (681) 对新截停权成立，因为 (662)、(663) 给 (623)–(629) 的全部条件，所需 $w(C)=d_0d(C)$ 不变。若没有额外环，整个最小值项可删除。也可用更小的 $z$ 替代最小值项内的 $Z(R)$，但 $z$ 仍未知。

## 3　一个完全有限的层选择

令
$$
 t=\max(7,\lceil(\log_2(n+2))^{2/3}\rceil),\qquad
 R=2^t,\quad m=R^2,\quad e_n=Z_R(m).
$$
则 $m=n^{o(1)}$，且 $R^3e^{-c\ln^2(2+m/R)}\ll_A n^{-A}$ 对每个固定 $A$ 成立。因此
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
  &\le \frac{\mathcal E_n}n
   \le e_n^2+\frac{C(1+R)}n+
        \min\left\{\frac{(n e_n+C)^2}{102225496\,n},
                           C n e_n^{21/10}\right\},\\
 e_n&\longrightarrow z,\qquad
 [\text{式 (221) 消失}]\iff \liminf_n e_n=0 .
 \end{aligned}}\tag{697}
$$
由 (695)、(696) 替换时，$n^2$ 乘超多项式误差仍可吸收。与直接读取长为 $n$ 的逆层相比，所用的有限时钟小很多。逐个枚举该层仍可花费 $2^m$ 量级，不能据此声称运算量小于 $n$。

同样的界也可把 $e_n$ 换为 $(d_0-F_R(R))_+$，见 (687)。这时把 $Z(R)$ 换成 $s_{R-1}$，在 $s_j^2$ 的和中把头 $R$ 项直接上界，其余用单调性。这个版本只用第 $2R$ 层，需检查实际截停条件。式 (697) 第一个版本只比较倒数第 $j$ 个真实前驱与一条已知高度线。

**未消掉的项。** 若沿一列 $e_n\to0$，则 $z=0$，每个额外环的正入口权排除了存在额外环的可能，回到没有最小值项的上界即可。不能只把 $e_n=o(1)$ 代入 $n e_n^{21/10}$。目前已证的是有限逆层对 $Z(R)$ 的逼近足够快，尚未证明 $Z(R)$ 本身趋零。
