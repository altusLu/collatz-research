# XXIV　T330　临界行的一阶矩、总量和边界质量

[总览](README.md) · [实际递推](critical-errors.md) · [每个单位目标](critical-row.md) · [按入口分解](critical-source.md)

对 (842) 半轴上任一固定 $L$ 的行，定义
$$
 \begin{aligned}
 J_n&=\sum_{t\ge0}(t+1)M^L_n(t),\qquad
 c_L=\lim_{n\to\infty}J_n,\\
 p_n(k)&=2^{-n}\binom n{(n+k)/2},
 \end{aligned}
$$
无意义的二项系数为零。$c_L$ 还依赖行的种类和目标。本页所有渐近均先对固定 $L$。入口和斜率、倒数的 $L=0$ 版本对目标一致。

## 1　比总质量更快收敛的量

$\mathsf P$ 在半轴外杀死离开者，而 $t+1$ 在 $-1$ 处取零，故 $\sum(t+1)(\mathsf P f)(t)=\sum(t+1)f(t)$。由 (842)，
$$
 \boxed{\begin{aligned}
 c_L&=(L+1)m_0+\sum_{j\ge0}\sum_{t\ge0}(t+1)r_j^L(t)\ \ge0,\\
 |J_n-c_L|&\ll m_0(1+L)\eta(n).
 \end{aligned}}\tag{846}
$$
主环行第二式在 $n\ge4L$ 对一切 $L$ 一致。入口行对任意 $n,L$ 一致。其余按 (842) 的范围。理由是第 $j$ 项绝对值至多 $(L+j+2)\|r_j^L\|_1$，尾和仍具该速率。计算 $J_n$ 时只用有限层和整数，避免用 $\sqrt n$ 外推缓慢的质量。

## 2　反射与两个不同的幂次

若从 $u\ge0$ 出发，反射到首次经过 $-1$ 为止的部分给出
$$
 (\mathsf P^m\delta_u)(t)=p_m(t-u)-p_m(t+u+2).
$$
于是生存总量为 $\sum_{k=-u}^{u+1}p_m(k)$，边界点质量为 $p_m(u)-p_m(u+2)$。对 $m\ge1$，
$$
 \boxed{\begin{aligned}
 \sum_t(\mathsf P^m\delta_u)(t)
   &=(u+1)\sqrt{2/(\pi m)}+O((u+1)^3 m^{-3/2}),\\
 (\mathsf P^m\delta_u)(0)
   &=1_{\{u\equiv m\bmod2\}}
        \left[2(u+1)\sqrt{2/\pi}\,m^{-3/2}
                  +O((u+1)^3m^{-5/2})\right].
 \end{aligned}}\tag{847}
$$
确实，同奇偶格有 $p_m(k)=\sqrt{2/(\pi m)}+O((1+k^2)m^{-3/2})$。中心项用 (743) 所用的阶乘估计，或用瓦利斯乘积的上下界。其余项对 $|k|\le\sqrt m$ 用相邻比相乘，外面用峰值。首行有 $u+1$ 个同奇偶格。次行用 $p_m(u)-p_m(u+2)=2(u+1)p_m(u)/(m+u+2)$。

迭代 (842) 后
$$
 M_n^L=m_0\mathsf P^n\delta_L+
                 \sum_{j<n}\mathsf P^{n-1-j}r_j^L .
$$
对 $j<n/2$ 用 (847)，把时间 $n-1-j$ 换成 $n$，相对误差 $O((j+1)/n)$ 只作用于主系数。边界指示总为 $1_{\{n\equiv L\bmod2\}}$，由 (842) 的支撑式。其余 $j$ 的绝对和由 $\eta(n)$ 控制。于是
$$
 \boxed{\begin{aligned}
 \sum_t M_n^L(t)&=c_L\sqrt{2/(\pi n)}+O_L(m_0 n^{-3/2}),\\
 M_n^L(0)&=1_{\{n\equiv L\bmod2\}}
      \big[2 c_L\sqrt{2/\pi}\,n^{-3/2}+O_L(m_0 n^{-5/2})\big].
 \end{aligned}}\tag{848}
$$
在入口行，两处 $O_L$ 的常数至多 $C(L+1)^3$，因为 (842) 对全部 $n$ 一致。更一般地，任一固定高度 $t$ 有 $M_n^L(t)\ll_{L,t} m_0(n+1)^{-3/2}$，直接用反射公式把差写成至多 $t+1$ 个相邻差即可。

公式中出现的公平步概率只负责求解一个线性算子的幂。首项常数已经含有**全部早层的算术误差**。例如非单位目标的斜率行 $c_0=0$，不可擅自代入 1。
