# XXIV　T259　原平方和的上下界可共用同一张纯倒数表

[总览](README.md) · [截停规则](rate-gate.md) · [一致估计](rate-weight.md) · [旧入口权](reciprocal-tail.md) · [原式 (221)](../22-Balance/limits.md)

取 [T257](rate-gate.md) 的参数，$g=g(\mu)$，$\gamma=g+\epsilon_\mu$ 如 (663)。令
$$
 \theta_\mu(b)=\frac{1_{B_\mu^\times}(b)}b,\qquad
 N_n(b,y)=\#\{1\le j\le n:T^j b=y\},\qquad
 X_n(R)^2=\sum_{y\ge3}
       \left(\sum_{b\le R}\theta_\mu(b)N_n(b,y)\right)^2 .
$$
把同一条轨道多次到达同一点的次数按原数保留。计算 $X_n(R)$ 只用有限个正整数的真实前向轨道和有理数加法、乘法。$\theta_\mu$ 与 T247 的 $\theta$ 可能取不同的值。

## 1　无需对数上权，且不必除以回访数

对所有 $n\ge1,\ R\ge7$ 有
$$
 \boxed{\begin{aligned}
 X_n(R)^2&\ll\mathcal E_n\ll X_n(R)^2+n^2R^{-2\gamma},\\
 \mathcal E_n&\asymp X_n(\infty)^2\asymp X_n(\lceil n^{1/g}\rceil+7)^2,\\
 d(G)&\asymp\sum_{b\in G}\theta_\mu(b)\qquad(G\text{ 为任意不变集合}).
 \end{aligned}}\tag{669}
$$
常数依赖于固定的截停参数，对分量和 $n,R$ 一致。

由 (665) 与 (664) 的第二行，$P_n(y)\ge c\sum_b\theta_\mu(b)N_n(b,y)$。上界用 (664) 的第三行，$w_\mu(b)\le C\theta_\mu(b)$。从而
$\sqrt{\mathcal E_n}\le C(1+X_n(\infty))$。截去 $b>R$ 的二范数损失至多是一次范数 $n\sum_{b>R}\theta_\mu(b)\ll nR^{-\gamma}$，用 (663) 逐档求和。$7\in B_\mu^\times$ 且 $T7=11$，所以 $X_n(R)\ge1/7$，可吸收常数。这证明前两行。末行用 (664)、(665) 直接比较。这里不要求 $\theta_\mu$ 是概率测度。

例如取 $\mu=1/65536$，$R_n=7+\lceil n^{8.8}\rceil$，有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
   &\ll \frac{X_n(R_n)^2}n+n^{-0.00496},\\
 \frac{X_n(R_n)^2}n&\ll\frac{\mathcal E_n(2^n)}n
             \qquad(n\text{ 充分大}).
 \end{aligned}}\tag{670}
$$
因为 $17.6\cdot0.0571=1.00496$，且 $(R_n+1)(3/2)^n\le2^n$ 对充分大的 $n$ 成立。若用 $R_n=7+\lceil n^{17.52}\rceil$，则原平方和与有限倒数表甚至在未归一化时双侧可比。式 (670) 允许把判断消失改为在同一张表上证明 $X_n(R_n)^2=o(n)$ 或其归一化下极限为零。比较常数并未求出，不能从中读出原增长率的精确系数。

## 2　直接用标量尾估计

令 $d_j(R)=\sum_{b\le R,\ T^j b\ge3}\theta_\mu(b)$，$d_j=d_j(\infty)$。对额外周期分量 $C$ 记其环为 $O_C$、环长为 $\ell_C$，定义
$$
 u_{n,C}=\sum_b\theta_\mu(b)\sum_{y\in O_C}N_n(b,y).
$$
由 (669)、(630) 的访问表内积证明及环上柯西不等式，
$$
 \boxed{\begin{aligned}
 \sum_{C\ne C_1\ {\rm 周期}}\frac{u_{n,C}^2}{\ell_C}
 &\ll \mathcal E_n
 \ll \sum_{j=1}^n d_j^2+
        \sum_{\substack{C\ne C_1\ {\rm 周期}\\\ell_C<n}}\frac{u_{n,C}^2}{\ell_C},\\
 d_j&\downarrow\sum_{H(b)=\infty}\theta_\mu(b)\asymp1-p,\qquad
 0\le d_j-d_j(R)\ll R^{-\gamma}.
 \end{aligned}}\tag{671}
$$
$p$ 是到达主环的自然密度。上界最右边的短环项不能直接删掉。$C$ 为周期分量时，$u_{n,C}/n$ 单调增至 $\sum_{b\in C}\theta_\mu(b)\asymp d(C)$。额外环一旦存在就留下严格正的二次项，单条逃逸轨道也会使其分量的倒数尾保持正值。

设任意 $R_j\to\infty$。若能证明 $\liminf_j d_j(R_j)=0$，则 (671) 排除了全部额外环，且 $\mathcal E_n\ll\sum_{j\le n}d_j^2=o(n)$。也可直接用每个非主分量的最小单位必在 $B_\mu^\times$ 证明充分性。反向由 T110 成立。[旧表 (642)](reciprocal-tail.md) 中的三次对数因子在新表上消失了。仍须控制**固定入口**永久未到 1 的贡献。

## 3　速率时限足够时会得到什么

例如若对所有 $b\in B_\mu^\times$ 能证 $H(b)\le K b^{2g}$，则不存在额外环，$d_j\ll_K(1+j)^{-\gamma/(2g)}$，因 $\gamma>g$ 有 $\sup_n\mathcal E_n<\infty$。这是一条更强的充分条件。有限范围内的时限、$B_\mu^\times$ 在每一档的稀疏性，以及 (665) 的相对收敛，均没有给出这一全体起点时限。
