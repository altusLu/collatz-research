# XXIV　T258　新截停权的一致相对收敛和双侧倒数界

[总览](README.md) · [速率截停](rate-gate.md) · [列消项](relative-descent.md) · [逆字下界](entrance-floor.md) · [原量](rate-sum.md) · [三进制系数](rate-profile.md)

固定 [T257](rate-gate.md) 的任一 $\mu$。略写 $V=V_\mu,\ h_n=h_{\mu,n},\ w=w_\mu$。有 $c,C>0$ 使
$$
 \boxed{\begin{aligned}
 \sup_{b\in B_\mu} b|h_{n+1}(b)-h_n(b)|
       +\sup_{b\in B_\mu} b|h_n(b)-w(b)|
       &\le C\exp[-c\ln^2(n+2)],\\
 c/b\le h_n(b),\ w(b)&\le C/b\quad (b\in B_\mu^\times,\ n\ge0),\\
 h_n(b)=2^{-n}/b,\quad w(b)&=0\quad (b\in B_\mu,\ 3\mid b).
 \end{aligned}}\tag{665}
$$
第二行表示两者各有同样的上下界。与 [式 (637)](entrance-weight.md) 的区别在于换了截停规则。对旧规则此结论会违反 (659)。

## 1　完整三进制周期上的平均

取 [式 (357)](loss.md) 的 $\mathscr H_r$ 为 $r$ 步原像的斜率和，写 $D_r=\mathscr H_{r+1}-\mathscr H_r$。因为 $\mathscr H_1(x)-1=d(x)/2$，$d(x)=3\,1_{\{x\equiv2\bmod3\}}-1$，有
$$
 D_r(z)=2^{-r-1}\sum_{a=0}^r 3^a D_{r,a}(z),\qquad
 \boxed{\displaystyle 3^{-r-1}\sum_{z\bmod 3^{r+1}}|D_r(z)|
       \ll e^{-c_1\ln^2(r+2)}.}\tag{666}
$$
第一式从末点倒推 $r$ 步，$D_{r,a}$ 如 (582)。对每个低位字和实际正末点，满足整除的逆解必为正整数，因正点的两种合法直接原像均为正点。$D_{r,a}$ 的周期为 $3^{a+1}$，所以上式的绝对平均至多是 (582) 左边乘 $2^{-r}/6$。小 $r$ 调常数。第 1 步的非单位原像也计入。

## 2　靠近入口的长段提供足够多的潜在位置

令 $r=\lfloor\sqrt n\rfloor,\ i=n-r$。下面先取充分大的 $n$。固定 $b\in B_\mu$ 和 $0\le a\le i$，取
$$
 Z_a=\{z:T^i z=b,\ \tau_\mu(z)=i,\ A_i(z)=a\},
 \qquad A=3^a2^{-i}.
$$
非空时，由 (662) 和乘积公式，
$$
 \boxed{\begin{gathered}
 A\le 2^{-\mu i},\qquad
 0\le\ln\frac b{Az}\le\frac1{3b}\sum_{j\ge1}2^{-\mu j}=C_\mu/b,\\
 Z_a\subset[(b-C_\mu)/A,b/A],\qquad
 1/z\le e^{C_\mu}A/b .
 \end{gathered}}\tag{667}
$$
区间的左端若为负也可使用。依靠最后一个倒数界处理小 $b$，不需假设 $b$ 大。$3^{r+1}\le A^{-1}$ 对充分大的 $n$ 一致成立。故
$$
 \sum_{z\in Z_a}\frac{|D_r(z)|}{z}
 \ll_\mu b^{-1}e^{-c_1\ln^2(r+2)} .
$$
这里将非负量扩大到整个潜在区间，再用 (666) 对周期求和。没有假设 $Z_a$ 自己在模 $3^{r+1}$ 上均匀。

## 3　远端短段可以移去截停，但要付重新遇到入口的代价

由 (622)，
$$
 h_{n+1}(b)-h_n(b)
 =\sum_{a=0}^i\sum_{z\in Z_a} \big[V^r(\kappa-Uv_{B_\mu})\big] (z).
$$
记 $g=g(\mu)$。逐个非空 $Z_a$ 有
$$
 \boxed{\displaystyle
 \sum_{z\in Z_a}
 \left|\big[V^r(\kappa-Uv_{B_\mu})\big] (z)-D_r(z)/z\right|
       \ll_\mu b^{-1}2^{O(r)}A^g .}\tag{668}
$$

先不截停。对 $T^r x=z$ 写 $\sigma=3^{A_r(x)}2^{-r}$，$z=\sigma x+R$，$0\le R<3^r$。由 $z\ge2^{\mu i}b$，$R\le z/2$。于是
$$
 \kappa(x)=d(x)/(2x)+O(1/x^2)
          =\sigma d(x)/(2z)+O(2^{O(r)}/z^2).
$$
对每个 $z$ 至多 $2^r$ 个原像，首项之和正是 $D_r(z)/z$。因 $\#Z_a\ll_\mu 1/A$，分母误差总和 $\ll_\mu 2^{O(r)}A/b^2$。

若删掉某条 $r$ 步路径，必有一个距 $z$ 至多 $r$ 步的先前点 $u\in B_\mu$。$V^r Uv_{B_\mu}$ 的源则从一个距 $z$ 恰 $r+1$ 步的 $u\in B_\mu$ 出发。统一考虑 $1\le t\le r+1,\ T^t u=z\in Z_a$。固定奇输入数 $a'$，由 (667) 的区间和 $T^tu=3^{a'}2^{-t}u+R',\ 0\le R'<3^t$，全部 $u$ 在长 $\ll_\mu 2^{O(r)}/A$ 的**一个区间**内。故由 (663) 计得 $\ll_\mu 2^{O(r)} A^{-1+g}$ 个。每个 $u$ 决定 $z$，至多有 $2^{r+1}$ 个更早的源。所涉倒数都至多 $2^{O(r)}/z\ll_\mu 2^{O(r)}A/b$，用的是 $z\ge 2^{\mu i}$。对 $t,a'$ 求和，得到 (668)。不能对每个实际 $z$ 各自使用整档稀疏性再相加。

由 $A^g\le 2^{-\mu gi}$，(668) 的误差可吸收。再加 (667) 后的平均界，乘 $i+1$ 个计数组，得 (665) 的增量估计。求尾只需减小 $c$。起始值 $h_0(b)=1/b$，有限多个小时刻可用固定层的 $P_n(b)\le 2\cdot 3^n/b$，故上界一致。

## 4　每个单位入口的正下界

沿用 [式 (634) 的构造](entrance-floor.md)，取目标 $b$。对其所选的中央窗子族，$D_s=2s+O((s+1)^{5/6})$，$x_s$ 为第 $s$ 个逆奇点，$x_0=(2^e b-1)/3$。对充分大的 $s$ 取 $t=s-\lfloor s^{9/10}\rfloor$，那么
$$
 D_s-D_t=(2+o(1))(s-t),\qquad
 x_t/x_s\le 2^{-(2-\lambda+o(1))(s-t)}
      \le 2^{-\mu(D_s-D_t)}.
$$
所需快捷步数 $o(s)<l_{m(x_s)}$。故 $x_s\notin B_\mu$。小 $s$ 在该子族上的 $D_s$ 一致有界，把 $e$ 的固定下限增大，使
$x_s/b\gg 2^e3^{-s}\ge 2^{\mu(D_s+e)}$（取足够余量），且 $D_s+e\le l_{m(x_s)}$。由选取时的同余，$e$ 仍有统一上界。小 $s$ 的奇点都能按时下降到 $b$，途中的偶点第一步就合格。于是 [式 (607)](gate-floor.md) 选中的全部路径在到达 $b$ 前都未截停，给 $h_n(b)\ge c/b$。有限多个小时刻用 $2^n b$。非单位目标只能沿偶前驱反复倍增，正好得 (665) 末行。

因此 $b w_\mu(b)$ 的上下界不涉及入口高度或后来是否入环。常数尚未数值化，尤其 (667) 需要的统一门槛可能很大。
