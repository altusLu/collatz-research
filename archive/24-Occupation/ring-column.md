# XXIV　T512　同一时限的双侧界，每环只加最小点的累计首访

[总览](README.md) · [旧的整数回补](integer.md) · [单点](one-column.md) · [首访表](high-column.md) · [高处上界](column-maximum.md) · [原式 (221)](../22-Balance/limits.md)

用 (1364)，令 $n\ge1$。所有环均指非主环，$\ell_O$ 是最小周期。定义两项非负有理数
$$
 \boxed{\begin{aligned}
 B_n&=\frac1n\sum_{3\le y\le 2^n}D_n(y)^2,\\
 L_n(O)&=\sum_{k=0}^n D_k(m_O),\qquad
 C_n=\frac1n\sum_{\ell_O\le n}\frac{L_n(O)^2}{\ell_O}.
 \end{aligned}}\tag{1370}
$$
不必在环上每一点对各个绕圈次数重复回补。只对最小点累计首访，分母保留完整环长。$D_k(m_O)$ 是两层整数列之差除以 $2^k m_O$。也可将分子里的不同深度先按等比系数合并。

## 1　下界直接从全部原像得到

有
$$
 \boxed{\displaystyle
 \max\{B_n,C_n\}\ \le\ \frac{\mathcal E_n}{n}
       \ \ll\ B_n+C_n+1/n .}\tag{1371}
$$
左侧第一项用 $D_n(y)\le f_n(y)\le P_n(y)$。第二项对每环用
$L_n(O)\le\sum_{k\le n} f_k(m_O)\le\sum_{y\in O}P_n(y)$。中间每个源只计一次，且到 $n$ 步时必仍在这个环上。柯西后对互不相交的环求和。这里用全高度的 $\mathcal E_n$，以免暗设整个周期都低于 $2^n$。改用 $\mathcal E_n(2^n)$ 时，只要在左侧比较中加回 [T111](interval.md) 的 $O(n^2(3/4)^n)$。

## 2　上界逐源分开第一圈和其余整圈

写 $N_n(y)=\sum_{j=0}^n U^j\nu'(y)$，即第 $0,\ldots,n$ 步在 $y$ 的加权出现次数。(1355) 给 $\|P_n-N_n\|_2\ll1$，因为多出的 $\nu'$ 也在二范数中有界。若 $y$ 没有长至多 $n$ 的回返，则 $N_n(y)=S_n(y)$。若 $y\in O$，$\ell=\ell_O\le n$，则
$$
 \boxed{\displaystyle
 S_n(y)\le N_n(y)\le 2S_n(y)+
       \frac1\ell\sum_{k=0}^n S_k(m_O)
     \ll S_n(y)+L_n(O)/\ell .}\tag{1372}
$$
确实，某源第一次到 $y$ 在时刻 $t\le n$，它出现 $1+\lfloor(n-t)/\ell\rfloor$ 次。若未再出现，一次足够。若有重复，它到最小点的首达时刻 $u\le t+\ell-1$，所以该次数至多 $2+(n-u+1)/\ell$。按 $\nu'$ 求和，得中间不等式。用 $m_O\in B'$ 和 (1369) 末行，$S_k(m_O)\ll D_k(m_O)$，没有环前的纠正项。

将 (1372) 平方，一圈共 $\ell$ 个点，因此 $\sum_{y\ge3}N_n(y)^2\ll\sum_{y\ge3}S_n(y)^2+nC_n$。用 (1369) 第一、二行，$\sum_{y\ge3}S_n(y)^2\ll1+\sum_{y\ge3}D_n(y)^2$。超过 $2^n$ 的部分用 $D_n\le P_n$ 和 T111，为 $O(1)$。这就给 (1371)。

由 $C_n\ll\mathcal C_n$ 也可看出改进的方向。具体地，(1365) 中单位贡献对每个 $k\le n$ 都由 $S_n(m_O)$ 控制。非单位贡献在 $k$ 上先求和，按几何级数至多 $2\sum_{x\in B',\ \sigma_{m_O}(x)\le n,\ 3\mid x}1/x$。若不另作估计，不能把它逐项换成 $D_n(m_O)$。下一页补这一点。仅就 (1371) 而言不需要这项比较，且尚无 $B_n+C_n$ 消失的证明。
