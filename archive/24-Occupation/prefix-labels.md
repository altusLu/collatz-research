# XXIV　T205　同前缀两端的分量分布趋于乘积

[本轮总览](README.md) · [联合检验](prefix-limit.md) · [统一速率](density-rate.md) · [原 T77 与式 (108)](one-scale.md) · [原 T43](../15-Tails/transfer.md)

本页的**乘积是推出来的极限**。样本先取一个完整低位类，再在类内独立重抽商。两端有长达线性比例的相同奇偶字，后续的奇偶位没有被假定成独立位。所得结论针对分量标签，不能把两条路径的任意统计量相乘。

设 $N\to\infty$，$0\le k\le(1-\epsilon)N$，$\epsilon>0$ 固定。取 $c\in[1,2^k]$ 等权，$t,t'$ 独立均匀取自 $0,\ldots,2^{N-k}-1$，与 $c$ 独立。令
$$
 x=c+2^k t,\quad x'=c+2^k t',\qquad
 \pi_c(C)=\Pr(C(x)=C\mid c),\quad \nu(C)=q_C=d(C).
$$
$C(x)$ 表示轨道分量，允许异时相遇。$\nu$ 是在可数分量集上的概率测度。则对某个 $\gamma>0$，
$$
 \boxed{\begin{aligned}
 \mathbb E_c\, d_{\rm TV}(\pi_c,\nu)&\ll_\epsilon N^{-\gamma},\\
 d_{\rm TV}\!\left(\mathcal L(c,C(x),C(x')),
       \mathcal L(c)\otimes\nu\otimes\nu\right)
     &\ll_\epsilon N^{-\gamma}.
 \end{aligned}}\tag{530}
$$
这里总变差取半个一范数。特别是对**每个固定**非主分量 $D$，若存在，有
$$
 \boxed{\displaystyle
 \mathbb E_c\,\pi_c(C_1)\pi_c(D)=p q_D+O_\epsilon(N^{-\gamma}),
 \qquad p q_D\ge c_0/\min D>0.}\tag{531}
$$
常数 $c_0>0$ 由 [T110](../23-Internal/bridge.md) 给出。指数量级和门槛均未数值化。对分量的并集也可统一取误差。

## 1　给一个分量标签的二次平均

取任何不变指标 $F$，密度 $\rho$。用 [式 (525)](prefix-limit.md) 取 $f(a,y)=F(y)$，可任选足够的后续步数。此时 $H_c=\mathbb E(F(x)\mid c)$，而 $H_a^*=\phi_F(M+\lambda a)$。因 $M=N-k\ge\epsilon N$，由 [式 (528)](density-rate.md) 有某个 $\gamma_1>0$ 使
$$
 \boxed{\displaystyle
 \mathbb E_c|\mathbb E(F(x)\mid c)-\rho|^2
        \ll_\epsilon N^{-\gamma_1}.}\tag{532}
$$
常数对不变指标一致。只需极限时，可直接用 (172) 得到 $o(1)$，不需要 (527)。注意这里消失的是**不同类的指标均值之间的方差**。类内二值方差的平均反而趋于 $\rho(1-\rho)$。

## 2　同时放入所有分量

对最小元 $\le R$ 的有限批分量，给每个分量一个独立的符号 $\sigma_C=\pm1$，等权。取 $F$ 为符号为正的这些分量之并的指标，以及符号为负者之并的指标，各用一次 (532)。用差的平方至多为两平方和的两倍，再对符号取平均，交叉项恰为零。于是
$$
 \mathbb E_c\sum_{\min C\le R}|\pi_c(C)-q_C|^2\ll_\epsilon N^{-\gamma_1}.
$$
这些人工符号只用来展开确定向量的平方和。由柯西不等式，一范数的这部分平均至多 $O_\epsilon(\sqrt R N^{-\gamma_1/2})$。余下部分总质量至多
$\Pr(x\in G_R)+d(G_R)\ll R^{-g/2}$，由 (529)。取 $R=\lfloor N^{\gamma_1/2}\rfloor$，得 (530) 第一行。若只问定性极限，逐个固定分量作有限求和后再令尾量趋零也可以。

给定 $c$，起点的抽样给 $\mathcal L(C(x),C(x')\mid c)=\pi_c\otimes\pi_c$。乘积总变差至多 $2d_{\rm TV}(\pi_c,\nu)$。混合后仍可保留 $c$，得第二行。性质 (531) 由测试单个有向分量对即得。任意固定个数的类内独立重抽也有同样结论，损失至多为个数乘第一行的误差。

## 3　方向与适用范围

* 若 $D$ 存在，由 (530) 甚至有占比趋于 1 的类同时满足 $\pi_c(C_1)\ge p/2,\ \pi_c(D)\ge q_D/2$。因此，单靠长前缀把固定的两个分量分配到不同类的设想走不通。要在正号证明长期不共存，仍要用算术性质排除 $D$ 本身。
* 允许 $k/N$ 接近任意固定的 $1$ 以下的数，包括原始约 $0.52$。没有得到 $N-k=o(N)$ 的一致结论，也不能由 (530) 推断指定的单一例外类，例如 $c=1$，满足相同的估计。
* 既可用 (530) 处理随尺度变化的分量对事件，也可把它用于任何预先确定的有界分量统计量。若两端商间有固定的仿射关系，则条件乘积抽样不成立，必须另作比较。[相邻对](edge-test.md) 的分歧是更小的量级。
