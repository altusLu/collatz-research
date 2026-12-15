# XXIV　T422　用有理逼近的分母选层，高处短周期不再可能

[总览](README.md) · [低区切开](low-crossing.md) · [新入口](four-gate.md) · [已有的分母](ring-floor.md) · [等权配对](low-pairs.md)

固定 $g=0.062$，记 $a_j=\lfloor j\ln2/\ln3\rfloor$。给定 $R\ge3$，定义完全可算的长度下界
$$
 \boxed{\displaystyle
 L(R)=\min\{j\ge1:2^j R^{a_j}<(3R+1)^{a_j}\},\qquad
 O\subset(R,\infty)\ \Longrightarrow\ |O|\ge L(R).}\tag{1112}
$$
$O$ 为周期轨道。实际计算只需比较到所用时限，$3^{a_j}<2^j<3^{a_j+1}$ 可用整数逐次确定。集合非空，因为 $2^j/3^{a_j}<3$，而 $(1+1/(3R))^{a_j}$ 终将大于 3。若一个环长度为 $j$，奇输入数为 $a$，且各点都大于 $R$，则
$3^a<2^j=\prod_{x\in O,\ x\ {\rm 奇}}(3+1/x)<(3+1/R)^a$，且 $a\le a_j$，即得结论。

写 $r=r_{n,R}$ 如 (1076)，$k=5\lceil\log_2 R\rceil,\ \rho=\rho_k(R)$。有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\ll (1+r)\left(\rho^2+\frac kn+R^{-2g}\right)+\frac1n\\
 &\quad +\min\left\{n^{2-g}R^{-1-g},\ \frac{n R^{-2g}}{L(R)}\right\}
                     \qquad(R\ge n).
 \end{aligned}}\tag{1113}
$$
只保留第二个选项时不要求 $R\ge n$。同样可将 $\rho$ 换为 $Z(R)$。这里在**每层**都能先比较两个实上界。第一种防止高处质量集中于某一点，第二种防止同一个点被同一条高处路径反复访问。

## 1　在突破低区之前数重复

只改动 (1073) 的向量 $A$，用 (1109) 的 $\nu'$。若 $b>R$ 从未到低区的初段中出现同一点两次，中间的全部状态都大于 $R$，从该点起已在一个完全位于高处的环上。因而每条初段对一个点至多有 $1+n/L(R)$ 次访问。每份访问表的一次和不超过 $n$，故
$$
 \|A\|_2/\sqrt n\le \sqrt{1+n/L(R)}\sum_{b>R}\nu'(b)
                          \ll\sqrt{1+n/L(R)} R^{-g}.
$$
一旦走入低区，按 (1077) 从切点起重新结算，哪怕后来又进入一个高处环。与 (1110) 合并给 (1113)。不能把 (1112) 直接用于一个有低点的环在高处的一段，重复两次才保证其间有完整一圈。

## 2　为下极限选一条不看实际轨道的子列

令 $u/v$ 约分且 $|u/v-\log_2 3|<1/v^2$，如 (615) 的无穷分母。取 $R=v^2$。若 $1\le j\le v/2$，则 $0\le a_j<v$ 且 $vj-a_j u\ne0$，故
$$
 j\ln2-a_j\ln3\ge(\ln2)(1/v-a_j/v^2)\ge\frac{\ln2}{2v}
                    > \frac{a_j}{3R}.
$$
所以 $L(v^2)>v/2$。对任意固定 $1<b<1+4g$，取 $n=\lfloor v^b\rfloor$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll(1+r)\rho^2+r v^{-4g}+v^{-(1+4g-b)},\\
 b=6/5:\quad R&\sim n^{5/3},\qquad
 \frac{\mathcal E_n}n\ll(1+r)\rho^2+r n^{-31/150}+n^{-1/25}.
 \end{aligned}}\tag{1114}
$$
因为 $k/n\ll v^{-4g}$，故不需对 $r$ 控制后再吸收。一般可把半径的幂次逼近 $2/(1+4g)=125/78$，但不在端点宣称幂次节省。取 $n=\lfloor v^{1+4g}/\ln v\rfloor$ 也可，最后一个独立误差为 $O(1/\ln v)$。

此处没有声称 $L(R)\gg\sqrt R$ 对每个 $R$ 都成立。也没有忽略 $r$。在检验没有发现额外环的层，$r$ 恰为零。若某次发现 $r>0$，则已得到可独立验明的额外环。若只求式 (221) 的下极限，(1114) 说明这条预定子列已够用，但实际主环外比例的消失仍待证。
