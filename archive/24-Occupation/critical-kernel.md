# XXIV　T327　临界返回的逆字、卡塔兰系数与两种不同的平均

[总览](README.md) · [压缩映射](critical-map.md) · [三进制极限](ternary-entropy.md) · [逐列消项](critical-trit.md) · [实际整数](critical-row.md)

从目标 $y$ 逆向读二进制字 $e$。置
$$
 a_i=\sum_{j\le i}e_j,\qquad S_i^-=2a_i-i,\qquad
 A_i=3^{a_i}2^{-i},\qquad R_i=\sum_{j\le i,\ e_j=1}A_j/3 .
$$
兼容的条件是 $y\equiv R_i\bmod3^{a_i}$，相应源 $x_i=(y-R_i)/A_i$。用 $R_i$ 表示逆字偏移，用 $R(x)$ 表示 [T293](critical-map.md) 的下一次临界返回。二者含义不同。

## 1　首次高于零

取满足 $S_i^-\le0$ 对 $i<j$ 且 $S_j^-=1$ 的字集 $\mathcal K_j$。令
$$
 K_j f(y)=\sum_{e\in\mathcal K_j} A_j
       1_{\{y\equiv R_j\bmod3^{a_j}\}} f(x_j),\qquad K=\sum_{j\ge1}K_j.
$$
对 $y\in\mathcal P$，这些字恰给出 $R(x)=y$ 的各个临界步。确实，反读后首步为奇，余下是平衡段。正向所有非空前缀高度至少为 1，且在末点等于 1，接上 $y$ 的严格正前缀便有 $x_j\in\mathcal P$。内部点到末点的后缀高度非正，故内部没有 $\mathcal P$ 点，也不能经过 1。反向用 (754) 前的分解。对 $y=1$ 还须明确要求**首次**到 1，否则末端主环可重复。

若 $\mathcal K_j$ 非空，$j=2k+1$。前 $2k$ 位是一条始终非正的桥，数目
$C_k=\binom{2k}k/(k+1)$，由反射首个正高度以前的部分得 $\binom{2k}k-\binom{2k}{k-1}$。因此 Haar 平均下单条路径的 $p$ 次矩之和为
$$
 \boxed{\begin{aligned}
 r_p&=\sum_{k\ge0} C_k 2^{-2k-1}
             \left[\tfrac32(3/4)^k\right]^{p-1},\\
 r_1&=r_2=1,\quad r_p<1\quad(1<p<2),\qquad
       \langle K f\rangle=\langle f\rangle\quad(f\in L^1).
 \end{aligned}}\tag{838}
$$
兼容率是 $3^{-a_j}$，条件下高位仍为 Haar 均匀位。$r_1=1$ 可由首达尾 $\binom{2k}k/4^k\to0$ 得到，$r_2$ 用 $\sum C_k t^k=(1-\sqrt{1-4t})/(2t)$ 在 $t=3/16$ 的值。此母函数由按首次回零切分非正桥得 $C=1+t C^2$。中间的严格性来自严格对数凸性。这里 $r_p$ 只算各支单独的幂。即使 $r_p<1$，完整和的 $L^p$ 算子范数也至少是 1，取输入 1 再取平均即可。与 (699) 对照，临界字的末乘子不必大于 1。

## 2　三进制不动点仍须另过正整数这一关

令 $h$ 是 (784) 的 $L^1$ 极限，$\mathcal F_n$ 为 $\mathscr H_n$ 中 $S_i^-\le0$ 对每个 $1\le i\le n$ 成立的斜率和。则
$$
 \boxed{\displaystyle
 \mathscr H_n=\mathcal F_n+\sum_{j=1}^n K_j\mathscr H_{n-j},
 \quad\|\mathcal F_n\|_1=2^{-n}\binom n{\lfloor n/2\rfloor},\qquad
 K h=h\ \text{在 }L^1\text{ 中}.}\tag{839}
$$
首个等式由首次上穿位置分拆，第二个由反射及每字平均 $2^{-n}$。对 $j\le J$ 用 (784) 逐项取极限，余项在 $L^1$ 中由 $\sum_{j>J}\#\mathcal K_j 2^{-j}$ 控制，再令 $J$ 增大。

(839) 单独不能控制某个正整数行，尤其不能把等权桥概率直接当作给定实际目标的概率。下面将保留每一步的上界、最末高度和真实倒数。为避免循环论证，后面的逐点估计只用这里的有限字分拆，不用 $K h=h$ 的逐点解释。
