# XXIV　T346　只保留临界点和 1 的速率入口

[总览](README.md) · [按速率截停](rate-gate.md) · [平衡段](critical-balance.md) · [统一下界](local-floor.md) · [有限上界](critical-sample.md)

取 $\mu=1/128,\ \gamma=0.046$。在原集合内继续删除不合格的点，定义
$$
 B^*=\{1\}\cup(B_\mu\cap\mathcal P),\qquad
 \tau^*(x)=\inf\{i\ge0:T^i x\in B^*\},\quad \psi^*(x)=T^{\tau^*(x)}x .
$$
$g(b)=0$ 在整个 $B^*$ 上成立，包括 $b=1$。对所有 $x$ 均有
$$
 \boxed{\begin{aligned}
 \tau^*(x)&\le128\log_2 x,\qquad
 T^{\tau^*(x)-j}x\ge 2^{j/128}\psi^*(x)
                  \quad(0\le j\le\tau^*(x)),\\
 r^*(x)&=\sum_{i<\tau^*(x)}1_{\mathcal P}(T^i x)
       =S_{\tau^*(x)}(x)+g(x),\qquad
 V(x)=r^*(x)+V(\psi^*(x)).
 \end{aligned}}\tag{886}
$$

## 1　被跳过的点一定有一次平衡下降

先按 (662) 走到 $B_\mu$。若是 1 或 $\mathcal P$ 中的点就停。否则该点为奇数，下一段取到奇偶数首次平衡的位置。由 [T292](critical-balance.md)，该段内部没有 $\mathcal P$ 点或 1，末点严格小于起点。对任一长 $j$ 的非空末段，奇输入不超过 $j/2$，且所有奇输入至少 3，故实数比值至多
$$
 2^{-j}(10/3)^{j/2}=(5/6)^{j/2}<2^{-j/128}.
$$
也就是说，检查**每个末段**时仍有足够的下降。与原来的 (662) 各段相接，得第一行。实际值的严格下降保证迭代有限。第二行用 (763) 及 $g(\psi^*)=0$。这里并不要求原来的每个入口都属于 $\mathcal P$。

## 2　入口权及其依赖

记 $h_n^*(b)$ 为首次在第 $n$ 步到 $B^*$ 并落在 $b$ 的倒数和。则
$$
 \boxed{\begin{aligned}
 |h_n^*(b)-\nu^*(b)|&\ll\eta(n)/b,\qquad
 c1_{\{3\nmid b\}}/b\le\nu^*(b)\le C1_{\{3\nmid b\}}/b,\\
 \nu^*&=(\psi^*)_*\nu,\qquad
             \nu^*(G)=d_0d(G)\quad(T^{-1}G=G).
 \end{aligned}}\tag{887}
$$
原来每个入口都在有限时间内到 $B^*$，且任何一条轨道先到 $B_\mu$。于是
$$
 h_n^*(b)=\sum_{\substack{u\in B_\mu,\ \psi^*(u)=b\\ \tau^*(u)\le n}}
                    h_{\mu,n-\tau^*(u)}(u).
$$
由 (665) 和 (663) 逐项有可和支配，证明推送关系。为得一致相对速率，(886) 保证 (667) 对 $B^*$ 仍成立，且 $B^*\subseteq B_\mu$ 可沿用任意区间的 (663)。故 [T258 第 1–3 节](rate-weight.md) 或 (842) 整轴行逐字适用。下界按 (868)。此处也可对 $b\in B^*\cap B_\mu$ 直接用 $\nu^*(b)\ge\nu(b)$。

对 (842)、(877)、(880)、(883)、(885) 用 $B^*$、$\psi^*$、$\tau^*$、$\nu^*$ 全部替换后结论成立，所有目标都取 $g(b)=0$。这些证明中的删项只用 (663)、(667) 与首次截停的定义。普通区间 $X/b$ 有界时用 $\tau^*(x)\le128\log_2(x/b)$ 在 $\psi^*(x)=b$ 上的直接推论。汇总大目标亦可用
$$
 \#\{x\le X:\psi^*(x)=b\}\ll X(1+\ln X)/b,
$$
由 (886) 限定时刻再用 (887)。在 $b>\sqrt X$ 的一次和中多出的对数可由幂次尾吸收。这避免了把 (771) 未经证明就移用到新入口。

## 3　原始时间上界不用重建

令 $s_j^*=\nu^*\{H>j+1\}$。则
$$
 \boxed{\displaystyle
 0\le s_j^*\le s_j,\qquad
 \sum_{j\ge1}(s_j-s_j^*)\le\sum_{b\in B_\mu}\nu(b)\tau^*(b)<\infty,\qquad
 s_j^*\downarrow z.}\tag{888}
$$
有限 $H$ 的源只缩短 $\tau^*(b)$ 步，永久不达的源两边均保留。$\tau^*(b)\ll\ln b$ 与 (663)、(665) 给可和性。因此 (681)–(683) 中使用 $s_j$ 作上界的地方可用 $s_j^*$ 并增加常数级误差。这里不必从头证明原始平方和的分解。
