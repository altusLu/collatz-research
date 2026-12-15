# XXIV　T142　按快捷步数或奇步数求和会得到同一个整数极限

[本轮总览](README.md) · [快捷步数](loss.md) · [实坐标](fibre-limit.md) · [几何字](../23-Internal/mixing.md)

记 $\xi=(V-I)v$，$Vf=U((1-g)f)$，$g(x)=1_{\{x\ {\rm 奇}\}}/(3x+1)$，$w_i$ 为前 $i$ 步保留的质量。给任意源 $f$ 置
$$
 (\mathcal V_{i,k}f)(y)=
 \sum_{\substack{T^i x=y\\A_i(x)=k}} w_i(x)f(x).
$$
当 $k<0$ 或 $k>i$ 时取零。记 $e_j\ge1$ 为独立几何数，$\Pr(e_j=t)=2^{-t}$，令
$$
 D_j=\sum_{s\le j}e_s,\qquad
 A_j^*=3^j2^{-D_j},\quad B_k^*=\sum_{j=1}^k3^{j-1}2^{-D_j},\qquad
 \rho_k(y)=3^k\Pr(B_k^*\equiv y\bmod3^k).
$$
$\rho_0=1$。这正是 [第 176 稿](https://rstation.ai/problems/collatz/papers/176) 中固定奇步数的标度质量，本文也允许目标 $y$ 为偶数。几何概率只用于给可行逆字赋精确权重。

## 1　双重级数的绝对收敛

有
$$
 \boxed{\displaystyle
 \sum_{i\ge0}\sum_{k=0}^i\sum_{y\ge1}
          \frac{|(\mathcal V_{i,k}\xi)(y)|}{y}<\infty .}\tag{370}
$$
加强之处在于先固定两个时钟及末点，才在输入间消项，然后对所有时钟和末点取绝对值求和。

**证明。** 在 [式 (206)](../22-Balance/transport.md) 的第一类中，可以用
$f(y)=b(A_l(y),T^l y)$，任意 $|b|\le1$。确实，对 [式 (167)](../21-Clock/renewal.md) 两侧检验 $(j,z)\mapsto b(j-1,z)$，将 $b$ 在负数上也延为有界值。左端的偶分支与右端 $e=0$ 给出完全相同的小区间和，除取整误差外消去。左端奇分支及右端 $e=1$ 留下的正是所需的比较。若 $l$ 比原缓冲长，可由末点和已用奇步数向前续推。于是同 T112 的分部求和，在 $X<x\le2X$，$l=\lceil\log_2(2X)/4\rceil+1$，可取各 $(k,y)$ 格子的符号，得
$$
 \sum_{k\le l}\|\mathcal V_{l,k}\xi_X\|_1\ll\eta(X).
$$
由不带 $w_l$ 的比较到此式只损失 $O(2^l/X)$。早于 $l$ 时丢掉符号，按时间求和的加权误差仍是 $O(2^l/X)$。在 $i=l+j$ 按前段 $k'$ 和余段 $k-k'$ 卷积，分别对各 $k'$ 的已消项向量用 (360)。余段丢符号时，每条轨道只占一个余段奇数格，故不会多付 $j+1$。对 $X$ 的倍增段求和即得 (370)。

## 2　两种求和次序

给偶、奇输入的前移分别记为 $V_0,V_1$，$V_0 f(y)=f(2y)$。令
$$
 Df(y)=\sum_{j\ge0}f(2^j y),\qquad W=DV_1.
$$
这里 $D$ 是算子，区别于逆字总指数 $D_j$。直接换元有
$$
 (Wf)(y)=\sum_{\substack{e\ge1\\2^e y\equiv1\ (3)}}
       \frac{3z_e}{2^e y}f(z_e),\qquad z_e=(2^e y-1)/3 .
$$
每个 $z_e$ 都是正奇整数。故 $W^k v(y)=\rho_k(y)/y$，因为合法逆字恰由 $B_k^*\equiv y\bmod3^k$ 给出，每个字贡献 $3^k2^{-D_k}/y$。固定 $k$ 时绝对值可用 $\rho_k(y)\le3^k$。有 $D\xi=Wv-v$，因为 $D(V_0-I)v=-v$。把一段含恰好 $k$ 次奇输入的快捷路径按各次奇输入前后连续偶段唯一拆分，得到
$$
 \begin{aligned}
 \sum_{k=0}^i\mathcal V_{i,k}\xi
   &= V^i\xi =(\mathscr H_{i+1}-\mathscr H_i)/y,\\
 \sum_{i\ge0}\mathcal V_{i,k}\xi
   &= W^kD\xi =(\rho_{k+1}-\rho_k)/y .
 \end{aligned}\tag{371}
$$
第二行中右端先作用 $D$，进入第一奇步之前也允许任意多个偶步。固定 $k$ 的拆分在每个 $y$ 上可逐源绝对求和，因 $|\xi|\le v$，$Dv=2v$。不能据此在 $k$ 上再取逐源绝对值。

由 (370) 改变求和次序，两项首值同为 1，故对所有正整数
$$
 \boxed{\displaystyle
 \lim_{k\to\infty}\rho_k(y)=\mathscr H(y),\qquad
 \sum_{k\ge0}\sum_{y\ge1}\frac{|\rho_{k+1}(y)-\rho_k(y)|}{y^2}<\infty .}\tag{372}
$$
这给出 [T139 的正项级数](loss-limit.md) 用奇步数截层的版本。对任意变化的目标集合，增量的总误差仍由上式控制。特别不需要把一个周期的平均当作指定正整数的典型行为。
