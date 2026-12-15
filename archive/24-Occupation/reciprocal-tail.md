# XXIV　T247　显式倒数表直接夹住未除回访的原平方和

[本轮总览](README.md) · [固定正源](entrance-law.md) · [倒数上下界](entrance-weight.md) · [首个未降档点](stopped.md) · [只在截停点之间走](induced.md)

取 $\theta(b)=1_{B^\times}(b)/b$ 和 $\theta_3(b)=\ln^3(2b)\theta(b)$。这些正源按 [式 (621)](stopped.md) 逐点判定，质量有限。设
$$
 D_n(a)=\sum_{j=1}^n U^j a,\qquad
 X_n(a)=\|1_{\{y\ge3\}}D_n(a)\|_2 .
$$
这里 $D_n$ 是前移求和算子。每条源轨道在同一末点的所有出现都相加再平方。

## 1　比较整个时钟

有
$$
 \boxed{\displaystyle
 c X_n(\theta)\le \sqrt{\mathcal E_n}
       \le C(1+X_n(\theta_3)).}\tag{639}
$$
下界由 (635)，上界用 (627)、(637) 及正性。若右边只跑 $b\le R$，则另加 $C n R^{-g_6}$，因为 (621) 的严格余量可以吸收三次对数。若左边也只跑 $b\le R$，且 $(R+1)(3/2)^n\le2^n$，那么左边直接给 $\sqrt{\mathcal E_n(2^n)}$ 的下界。上侧可以把 $\ln^3(2b)$ 换成 $(1+\lceil\log_2 b\rceil)^3$，只需有理数运算。

## 2　只数未达起点

定义
$$
 d_j(R)=\sum_{\substack{b\in B^\times,\ b\le R\\ T^j b\ge3}}\frac1b,
 \qquad d_j=d_j(\infty),\quad
 F(t)=t(1+\ln_+(1/t))^3\ (t>0),\quad F(0)=0 .
$$
$F$ 在零点连续，但全域不单调，下列估计无需在全域用它的单调性。有
$$
 \boxed{\begin{gathered}
 c\,d_j\le s_j\le C F(d_j),\qquad
 c\,d_j(R)\le s_j\le C\big(F(d_j(R))+ R^{-g_6}\big),\\
 0\le d_j-d_j(R)\ll R^{-g_6},\qquad
 d_j\downarrow d_\infty=\sum_{\substack{b\in B^\times\\H(b)=\infty}}\frac1b .
 \end{gathered}}\tag{640}
$$
事实上，对任意 $S\subset B^\times$，设 $t=\sum_{b\in S}1/b$。小 $t>0$ 时在 $M=t^{-1/g_6}$ 截断，以下的 $\theta_3$ 总量至多 $t\ln^3(2M)$，以上用 $O(M^{-g_6})$。$t=0$ 时为空集，$t$ 远离零时用总质量。结合 (637) 即得。高于 $R$ 的部分可以单独用 (625)。

因而任给预先指定的 $R_j\to\infty$，哪怕 $R_j$ 增长得极慢，都有
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \quad\Longleftrightarrow\quad
 \liminf_j d_j(R_j)=0 .}\tag{641}
$$
**上界方向。** 由 (640) 得 $s_j\to0$，任一额外环将留下一份固定正质量，因而不可能存在。由 (630) 的第一行直接给
$$
 \boxed{\displaystyle
 \mathcal E_n\ll 1+\sum_{j=1}^n
      \left(F(d_j(R_j))^2+R_j^{-2g_6}\right)
      \qquad\text{仅假设没有额外环}.}\tag{642}
$$
在 (641) 右侧条件下，$d_j(R_j)$ 有极限且为零，故上界为 $o(n)$。反向由 (633) 与 (640)。不先排除额外环时，(642) 必须加回周期项，或使用 (639)。不能用极慢截断直接删掉原平方和中的重复访问。

## 3　哪一类异常会被看见

设某个分量的最小元为 $u$，它必为奇数。若 $u>1$ 且 $u\equiv2\bmod3$，则 $(2u-1)/3$ 是同分量更小的正整数，不可能。若 $3\nmid u$，则 $u\in B^\times$。若 $3\mid u$，由 T245 的末段有该分量的 $b\in B^\times,\ b\le4u$。故每个非主分量至少贡献 $1/(4u)$ 给 $d_\infty$。同时，所有 $\theta$ 的源前移一步后都满足
$$
 T b\equiv 2\ \text{或}\ 8\pmod 9 ,
$$
因为 $b$ 奇且为模 3 单位。它们只落在 $\kappa$ 的正号类，模 9 为 5 的正号类没有这些直接入口。其后仍要按实际轨道前移。

这个单调尾本身也能从逐点收敛与正分量最小元直接理解。它在本页的附加用途，是 (639)、(640)、(642) 对**原能量和实际增长率**给出的估计。尚未证明 $d_\infty=0$。
