# XXIV　T431　同一次短时筛，分别控制暂态和回访，直接上界式 (221)

[总览](README.md) · [倒数和](tilt-push.md) · [未知周期](tilt-period.md) · [前一个上界](adjusted-bound.md) · [平方公式](square-tail.md)

给定任意整数 $n\ge1,\ R\ge3,\ t\ge1$。生成 (1126) 的表，只对有限正整数走至多 $t$ 步。取 $V=V_{R,t},\ V^*=V^*_{R,t},\ P=P(R,t)$ 如 (1129)，$g=0.0626$。则
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll \frac{1+t}n+
          \left(1+\frac nP\,1_{\{P<n\}}\right)(V+R^{-g})^2 .}\tag{1132}
$$
右端的可变量都是有限数。$V$ 可用纯奇偶前缀的放宽版，$P$ 也可按放宽版生成。若不作末点分组，(1129) 用 $V$ 代替 $V^*$。实际数值上选用 $t\ll n$，无需另走 $n$ 步查同一轨道的回访。隐常数仍未数值化。

## 1　从源的尾到整个平方和

设 $P_n(y)=\sum_{T^n x=y}1/x$，$U$ 沿正号映射前推。用 (1124) 证明中 $\nu$ 的
$\|P_n-\sum_{j=1}^n U^j\nu\|_2\ll1$ 及 (630) 的逐对计数，有
$$
 \mathcal E_n\ll1+\sum_{j=1}^n(s_j'')^2+
       n^2\sum_{\substack{C\text{ 为非主周期分量}\\ \ell_C<n}}
                              \nu(C)^2/\ell_C .
$$
其中对长度至少 $n$ 的周期，任一路径在所数的 $n$ 个位置上都还不能重复，故不需要该环的第二份费用。对较短周期，进入环的总质量至多 $n\nu(C)$。按 (1127)，在 $t+h_Y$ 以前用 $s_j''\le d_0$，以后平方相加即得 $O(1+t+n(V+R^{-g})^2)$。而所有非主周期分量的总权至多 $z\ll V+R^{-g}$，每个周期都受 (1129) 限制。由此得到 (1132)。短周期项仍是原表的一部分。

## 2　直接可检验的负幂余项

取 (1131) 的分母 $v$，$R=v^2,\ n=\lfloor v^{5/4}\rfloor$，于是 $R\sim n^{8/5}$。若表内满足 $16cv V^*\le1$，则
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll \frac{1+t}n+n^{1/5} V^2+n^{-1/3125},\\
 16cv V\le1\quad &\Longrightarrow\quad
 \frac{\mathcal E_n}n\ll\frac{1+t}n+n^{-1/3125}.
 \end{aligned}}\tag{1133}
$$
因为 $n/P\le 2n/v\ll n^{1/5}$，且 $v^{1/4-4g}=v^{-1/2500}\asymp n^{-1/3125}$。第一行只对去重后的 $V^*$ 提出周期要求，若 $V=o(n^{-1/10})$ 且 $t=o(n)$ 就够。第二行只查一个正有理数。特别可以在 $t=5\lceil\log_2 R\rceil$ 使用。若只记录主环外的等权比例 $\rho$，由 (1127) 知 $\rho=o(1/v)$ 也足够。后一种代换没有已算出的有限门槛。

若 $t\to\infty$ 且 $t\ge L_{\lceil\log_2 R\rceil},\ R\to\infty$，则
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]\quad\Longleftrightarrow\quad
       \liminf V^*_{R,t}=0
       \quad\Longleftrightarrow\quad
       \liminf V_{R,t}=0 .}\tag{1134}
$$
充分性也能看清最小的障碍。若有非主分量，由 (708) 的相同证明取一个单位源，沿未来在 $M_i$ 最小时取 $b$。则 $b$ 是固定正整数，对一切 $t$ 都合格。只要 $R\ge b$，即使同格有更小的源，$V^*\ge1/b$。反之若均到 1，(1127) 后的可和支配使 $V\to0$，由 T110 得等价。对无速率的下极限，不能直接在 (1132) 中删除 $n/P$。

## 3　量词和计算量

一次前向扫描就得到 $V,V^*$。可以先按位提升奇偶前缀，第一次失败即舍去其全部延长。$b\le R$ 时用满 $\lceil\log_2 R\rceil$ 个二进制位以后，后续只依赖这个确定的整数。$P$ 的计算是纯整数幂比较和有理比较。使用 (1133) 的门槛时甚至不需要逐个试周期。

这里还没有证明实际的 $V$ 在无穷多分母处通过门槛。$V^*$ 消失本身就排除了每个固定非主分量。有限层即使 $V=0$ 也不能越过这个量词。
