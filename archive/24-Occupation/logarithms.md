# XXIV　T164　用整数积分数任意长度以下的周期

[总览](README.md) · [整批周期](budget.md) · [用于原平方和](short.md) · [分数核验](checks/sampling.py)

用 [Zudilin 讲义 §3.4 对 Rhin 同时逼近的介绍](https://www.math.ru.nl/~wzudilin/PS/pi.pdf#page=14) 中的六个因子，作 $x=3z$ 换元，另选便于整数核验的幂次。这里的目标是两个对数的齐次线性型，不能把单个对数的无理性指数直接移用。本页给出足够用的初等版本，连最小公倍数的界也在下文证明。未用素数定理。

对正整数 $a,\ell$，若 $0<\ell\ln2-a\ln3$ 且 $\ell\le2a$，有绝对常数 $c>0$ 使
$$
 \boxed{\ell\ln2-a\ln3\ \ge\ c\,\ell^{-10}.}\tag{434}
$$
对于一圈周期，总有 $3^a<2^\ell\le4^a$，因 $2^\ell=\prod_{y\in O,\ y\ {\rm 奇}}(3+1/y)$。所以由 [式 (432)](budget.md)，
$$
 \boxed{\displaystyle
 \sum_{O}\ell_O^{-10\gamma}<\infty,\qquad
 \#\{O:\ell_O\le L\}=o(L^{10\gamma}),\qquad
 \min O\ll L^{11}\quad(\ell_O\le L),\quad\gamma=1-g .}\tag{435}
$$
最后一项由 $\delta_O\le a_O/(3\min O)$。下面证明 (434)。

## 1　所需的最小公倍数界

记 $\psi(t)=\ln\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$，$B(t)=\ln(\lfloor t\rfloor!)$，空集的最小公倍数为 1。$B(t)$ 中每个素数幂 $p^j$ 的贡献为 $\lfloor t/p^j\rfloor\ln p$。在
$$
 C(t)=B(t)-B(t/2)-B(t/3)-B(t/5)+B(t/30)
$$
中，该系数变成 $b(u)=\lfloor u\rfloor-\lfloor u/2\rfloor-\lfloor u/3\rfloor-\lfloor u/5\rfloor+\lfloor u/30\rfloor$，$u=t/p^j$。这是周期 30 的阶梯函数，检查 0 到 29 的整数可知非负，且在 $1\le u<6$ 恒为 1。因此 $\psi(t)-\psi(t/6)\le C(t)$。

用积分上下和夹逼 $\sum_{j\le t}\ln j$，有 $B(t)=t\ln t-t+O(\ln(2t))$，$t\ge1$。令
$$
 b=\ln2/2+\ln3/3+\ln5/5-\ln30/30 .
$$
于是 $C(t)=bt+O(\ln(2t))$。从 $t$ 递推到 $t/6,t/36,\ldots$，得到 $\psi(t)\le(6b/5)t+O(\ln^2(2t))$。因为 $6b/5<\ln(3.022)$，对充分大的整数 $N$，
$$
 D=\operatorname{lcm}(1,\ldots,N+1)\le(3.022)^N .
$$
这里的严格比较也可化为正整数幂比较。

## 2　两个积分共用的整数系数

按表定义 $P=\prod_i A_i^{h_i}$，置 $F=P/x^{65}$。

| $A_i$ | $h_i$ | $d_{2,i}$ | $d_{3,i}$ |
|---|---:|---:|---:|
| $x-2$ | 36 | 1 | 0 |
| $x-3$ | 46 | 0 | 1 |
| $x-4$ | 29 | 2 | 0 |
| $5x-12$ | 7 | 2 | 1 |
| $17x^2-102x+144$ | 2 | 3 | 2 |
| $19x^2-108x+144$ | 4 | 4 | 2 |

对正整数 $s$ 令 $N=130s$，
$$
 G(x)=(x-3)F(x)^{2s}=\sum_{j=-N}^{N+1} c_j x^j.
$$
表中每个因子的 $x^k$ 系数的 2、3 进赋值分别至少为 $d_{2,i}-2k$、$d_{3,i}-k$。例如第五行常数项虽有四个 2，线性项只有一个 2，因此只用了 $d_{2,i}=3$。表内两列以 $h_i$ 加权的和分别为 130、65。对乘积逐项相乘相加，额外的 $x-3$ 只用非负赋值，即得
$$
 2^{2j}3^j\mid c_{-j}\quad(1\le j\le N).
$$
因此 $c_{-j}/u^j$ 在 $u=2,3,4$ 都是整数。对 $G(x)\,dx/x$ 的每项积分可知
$$
 D\int_2^3G(x)\frac{dx}{x}=Q\ln(3/2)+Z_1,\qquad
 D\int_3^4G(x)\frac{dx}{x}=Q\ln(4/3)+Z_2,
 \quad Q=Dc_0,\quad Z_1,Z_2\in\mathbb Z .
$$
分子多项式的次数为 $2N+1$，各因子系数交错且无零项。故 $c_0$ 为负，因为其对应的次数 $N$ 为偶数。取 $x=-3$ 后各项同号，得到
$$
 |Q|\le 6D|F(-3)|^{2s}\le6(3.022\cdot18)^N .
$$

## 3　有理数即可核验的两个极值

使用
$$
 |F(-3)|<18^{65},\qquad
 \max_{2\le x\le4}|F(x)|\le(2217/10000)^{65}.
$$
第一项直接代入。为证第二项，六个因子共有八个不同实根，都在 $[2,4]$ 内，包括两端点。设 $J(x)=\sum_i h_i A_i'(x)/A_i(x)-65/x$。在两个相邻根间，$xJ(x)$ 严格递减，因为每个正根 $r$ 给出的 $x/(x-r)$ 导数为 $-r/(x-r)^2$。因此各区间上最多一个内点极值。依次取下表的整数 $t$，
$$
 211350,\quad223040,\quad230927,\quad251919,\quad
 347118,\quad366361,\quad377637 .
$$
令 $u=t/10^5,\ v=(t+3)/10^5$。在这七个不交区间上，各因子不变号且单调，直接比较有 $J(u)>0>J(v)$、$\prod_i\max(|A_i(u)|,|A_i(v)|)^{h_i}<(2217u/10000)^{65}$。由此覆盖全部极值。[分数程序](checks/sampling.py) 也核验表内赋值与这些不等式。

## 4　用相反的符号排除整数项为零

令 $\delta=\ell\ln2-a\ln3>0$，$\ell\le2a$。取上述两个积分分别乘 $\ell-2a\le0,\ell-a>0$ 再相加，记左端为 $I$，则
$$
 I=Q\delta+Z,\quad Z\in\mathbb Z,\qquad
 0<I\le 2\ell \rho^N,\quad
 \rho=3.022\cdot0.2217<1 .
$$
严格正性来自 $x-3$ 和偶次幂。右端对数系数相同，故恰好合成 $\delta$。**由于 $Q<0$，$Z$ 必为正整数。** 仅有两个积分都很小而没有这一步，会留下 $Z=0$ 的问题。

对充分大的 $\ell$，取满足 $2\ell\rho^N\le1/2$ 的最小正的 130 倍数 $N$，则 $\rho^N>\rho^{130}/(4\ell)$。又有 $(3.022\cdot18)\rho^{10}<1$。因此
$$
 \delta\ge 1/(2|Q|)\ge(3.022\cdot18)^{-N}/12
     \ge \rho^{10N}/12\gg\ell^{-10}.
$$
有限多个小 $\ell$ 只需减小常数。证明完毕。该指数只作本库内的下界，不声称是已知最优值。
