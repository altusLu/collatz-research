# XXIV　T522　一个奇步数的多项式范围峰值，兼顾逃逸与全部回访

[总览](README.md) · [固定奇步数](middle-column.md) · [一致支配](middle-energy.md) · [短环最小点](intercept-delay.md) · [越界区间](column-strip.md) · [式 (221)](../22-Balance/limits.md)

这是一个**不用另列周期、截距名单或首达时刻**的上界。取 $n\ge3,\ N=2n^2,\ X=(4/3)^{n^2}$。选整数 $D\ge2n$，要求凡是长不超过 $n$ 的非主环，其最小点不超过 $D$。下文给出事先可选的 $D$，不用先找实际的环。

令 $q=\lfloor\sqrt n\rfloor$，$K_n$ 如 (1394)，定义一个非负有理数
$$
 \boxed{\displaystyle
 \Theta_n(D)=\max_{3\le y\le D}\min(1,y/q)\,
 n\!\!\sum_{\substack{T^{2n^2}x=y\\ a_{2n^2}(x)=n^2}}\frac1x .}\tag{1400}
$$
若 $D<3^{n^2}$，所用 $x\le X y<2^N$ 全是首个正代表。也可枚举 $n^2$ 个奇输入的位置，计算 $C$ 如 (1379)，以 $3^{n^2}\mid 2^N y-C$ 为条件，按 $x=(2^N y-C)/3^{n^2}$ 计倒数。完整窗口下没有末段独立分配的步骤。

## 1　回访只查一段低目标

有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
       \ll n^{-0.06603}+\Theta_n(D)^{0.132}+\Theta_n(D)^2 .}\tag{1401}
$$
令 $\Theta=\Theta_n(D)$。下文在 $N_n'=\sum_{j=0}^n U^j\nu'$ 上估计。由 (1355)，给它平方后多付常数和 $O(1/n)$ 即可。只需按 $y$ 在本段是否有长不超过 $n$ 的回返分开，不需把未来会入环的整条树移走。

* 对不在这样的环上的 $y$，$N_n'(y)=S_n(y)$。对任一 $x\in B'$、$3\nmid x$，若 $x\le n$ 且在前 $n$ 步越过 $n$，第一次高点 $y$ 必在 $W(n)$，有 $1/x\ll\nu'(x)\le S_n(y)\ll K_n(y)\le\Theta$。若 $x>n$ 则 $1/x<1/n$。故这些高处源的总权为 $O((n^{-1}+\Theta)^{0.066})$。其余源只贡献 $O(n^{1-0.06603})$ 个互异位置，见 (1283)、(1355)。如 (1378)，$\|S_n\|_2^2/n\ll n^{-0.06603}+\Theta^{0.132}$。
* 对整个环都在 $[3,q]$ 中的目标，由 (1396)，$\sum N_n'(y)^2/n\ll \Theta^2(q^2/n)\sum_{y\ge3}y^{-2}\ll\Theta^2$。这就是在最大值中压低固定小目标的原因。
* 对其余长至多 $n$ 的非主环 $O$，一定有 $z\in O\cap(q,D]$。若最小点已经大于 $q$，取最小点。否则从最小点沿环第一次越过 $q$，落点不超过 $(3q+1)/2\le D$。任取 $y\in O$，从 $y$ 到 $z$ 有一个固定的步数 $0\le d<\ell_O$。把 $0,\ldots,n$ 中每次对 $y$ 的访问向后平移 $d$，得到 $0,\ldots,2n$ 中互不混淆的访问。故
$N_n'(y)\le N_{2n}'(z)\ll K_n(z)\le\Theta$，这里 (1396) 用 $A=2$。与 $\sum_y N_n'(y)\le(n+1)d_0$ 相乘，代价除以 $n$ 至多 $O(\Theta)$。由于 $\Theta\le\Theta^{0.132}+\Theta^2$，得到 (1401)。

这个平移只比较一个环上的两个点。多个点都移到同一个 $z$ 时，没有宣称各自的访问仍然互斥，求和用的是原表的一次总量。

## 2　预先选定的范围

沿用 (1385) 的 $k_\ell,N_0(n)$。可取
$$
 \boxed{\begin{aligned}
 D&=N_0(n)\ll n^{11} &&\text{所有 }n,\\
 D&=(2n+1)n &&n=\lfloor v/2\rfloor,\quad
              (u,v)=1,\quad |u/v-\log_2 3|<1/v^2,\\
 \liminf_n\mathcal E_n(2^n)/n=0
 &\quad\Longleftrightarrow\quad\liminf_n\Theta_n(D)=0
   \quad\Longleftrightarrow\quad\Theta_n(D)\to0 .
 \end{aligned}}\tag{1402}
$$
末行中 $\Theta$ 可按第一行取全列，也可按第二行只取指定的无穷子列。若 $\ell_O=\ell$，则 $\ell/(3m_O)\ge\Delta_O>(\ln2)/k_\ell$，故 $m_O<\ell k_\ell/(3\ln2)$。这证明第一行。沿 (615) 有 $\Delta_O\ge(\ln2)/(2v)$，故 $m_O\le2v\ell/(3\ln2)<v\ell\le(2n+1)n$。子列不使用 (434) 的有效指数。

下极限为零的充分性由 (1401)。必要性由 T110 和 (1397)。若全体到 1，$L_n^+$ 对 $y\ge3$ 恒为零，$K_n\le2D_n^+$ 对高点一致趋零。固定有限批低点的值一致有界，再乘 $y/q$ 后趋零。还可直接看两类妨碍。固定逃逸入口的首次越界使 $\Theta$ 有固定正下界。若有固定非主环，则其最小点的 $N_n'$ 至少线性增加，(1396) 迫使 $\Theta\gg_O\sqrt n$。目前未证明 (1400) 的峰值能沿无穷子列压到零。二次范围指的是**末点**数目，并非枚举逆字的总复杂度。
