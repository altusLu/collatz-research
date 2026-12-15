# XXIV　T509　入口先按大小分开，可以改用任意固定的单源幂次

[总览](README.md) · [首次扣除](power-survival.md) · [同一时钟的分解](one-clock.md) · [端点的一列](one-column.md)

保持 (1355) 的 $g=0.066$，取 $s\ge1$。对 $A\subseteq\mathbb N$ 写 $Z_s(A)=\sum_{x\in A}x^{-s}$，$\theta_s=2g/(s-1+g)$。则有
$$
 \boxed{\displaystyle
 \nu'(A)^2\ll \min\{1,Z_s(A)^{\theta_s}\}.}\tag{1361}
$$
对 $0<Z_s(A)\le1$，在 $X=Z_s(A)^{-1/(s-1+g)}$ 分开。低段至多 $C X^{s-1}Z_s(A)$，高段至多 $C X^{-g}$，两者相等到常数。其余用零或总权。$s=1$ 情形直接由 $\nu'(x)\ll1/x$ 得到，允许右端 $Z_1$ 为无穷。

## 1　任意固定的 $s>1$

用 $K_n=4n^{11}$，取 $A_n=\bigcup_O A_O(n)$ 如 (1359)，并取
$$
 z\in\{J_{s,0}(n),\ C_s(K_n),\ V_s(k)\},\qquad k\ge1.
$$
各自均给 $Z_s(A_n)\ll_s z$，由 (1358)、(1328) 的周期证明和 (1324)。在 $A_n$ 非空时用 $L$ 表示相应最短环长。每个所用环的最小点都在 $A_n$，由 $m\gg_s z^{-1/s}$ 和 (434) 有 $L\gg_s z^{-1/(11s)}$。先并集再用 (1361)，得到
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll_s\frac{1+\sum_{j=1}^n
          \min\{V_s(j)^{\theta_s}, R_j^{-2g}\}}n
          +n z^{\,\theta_s+1/(11s)},\\
 s=2:\qquad\theta_s&=66/533,\qquad
 s=1+g/3:\qquad\theta_s=3/2 .
 \end{aligned}}\tag{1362}
$$
具体地，(1359) 第一行的周期费用至多 $(n/L)\nu'(A_n)^2$，其中用到了平方的交叉项非负。第一类每个时刻可独立按 (1361)、(1324) 或按 (1359) 的最小值上界。若 $A_n$ 为空，直接去掉周期费用。这样 $s=2$ 的整数逆字也有完整上界，付出的是小于 1 的幂次。它不享有 (1328) 那个线性系数。

## 2　避开对数间距的另一种选择

若 $1\le s\le1+g$，则 $\theta_s\ge1$，所以可保留各环的周期，直接估
$$
 \boxed{\begin{aligned}
 \sum_{\ell_O\le n}\frac n{\ell_O}\nu'(A_O(n))^2
 &\ll_s n\,J_{s,1/\theta_s}(n)^{\theta_s},\\
 \frac{\mathcal E_n}n
 &\ll\frac{1+\sum_{j=1}^n R_j^{-2g}}n+n\,J_{1,1/2}(n)^2 .
 \end{aligned}}\tag{1363}
$$
第一行逐项用 (1361) 和 (1358)，再把幂次移到总和外。对于 $s=1$，只沿用 (1322) 的有限字定义和 (1358) 的有限平均。$J_{1,\beta}(n)$ 每层有限，不能切换到 (1323) 的无穷初值，因为 $\sum_{x\ge3}1/x$ 发散。下一页还可以把首访平均换成环上最小点在第 $n$ 层的一个整数。
