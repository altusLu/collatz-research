# XXIV　T165　原平方和在一条子列上只测少于平方根个末点

[总览](README.md) · [按到达权重筛选](screen.md) · [短周期总数](budget.md) · [两对数间距](logarithms.md) · [原目标](../22-Balance/limits.md)

保留 [T162](screen.md) 的有限选点规则，再单列一批有总数界的周期。仍用**全部正整数原像**计算 $P_n(y)$。记所得加权和为 $Q_n^\dagger$，互异的测点数为 $N_n^\dagger$。本页得到
$$
 \boxed{\displaystyle
 \left|\sqrt{\mathcal E_n/n}-\sqrt{Q_n^\dagger/n}\right|=o(1),
 \qquad N_n^\dagger=
 \begin{cases}
 O(n^{0.822}) &\text{所有层},\\
 O(n^{0.4614}) &\text{下表子列}.
 \end{cases}}\tag{436}
$$
这是加在**平方根**上的绝对误差，没有用 $r_n$ 除掉原量中的周期项。因 [T111](interval.md)，左边的 $\mathcal E_n$ 换成 $\mathcal E_n(2^n)$ 同样成立。

## 1　选择层数和测点

记 $\beta=1.0528=658/625$。两套参数分别为

| 适用范围 | $n$ | $R$ | $L$ | $Y$ |
|---|---|---|---|---|
| 全部 | 任意充分大 $n$ | $\lceil n^{1/(\beta+1/10)}\rceil$ | $R^{1/10}/2$ | $n^{10}$ |
| 子列 | $\lceil v^{\beta+1}\rceil$ | $v$ | $v/2$ | $n^5$ |

$v$ 遍历 $|u/v-\log_2 3|<1/v^2$ 的约分分母，取一列趋于无穷的分母即可。取
$$
 \theta=1/(2RL),\quad S=\lfloor n e^{-(\ln n)^{2/3}}\rfloor,
 \quad U=\lceil e^{(\ln n)^{3/4}}\rceil,\quad
 d=\lfloor n e^{-(\ln n)^{5/6}}\rfloor .
$$
充分大时 $U<R<L+R$、$1<L<S<n$。全部点去重，排除 1、2。

* 先走所有 $x\le R^2$，凡 **$x$ 自己在最小周期 $\ell_O\le L$ 的环上**，把该环最小点列为末点，权重 $\ell_O$。只要检查前 $\lfloor L\rfloor$ 步是否回到 $x$。
* 对余下的 $L<\ell_O\le S$ 的环，若从某 $x\le R$ 出发在前 $n$ 个时刻遇到，或 [式 (427)](screen.md) 的 $z_O>\theta\ell_O$，同样保留该环最小点和权重 $\ell_O$。上式的 $R,Y,\theta$ 使用本页参数。分数只须为实际遇到的环登记。
* 对去掉所有 $\ell_O\le S$ 的其余部分，在 $B_{n,U}$ 上照 [T160](sampling.md) 第二批规则补环、切成路径、按 $d$ 分块，测各块首点，给实际块长为权重。

令 $Q_n^\dagger=\sum w_y P_n(y)^2$。三批点都可有限产生，且充分大时均在 $[3,2^n]$，见 (428) 后同样的高度论证。涉及整数取整的长度若改成差一个单位，$S,U,d$ 的估计不变，$L$ 处用 $\ell_O\le L$ 的实数比较即可。

## 2　为什么第一批恰好能计入所有极短环

全层用 [式 (435)](logarithms.md)，$\ell_O\le L$ 蕴含 $\min O\ll R^{11/10}\le R^2$（充分大时含隐常数）。这批环数为 $o(L^{10\gamma})=o(R^\gamma)$，其中 $\gamma=1-g$。在子列直接用 [式 (433)](budget.md)，有 $\min O\le v^2$ 且环数为 $o(v^\gamma)$。子列版**不需要** (434) 的整数积分。两种情形都不需要估计从高处进入这批环的流量。取了代表点后，完整原像和会包括这部分流量。

第二批中从 $x\le R$ 遇到者至多 $O(R^\gamma)$ 个，由 (425) 前的最小起点计数。另由 (429)，用分数选出的环数至多
$$
 C R^{-g}/(\theta L)=2C R^{1-g}.
$$
第三批只有 $O(U(1+n/d))=n^{o(1)}$ 个。因为
$$
 \frac{\gamma}{\beta+1/10}<0.822,\qquad
 \frac{\gamma}{\beta+1}<0.4614,
$$
得到 (436) 的计数。**第一批按周期长度选，第二批按实际到达选。** 若按代替周期长度的粗略起点界 $R^2$ 来数第一批，会丢失上述收益。

## 3　直接核对未测部分的消失

记 $\mathcal F$ 为未保留的全部 $\ell_O\le S$ 的环上点。充分大时每个遗漏环的长度大于 $L$，没有从 $x\le R$ 在前 $n$ 个时刻遇到它的轨道，而且 $z_O\le\theta\ell_O$。这恰为 [式 (430)](screen.md) 证明所用的三个条件，因而
$$
 \boxed{\displaystyle
 \frac1n\sum_{y\in\mathcal F} P_n(y)^2
 \ll e^{C\sqrt{\ln n}}\left(n^{-1}
      +\frac{n}{2L R^{1+g}}+\frac nL\,Y^{-2g}\right)=o(1).}\tag{437}
$$
写 $2L=R^\alpha$，$\alpha=1/10$ 或 1。由于 $n\asymp R^{\beta+\alpha}$，中项的 $R$ 幂次是 $\beta-1-g<-0.000093$。末项在两种情形中的幂次分别为 $(\beta+1/10)(1-20g)-1/10<0$ 和 $(\beta+1)(1-10g)-1<0$。缓慢趋零仍足以吸收 $e^{C\sqrt{\ln n}}$。这些幂次只用于遗漏的短周期。

其余遗漏项和取样误差由 [式 (423)–(424)](sampling.md) 的证明控制，那里对互异整圈的估计与所选环数无关。也可对总误差给出一个速率。对第三批的遗漏项用 (413) 的第一项开方，得
$\ll\exp(C\sqrt{\ln U}+\tfrac12(\ln n)^{2/3}-g\ln U)$。
取样的三项误差至多
$$
 C\left(\sqrt{S/n}+\sqrt{dU/n}(1+n/S)
       +(1+\sqrt S)e^{C\sqrt{\ln n}}/\sqrt n\right).
$$
加上 (437) 的平方根，各项均为 $O(\exp(-c(\ln n)^{2/3}))$，其中 $c>0$。不声称常数和起始层数已数值化。

## 4　式 (221) 还剩下什么

特别地，取 $n=\lceil v^{1283/625}\rceil$，有
$$
 \boxed{\displaystyle
 \sqrt{\frac{\mathcal E_n(2^n)}n}
 \le\left(\frac1n\sum_{y\ {\rm 所测}}w_y P_n(y)^2\right)^{1/2}
          +C e^{-c(\ln n)^{2/3}}.}\tag{438}
$$
反向也有同一误差。用 [式 (385)](integer.md) 的 $I_n$ 可进一步将右侧第一项上界为
$$
 \frac{121}{81}\left(
 \sum_{y\ {\rm 所测}}\frac{w_y I_n(y)^2}{n4^ny^2}
 \right)^{1/2}
$$
且不加 $121/81$ 时给出该项的下界，见 [式 (400)](sharper.md)。因此这一个有限整数检验沿子列的下极限等于零，仍与 (221) 的消失等价。必要性使用 (221) 的全序列结论。

目前只证明了**所测集合外的误差**趋零。如果存在任一固定额外周期，最终必被第一批保留，其一个代表就有 $P_n(y)/n\to d_0 q_C/\ell_O>0$。若存在逃逸分量，第三批也不能省略。式 (438) 的右端主项仍待证明消失。这里控制了需要计算完整逆像和的不同末点数，未给出次线性的整个算法。
