# XXIV　T221　不加时差的原始同前缀碰撞极限

[本轮总览](README.md) · [前缀精度](raw-transfer.md) · [时差平均版本](prefix-window.md) · [未平滑系数](raw.md) · [原式 (221)](../22-Balance/limits.md)

本页的 **T221 是研究条目号**。第 XXII 轮的**公式 (221)** 仍是待证的消失目标。

设 $N=\alpha n+O(1)$，$k/N\to\theta<1$，$r=\alpha\theta$，$A_r=1/4+\arcsin(r)/(2\pi)$。可原样用 $N=i-1,\ n=\lfloor\beta i\rfloor,\ k=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。均匀抽取完整 $k$ 位前缀，再在该类内独立均匀抽 $x,x'\le2^N$，含自配对。令 $R=\lfloor c_1\sqrt n\rfloor$，其中 $c_1>0$。令 $Y=T^n x,\ Y'_j=T^{n-j}x'$，定义
$$
 B_j(n,k)=R\,\mathbb E\frac{1_{\{Y=Y'_j\ge3\}}}{r_R(Y)}
       \qquad(j=0,1,2).
$$
设 $P_*,E_*$ 分别是非主周期分量与逃逸分量的密度平方和，$K_*=\sum_{C\ {\rm 逃逸}}\mathcal K_C$、$D_*=\sum_{C\ {\rm 逃逸}}m_{C,+}m_{C,-}$ 如 (344)、(349)。记 $h=\ln3,\ J_0=d_0/(4\sqrt\pi\,\sigma),\ \sigma=h/2$。则
$$
 \boxed{\begin{aligned}
 \lim_n B_0(n,k)&=A_r P_*+\frac{c_1 J_0}{\sqrt{1-r}}K_*,\\
 \lim_n B_1(n,k)&=A_r P_*+\frac{c_1 J_0}{\sqrt{1-r}}\frac{42h}{48}D_*,\\
 \lim_n B_2(n,k)&=A_r P_*+\frac{c_1 J_0}{\sqrt{1-r}}\frac{43h}{48}D_* .
 \end{aligned}}\tag{570}
$$
特别地 $1.0436 E_*\le K_*\le h E_*$、$E_*\le D_*\le1.017 E_*$。去掉 [式 (546)](prefix-window.md) 的平移平均以后，第一行的逃逸项必须用 $K_*$，即使起点范围和中心时刻都不变。

## 1　证明

对 $n,n-1,n-2$ 各用 (567)。取 $L=n-k$、$u_a=(N-k)\ln2+a\ln3$，写 $p_a^{*,j}=U^{L-j}\mu_{u_a}$ 为参考端的普通均匀末点律。由于 $k/N$ 一致远离 1，可用某个固定 $\epsilon>0$。参考向量按 (568) 在 $\sqrt R\|\cdot\|_{[R]}$ 下一致有界。故由柯西不等式，
$$
 B_j(n,k)=
 \mathbb E_a R\sum_{y\ge3}
       \frac{p_a^{*,0}(y)p_a^{*,j}(y)}{r_R(y)}+O(n^{-c_2})
 \qquad(c_2>0).
$$
两端仍使用**同一个** $a$，其分布由完整前缀给出。不能先对 $a$ 各自平均。

在 $(u_a-d_0L)/\sqrt L$ 的固定紧区间上，对 $j=0$ 用 [式 (344)](raw.md)，另两项用 [式 (352)](bands.md) 并乘 $R/\sqrt L$。系数在紧区间上一致，证明中 (342) 的有限源黎曼和、(343) 的尾和、三角多项式逼近及 (352) 的有界平移都可对该参数一致取界。也可沿参数收敛的子列用同一计算。紧区间以外用 (568) 后再放宽区间。与 [T212 第 2 节](prefix-window.md) 相同，
$$
 \frac{u_a-d_0L}{\sqrt L}\Longrightarrow
    \sigma\sqrt{\frac r{1-r}}\,G,\qquad
 \mathbb E\Psi^2\to A_r,\quad \mathbb E J\to J_0,\quad
 R/\sqrt L\to c_1/\sqrt{1-r}.
$$
代入得 (570)。系数范围由 (345)–(346)、(349)。原始同刻的极限也可直接用 (567) 配合 (543) 获得一致有界性，这不预设任何分量消失。

## 2　接回原上界

取 $c_1=A_r\sqrt{1-r}/J_0$。则
$$
 \boxed{\begin{aligned}
 \lim_n \frac{\mathcal D_n}{n d_0^2}
       &=P_*+E_*\le \frac{\lim_n B_0(n,k)}{A_r}
                  =P_*+K_*\le h(P_*+E_*),\\
 W&\le\frac{3d_0^2}{A_r}\liminf_n B_0(n,k),\\
 [\text{式 (221) 消失}]
     &\ \Longleftrightarrow\ \liminf_n B_0(n,k)=0\\
     &\ \Longleftrightarrow\
       \liminf_n\sqrt n\,\Pr(T^n x=T^n x'\ge3)=0 .
 \end{aligned}}\tag{571}
$$
前两行用 [式 (287)](overlap.md) 与 [式 (468)](first-pairs.md)。若最后的无权概率有此消失，$B_0$ 也有。若原式成立，T110 保证没有任何主环外周期点，此时所有 $y\ge3$ 的 $r_R(y)=1$，并且 $P_*=K_*=0$，所以最后一项甚至有极限零。任意固定 $c_1>0$ 都给相同的零值判据。

还可由 $43B_1-42B_2$ 的极限单独取得 $A_rP_*$，由 $B_2-B_1$ 的极限单独取得 $c_1 J_0 h D_* /(48\sqrt{1-r})$。这些差只用三个实际层，不需要预先判定任何末点的无限轨道类型。

**尚缺的上界。** (567) 使原始长前缀的误差在乘 $\sqrt n$ 以后消失。留下的普通参考项仍有 (570) 的两个非负来源。证明前缀误差更小，不能替代对这两项本身的排除。
