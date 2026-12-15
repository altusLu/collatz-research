# XXIV　T172　全体正整数上的正向表示与固定余项

[总览](README.md) · [移动截点](moving.md) · [向量尾界](vector.md) · [只读主环](principal-gap.md)

在 [T169](moving.md) 固定 $p,r,R_j$。仍写 $v=1/x,\ v_R=b_R(x)/x$、$\kappa=Uv-v$，$U$ 沿 $T$ 推送。下面给出全空间近似。令
$$
 Z_n=\sum_{j<n}U^j\zeta_j,\qquad
 Y_n=U^n v_{R_{n-1}},\qquad A_n^+=Z_n+Y_n .
$$
$A_n^+$ 为非负的可和向量，$Z_n$ 逐点不减。本页 $Z_n$ 与 (441) 的带截点有符号函数不同。以下包含主环。存在一个与 $n$ 无关的向量 $F\in\ell^2(\mathbb N)$ 及实数 $c_0$，有
$$
 \boxed{\begin{aligned}
 P_n&=A_n^++F+E_n,\qquad
 \|E_n\|_2\ll_B(1+n)^{-B},\\
 \sum_x A_n^+(x)&=nd_0+c_0+O_B((1+n)^{-B}).
 \end{aligned}}\tag{453}
$$
任意固定 $B>0$ 均可。若固定 $\mathcal S$ 满足 $\#(\mathcal S\cap[1,t])\le K t^{1-\sigma}$，$\sigma>0$，还成立
$$
 \boxed{\displaystyle
 \sum_{y\in\mathcal S}|F(y)|<\infty,\qquad
 \sum_{y\in\mathcal S}|E_n(y)|\ll_{B,K,\sigma}(1+n)^{-B}.}\tag{454}
$$
允许取全部正周期点。**不要求也不能声称** $F$ 在整个整数集绝对可和。$P_n$ 全体坐标之和是无穷，$A_n^+$ 的总和是有限的。

## 1　精确分解

取
$$
 a_R(x)=\kappa(x)(1-b_R(2x/3)),\qquad
 e_R=\sum_{x\ {\rm 奇}}\frac{b_R(x)-b_R(x+1/3)}x\,\delta_{Tx}.
$$
由 [式 (200)](../22-Balance/kernel.md) 的换元，
$$
 \kappa=(U-I)v_R+\lambda_R-e_R+a_R.
$$
$R=R_j$ 时，右侧前两项依 (445) 等于 $Uv_{R_j}-v_{R_{j-1}}+\zeta_j$。在 $P_n=v+\sum_{j<n}U^j\kappa$ 中逐层代入，得到
$$
 P_n=Z_n+Y_n+v-v_4+\sum_{j<n}U^j(a_{R_j}-e_{R_j}).
 \tag{455}
$$
初始项为 $v-v_4$，因为 $R_{-1}=4$。取
$$
 F=v-v_4+\sum_{j\ge0}U^j(a_{R_j}-e_{R_j}),\quad
 E_n=-\sum_{j\ge n}U^j(a_{R_j}-e_{R_j}).
$$
$e_R$ 一次范数 $O(1/R)$。[式 (277)](vector.md) 第一行给 $\|U^j a_{R_j}\|_2\ll\eta(R_j)$，对 $j=0$ 直接用 $O(1)$。因为 $\ln R_j\asymp1+j$，这是任意负幂。故两个级数在普通平方范数绝对收敛，余项满足 (453)。

对 $\mathcal S$，在 [式 (211)](../22-Balance/transport.md) 的证明中取支持在 $\mathcal S$ 且与 $U^j a_{R_j}$ 同号的检验。被删的截点乘子仍单调，得到 $\sum_{\mathcal S}|U^j a_{R_j}|\ll_B(1+j)^{-B}$。又 $\sum_{\mathcal S}1/y<\infty$，故 (454) 成立。

## 2　正向总质量

通过 (445) 中 $\zeta_j$ 的定义相加，得
$$
 \|A_n^+\|_1=\|v_4\|_1+\sum_{j<n}\sum_x\lambda_{R_j}(x).
$$
用常数检验 1，(200) 的两项 $v_R$ 相消，且 $\langle\kappa,1\rangle=d_0$。原核的前缀余项是 $O(1/R)$，因为 $\kappa(x)=(3\,1_{\{x\equiv2\ (3)\}}-1)/(2x)+O(x^{-2})$，首项的分子周期均值为零。对单调的截点乘子分部求和即可。因此
$$
 \sum_x\lambda_R(x)=d_0+O(1/R),\qquad
 c_0=\|v_4\|_1+\sum_{j\ge0}\left(\sum_x\lambda_{R_j}(x)-d_0\right).
$$
误差级数几何收敛，得 (453) 第二行。

## 3　何处真正使用了原系统的方向

$Z_n$ 的每次增量都是非负向量。它使用的是带余数误差的真实整数前移，不是从时刻 $j$ 重新模拟后续位。$Y_n$ 也为正，但支撑和质量随 $n$ 变化，不能在考察固定余项时去掉它。把 $p$ 取回 1 时，(445) 的移动正性失效。偏移改变时还须另查 (200) 的最低合法奇原像、$e_R$ 的符号及 (211) 的适用条件。
