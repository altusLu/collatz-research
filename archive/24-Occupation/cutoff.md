# XXIV　T156–T157　未除回访数的原量再降幂

[总览](README.md) · [原多项式界](descent.md) · [间距证明](two-primes.md) · [稀疏末点](markers.md)

仍用 $P_n(y)=\sum_{T^nx=y}1/x$，$B_{n,R}=\{T^i x:x\le R,0\le i<n\}$，$F=E_{n,R}=\{y\ge3:y\notin B_{n,R}\}$。记 $L_F$ 为 $F$ 内最短周期，无则取 $\infty$。本页直接控制
$$
 E(n,R)=\frac1n\sum_{y\in F}P_n(y)^2,\qquad
 g=1-H_2(1/\log_2 3)+1/351=0.05289347566\ldots
$$
没有删去额外环点。强指数现在可由 [T154–T155](two-primes.md) 和 [T109](../23-Internal/separation.md) 在本库内推出。

## T156　把十二块计数用到任意位置的短区间

对 $m\ge1$，令 $M=2^m$，$l_m=m+\lfloor m/14\rfloor$。记
$$
 D'_m=\{M/2<u\le M:T^i u>M/2\ \ (1\le i\le l_m)\}.
$$
对任意实区间 $I$ 都有
$$
 \boxed{\#(D'_m\cap I)\ll \min\{M^{1-g},(1+|I|)^{1-g}\}.}\tag{412}
$$

**为什么与位置无关。** 取 $s=\min(m,\lceil\log_2(1+|I|)\rceil)$，$k=\lfloor s/14\rfloor$，$L=s+k$。小 $s$ 平凡。长为 $L$ 的字确定起点模 $2^L$。起点限制在 $I\cap(M/2,M]$ 意味着该余数的最高 $k$ 位落在至多两个预先给定的格内，允许绕过零。对 [T109 式 (265)](../23-Internal/separation.md) 的任一指定格，证明原封不动成立。具体地，记录和前后固定字确定平移量，每块格化损失小于一格，十二块总和的要求仍只落在至多 14 个连续格中。(269) 后的卷积估计对每格一致，故两格的总概率仍为 $O(2^{-0.99k})$。这里是按 $\alpha=1/\log_2 3$ 偏置的形式字质量。

实际起点在 $M/2$ 之上保持到 $L\le l_m$，因此
$M/2<T^L u\le M 3^{A_L(u)}2^{-L}\exp(2L/(3M))$。有 $A_L(u)\ge\alpha L-O(1)$，每个字的偏置质量至少 $c2^{-H_2(\alpha)L}$。同一余数在该区间最多对应一个起点。故计数上界为
$$
 C2^{H_2(\alpha)s-(0.99-H_2(\alpha))\lfloor s/14\rfloor}
 \ll 2^{(1-g)s},
$$
因为 $H_2(\alpha)<0.95$ 且 $0.04/14>1/351$。这一步没有对某一短区间内的真实字假设独立性。

### 原能量尾界

在 [T115 的证明](descent.md) 中，把第 $m$ 档下降预算改成 $l_m$ 并用 $D'_m$，总预算仍小于 $H=2(J+1)^2$。首次失败点之前的计数给 $\mu_m(u)\ll (H+1)^3/M$，并无改动。用 (412) 的整层界把 (284) 右端改成 $C(H+1)^3R^{-g}$。在 (285) 的每个短区间，再用 (412) 把 $O((Mn/R)^\theta)$ 改为 $O((Mn/R)^{1-g})$。由此
$$
 \boxed{\displaystyle
 E(n,R)\ll e^{C\sqrt{\ln R}}
 \left(\frac1{nR}+
 \min\left\{\left(1+\frac{n}{L_F}\right)R^{-2g},
             \frac{n^{\,2-g}}{R^{\,1+g}}\right\}\right).}\tag{413}
$$
第二项只在 $R\ge n$ 使用，第一项对所有 $R\ge3$ 成立。若在左边每项再除以 $r_n(y)$，第一项可直接改成 $R^{-2g}$。在普通平方和中，若只保留 $r_n=1$ 的点也有相同改进。

所以 $R=n^\beta$、$\beta>(2-g)/(1+g)=1.84929109\ldots$ 时，$E(n,R)=o(1)$。例如 $\beta=1.85$ 对**全部充分大的层数**适用。这里仍然只控制 $B_{n,R}$ 的补集。

## T157　只为下极限选择层数

取一列约分后的 $u/v$ 满足 $v\to\infty$ 且 $|u/v-\log_2 3|<1/v^2$。其存在可由抽屉原理得到。将 $0,\lambda,\ldots,Q\lambda$ 的小数部分放入 $Q$ 个等距区间，有 $1\le b\le Q$ 与整数 $a$ 满足 $|b\lambda-a|<1/Q$。约分后仍满足要求，$\lambda=\log_2 3$ 无理，故分母无界。

置 $R=v^2$。若 $y\in F$ 在周期 $l\le n$ 上，则它所在的环全部大于 $R$，否则从一个不超过 $R$ 的环点出发在 $l-1$ 步内可达 $y$。设该环一圈的奇输入数为 $a$，则
$$
 0<l/a-\lambda\le\frac{1}{3R\ln2}<1/v^2 .
$$
若 $l/a=u/v$，有 $a\ge v$。若不相等，$1/(av)\le|l/a-u/v|<2/v^2$。两种情形都有 $l>v/2$。周期大于 $n$ 时只需 $1+n/l<2$，所以在 (413) 的第一项可统一使用 $2+2n/v$。**没有**为所有 $R$ 主张相同的周期下界。

任取
$$
 \beta>\frac{1}{1/2+2g}=1.65074536\ldots,\qquad
 n_v=\left\lceil v^{2/\beta}\right\rceil .
$$
因 $n_v^\beta\ge v^2$，用 (413) 有
$$
 \boxed{\displaystyle
 E(n_v,n_v^\beta)\ll
 e^{C\sqrt{\ln v}}\left(\frac1{n_v v^2}
             +v^{-4g}+v^{\,2/\beta-1-4g}\right)=o(1).}\tag{414}
$$
例如 $\beta=1.651$。可依次只保留 $n_v$ 严格增长的项。每个 $u/v$ 的资格能用整数幂或对数有理区间判定。因为 (221) 只需要下极限，故等价于
$$
 \boxed{\displaystyle
 \liminf_v\ \frac1{n_v}
   \sum_{\substack{3\le y\le2^{n_v}\\ y\in B_{n_v,n_v^\beta}}}
                   P_{n_v}(y)^2=0 .}\tag{415}
$$
充分性由 (414)，必要性用 [T95](../22-Balance/limits.md) 的整个 $\mathcal E_n=o(n)$。右边每一层只需选出至多 $n_v^{1+\beta}$ 个末点。选择末点时缩小了起点范围，计算每个 $P_{n_v}(y)$ 仍须计入**所有**正整数原像。

**与外部输入的关系。** 不使用十二块计数时，直接把 $g$ 换回 $g_0$，同一分母选择仍给 $\beta>1/(1/2+2g_0)$。在两种版本中，证明都没有控制某个固定起点的轨道在 $B_{n,R}$ 内所占的质量。
