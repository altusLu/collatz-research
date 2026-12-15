# XXIV　T244　式 (221) 的上界只用一份固定正权的未达尾与重复到达

[本轮总览](README.md) · [截停点](stopped.md) · [固定正源](entrance-law.md) · [原平方和](../22-Balance/limits.md)

设 $\mathcal C$ 为全部非主周期分量，$\mathcal X$ 为全部逃逸分量。$\mathcal N$ 是非周期点的集合，$O_C$ 是周期分量 $C$ 的环，$\ell_C$ 为其长度。用 [T243](entrance-law.md) 的固定非负权 $w$，只在 $b\in B$ 上计。令
$$
 \begin{aligned}
 s_j&=\sum_{T^j b\ge3} w(b)=\sum_{H(b)>j+1}w(b),\\
 t_j&=\sum_{T^j b\in\mathcal N}w(b),\\
 a_{n,C}&=\sum_{j=1}^n\sum_{T^j b\in O_C}w(b)
        \qquad(C\in\mathcal C).
 \end{aligned}
$$
$s_j$ 是第 $j$ 步还在主环外的总量，$t_j$ 是还在所有环外的总量。两者都不增。对 $j=1,\ldots,n$，轨道从 $b$ 出发后**不计第零步**。

## 1　原平方和的直接上界

有绝对常数 $C_0$ 使
$$
 \boxed{\begin{aligned}
 \mathcal E_n^{\rm off}
      &\le C_0+\sum_{j=1}^n t_j^2,\\
 \sqrt{\mathcal E_n(2^n)}
      &\le\sqrt{\mathcal E_n}\le C_0+
      \left(\sum_{j=1}^n s_j^2+
              \sum_{C\in\mathcal C}\frac{a_{n,C}^2}{\ell_C}\right)^{1/2}.
 \end{aligned}}\tag{630}
$$
右端一次未达量是**先求尾再平方**，不要求知道两条路径何时同步。第二行可以只对长度小于 $n$ 的额外周期加末项。

**证明。** 对 $b,b'$，考察两张第 1 至 $n$ 步的访问表的内积。非周期共同点数至多是各自留在 $\mathcal N$ 的步数之较小者。两条轨道留在 $\mathcal N$ 的时刻均为初段，故这个较小者恰为 $\sum_{j=1}^n1_{\mathcal N}(T^j b)1_{\mathcal N}(T^j b')$。乘 $w(b)w(b')$ 求和再用 (629) 得第一行。若需要，先按分量分开取各自的尾再平方求和，同样成立。

只去主环时，若没有共用的额外环或环长至少为 $n$，仍按留在主环外的初段计。若共用长度 $\ell<n$ 的额外环，在该环的访问时长分别为 $u,v$。环上内积至多 $uv/\ell+\min(u,v)$，用一表的最大单点次数不超过 $1+u/\ell$ 乘另一表的总次数，再交换两表即可。此前共同点数至多 $\min(n-u,n-v)$，合并至多 $n+uv/\ell$。此时两者始终留在主环外。按权求和，$uv/\ell$ 的总费用为 $a_{n,C}^2/\ell_C$。由 (628) 即得第二行。没有对环上相位预设均匀。

## 2　不识别任何周期的版本

令 $A_n$ 为全部正源在第 1 至 $n$ 步主环外的重复访问总权
$$
 A_n=\sum_b w(b)
    \sum_{\substack{1\le j\le n\\T^j b\ge3}}
       1_{\{\exists\,1\le i<j:T^i b=T^j b\}} .
$$
令 $s_{j,R},A_{n,R}$ 分别只计 $b\le R$ 的正源，$M_R=\sum_{b>R}w(b)\ll R^{-g_6}$。有
$$
 \boxed{\displaystyle
 \sqrt{\mathcal E_n}\le C_0+
 \left(\sum_{j=1}^n s_{j,R}^2\right)^{1/2}
       + A_{n,R}+n M_R .}\tag{631}
$$
每条低源轨道只保留各主环外点第一次访问，任意表对的内积至多是原来两边主环外时长之较小者。剩下的低源重复表用一次范数，高源表全部用一次范数。结合 (627) 即得。若给低源的权统一换成 $h_i$，可直接对截断表的原向量作变更，右端各低源量均用新权，另加 $n\|h_i-w\|_1$。

故取 $R=\lceil n^{8.8}\rceil,\ i=\lceil n^{1/10}\rceil$，只要沿一列有
$$
 \boxed{\displaystyle
 \frac1n\sum_{j=1}^n s_{j,R}(h_i)^2+
                 \frac{A_{n,R}(h_i)^2}{n}\longrightarrow0,}\tag{632}
$$
就有式 (221)。反向也成立。由 (221) 与 T110，所有点都到 1，主环外不会重复。$s_j\to0$ 由 $w$ 可和，$s_{j,R}(h_i)\le s_j+\|h_i-w\|_1$。式 (632) 是有限正和条件，未对它证明所需的消失。

## 3　只余一个单调尾的版本

由 (625) 与逐源单调性，
$$
 \boxed{\displaystyle
 s_j\downarrow d_0(1-p),\qquad
 [\text{式 (221) 消失}]\iff \liminf_j s_j=0 .}\tag{633}
$$
若 $s_j\to0$，任一额外周期分量将违反 (625) 及分量正下界，故 (630) 的重复项严格为零，首项的平均趋零。反向用 [原判据](../22-Balance/limits.md)。若不想用完全相同的固定权，可以在 $s_j$ 中取任意 $R_j\to\infty,\ i_j\to\infty$，只用 $b\le R_j$ 的 $h_{i_j}(b)$，绝对误差 $\le M_{R_j}+\|h_{i_j}-w\|_1$。这种任意慢截断只适用于 (633) 的极限或先排除额外环之后的第一行，不能替代 (631) 的 $nM_R$。

**强一些的充分条件。** 若 $\sum_j s_j^2<\infty$，则 $\sup_n\mathcal E_n<\infty$。例如对 $w$ 有正质量的截停点都能在 $O(b^\theta)$ 步内入主环且 $0<\theta<2g_6=0.1142$ 即足够，因为 $s_j\ll j^{-g_6/\theta}$。这不是已知的全局时间上界。该平方可和条件也未被证明是 (221) 所必需的。
