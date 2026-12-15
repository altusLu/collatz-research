# T123 · 正增量

> 分库摘编　T123 · 正增量。原稿中的轮次、脚本路径和历史依赖沿用原记法。


沿用 $P_j(y)=\sum_{T^j x=y}1/x$。取 $1\le k\le n$，比较同一末点前后两个长度相同的窗口
$$
 A_{n,k}(y)=\frac1k\sum_{i=0}^{k-1}\left(P_{n+i}(y)-P_i(y)\right),\qquad
 B_{n,k}=\sup_{y\ge3}(A_{n,k}(y))_+ .
 \tag{309}
$$
取正部在两段相减以后。这一个量不需要先指定目标属于哪个分量，也不含平方和。

## T123　对未除回访数的原量直接给上界

取 $k=\lceil\sqrt n\rceil$。对每个 $\varepsilon>0$ 有常数 $C_\varepsilon$ 使
$$
 \boxed{\displaystyle
 \sqrt{\mathcal E_n/n}
 \le\sqrt{(d_0+C_\varepsilon n^{-1/2})B_{n,k}
                        +C_\varepsilon n^{-1/2+\varepsilon}}
              +C_\varepsilon n^{-1/2+\varepsilon}.}\tag{310}
$$
包括短周期，未假定只有主环。反向的消失判据见下一节。有限计算时可只测 $3\le y\le2^n$，此时把 $B_{n,k}$ 换成相应有限最大值，公式仍成立。

### 1　一个方向正确的端点估计

令 $K_n=\sum_{j<n}U^j$，$R\ge3$，记
$$
 L=K_n\lambda_R,\qquad W=k^{-1} K_k K_n\lambda_R,\qquad
 s=\|\lambda_R\|_1=d_0+O(1/R).
$$
对任意 $x,y$，后移任意 $h\ge0$ 后，长为 $j$ 的窗口中对 $y$ 的访问次数**至多减少一次**。事实上，非周期点总共至多访问一次。若最小正周期为 $l$，则自首次命中起每隔 $l$ 个时刻访问一次。若前窗有命中，后窗或仍包含首次命中及之前窗口中的全部命中，或已进入规则回访段，至少有 $\lfloor j/l\rfloor$ 次。前窗至多 $\lceil j/l\rceil$ 次。这里没有声称反方向也只差一次，晚入环者可能在后窗增加很多次。

令 $D=(L-W)_+$。先逐源看访问次数，再对 $h=0,\ldots,k-1$ 平均，得
$$
 \|D\|_\infty\le s,\qquad \|D\|_1\le s(k-1)/2.
 \tag{311}
$$
第二式因从长度 $n$ 的窗口中至多移走 $h$ 个状态。由 $L\le W+D$，若 $w=\sup_{y\ge3}W(y)$，则
$$
 \sum_{y\ge3}L(y)^2
 \le w\sum_y L(y)+(w+s)\sum_y D(y)
 \le nsw+\tfrac12 s(k-1)(w+s).
 \tag{312}
$$

### 2　把正权窗口换成实际增量

由 [式 (278)](vector.md)，令 $a_R=\kappa(x)(1-b_R(2x/3))$，有
$$
 A_{n,k}=W+\frac{(U^n-I)K_kv_R}{k}
             -\frac{K_kK_ne_R}{k}
             +\frac{K_kK_na_R}{k},\qquad v_R(x)=b_R(x)/x .
$$
$v_R$ 为正，上一段的访问估计给第二项逐点下界 $-\|v_R\|_1/k$，即使周期很短也如此。第三项绝对值至多 $n\|e_R\|_1\ll n/R$。第四项用 [式 (277)](vector.md) 第一行对每一项 $U^j a_R$，$j=0$ 时直接用 $\|a_R\|_2\ll R^{-1/2}$。总得
$$
 w\le B_{n,k}+C\left(\ln(2R)/k+n\eta(R)\right).
 \tag{313}
$$
故全部目标的负增量也满足同样大小的上界。再用 (279) 的普通范数界控制 $\|P_n-L\|_{2,\{y\ge3\}}/\sqrt n$。在 (312)–(313) 取 $R=\exp(n^{\varepsilon'})$，$0<\varepsilon'<\min(\varepsilon,1/4)$，则 $n\eta(R)$ 比任意固定负幂小。结合 $k=\lceil\sqrt n\rceil$ 得 (310)。

对 $y>2^n$，$j<n+k$，所有 $T^j x=y$ 的路径都始终高于 $R_0=(4/3)^n(2/3)^k/4$，对充分大 $n$ 成立。这由 $Tz+1\le(3/2)(z+1)$ 反推。按 [式 (274)](interval.md) 有 $P_j(y)\ll(n+k+1)^2/R_0$，故在 (310) 内可将无穷上确界换成有限最大值，指数小误差并入余项。
