# XXIV　T243　固定稀疏正源的总质量、分量质量与全时间表示

[本轮总览](README.md) · [截停规则](stopped.md) · [平方和上界](square-tail.md) · [正源逐点下界](entrance-floor.md)

沿用 [T242](stopped.md) 的 $B,\tau,\psi,V,Q_i,h_i,Q$。定义固定正源
$$
 w=1_B Q=\lim_i h_i,\qquad r_i=h_i-w,\qquad
 L_n=\sum_{j=1}^n U^jw=K_nUw .
$$
这里 $w$ 不是 (199) 的 $w_R$。正源从**第 1 步**算到第 $n$ 步，不是从第零步开始。

## 1　无限起点只留下有限总量

对任意不变集合 $G$，即 $1_G\circ T=1_G$，有
$$
 \boxed{\begin{gathered}
  w\ge0,\qquad \sum_b w(b)=d_0,\qquad
  \sum_{b\in G}w(b)=d_0d(G),\qquad d_0=\tfrac12\ln(4/3),\\
  w(b)=0\ (3\mid b),\quad
  w(b)\ll_\epsilon b^{-1+\epsilon}\quad(\epsilon>0),\qquad
  \sum_{b>R}w(b)\ll R^{-g_6}.
 \end{gathered}}\tag{625}
$$
由 (623)，$h_i$ 在一次范数收敛，$\sum_i\|r_i\|_1<\infty$。将 (622) 在 $B$ 上求和，再对时间求和。由 (624)，按整档分组后的第一项可以换序，第二项本身绝对可和。若 $\psi_*f$ 表示按首次截停点合并各个源的权，得到
$$
 w=v_B+\psi_*\kappa-\psi_*Uv_B .
 \tag{626}
$$
中间项在 $\ell^1(B)$ 中按 $x=1,I_1,I_2,\ldots$ 的顺序定义。每个固定源只出现在一个时刻，因 $\tau$ 总是有限。对不变集合求和，第一项与第三项精确抵消，第二项等于 $\sum_{x\in G}\kappa(x)=d_0d(G)$，见 [式 (200)](../22-Balance/kernel.md)。取 $G=\mathbb N$ 得总量。这里没有从有限集合的可加性推断自然密度可数可加。

若 $3\mid b$，所有正深度原像须逐次倍增，$h_i(b)\le2^{-i}/b$。对 $b\in B$，(621) 保证首次到达路径此前都高于 $b/2$。由 [式 (274)](interval.md) 按奇输入数分组，共 $i+1$ 组，每组倒数和 $\ll(i+1)/b$。故
$$
 0\le h_i(b)\ll(i+1)^2/b,\qquad
 |h_i(b)-w(b)|\ll e^{-c\ln^2(i+2)} .
$$
取 $i=\lceil b^{\epsilon/3}\rceil$ 得逐点上界。先取 $\epsilon<\epsilon_0$，用 (621) 的严格余量逐档相加得尾界。相同逐点上界也给 $\sup_i h_i(b)\ll_\epsilon b^{-1+\epsilon}$，只需将前后两段按该 $i$ 分开。

## 2　固定正源代替逐时刻的正源

在全体正整数上逐点有精确公式
$$
 \boxed{\begin{aligned}
 P_n&= Q_n+L_n+J_n,\qquad
 J_n=\sum_{i=0}^{n-1}U^{n-i}r_i,\\
 \sup_n\|J_n\|_1&\le\sum_{i\ge0}\|r_i\|_1<\infty,\qquad
 \sup_n\|P_n-L_n\|_2<\infty .
 \end{aligned}}\tag{627}
$$
按每条源轨道的 $\tau(x)\ge n$ 或 $\tau(x)=i<n$ 分类，得 $P_n=Q_n+\sum_{i<n}U^{n-i}h_i$，代入即得。注意 $Q_n$ 可在全部正整数上一次和发散，不能把它也放入 $J_n$ 的一次范数。

于是对**任意** $F\subseteq\mathbb N$，
$$
 \boxed{\displaystyle
 \left|\frac{\|1_F P_n\|_2}{\sqrt n}
       -\frac{\|1_F L_n\|_2}{\sqrt n}\right|\ll n^{-1/2}.}\tag{628}
$$
包括全部短周期，不除回访数，常数与 $F$ 无关。这是平方根的加性误差。若用 $b\le R$ 的有限正源，另付 $C\sqrt n R^{-g_6}$。取 $R=\lceil n^{8.8}\rceil$ 即趋零。取 $h_i$ 代替这些 $w$，另付 $C\sqrt n e^{-c\ln^2(i+2)}$，例如 $i=\lceil n^{1/10}\rceil$ 已足够。每个 $h_i(b)$ 只涉及 $x\le2^i b$，可以做有限逆像枚举，但代价与 [T238](ring-floor.md) 只用显式正源的计算不同。

## 3　非周期部分甚至只有常数级的平方误差

记 $\mathcal N$ 为全体非周期点。对任意 $F\subseteq\mathcal N$，有
$$
 \boxed{\displaystyle
 \left|\sum_{y\in F}P_n(y)^2-\sum_{y\in F}L_n(y)^2\right|\ll 1.}\tag{629}
$$
事实上 $\sup_{\mathcal N}L_n\le d_0$，因为一条路径在非周期点不重复。故与 $J_n$ 的交叉项有界。与 $Q_n$ 的交叉项至多
$\sum_b w(b)\sum_{y\in\mathcal R(b)}Q_n(y)$，这里已用到求和的点都非周期，每个只出现一次。由 (623) 对单条互异轨道的一致估计及初值 $v$ 的稀疏和界，内和一致有界。余下平方项由 (627) 控制。对整个周期集合没有沿用不重复条件。

**尚缺的量。** $w$ 在某一完整分量上的总量恰好是其密度乘 $d_0$。如果该分量非空，T110 的统一下界保证这份质量为正。把所有高处正源都换成这份稀疏表，仍须证明主环外的永久质量为零。
