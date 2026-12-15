# XXIV　T163　所有周期共用的倒数和上界

[总览](README.md) · [坏点短区间](cutoff.md) · [单条路径](grid.md) · [周期筛选](short.md)

令 $\mathcal P$ 为所有正周期点的并，每个周期只取一圈，不计入通往它的树。仍用
$$
 g=1-H_2(1/\log_2 3)+1/351,\qquad \gamma=1-g .
$$
若 $O$ 是一个最小周期，记圈长为 $\ell_O$，奇数步数为 $a_O$，一圈的对数修正为
$$
 \delta_O=\ell_O\ln2-a_O\ln3
   =\sum_{y\in O,\ y\ {\rm 奇}}\ln\left(1+\frac1{3y}\right)>0 .
$$
则
$$
 \boxed{\displaystyle
 \sum_{y\in\mathcal P}y^{-\gamma}<\infty,\qquad
 \sum_O\delta_O^\gamma<\infty .}\tag{432}
$$
尤其是 $\sum_{y\in\mathcal P,\ y>R}1/y=o(R^{-g})$。这里允许有任意多个环，包括主环。不能对每条环各使用一次 [式 (394)](grid.md) 后再求和。

## 1　下降成功时在整批环内转移

先取任意有限批完整的环，点集为 $B$，置 $S_B=\sum_{y\in B}y^{-\gamma}$。在 $M/2<y\le M=2^m$ 中，若有 $1\le j\le l_m=m+\lfloor m/14\rfloor$ 使 $T^j y\le M/(2m^4)$，取第一个这样的 $j$。则
$$
 y^{-\gamma}\le m^{-4\gamma}(T^j y)^{-\gamma}.
$$
因为 $T$ 在 $B$ 上是置换，同一个 $m,j$ 下的右端目标全不相同。对 $m\ge m_*$ 求和只花
$\sum_{m\ge m_*}l_m m^{-4\gamma} S_B\le S_B/2$，其中 $m_*$ 是充分大的固定数。指数 $4\gamma>2$ 足够。若只取各环的一截，这个吸收步骤不能直接使用。

## 2　下降失败时只数不同整数

对剩余的 $y$，用 [T156](cutoff.md) 的证明，将过线高度从 $M/2$ 改为 $M/(2m^4)$。所有输入都高于新阈值，故
$$
 M/(2m^4)< T^{l_m}y
 \le M\,3^{A_{l_m}(y)}2^{-l_m}\exp(2m^4 l_m/(3M)).
$$
以 $\alpha=1/\log_2 3$ 记，得 $A_{l_m}(y)\ge\alpha l_m-O(\ln m)$。按参数 $\alpha$ 对形式字加权，单字质量至少 $m^{-C}2^{-H_2(\alpha)l_m}$。起点限制仍只占一个长 $2^m$ 的格，故 [式 (265)](../23-Internal/separation.md) 的任意格版本给出失败点数至多
$$
 C m^C\,2^{H_2(\alpha)m-(0.99-H_2(\alpha))\lfloor m/14\rfloor}.
$$
因 $H_2(\alpha)<0.95$ 且 $0.04/14>1/351$，此数为 $O(2^{(\gamma-c)m})$，其中 $c>0$ 可以很小。这是必须保留指数余量的地方。若只将 (412) 最终的幂直接代入，按层求和不够。

这一批的 $y^{-\gamma}$ 之和至多 $C'\sum_{m\ge m_*}2^{-cm}$，与所选周期无关。小于 $2^{m_*}$ 的点直接加上。故 $S_B\le S_B/2+O(1)$。对所有有限批取上确界得第一式。由 $0<\gamma<1$，
$$
 \delta_O^\gamma\le 3^{-\gamma}
          \sum_{y\in O,\ y\ {\rm 奇}}y^{-\gamma},
$$
得第二式。

## 3　用逼近分母数短周期

对 $t\downarrow0$，由 (432) 有
$$
 \#\{O:\delta_O\ge t\}=o(t^{-\gamma}).
$$
先删去固定有限批环使余和任意小，再乘 $t^\gamma$ 即证。取约分后 $|u/v-\log_2 3|<1/v^2$，$v\to\infty$。对于 $\ell_O\le v/2$，有 $1\le a_O\le v/2$，故 $\ell_O v-a_O u$ 是非零整数。由三角不等式，
$$
 \delta_O\ge \ln2\left(\frac1v-\frac{a_O}{v^2}\right)
      \ge\frac{\ln2}{2v}.
$$
从而
$$
 \boxed{\displaystyle
 \#\{O:\ell_O\le v/2\}=o(v^\gamma),\qquad
 \min O\le v^2 \quad(\ell_O\le v/2).}\tag{433}
$$
最后一项用 $\delta_O\le a_O/(3\min O)$。分母子列的存在见 [T157](cutoff.md)。这个界同时数了**所有**满足长度限制的环，因而即使从很高处很晚才落到其中一个，也只需为该环保留一个末点。无子列限制的版本见 [T164](logarithms.md)。

**边界。** (432) 对点集的结论也可用于任意 $T$ 为置换且由有限批完整周期穷竭的集合。不能把非周期前驱放进 $B$，也不能把 $\sum_O\delta_O^\gamma$ 换成 $\sum_O q_O^\gamma$，后者里的 $q_O$ 会计入整个吸引域。
