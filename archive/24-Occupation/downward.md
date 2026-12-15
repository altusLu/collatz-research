# XXIV　T252　原平方和的所有下降幅度之和有限

[本轮总览](README.md) · [入口与余项](entrance-law.md) · [原二阶差](differences.md) · [归一化的变化](ratio-variation.md)

令 $E_n=\mathcal E_n^{\rm off}=\sum_{y\in\mathcal N}P_n(y)^2$，$\mathcal N$ 为全部非周期点，包含主分量内的非周期点。仍令 $L_n=\sum_{j=1}^n U^j w$，$L_0=0$。记 $\nabla a_n=a_{n+1}-a_n$。本页证明
$$
 \boxed{\begin{aligned}
 &\sum_{n\ge0}\left|\nabla\left(E_n-
                      \|1_{\mathcal N}L_n\|_2^2\right)\right|<\infty,\\
 &\sum_{n\ge0}(E_n-E_{n+1})_+<\infty,\qquad
   \sum_{n\ge0}(\mathcal E_n-\mathcal E_{n+1})_+<\infty .
 \end{aligned}}\tag{653}
$$
同样适用于最后一项换成 $\mathcal E_n(2^n)$。上界允许有额外周期，也允许有逃逸。这比仅知道二阶差绝对可和更强，但没有断言原量终将单调。

## 1　逐个控制交叉项的总变差

以下内积和范数只看 $\mathcal N$。由 (627)，$P_n=Q_n+L_n+J_n$，其中 $J_n=\sum_{i<n}U^{n-i}r_i$，$\sum_i\|r_i\|_1<\infty$。把 $Q_n$ 换成 $Q$ 造成的平方误差按时间绝对可和，因 (623) 乘 $O(1+n)$ 仍可和。绝对可和序列的总变差有限。下文只看固定 $Q$。

* $\|Q\|^2$ 为常数，$\langle Q,L_n\rangle$ 不减且有界，由 (629) 的证明。$\sum_n|\langle Q,J_n\rangle|<\infty$，因为对每个 $i,b$，从 $b$ 出发在非周期点上不重复，沿途 $Q$ 之和一致有界，乘 $|r_i(b)|$ 再相加即可。
* 展开 $\|J_n\|^2$。对固定 $i,b,i',b'$，时间系数为
$$
 1_{\{n>\max(i,i'),\ T^{n-i}b=T^{n-i'}b'\in\mathcal N\}} .
$$
这是一个整数区间的指标，允许空区间或无穷尾。因为同步相等后继续同步，一旦入环就不再是非周期点。总变差至多 2。全部系数绝对值之和至多 $(\sum_i\|r_i\|_1)^2$。
* 展开 $\langle L_n,J_n\rangle$，固定 $b,b',i$ 的时间因子为
$$
 1_{\{n>i\}}\sum_{j=1}^n
            1_{\{T^j b=T^{n-i}b'\in\mathcal N\}} .
$$
每个 $n$ 至多有一个合格的 $j$。一旦出现，随 $n$ 每前进一步，$j$ 增加 1 仍在范围内，直至进入周期。故也是区间指标，系数的绝对和至多 $d_0\sum_i\|r_i\|_1$。

因此第一式成立，且可把 $\mathcal N$ 换成任意完整分量之并的非周期部分。因 $L_n$ 逐点不减，第二行首式随即成立。

## 2　把额外环放回去

在完整主分量外，$T$ 把所有点都送回主分量外。对非负权使用 $(\sum a_i)^2\ge\sum a_i^2$，故该部分完整平方和逐步不减。对主分量只留非周期点，刚才的证明适用。二者相加给 (653) 末式。$2^n$ 截断的误差按时间绝对可和，见 [T111](interval.md)。

## 3　每一次正增长来自哪一对路径

从 $b,c\in B^\times$ 出发，均只计正时间。如果两条轨道没有共同的非周期点，置 $I(b,c)=\varnothing$。否则按路径次序取第一个这样的点 $y=T^i b=T^j c$，$i,j\ge1$。共同部分是一条路径，直到进入任意环即止。令 $h$ 为这段的点数，可以是无穷，定义
$$
 I(b,c)=[\max(i,j),\ \max(i,j)+h)\cap\mathbb N .
$$
因非周期点不重复，定义中的次序对两边一致。每对路径截至 $n$ 的表内积正是 $\#(I(b,c)\cap[1,n])$。于是有某个实序列 $\epsilon_n$ 满足
$$
 \boxed{\displaystyle
 E_n-E_{n-1}
   =\sum_{b,c}w(b)w(c)1_{\{n\in I(b,c)\}}+\epsilon_n,\qquad
 \sum_{n\ge1}|\epsilon_n|<\infty .}\tag{654}
$$
无限区间恰好对应同一个逃逸分量中的两点。令 $n\to\infty$ 即恢复 (462) 的极限 $d_0^2\sum_{\mathcal X}q_C^2$。即使小 $n$ 有下行波动，所有这些波动加在一起也不能长期抵销一批无限区间。
