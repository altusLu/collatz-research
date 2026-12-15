# XXIV　T526　只用一个奇步数的完整有符号和，逼近不增的正量

[总览](README.md) · [中心符号](middle-sign.md) · [分格估计](middle-profile.md) · [首次到达](sharper.md) · [分出两类障碍](middle-split.md) · [能量](middle-bound.md)

本页 $H(b)$ 是首达 1 的步数，未达时取无穷。记 $a=\ln3/2,\ d_0=\ln(4/3)/2,\ \kappa=a/d_0$，并令
$$
 g(v)=\pi^{-1/2}e^{-v^2/4},\qquad G(v)=\int_0^v g(t)\,dt,\qquad G(+\infty)=1 .
$$
$G(v)=\operatorname{erf}(v/2)$。取 (1409) 的整个 $U_n^0$。有
$$
 \boxed{\displaystyle
 U_n^0=\frac1n\sum_{b\in B'}\nu'(b)\sum_{j\ge1}
       g\big(s_j(b)/n\big)\,\omega(T^j b)+O(n^{-1}).}\tag{1412}
$$
由 (1411) 只需处理 $\tau'<N$。这部分绝对收敛，因为固定 $N$ 只用 $N$ 层入口表，每层一次质量有界。又 $\omega(1)=\omega(2)=0$，故可以只考虑 $T^jb\ge3$。此时按 (1403) 证明中 **$E_n$ 的一次误差**替换，即 (1405) 及 $b>e^n$ 的尾。除以 $n$ 就得上式。没有对 $M_0$ 使用一次可和性。

## 1　累积符号正好是两步的差

对正号系统，
$$
 \boxed{\begin{aligned}
 s_{j+2}(b)-s_j(b)&=2\omega(T^j b),\\
 \frac1n\sum_{j\ge1}g\big(s_j(b)/n\big)\omega(T^j b)
     &=G\!\left(\frac{H(b)}{\kappa n}\right)
            +O\!\left(\frac{1+\ln(2b)}n\right).
 \end{aligned}}\tag{1413}
$$
第一行由四个余数直接列举。因 $|s_{j+2}-s_j|\le2$，单项可换成
$\tfrac12(G(s_{j+2}/n)-G(s_j/n))$，代价至多 $C n^{-2}\exp(-c s_j^2/n^2)$，若 $s_{j+2}=s_j$ 则代价为零。只有 $T^j b\ge3$ 需计代价，由 (1397) 证明的 $s_j\ge c_1j-c_2\ln(2b)$，误差总和 $O((n+\ln(2b))/n^2)$。起端两项总计 $O(1/n)$。

若永不到 1，所有状态至少为 3，$s_j\to+\infty$，故两端相减后留下 1。若到达，则终端是 $G(s_H/n)$ 和 $G((s_H+1)/n)$ 的平均。由
$a s_H=d_0H-\ln b-\Delta_H(b)$ 和 (399)，可换成上式的 $G(H/(\kappa n))$，代价至多 $C(1+\ln(2b))/n$。入主环后两步符号和恒为零，终端不再积累误差。

## 2　不增包络与单侧判据

定义 $p=d(\{x:H(x)<\infty\})$ 和 $z=d_0(1-p)$。由 (1109)、(1355) 有
$$
 \boxed{\begin{aligned}
 F_n&=\sum_{b\in B'}\nu'(b)G\!\left(\frac{H(b)}{\kappa n}\right)
                 \ \downarrow\ z,\qquad |U_n^0-F_n|\ll 1/n,\\
 \sup_{m\ge n}U_m^0&\le U_n^0+O(1/n),\\
 \liminf_n\mathcal E_n(2^n)/n=0
     &\quad\Longleftrightarrow\quad\liminf_n U_n^0\le0
      \quad\Longleftrightarrow\quad U_n^0\longrightarrow0 .
 \end{aligned}}\tag{1414}
$$
首行只需对 (1413) 用 $\sum_b\nu'(b)(1+\ln(2b))<\infty$ 和支配收敛。次行即由首行。末行用 [T110](../23-Internal/bridge.md) 以及每个非空分量都带严格正的入口质量。也可从后面的有限上界和 (1414) 的首行看出其含义。

这个中心行符号的极限常数没有夹逼损失。与 [式 (778)](critical-finite.md) 比，起点权、时间及取字条件均改变了。给出距一个不增量的误差，仍未给出这个不增量必须下降到零的理由。
