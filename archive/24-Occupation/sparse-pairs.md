# XXIV　T185–T186　每个时刻只留至多 R 个分叉的幂次误差

[本轮总览](README.md) · [原像短区间](interval.md) · [首次下降](descent.md) · [总变差](variation.md) · [双线性界](differences.md) · [首达对](first-pairs.md)

以下用 $R\ge3$，$\gamma=1-g$，$g$ 来自 (412)，$g_0=1-H_2(1/\log_2 3)$。取
$$
 \beta=\frac{g}{2-g}>0.027,\qquad
 \varepsilon_R=e^{C\sqrt{\ln R}}R^{-\beta}.
$$
这里 $C$ 是绝对常数，可按有限次估计增大。$n\ge1$ 可取无穷。用
$$
 U_{R,n}=\{T^j x:1\le x\le R,\ 0\le j<n\},\qquad
 A_n(y)=1/y+\sum_{0\le j<n}|\nabla f_j(y)|
$$
记录低起点的可达点，以及截至第 $n$ 层的变差。$A_\infty=A$ 如 [式 (478)](differences.md)，$U_{R,n}$ 与早先的 $B_{n,R}$ 相同。注意一个时刻的差别，$A_n$ 支配 $f_n$，而 $U_{R,n}$ 只走到 $n-1$。

## T185　低起点未到达处的统一上界

在 (479) 所用范数下，
$$
 \boxed{\displaystyle
 \|1_{U_{R,n}^c} A_n\|_*\ll\varepsilon_R
       \qquad(1\le n\le\infty).}\tag{484}
$$
这次误差是关于 $R$ 的负幂，可对任意满足 (475) 的测试求和。即使 $n$ 很大也不在右边付 $n$。

### 1　只需看尚未触及低区的路径

固定满足 (475) 且 $D=1$ 的 $w$。在 $U_{R,n}$ 外有 $y>R$。用 [式 (477)](variation.md) 展开。初值和一次回返修正由 $\sum_{y>R}w(y)/y\ll R^{-g}$ 控制。令
$$
 J=\lceil e^{K\sqrt{\ln R}}\rceil,\qquad Q=2^J,\qquad H=2(J+1)^2 ,
$$
取绝对 $K$ 足够大使 $J>\log_2 R$ 且 $\eta(Q)\ll R^{-3}$。由 (476)，所有 $x>Q$ 的段在本范数下合计至多 $O(R^{-3})$。余下可以对源取绝对值，代价 $O(1/x)$。若 $H_y(x)=j<n$ 且 $y\notin U_{R,n}$，则从起点到这一刻**每个状态都大于 $R$**。这里使用 $j<n$，没有将 $T^n x=y$ 混进来。因而只需估计
$$
 \sum_{R<x\le Q}\frac1x
    \sum_{\substack{y\in\mathcal R(x)\\
          H_y(x)<\tau_R(x)}}w(y),\qquad
 \tau_R(x)=\inf\{j\ge0:T^j x\le R\}.
$$

### 2　首次失败以后不再按步数收费

按 [T115 式 (284)](descent.md) 的原始 $m$ 步版本，从 $m=J$ 向下到 $\lfloor\log_2 R\rfloor+1$。在 $M=2^m$ 档，若未到低区，首次进入 $[1,M]$ 时处于 $(M/2,M]$，便用至多 $m$ 步找下降至 $M/2$ 的时刻。已在 $[1,M/2]$ 时直接跳过，若已到 $[1,R]$ 就结束。可以在最后一档继续估计至 $M/2$，这只多计非负项。到首个失败档为止，每个档的入点时间均不超过 $H$。固定档和入点 $u$，起点倒数和至多
$$
 C(H+1)^3/M.
$$
这正是 (284) 第一式的证明，只用进入 $[1,M]$ 前的输入都大于 $M$，与该档后来是否失败无关。第一次失败的点数由 (280) 整档界控制，故到过首次失败档的源总权重至多 $C(H+1)^3 R^{-g_0}$。这些源自失败起的所有不同点合计每条至多 1，因 (475) 第一式，允许永远不再下降。

### 3　成功下降前的上冲要另估

对尚需计算的每个档，固定 $0\le j<m$，只保留 $u\in(M/2,M]$ 在这 $j$ 步的输入均大于 $M/2$ 的情况。当 $T^j u=y\le M^{1+\beta}$ 时，给定 $y$ 及奇步数 $a$，由 [式 (274)](interval.md) 有
$$
 u\le 2^j y/3^a\le u\,e^{2j/(3M)} .
$$
对应整数 $u$ 至多 $C(j+1)$ 个。对 $a$ 相加后，每个 $y$ 至多有 $C(j+1)^2$ 个原像。故这些 $u$ 的 $w(T^j u)$ 总和至多 $C(j+1)^2 M^{\gamma(1+\beta)}$。

对 $T^j u>M^{1+\beta}$ 者，由同一估计必有 $3^a2^{-j}\gg M^\beta$。放大到 $1\le u\le M$ 的完整块时有精确恒等式
$$
 \frac1M\sum_{1\le u\le M}3^{A_j(u)}2^{-j}=1\qquad (j\le m).
$$
每个 $j$ 位字恰出现 $M/2^j$ 次。故上冲者个数至多 $CM^{1-\beta}$，逐个用 $w\le1$。没有在经过筛选的入点上直接使用无条件字分布，也没有在 $j>m$ 套这个等式。

乘上每个入点的 $(H+1)^3/M$，再对步数和各档相加，因 $\gamma(1+\beta)=1-\beta$ 且 $g_0>\beta$，总量为
$$
 \ll (H+1)^3\left(R^{-g_0}+\sum_{2^m>R}(m+1)^3\,2^{-\beta m}\right)
       \ll \varepsilon_R.
$$
这估计了成功档上的全部访问，便是有界初值以外最后一项，证完 (484)。若需只用初等下降版本，将 (475) 中 $g$ 改为 $0.049$ 并相应调整 $\beta$ 即可。

## T186　有限前移筛出真正的两侧相遇

置
$$
 \mathcal J_{R,n}=\{k\ge1:a_k,b_k\in U_{R,n}\}.
$$
则
$$
 \boxed{\begin{aligned}
 \#\mathcal J_{R,n}&\le\lfloor R\rfloor,\\
 \sum_{k\notin\mathcal J_{R,n}} A_n(a_k)A_n(b_k)&\ll\varepsilon_R,\\
 \sum_{k:\ a_k,b_k\notin U_{R,n}} A_n(a_k)A_n(b_k)&\ll\varepsilon_R^2 .
 \end{aligned}}\tag{485}
$$
第一行对有限 $n$ 的证明是将每个 $u\in U_{R,n}$ 连一条边到 $Tu$，把最后一步的像也补为顶点。入度零者至多 $\lfloor R\rfloor$ 个，因其余点从前一步进入。出度至多 1，入度至多 2。由边数不超过顶点数，入度 2 的点不超过入度零的点。每个入选的 $k$ 给一个不同的入度 2 点。对于 $n=\infty$，由单调取并即得。第二行用 (479) 和 (484)，一侧限制到补集，另一侧用 $A$。第三行两侧都用 (484)。

由此得到直接的逐层上界
$$
 \boxed{\begin{aligned}
 0\le W_n-\left(2\sum_{k\in\mathcal J_{R,n}}
     f_n(a_k)f_n(b_k)-f_n(4)^2\right)&\ll\varepsilon_R,\\
 0\le W-\left(2\sum_{k\in\mathcal J_{R,\infty}}
     m(a_k)m(b_k)-m(4)^2\right)&\ll\varepsilon_R .
 \end{aligned}}\tag{486}
$$
$W_n$ 包含完整首达层，$W$ 为 [式 (466)](first-pairs.md) 的极限。第一行用有限轨道选点，至多读取 $2\lfloor R\rfloor+1$ 个完整首达层。第二行的点集虽有限，未给出识别全部点的停止时限。实际可以用第一行配任意慢增的 $R(n)$，对有限层测得的差证下极限不正便足够。与 [式 (464)](mergers.md) 不同，(486) 给一致的误差阶，但采用去回返量。未扣回返时，固定的短额外周期会重新放大误差。

**保留和遗漏的交界。** 若 $[1,R]$ 的轨道均已证在主分量内，则 $U_{R,\infty}\subseteq C_1$，任何非主分叉的**两支**都没被访问。此时 (469) 与 (485) 第三行给 $W\ll\varepsilon_R^2$。这仍是固定 $R$ 的上界，不能由一个有限范围推出 $W=0$。对这一特殊情形可进一步省去上冲损失。
