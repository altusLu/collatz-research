# XXIV　T470　短逆路的最大值迫使整条前缀落在同一条带内

[总览](README.md) · [高度图](height-minima.md) · [完整周期的短路](height-constant.md) · [真实整数误差](height-trace.md)

本页只在完整二进制字表上运算。正向读字，$a_i$ 是前 $i$ 步的奇步数，$S_i=a_i\ln3-i\ln2$。$p=\ln2/\ln3$，记
$$
 \boxed{\begin{aligned}
 \theta&=\frac{\ln(p/(1-p))}{\ln3},\quad
 r=\frac{1+3^\theta}{2^{1+\theta}},\quad
 g_0=-\log_2 r=1-H_2(p),\\
 \mathbb E_{1/2}G&=r^j\mathbb E_p[e^{-\theta S_j}G]
       \quad\text{对任意 $j$ 位函数 $G$}.
 \end{aligned}}\tag{1244}
$$
$H_2$ 是底 2 的二元熵。下标 $p$ 表示在完整字上给每一奇位权 $p$、偶位权 $1-p$。恒等式逐字相除即得。此权下 $S_i$ 的每步增量均值为零。计算中只需 $0.45<\theta<0.51,\ 0<g_0<0.06$，可用对数幂级数或 (328) 的参数检验。特别 $(3/4)^\theta<r$、$2^{1/4}r>1$。

## 1　条带内存活

在 $p$ 权下，对任意宽度 $W\ge0$ 的固定区间 $I$，有绝对 $c,C>0$ 使
$$
 \boxed{\displaystyle
 \Pr_p(S_i\in I,\ 0\le i\le j)\le
 C\exp[-c j/(1+W)^2].}\tag{1245}
$$
给出初等证明。长度 $l$ 的增量和 $X$ 有 $\mathbb E X^2=l\sigma^2$，$\sigma^2>0$，且 $\mathbb E X^4\le C_1 l^2$，由独立、零均值和四次展开即可。取 $l=\lceil 2(1+W)^2/\sigma^2\rceil$，则
$\mathbb E[X^2 1_{\{|X|>W\}}]\ge l\sigma^2/2$，柯西给 $\Pr(|X|>W)\ge\sigma^4/(4C_1)>0$。若两端都在 $I$，不可能有这么大的绝对位移。对全部不重叠的完整块相乘，得 (1245)。

## 2　按末步高度付费

对任意固定 $C_0\ge0$ 定义完整字事件
$$
 \mathcal A_j=\{0\le S_i\le S_j+C_0\quad(0\le i\le j)\}.
$$
对每个固定 $0\le u<\theta$，有
$$
 \boxed{\begin{aligned}
 \mathbb E_{1/2}\!\left[e^{uS_j}1_{\mathcal A_j}\right]
      &\ll r^j\exp(-c j^{1/3}),\\
 \Pr_{1/2}\!\left\{-C_0\le S_i\le C_0+l\ln2\ (i\le j),\
                     S_j\ge l\ln(4/3)-C_0\right\}
      &\ll r^j(3/4)^{\theta l}\exp[-c j/(1+l)^2]\qquad(l\ge0).
 \end{aligned}}\tag{1246}
$$
第一行按 $S_j\ge j^{1/3}$ 与其余情况分开。在 (1244) 中，前一类由 $e^{-(\theta-u)S_j}$ 支付，后一类在宽 $j^{1/3}+C_0$ 内用 (1245)，且余下的指数因子至多为 1。第二行把末高度直接代入 (1244)，再用 (1245)。

这个额外的指数因子来自两端同时受限。只有“末时刻奇步偏多”这一项时，不能要求全程在条带内。下面会分别证明什么时候完整余数上的极大逆路、什么时候实际整数的某个**足够短的前缀**满足这些限制。
