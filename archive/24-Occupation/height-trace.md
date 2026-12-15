# XXIV　T472　把三进制最大值移回整数出口，只为实际候选支付离散误差

[总览](README.md) · [高度图与出口](height-minima.md) · [完整周期常数](height-constant.md) · [大模数](height-large.md)

沿用 (1241)–(1249)，$k=\lfloor\log_2 B\rfloor$。先将每个出口的短逆路限于 $3^{a(w)}\le 2B$，仍用实际路径、实际最小源的倒数求和，记作 $Q_{b,k}^{\le}(B)$。空字在内。存在绝对 $c>0$ 使
$$
 \boxed{\displaystyle
 Q_{b,k}^{\le}(B)
   =\kappa_b\mathscr C+
       O_b\!\left(B^{-g_0}\exp[-c(\ln B)^{1/3}]\right).}\tag{1250}
$$
这是上下两侧的估计。它不要求对每个字都出现足够多的整数代表。

## 1　用两个平移的实数门槛夹住

令 $t=y/B,\ z=b^{-1}y$ 取三进制余数，$\epsilon=D(3/2)^k/B$。若 $q(y)$ 是单个出口对 $Q^{\le}$ 的贡献，则对充分大 $B$ 有
$$
 \boxed{\displaystyle
 \frac{F^{[B]}_k(t+\epsilon,z)}{B(t+\epsilon)}
 \ \le\ q(y)\ \le\
 \frac{F^{[B]}_k(t-\epsilon,z)}{B(t-\epsilon)} .}\tag{1251}
$$
出口使 $t-\epsilon\ge1/2$。每个逆状态都是 $(y-b\beta^{[i]})/A^{[i]}$，其分子位于 $B(t\pm\epsilon)$ 两端之间且为正。故左端的每个候选均给出实际的整条图内逆路，右端覆盖实际候选。这里对 $t+\epsilon>1$ 沿用零延拓。

## 2　先固定水平集，按模数从小到大去重

令 $F=F^{[B]}_k$，$\delta=\epsilon$ 或 $-\epsilon$，$I_B=((2B-b)/(3B),1]$。对固定 $u\ge0$，在 $t\in I_B$ 上，$F(t+\delta,z)>u$ 是一批集合的并。每个集合由一条满足 (1248)、$A(w)>u,\ 3^{a(w)}\le2B$ 的字给出，条件为一个模 $3^{a(w)}$ 的同余类和 $t\le d(w)-\delta$。超过 1 的零延拓也满足此描述。

三进制同余类或互不相交，或一方包含另一方。按模数递增，同模任意排序。对当前的同余类，先前与它相交的每个类都覆盖它的全部余数。删去先前覆盖的部分，只须从当前区间的左端切去一个初段，切完仍至多一个区间。因此去重的代价至多是每字一个区间。实积分和整数求和可共用这一拆分。

在任一区间内，奇数 $y$ 还要满足 $(y,D)=1$，$b^{-1}y$ 在给定的模 $3^a$ 同余类。由中国剩余定理，计数等于区间长度乘 $\kappa_b/(2\cdot3^a)$，误差 $O_b(1)$。乘 $1/(y+B\delta)$ 后分部求和，单区间的误差为 $O_b(1/B)$。故按 $u$ 积分后
$$
 \boxed{\begin{aligned}
 &\left|\sum_{y\in\mathcal S_b(B)}
    \frac{F(y/B+\delta,b^{-1}y)}{y+B\delta}
    -\frac{\kappa_b}2\int_{I_B}
          \langle F(t+\delta,z)\rangle\,\frac{dt}{t+\delta}\right|\\
 &\hspace{16mm}\ll_b\frac1B
   \sum_{\substack{|w|\le k,\ 3^{a(w)}\le2B\\w\ {\rm 满足}\ (1248)}} A(w).
 \end{aligned}}\tag{1252}
$$
每条字只在 $0\le u<A(w)$ 付费。若先按模 $3^k$ 完全展开后逐类取整，不能得到此界。

## 3　把总误差还原到条带

对长度 $j$，右端的贡献至多
$$
 2^{3/4}(2^j/B)^{1/4}
     \mathbb E_{1/2}[e^{S_j/4}1_{\mathcal A_j}],\qquad C_0=\ln2 .
$$
这是在 $3^a/B\le2$ 时用 $3^a/B\le 2^{3/4}(3^a/B)^{1/4}$。按 (1246) 求和，为 $O(r^k e^{-c k^{1/3}})$。积分变量改作 $t+\delta$ 后，端点移动由 (1249) 至多付 $O_b(\epsilon+1/B)$，因 $2-\log_2 3>g_0$ 可吸收。按 [T471 第 3 节](height-constant.md) 恢复大模数均值，再按 (1249) 延长到无穷，即得 (1250)。这一步没有把实际整数的大模数逆路算入。
