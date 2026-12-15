# XXIV　T265　任意延后首达窗口的原平方和上界

[总览](README.md) · [缺额与未达尾](deficit-layer.md) · [逐层平方](deficit-square.md) · [原判据](../22-Balance/limits.md)

仍取 $h_k=\sum_{H(x)=k}1/x$、$z=d_0(1-p)$。对任意 $K\ge0,\ n\ge1$ 定义三项**可有限求值**的数
$$
 \begin{aligned}
 V_n(K)&=\sum_{j=1}^K(h_{j+n+1}-h_{j+1})^2,\\
 B_n(K)&=\sum_{j=K+1}^{K+n}(d_0-h_{j+1})^2,\\
 D_n(K)&=n d_0-\sum_{j=K+1}^{K+n} h_{j+1}.
 \end{aligned}
$$
$D_n(0)=D_n+3/2$，用 (456) 的记号。每个 $h_k$ 的源不超过 $2^k$。令 $\ell_*=102225496$。存在与 $n,K$ 无关的常数 $C$ 使
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
   &\le C+V_n(K)+B_n(K)
                    +\frac{((D_n(K))_++C)^2}{\ell_*},\\
 \sum_{y\in C_1,\ y\ge3}P_n(y)^2
   &\le C+V_n(\infty),\qquad
 \sup_{K\ge0} V_n(K)=V_n(\infty)=o(n).
 \end{aligned}}\tag{684}
$$
第一行最后一项也可换成 $C(1+n^{-1/10}(1+(D_n(K))_+)^{21/10})$。若无额外环则可去掉最后一项。把 $K$ 增大不会给前面的常数引入新的损失，允许 $K$ 随 $n$ 变化。

## 1　将主分量的末点按剩余时钟分层

在 $C_1$ 内，$y\ge3$ 当且仅当 $H(y)=k\ge2$。从 $b$ 的正时间表只在第 $H(b)-k$ 步访问这一层。故恰有
$$
 \sum_{H(y)=k}L_n(y)
 =\sum_{k<H(b)\le k+n}w(b)
 =s_{k-1}-s_{k+n-1}.
$$
每层的非负平方和至多为层总量的平方，取 (629) 即得主分量项的上界 $C+\sum_{j\ge1}(s_j-s_{j+n})^2$。这里必须先减去两条尾的公共部分。若对 $P_n$ 先按层合并再平方，得到的是 $\sum_{k\ge2} h_{n+k}^2$，因 $p>0$ 而发散。

由 (679)，上式的和与 $V_n(\infty)$ 相差 $O(1)$，任意部分和亦然，因移位不增大一次范数。令 $t_j=s_j-z\downarrow0$，对任意 $K$ 有
$$
 \boxed{\displaystyle
 \sum_{j>K}(s_j-s_{j+n})^2
 \le\sum_{j>K}(t_j^2-t_{j+n}^2)
 =\sum_{j=K+1}^{K+n}(s_j-z)^2 .}\tag{685}
$$
这是先对有限区间求和再令端点趋于无穷，未假定 $\sum t_j^2$ 收敛。取 $K=0$，用 $t_j\to0$ 即得 $o(n)$，也说明 $V_n(\infty)$ 总有限。

## 2　非主分量和最后 $n$ 层共同支付

由 (681)、(682) 的逐对证明，在每个非主分量 $C$ 上，$\|\Pi L_n\|_2^2$ 的贡献至多为 $n w(C)^2$。总额至多 $nz^2$。将它与 (685) 的末项相加，因 $(s_j-z)^2+z^2\le s_j^2$，得到 $\|\Pi P_n\|_2^2\le C+V_n(K)+B_n(K)$。最后 $\sum_C p_{n,C}\le nz+O(1)\le D_n(K)+O(1)$，其中求和只计额外环。按 (681) 加回原量即得 (684)。用 (683) 则得另一幂次版本。

对于真正的 $s_j$，对应于 $V_n(K)+B_n(K)$ 的和在 $K$ 增 1 时，差恰为 $-2s_{K+n+1}(s_{K+1}-s_{K+n+1})\le0$。由 (679)，真实 $h_k$ 给出的这个和对所有 $K,n$ 一致相差 $O(1)$。不能据此断言 $h_k$ 本身单调。

## 3　决定性缺口可以只落在任意一列晚窗上

由 $h_k\to d_0-z$，对所有 $K\ge0$ 一致有
$$
 \boxed{\displaystyle
 \frac{B_n(K)}n\longrightarrow z^2,\qquad
 \frac{D_n(K)}n\longrightarrow z,\qquad
 [\text{式 (221) 消失}]
 \ \Longleftrightarrow\ 
 \liminf_i\frac{B_{n_i}(K_i)}{n_i}=0
 \quad (n_i\to\infty).}\tag{686}
$$
最后一项可取任意预定的一列，$K_i\ge0$ 不必有界。一致性只需从和中分出固定个数的早期层。若该下极限为零，则 $z=0$。任何额外环都由 (613) 留下正质量，因而此时不存在，(684) 直接给原量 $o(n)$。这个步骤避免了把 $o(n)$ 的缺额平方直接当成 $o(n)$。反向用 T110。

**待证的具体数值。** 还需要在真实逆像上证明一列这样的晚窗平方均值趋零。$V_n(\infty)=o(n)$ 对 $p<1$ 也成立，单独估计前后两层越来越接近无法作出区分。
