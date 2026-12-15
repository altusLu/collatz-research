# XXIV　T168　直接对原归一化平方和给出加性上界

[总览](README.md) · [整圈投影](projection.md) · [筛选参数](short.md) · [原目标](../22-Balance/limits.md)

取 [T165](short.md) 表中任一套 $n,R,L,Y,\theta$。这次把第二批的上限改成 **$S=n-1$**，不再取第三批。具体地，先保留所有最小周期 $\ell_O\le L$ 的额外环，再保留 $L<\ell_O<n$ 中从小源 $x\le R$ 在前 $n$ 个时刻遇到的，或 [到达权重 (427)](screen.md) 超过 $\theta\ell_O$ 的。记所取环为 $\mathcal A_n$。所有访问都按真实的正整数轨道。令
$$
 J_{n,R}=\frac1n\sum_{O\in\mathcal A_n}\ell_O
    \big(P_n(\min O)+c_{n,R}(O)\big)^2 ,
$$
其中 $c_{n,R}$ 是 [式 (441)](projection.md) 之前给出的有限正向修正。另一项 $B_{n,R}^{\perp}$ 由 [T166](projection.md) 的有限正源给出。则
$$
 \boxed{\displaystyle
 \left|\frac{\mathcal E_n(2^n)}n-B_{n,R}^{\perp}-J_{n,R}\right|
     \le C\exp[-c\ln^2(2+\ln n)] .}\tag{442}
$$
对 $\mathcal E_n/n$ 也成立。两项均非负。沿 $n=\lceil v^{1283/625}\rceil$ 只需 $O(n^{0.4614})$ 个完整逆像和，全层版本只需 $O(n^{0.822})$ 个。**全部都在周期点上**。非周期点及很长的环通过 $B_{n,R}^{\perp}$ 估计，无须计算任何这类点的 $P_n(y)$。

**证明。** [式 (437)](short.md) 的证明只用遗漏环长 $\ell_O\le n$、$\ell_O>L$、分数条件和从低源未遇四个事实，未用 $S=o(n)$。最后一个限制在 T165 中是为取样误差而设，整圈投影已经代替那一步。因此对未选中的 $\ell_O<n$ 的全部环，由柯西不等式，
$$
 \frac1n\sum_{O\in\mathcal O_n\setminus\mathcal A_n}
   \ell_O\bar P_{n,O}^2
 \le\frac1n\sum_{O\in\mathcal O_n\setminus\mathcal A_n}
                \sum_{y\in O}P_n(y)^2
 \ll n^{-\delta}
$$
对某个 $\delta>0$ 成立。(429) 的计数未变，且最小代表仍不超过 $(Y+1)(3/2)^n$ 或 $R^2$。其余环点不必受 $2^n$ 限制。先对 $\mathcal E_n/n$ 使用 (439)–(441)，再用 [T111](interval.md) 的指数尾。因为 $R$ 为 $n$ 的固定正幂量级，所有误差均可并入 (442)。

### 直接计算的含义

* 计算 $B_{n,R}^{\perp}$ 时，可在小源的访问表内逐点扣除整圈均值平方乘环长。完整的同一环只扣一次，未访问点也算入环长。计算 $c_{n,R}$ 则使用另一张权重表，以 $\kappa(x)$ 替代正源，并加 $1/y$。两张表均只需 $O(R)$ 个源。判定周期和筛选候选还需额外前移，按字面扫描至 $Y$。
* [式 (387)](integer.md) 可用于每个代表。先以多项式近似 $P_n(\min O)$，再加上 $c_{n,R}(O)$。这个修正可正可负，不能直接以 (400) 的夹逼因子乘整个 $J_{n,R}$。取 [式 (401)](sharper.md) 的次数 $N=\lceil 2\log_{10}(n+1)\rceil$ 时，逐点相对误差为 $O(n^{-2})$。由 (441) 的第一式和 $\sum_{O\in\mathcal O_n}\ell_O \bar P_{n,O}\ll n$，修正后的向量在权重 $\ell_O$ 下的范数为 $O(n)$。原代表向量也有此界，因每条环的 $P_n$ 振幅平方在不同环上相加为 $O(1)$。后者由 (441) 第一式取 $R=3$ 并对最大、最小代表各用一次，$Z_{n,3}$ 部分只需 $\sum_{y\ge3}y^{-2}<\infty$ 和有限源在每条环上的振幅至多 1。故平方并除以 $n$ 后至多再损失 $O(1/n)$。
* 若愿意在辅助正向表内增加源数，可把 (440)–(441) 中的 $R$ 单独改为 $R'=\lceil\exp(\exp((\ln n)^{2/3}))\rceil$。保持筛选的 $R$ 不变。此时 $\eta(R')$ 比任意固定负幂小，而 $\ln(2R')=n^{o(1)}$。所以 (442) 的误差可改成 $O(n^{-\delta'})$，$\delta'>0$。例如由 (437) 的显式指数两组均可取 $\delta'=1/30000$。这个版本的辅助源范围超过任意固定多项式，不能当作同等计算成本。

### 尚需证明的两项

由 (440) 及 [式 (220)](../22-Balance/limits.md)，在两套参数下均有
$$
 \boxed{\displaystyle
 \lim_n B_{n,R}^{\perp}=d_0^2\sum_{C\ {\rm 逃逸}}q_C^2,\qquad
 \lim_n J_{n,R}/n=d_0^2\sum_{C\ne C_1,\ C\ {\rm 周期}}
                    q_C^2/\ell_C .}\tag{443}
$$
第二式右边若为零，由 [T110](../23-Internal/bridge.md) 排除所有额外周期，此时 $J_{n,R}$ 逐层为零。故原目标等价于第一式和第二式的右边同时为零。假如某一层的筛选没有发现任何环，只能在该层将 $J_{n,R}$ 置零，不能据此取消随后层的筛选。
