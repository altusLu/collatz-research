# XXIV　T342　同一临界逆权下有一组无条件饱和的对照层

[总览](README.md) · [仅算入口前](critical-before.md) · [主环历代](critical-level.md) · [逐入口系数](critical-source.md) · [时间与高度](critical-ballot.md)

取 $B=B_{1/128}$。对所有 $x$ 定义
$$
 r(x)=\sum_{0\le i<\tau_\mu(x)}1_{\mathcal P}(T^i x),\qquad
 \mathcal L_h^+=\{y\in\mathcal P:r(y)=h\}\quad(h\ge1).
$$
$r$ 在每个正整数上有限，按 (662)、(752) 可判定。它只计**第一个速率入口以前**的压缩步。与 (757) 的 $V$ 比较，$V(x)=r(x)+V(\psi_\mu(x))$，允许无穷。

## 1　固定入口的精确分配

对 $b\in B$ 和 $h\ge1$，有
$$
 \boxed{\displaystyle
 \sum_{\substack{y\in\mathcal L_h^+\\\psi_\mu(y)=b}}W^\circ(y)
      =c_b(h+g(b))-c_b(h-1+g(b))=k_b(h).}\tag{874}
$$
对 $j=\tau_\mu(y)>0$，逆读从 $b$ 到 $y$ 的 $j$ 步。$y\in\mathcal P$ 当且仅当 $S_j^-$ 是严格新高且 $S_j^->g(b)$。前一个条件检查正向至 $b$ 的所有非空前缀，后者检查 $b$ 以后的所有前缀。此时由 (763)，$r(y)=S_j^--g(b)$。所以式中这些 $y$ 是从 $b$ 出发、沿途不遇到更早入口且**首次上达** $L=h+g(b)$ 的字。

对 $M_{n,b}^L$ 和 $M_{n,b}^{L-1}$ 的总量作差，所取的正是逆程最高高度恰为 $L$ 的字。按首次达到 $L$ 的时刻 $j$ 分组，余下的倒数恰为 $U_{n-j}^\circ(y)$。固定 $L,b$ 时相应 $j$ 层的 $\sum1/y\ll_{L,b}(1+j)^{-3/2}$，由 (848) 在第 $j-1$ 层的边界量乘有界的奇前驱权比。故按 (853) 的分半论证，乘 $\sqrt{\pi n/2}$ 后可以取极限。左侧由 (848) 得 $c_b(L)-c_b(L-1)$，右侧由 (872) 给第一项，证毕。

## 2　无条件的精确常数和分量选择

由 (856) 以及 $h\ge1$，对任意 $|f|\le1$ 有
$$
 \boxed{\displaystyle
 \sum_{y\in\mathcal L_h^+} W(y) f(\psi_\mu(y))
       =\sum_{b\in B}\nu(b)f(b)+O(e^{-c\ln^2(2+h)}).}\tag{875}
$$
先用 (874) 及 $\sum_{b\in B}1/b<\infty$。因 $y\in\mathcal L_h^+$ 意味着 $\tau_\mu(y)\ge h$，由 (662) 有 $y\ge 2^{h/128}$，故 (872) 将 $W^\circ$ 换为 $W$ 只花指数小误差。误差对 $f$ 一致。特别地，取任意不变集 $G$ 的指示，根据 (664)，极限是 $d_0d(G)$。

## 3　把消失目标写成两层的权重差

令 $\mathcal G_h=\{y\in\mathcal P:V(y)=h\}$。取 $f=1$ 则上一式的极限为 $d_0$。由 (852)、(856) 得
$$
 \boxed{\begin{aligned}
 \sum_{y\in\mathcal L_h^+}W(y)-\sum_{y\in\mathcal G_h}W(y)
   &=\sum_{y\in\mathcal L_h^+\setminus\mathcal G_h}W(y)
      -\sum_{y\in\mathcal G_h\setminus\mathcal L_h^+}W(y)\\
   &=\nu\{V>h\}+\epsilon_h,\qquad
              \sum_{h\ge1}|\epsilon_h|<\infty.
 \end{aligned}}\tag{876}
$$
故 (858) 中也可用这个差的正部代 $d_j^+$，取 $h=h_j$，$h=0$ 的有限项另并入常数。两层使用**同一个**实际正项 $W$，第一层的常数已定，第二层要求最终到 1。把 $V(\psi_\mu(y))$ 当成有界延迟将抹去全部可能的非主贡献。若只求第一层的极限，非主分量与主分量均会通过。
