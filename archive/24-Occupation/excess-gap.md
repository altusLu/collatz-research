# XXIV　T306　低值平方和的常数与主环外超额的一致上界

[总览](README.md) · [小门槛展开](excess.md) · [主环缺额](deficit-layer.md) · [原量](deficit-square.md) · [普通样本的有界检验](clipped.md)

保留 (788) 的 $\theta,u,\eta,R_n(\theta)$，写
$$
 D_n=nd_0-P_n(1)-P_n(2),\quad
 A_n^o(\theta)=\sum_{3\le y\le2^n}(P_n(y)-\theta)_+,\quad
 J_n(\theta)=A_n^o(\theta)-u-\gamma_{\rm E}+1-I_n-2\theta .
$$
$J_n(\theta)$ 是标量，本页不用 (627) 的向量 $J_n$。$D_n$ 有一致下界，但允许为负。

## 1　先去掉所有小值的平方

对全体正整数，任意 $n\ge0,\ 0<\theta\le1/4$ 有
$$
 \boxed{\begin{aligned}
 \sum_y\min(P_n(y),\theta)^2
 &=2\theta+2\int_0^\theta [R_n(\theta)-R_n(t)]\,dt
                      +O(\theta\eta(u)),\\
 2\theta-C\theta\eta(u)&\le
 \sum_y\min(P_n(y),\theta)^2\le
 2\theta+C\theta\eta(u)+Cn\theta^{1+g}.
 \end{aligned}}\tag{790}
$$
对单项 $a$ 用 $2\int_0^\theta ((a-t)_+-(a-\theta)_+)\,dt=\min(a,\theta)^2$。非负项可相加，代入 (788)。对数差给 $2\int_0^\theta\ln(\theta/t)\,dt=2\theta$，$R_n$ 按 (788) 不减。若仅算 $P_n(y)<\theta$ 的平方，再减 $\theta^2 N_n(\theta)$。当 $\theta\downarrow0,\ n\theta^g\to0$ 时，由 (789) 得这部分为 $\theta+o(\theta)$。不需要任何关于入环与否的假设。

## 2　留在原截断内的高值

以下令 $n$ 充分大，$(4/5)^n\le\theta\le1/4$。由 (273) 在 $R=(4/3)^n/2$ 时的逐点界，所有 $y>2^n$ 都有 $P_n(y)\ll(n+1)^2(3/4)^n<\theta$。由 (613) 用在主环，$P_n(1),P_n(2)>\theta$。故 (788) 精确给出
$$
 \boxed{\begin{aligned}
 J_n(\theta)&=D_n-R_n(\theta)+O(\eta(u)),\\
 J_n(\theta)-C\eta(u)&\le D_n
             \le J_n(\theta)+C\eta(u)+Cn\theta^g .
 \end{aligned}}\tag{791}
$$
在 $J_n$ 中扣 $2\theta$ 的原因是去掉两项 $(P_n(y)-\theta)_+$。没有假定除这两点以外再无周期点。

置 $B=1+(J_n(\theta))_++n\theta^g$。存在绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+d_0(J_n(\theta))_++Cn\theta^g\\
 &\quad+\min\left\{
  \frac{((J_n(\theta))_++C+Cn\theta^g)^2}{102225496},\
                      C n^{-1/10}B^{21/10}\right\}.
 \end{aligned}}\tag{792}
$$
由 (680)–(683)，$\sum s_j^2\le d_0\sum s_j=d_0 D_n+O(1)$，环项保持两种上界，再用 (791)。更精确时可在 (791) 用 $D_n$ 的相邻窗口作差，须保留两个窗口各自的 $R_n$。

因此对 $\theta_n\to0,\ \ln(1/\theta_n)=o(n)$，有 $A_n^o(\theta_n)/n\to z$。另一方面，只用 $\sum_{3\le y\le 2^n}\min(P_n(y),\theta_n)^2=o(n)$ 无法得出消失，这是 (790) 已无条件给出的低值部分。取 $\theta_n=(n+2)^{-18},\ g=0.0571$ 时 $J_n(\theta_n)=D_n+o(1)$，常数项中的 $I_n$ 可由 (784) 换成 $I_\infty$。证明一个真正的消失上界还须控制高值的超额，不能把 (788) 的全空间主项直接用于主环。
