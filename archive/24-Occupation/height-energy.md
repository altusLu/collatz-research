# XXIV　T475　用两张高度图，直接压到式 (221) 的完整上界

[总览](README.md) · [有限高度图](height-minima.md) · [扣除背景](height-defect.md) · [固定入口](adjusted-bound.md) · [两种时限](cost-scale.md) · [原式](../22-Balance/limits.md)

以下只取正号，$g=313/5000,\ g_*=0.062605,\ \alpha=2g+1/11$。记 $M_B$ 为高度 $B$ 图上除 1 外最小的分量最小元，空集取 $B+1$。只要求 $B$ 充分大。以下三个量中的**任一个**都可取作 $K(B)$，
$$
 \boxed{\displaystyle
 \frac1{M_B},\qquad
 \Omega_1(B)-1-Q_{1,\lfloor\log_2 B\rfloor}(B)+B^{-(2-\log_2 3)},
 \qquad (\Omega_1(B)-1-\mathscr C)_+ +R(B).}\tag{1259}
$$
$R$ 如 (1256)。第一种只看最小的未连通点，第二种用有限图及短逆路，第三种只用有限图的一个倒数和与固定常数。右两种均控制第一种的常数倍，见 (1242)、(1243)、(1253)。

对任意充分大的独立高度 $B,D'$ 以及 $n\ge1$，
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
     \ll\frac{B^{1-g_*}}n+K(B)^{2g}+nK(D')^\alpha .}\tag{1260}
$$
最后一项也可用 $n 1_{\{P<n\}}K(D')^{2g}/P$，其中 $P=L(M_{D'}-1)$ 如 (1112)，或任一已经证明的非主环长下界。两张图都允许有未连接的点。中间项无需乘 $n$。

## 1　高度换成时间，利用不重复

任何互异状态段全在 $[1,B]$ 时，其长度至多 $O(B^{1-g_*})$。取 [T428](adjusted-bound.md) 的入口 $B''$，阅读长度 $L_m=m+\lfloor8m/15\rfloor$，下降速率 $\mu=1/65536$。从左至右切段。在入口上只走一步，二进制对数增加至多 1。在非入口上走到首次满足 $T^i x\le 2^{-\mu i}x$ 的步数。若余段不够，保留至多 $O(\log(2B))$ 步结束。由两端对数差，所有完整下降段的步数之和至多 $(\log_2 B+\#(B''\cap[1,B]))/\mu$，因每个入口至多使用一次。在 1 处可单列一步。用 (1122) 和 [T428 对入口的计数](adjusted-bound.md) 即得。只用有限长度不重复的平凡界时，可把 (1260) 首项换成 $B/n$。

对 $x<M_B$，它与 1 在图内相连，故沿正向边在图内必到 1。在首次到 1 之前无重复，因而上述时间界一致适用。这与把图内任意无向路长当作正向时限有区别。

## 2　只把环的重复项留给第二张图

用 [T440 第 1 节](cost-energy.md) 的固定权 $\nu$，$s_j''=\nu\{H>j+1\}$，$z=\nu\{H=\infty\}$。当 $j\gg B^{1-g_*}$ 且常数足够大，第一张图给 $s_j''\ll M_B^{-g}$，更早层数只用 $\|\nu\|_1\ll1$。第二张图给 $z\ll M_{D'}^{-g}$ 且每条非主环都在 $M_{D'}-1$ 之上。按 (1162) 后的推导，$P=L(M_{D'}-1)\gg M_{D'}^{1/11}$。代入
$$
 \frac{\mathcal E_n}n\ll\frac1n+
          \frac1n\sum_{j=1}^n(s_j'')^2+
             \frac nP1_{\{P<n\}}z^2
$$
即得 (1260)。只用 $P=1$ 也成立，此时把 $\alpha$ 换成 $2g$ 即可。

## 3　一个有指定常数的单侧门槛

$$
 \boxed{\displaystyle
 \liminf_n\frac{\mathcal E_n(2^n)}n=0
 \quad\Longleftrightarrow\quad
 \liminf_{B\to\infty}\Omega_1(B)\le1+\mathscr C.}\tag{1261}
$$
右向左直接用 (1260)。取 $B_i\to\infty$ 使第三种 $K(B_i)\to0$，取 $n_i=B_i$，再取足够远的 $D'_i$ 使 $K(D'_i)^\alpha\le n_i^{-2}$。这并不要求误差按给定的速率下降。左向右由 [T110](../23-Internal/bridge.md) 和 (1256)。事实上 (1256) 已给出了无条件下界 $1+\mathscr C$ 和极限的存在性。任一固定非主分量，不论逃逸或成环，都会在该门槛上方留下严格正的差距。目前未证正号恰好取下端。
