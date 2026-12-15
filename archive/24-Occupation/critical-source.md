# XXIV　T333　速率入口对临界上界的响应是一条直线加快速衰减余项

[总览](README.md) · [带界递推](critical-errors.md) · [代际常数](critical-level.md) · [原量上界](critical-deficit.md)

令 $B=B_{1/128},\ \nu=w_{1/128}$。在入口 $b$ 处用 (842) 的逆字行，记 $M_{n,b}^L$、$r_{n,b}^L$。对整轴行记上标 $\infty$，其坐标 $t=-S_n^-$。写
$$
 c_b(L)=\lim_n\sum_{t\ge0}(t+1)M^L_{n,b}(t),\qquad
 e_b=\sum_{n\ge0}\sum_{t\in\mathbb Z}t\,r^\infty_{n,b}(t).
$$
由 (842)，$|e_b|\ll1/b$。因整轴 $\mathsf P$ 保持总质量和一阶矩，有
$$
 \boxed{\begin{aligned}
 \nu(b)&=1/b+\sum_{n\ge0}\sum_t r^\infty_{n,b}(t),\\
 e_b&=\lim_n\sum_t t M^\infty_{n,b}(t),\\
 c_b(L)&=(L+1)\nu(b)+e_b+\epsilon_b(L),\qquad
                   |\epsilon_b(L)|\ll \eta(L)/b .
 \end{aligned}}\tag{854}
$$
首行用无高度限制时的总质量恰为 $h_{\mu,n}(b)$，再用 (665)。第三行由 (846)，在 $n<L$ 时至多走 $L$ 步，任何字都不会越过上界，故带界误差等于整轴误差平移 $L$。从 $n=L$ 起，对两边分别用 $(L+n+2)C\eta(n)/b$ 即可。这解释了为什么一阶矩具有比存活总量更好的速率。对非单位，只有偶前驱，$\nu(b)=c_b(L)=e_b=0$。

## 1　把第一入口和最后到 1 的两段拼合

对固定 $h$，
$$
 \boxed{\displaystyle A_h=\sum_{\substack{b\in B\\ V(b)\le h}}
                 c_b\big(h-V(b)+g(b)\big).}\tag{855}
$$
对 $H(x)=n$ 按 $b=\psi_\mu(x)$ 分组。因为 $1\in B$，必先到 $b$，再经过 $H(b)$ 步首次到 1。反过来只要从源到 $b$ 的段首次在 $b$ 遇到 $B$，途中便没有更早的 1。逆向先读取这段固定的 $H(b)$ 步，它的最大高度是 $V(b)$，末高度是 $V(b)-g(b)$。因而还可用的上界正好是 $L=h-V(b)+g(b)$，且末距离加 1 正是 (851) 的权因子。有限层恒等式就是把右边每项换为第 $n-H(b)$ 层的一阶矩，负层记零。用 (842)、(846) 得其上界 $C(1+h+\log_2 b)/b$，在 $B$ 上可和，得 (855)。

对每个 $b$，定义 $j\ge0$ 的非负系数
$$
 k_b(0)=c_b(g(b)),\qquad
 k_b(j)=c_b(j+g(b))-c_b(j-1+g(b))\quad(j\ge1).
$$
非负性先在每个有限层比较，增大上界会保留旧路径并增加其末距离。由 (854)，
$$
 \boxed{\begin{aligned}
 Z_h&=\sum_{V(b)\le h} k_b(h-V(b)),\\
 |k_b(0)-\nu(b)|&\ll (1+\log_2 b)/b,\qquad
 |k_b(j)-\nu(b)|\ll \eta(j)/b\quad(j\ge1),\\
 \sum_{h\ge0}|Z_h-\nu\{V\le h\}|&<\infty,\qquad
 \lim_h\left(A_h-\sum_{i=0}^h\nu\{V\le i\}\right)
        =\sum_{\substack{b\in B\\H(b)<\infty}}(g(b)\nu(b)+e_b).
 \end{aligned}}\tag{856}
$$
第一行从 (855) 作差，第三行先对 $j$ 求绝对和再用 (663)，最后一式用 (854) 和支配收敛。两项公式均没有让 $V(b)=\infty$ 的源参加有限的求和。

## 2　不能把存量误差误读为逐层速率

(854) 中距该入口激活时刻 $j$ 越久，误差越小。可是第 $h$ 代可能刚出现很迟才到达 1 的入口，尤其 $j=0$ 的 $g(b)\nu(b)$ 不能按 $\eta(h)$ 处理。(851) 可以快速逼近 $Z_h$，(856) 对 $Z_h$ 与累计入口质量的差只给绝对可和。后一个误差在上界中还须保留。
