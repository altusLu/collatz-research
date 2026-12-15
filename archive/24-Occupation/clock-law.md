# XXIV　T210　原长前缀下的两只临界时钟仍然相关

[本轮总览](README.md) · [联合检验](prefix-limit.md) · [有限迟到](../21-Clock/renewal.md) · [单尺度极限](one-scale.md) · [同前缀碰撞](prefix-window.md)

取 [T205](prefix-labels.md) 的 $N,k,c,x,x'$，假定 $k/N\to\theta<1$。$H$ 为首次到 1 的时间，允许无穷。记 $\lambda=\log_2 3,\ \alpha=1-\lambda/2,\ \beta=1/\alpha$。引入
$$
 \begin{aligned}
 t_N(z)&=\left\lfloor \beta N+(\beta\lambda/2)\sqrt{\beta N}\,z\right\rfloor ,
 \qquad p=d(C_1),\quad q=1-p,\\
 r_N&=k/(\beta N)\to r=\alpha\theta,\qquad
 Z_c=\frac{2A_k(c)-k}{\sqrt{\beta N}},\\
 F_c(z)&=\Pr(H(x)\le t_N(z)\mid c).
 \end{aligned}
$$
$\Phi$ 为标准正态分布函数，$\Phi_2(z,z';r)$ 为相关系数 $r$ 的标准二元正态下方矩形概率。则
$$
 \boxed{\begin{aligned}
 \mathbb E_c\sup_{z\in\mathbb R}
 \left|F_c(z)-p\Phi\left(\frac{z-Z_c}{\sqrt{1-r_N}}\right)\right|&\to0,\\
 \Pr(H(x)\le t_N(z),\ H(x')\le t_N(z'))&\to p^2\Phi_2(z,z';r).
 \end{aligned}}\tag{540}
$$
第二行适用于每个固定的 $z,z'$。这是一条带缺失质量的分布律，相关系数指条件在两端最终到 1 后的高斯极限。它不表示任一有限样本的无穷时钟有二阶矩。

## 1　先取普通整数区间

令 $X_u$ 均匀于 $[1,2^u]$ 的正整数。对 $u\to\infty$，用同一 $t_u$ 有
$$
 \sup_z|\Pr(H(X_u)\le t_u(z))-p\Phi(z)|\to0 .\tag{541}
$$
由 [式 (173)](../21-Clock/renewal.md)，固定大的低截点 $L$，辅助和 $S_j=j-\lambda B_j$ 仅在此处用独立公平位计数 $B_j$。在 $\tau=\min\{j:S_j\ge u-L\}$ 时，原时钟律可由 $\tau+H(X_{u-S_\tau})$ 逼近，误差 $O_A(L^{-A})$。令 $m=t_u(z)$。则 $\{\tau\le m\}=\{\max_{j\le m} S_j\ge u-L\}$。反读最后的增量，
$$
 \Pr(\max_{j\le m} S_j-S_m>w)
 \le\sum_{j\ge1}\Pr(-S_j>w)\ll e^{-c w},
$$
因为小的正 $a$ 有 $\mathbb E e^{-a S_1}<1$。末项 $S_m$ 的中心和标准差分别为 $\alpha m$、$(\lambda/2)\sqrt m$，故 $\Pr(\tau\le m)\to\Phi(z)$，由二项分布的正态极限，亦可将 [T117 第 3 节](window.md) 的格点估计求和。

在终端高度 $[L-1,L]$ 上，有限时钟的总比例一致是 $p+o_{L\to\infty}(1)$。对固定 $L$，其中所有有限时钟有共同的有限上限 $D_L$，无需知道该数值。因而只须分别用 $\tau\le m$ 和 $\tau\le m-D_L$ 夹住。先 $u\to\infty$ 再 $L\to\infty$，得点态收敛。由总有限质量趋于 $p$、单调性和连续性，用有限网格和两尾得到 (541)。无界时间未被当成特别大的有限值。

## 2　固定类后保留公共的奇步偏移

对任一整数 $t\ge1$，$H(x)\le t$ 等价于 $T^{t-1}x\in\{1,2\}$。故每个固定 $z$ 都可用 [式 (525)](prefix-limit.md) 检验，对应后续时间 $t_N(z)-1-k$ 超过所需下限，余量为 $\beta(N-k)+O_z(\sqrt N)$。设 $a=A_k(c)$，余下的普通整数样本在高度
$$
 u=N-k+\lambda a=N-\alpha k+\lambda(a-k/2)
$$
上。它的时钟与 $t_N(z)-k$ 比较。中心之差除以 $(\beta\lambda/2)\sqrt{\beta N}$ 恰为 $z-Z_c+O(N^{-1/2})$。其标准差比例 $\sqrt{u/N}=\sqrt{1-r_N}+o(1)$ 依概率成立，因为 $a$ 在完整前缀上是二项计数。由 (541) 得 (540) 首行在每个固定 $z$ 上的一次平均收敛。

为取上确界，先在 $|Z_c|\le A$ 上用固定有限网格。待逼近函数的斜率有统一上界，因为 $r_N\le\alpha<1$。两尾用极小、极大网格值和 $F_c(+\infty)=\Pr(H<\infty\mid c)$ 控制，这里加无穷号表示所有**有限**时间的极限。最后一项由 [式 (532)](prefix-labels.md) 在一次平均下趋于 $p$。补上 $|Z_c|>A$ 的代价 $O(A^{-2})$ 并令 $A$ 增长。这个顺序不要求 (525) 对任意依赖 $c$ 的检验成立。

给定 $c$，两个起点独立重抽，故两概率相乘。$Z_c$ 依分布趋于 $\sqrt r\,G_0$，其中 $G_0$ 为标准正态，$r=0$ 时直接用二次矩。对两个函数的乘积求平均，等价于比较
$\sqrt r\,G_0+\sqrt{1-r}\,G_i$，$i=1,2$，其中 $G_0,G_1,G_2$ 在**极限积分**中独立。得到 (540) 第二行。相关性来自已知的实际前缀，未在整数中制造后续独立奇偶位。

## 3　中心档既可校正，也会误判

令 $A_r=1/4+\arcsin(r)/(2\pi)$。标准二维旋转对称高斯落在两个过原点半平面内的概率等于夹角除以 $2\pi$，这里夹角为 $\pi/2+\arcsin r$，故 $\Phi_2(0,0;r)=A_r$。令 $P_N$ 为一端在 $t_N(0)$ 前或恰好该时到 1 的概率，$Q_N$ 为两端同时满足这个截止条件的概率。则
$$
 \boxed{\begin{aligned}
 P_N\to p/2,\qquad Q_N&\to A_r p^2,\\
 I_i^+(t_N(0))=P_N-Q_N&\to p/2-A_r p^2,\\
 2P_N-Q_N/A_r&\to p q .
 \end{aligned}}\tag{542}
$$
第二行按 $N=i-1$ 记。把时限增加任意有界整数也成立，所以适用于原 $b_i$。**即便全部收敛，中心档未校正的类内方差仍趋于 $1/2-A_r>0$。** 以 $1/4$ 替代 $A_r$ 则错误消除了公共前缀。第三行给式 (534) 的另一种单尺度有限读数，其下极限不正足够，仍未证明这个符号。
