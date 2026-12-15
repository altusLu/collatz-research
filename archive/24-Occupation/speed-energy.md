# XXIV　T391　保留任意一部分源，怎样在原平方和里结算删去的入口权

[总览](README.md) · [投影](deficit-square.md) · [单时刻](speed-sample.md) · [具体的删源线](speed-cut.md)

以下用 $\mu=1/128,\ \nu=w_\mu$。记 $X$ 为要保留的任意起点子集，可以随 $n$ 变。用 $P^X_n=U^n(1_X v)$，$v(x)=1/x$，以及
$$
 E^X_n=\sum_{y\ge3}P^X_n(y)^2,\qquad \mathcal E_n=E^{\mathbb N}_n .
$$
对 $1\le j\le n,\ t=n-j$，记
$$
 r_j(b)=1_{\{T^j b\ge3\}}\sum_{\substack{x\notin X\\\tau_\mu(x)=t,\ \psi_\mu(x)=b}}\frac1x.
$$
这是删去的源中已经到入口、又在第 $n$ 步仍在主环外的部分，$j$ 是入口后的步数。

假设存在不增非负列 $G_1,\ldots,G_n$ 和非负向量 $e_j$，使
$$
 \boxed{\begin{gathered}
 r_j(b)\le G_j\nu(b)+e_j(b),\qquad
 \sum_{j=1}^n G_j\le D,\quad\sum_{j=1}^n\|e_j\|_1\le C_0,
 \qquad D\ge\sqrt n.
 \end{gathered}}\tag{1019}
$$
则有常数 $C$ 只依赖于 $C_0$ 及原来的固定估计，使
$$
 \boxed{\displaystyle
 0\le\mathcal E_n-E^X_n
   \le C D +\frac{C D}n\mathcal E_n .}\tag{1020}
$$
特别地，当 $D=o(n)$，有 $\mathcal E_n\le (1+O(D/n))E^X_n+O(D)$。没有预先排除额外周期。若不处理环上的同向叠加，单纯用删掉的一次质量作二范数界会在 $D=\sqrt n$ 时就损失线性量。

## 1　非周期点

记 $L_n=\sum_{j=1}^n U^j\nu$，$\mathcal N$ 为非周期点。由 (664)、(665) 得
$$
 P_n=Q_{\mu,n}+L_n+J_n,\qquad
 \|Q_{\mu,n}\|_2+\|J_n\|_1\ll1,
 \qquad J_n=\sum_{j=1}^n U^j(h_{\mu,n-j}-\nu).
$$
用 (663) 在入口上对 (665) 的一致误差求和。非周期点上 $L_n(y)\le d_0$，因每个固定源至多访问一次，总重 $d_0$。而 $\|L_n\|_1=n d_0$，所以 $P_n$ 在 $\mathcal N$ 上同时有 $O(1)$ 的最大值和 $O(\sqrt n)$ 的二范数。

删掉的向量在这些点上逐项不超过 $Q_{\mu,n}+\sum_j U^j r_j$。用 $a^2-b^2\le2a(a-b)$ 对 $a\ge b\ge0$，第一项以二范数配对，第二项以最大值配一次和，非周期平方和之差至多 $O(\sqrt n+D)$。

## 2　进入同一环以后，指示量随时间不减

在额外周期分量 $C$ 上记环为 $O_C$，长 $\ell_C$。置
$$
 p_C=P_n(O_C),\quad v_C=P_n^X(O_C),\quad
 f_C(j)=\nu\{b:T^j b\in O_C\},\quad a_C=\sum_{j=1}^n f_C(j).
$$
$G_j$ 不增而 $f_C(j)$ 不减，将 $(G_i-G_j)(f_C(i)-f_C(j))\le0$ 对所有 $i,j$ 求和，得到
$$
 \boxed{\displaystyle
 \sum_{j=1}^n G_j f_C(j)\le \frac Dn a_C,\qquad
 0\le p_C-v_C\le (D/n)p_C+u_C,\quad \sum_C u_C\ll1\quad(D\le n).}\tag{1021}
$$
第二项用 (1019)。具体地，$Q_{\mu,n}$ 在全部额外环上的一次质量有界，见 (623)、(627) 及 (681) 证明中的同一稀疏集估计。因此 $\sum_C|a_C-p_C|\ll1$，用 $D/n\le1$ 即可吸收。$D>n$ 时 (1020) 平凡成立。

去均值部分需要逐点计入。若某源在环上余下 $r$ 个不完整绕圈的访问，去均值后平方和为 $r(1-r/\ell_C)$。它可能随环长增大，因此下文只使用单点界。

在 $O_C$ 上有
$$
 P_n(y)\le p_C/\ell_C+\nu(C)+|Q_{\mu,n}(y)+J_n(y)|
                  +|a_C-p_C|/\ell_C .
$$
这是因为 $L_n$ 的单点值与环上均值之差至多 $\nu(C)$。右边除 $p_C/\ell_C$ 外的部分一致有界。与删去的质量配对，该有界部分贡献 $O(1+D)$，因为删去的入口总质量为 $O(D)$，且 $Q_{\mu,n}$ 在环上一次有界。均值部分贡献至多
$$
 2\sum_C \frac{p_C}{\ell_C}(p_C-v_C)
 \le \frac{3D}n\sum_C p_C^2/\ell_C
       +\frac nD\sum_C u_C^2/\ell_C
 \le \frac{3D}n\mathcal E_n+O(D).
$$
最后用 $n/D\le D$。这同时计入被删项与保留项的全部交叉乘积，证得 (1020)。
