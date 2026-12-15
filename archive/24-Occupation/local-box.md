# XXIV　T218　同一窄格的单商与双商局部概率

[本轮总览](README.md) · [带历史的短段](local-block.md) · [临界精度的传递](local-transfer.md)

取 [T217](local-block.md) 的 $p=1,2$、$m,l,P$ 和 $\delta_m$。本页固定
$$
 H=\lfloor l^{1/8}\rfloor,\qquad I=[m-H,m),\qquad
 \pi_I=\Pr\{l/2+\sqrt l\,G_1/2\in I\},\qquad
 V_I=\Pr_w\{A_l(X_i)\in I,\ 1\le i\le p\}.
$$
则有绝对 $c>0$，对每个固定 $A>0$，
$$
 \boxed{\displaystyle
 \Pr_{r,(t_i)}\left\{\left|V_I-\pi_I^p\right|>
           l^{-c}(H/\sqrt l)^p\right\}\ll_{A,C} l^{-A}.}\tag{561}
$$
这是**同一窄格**的两阶估计，误差按中心格质量的相应次幂缩放。并未给任意两格在同一固定长度的平移下作比较。不要求尾部小格的相对误差小。

## 1　辅助时间和热核

用 T217 的 $\rho$，取固定的足够大整数 $D$，置
$$
 e_j=1-\frac{13j}{16D},\quad B_j=\lfloor l^{e_j}\rfloor,
 \quad u_j=l-B_j,\quad 0\le j\le D.
$$
选 $D$ 使 $1-e_{j+1}/e_j<\rho/100$。于是充分大时
$B_j^{1-\rho/50}\le B_{j+1}\le B_j/2$，$B_D\asymp l^{3/16}$，每段符合 (558)。记 $S$ 和 $z$ 如 T217。令
$$
 E_j=\{\|S_{u_j}-z\|_\infty\le h_j\},\qquad
 h_j=2l^{1/8}+10\sqrt{B_j}\ln l.
$$
$E_0$ 恒成立。下文所有概率均在同一 $\delta_m$ 的平移上计算。将 (558) 的有限个规则同时取好，只付任意负幂的例外率。

对任意轴向长方体 $Q$，每边长至多 $C_0 h$，令
$$
 F_j(x)=\Pr(x+\sqrt{B_j}\,G/2\in Q).
$$
其中 $G$ 为 $p$ 维标准正态。由高斯卷积，
$F_j(x)=\mathbb E_G F_{j+1}(x+\sqrt{B_j-B_{j+1}}\,G/2)$。对 $a=0,1,2,3$，
$$
 \|\nabla^a F_{j+1}\|_\infty
 \le C_{a,C_0} B_{j+1}^{-a/2}
       \min(1,(h/\sqrt{B_{j+1}})^p).
$$
一边用高斯密度导数的一范数，另一边用其上确界乘盒子体积。令 $v_j=\min(1,(h/\sqrt{B_{j+1}})^p)$。将
$F_{j+1}(S_{u_j}+\sqrt{B_j}\,\cdot)$ 除以 $C_1v_j$ 后，是 (558) 允许的检验，因为 $(B_j/B_{j+1})^{3/2}\le B_j^{3\rho/100}$。取历史权为 $1_{E_j}$，得到
$$
 \left|\mathbb E_w 1_{E_j}
  \big(F_{j+1}(S_{u_{j+1}})-F_j(S_{u_j})\big)\right|
 \ll v_j B_j^{-\rho}\Pr_w(E_j)+l^{-A'}. \tag{562}
$$
$A'$ 可任意大，独立于最终例外率。[式 (558)](local-block.md) 中可先取二者较大者再留余量。

这里将用两类盒子。一类是以 $z$ 为中心、半径 $h_v$ 的盒子，$1\le v\le D$，取 $h=h_v$，只用 $j<v$。另一类是 $(I-l/2)^p$ 的各面内缩或外扩 $O(\sqrt{B_D}\ln l)$，取 $h=H$，用 $j<D$。在两种情形，$E_j$ 外距盒子都至少为 $4\sqrt{B_j}\ln l$，因为 $B_{j+1}/B_j\to0$。故 $F_j$ 在其外小于任意负幂。$F_{j+1}$ 的同一结论对平移平均成立，除任意负幂例外。确实，各端从 $u_j$ 到 $u_{j+1}$ 的真实中心化增量超过 $2\sqrt{B_j}\ln l$ 的联合概率由完整低位指数矩控制，再用 Markov 不等式转为对 $w$ 的质量控制。这样可删去 (562) 左侧的 $1_{E_j}$，仅增加任意负幂误差。

## 2　先控制到达各层的质量

归纳证明
$$
 \Pr_w(E_j)\ll (h_j/\sqrt l)^p\qquad(0\le j\le D).\tag{563}
$$
对 $j=0$ 显然成立。假设已到 $v-1$。取第一类盒子，$E_v$ 上 $F_v$ 一致有正下界，因为高斯尺度 $\sqrt{B_v}$ 远小于 $h_v$。从 $F_0(0)$ 逐段求和至 $F_v$。初项至多 $C(h_v/\sqrt l)^p$。对 $j<v$，利用 $h=h_v\ge H$ 有
$$
 v_j (h_j/\sqrt l)^p\ll
 (h/\sqrt l)^p\left(1+\sqrt{B_j/B_{j+1}}\ln l\right)^p .
$$
若 $h\ge\sqrt{B_{j+1}}$ 就直接用 $h_j/h$，否则其中 $h_j/\sqrt{B_{j+1}}$ 也满足右端的比例界。因 $p\le2$，乘以 (562) 中的 $B_j^{-\rho}$ 后，额外因子至多 $O(B_j^{-\rho/2})$。故误差总和仅为 $O(l^{-\rho/12}(h_v/\sqrt l)^p)$，隐常数允许依赖前面有限个归纳常数。证得 (563)。这一段需要导数估计里的体积因子，否则在很早的时刻会多付大盒子的质量。

## 3　在最后一小段作夹逼

令 $h=H$。用第二类盒子和 (563)，从 $0$ 求和至 $D$，得到
$$
 \mathbb E_w F_D(S_{u_D})= F_0(0)+
      O(l^{-\rho/12}(H/\sqrt l)^p).
$$
把最后 $B_D$ 步的真实增量和一个标准差 $\sqrt{B_D}/2$ 的辅助高斯都限制在 $\sqrt{B_D}\ln l$ 以内，代价为任意负幂，真实一端仍先用联合尾再用 Markov。不要求两者相互接近。向内和向外各移 $3\sqrt{B_D}\ln l$，就用上述两个平滑量夹住 $V_I$。在初始正态上，改变边界所付的误差至多
$$
 C\frac{\sqrt{B_D}\ln l}{H}(H/\sqrt l)^p
      \ll l^{-1/32}\ln l\,(H/\sqrt l)^p .
$$
此处 $\sqrt{B_D}\ln l=o(H)$，故即使在整数边界上有原子，包夹仍成立。减小 $c$ 即得 (561)。终段刻意保留在 $H$ 与 $H^2$ 之间，前一限制保证同商两平移还可分开，后一限制才使边界损失可忽略。
