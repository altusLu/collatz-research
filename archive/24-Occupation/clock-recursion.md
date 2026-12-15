# XXIV　T403　从普通整数的起点拆一步，余下时间很长时低区误差自动为零

[总览](README.md) · [负尾计数](negative-test.md) · [带奇步数的模 3 列](relative-descent.md) · [速率入口](rate-gate.md) · [单格误差](clock-quantile.md)

取 $\mu=1/128,\ B=B_\mu$ 和首次到 $B$ 的时刻 $\tau$。只研究这一次到达。$H$ 可以无穷大。用实数 $u$ 表示起点上限的自然对数，写
$$
 R_t(u)=e^{-u}\#\{1\le x\le e^u:\tau(x)>t\},
 \qquad (\mathsf P f)(u)=\tfrac12 f(u-\ln2)+\tfrac12 f(u+\ln(3/2)).
$$
所有 $u<0$ 的 $R_t$ 均为零。用 $e^u$ 作分母保留了取整误差。令 $I(u)=1_{\{u\ge0\}}$，
$$
 \boxed{\begin{aligned}
 K_0(u)&=R_0(u)-I(u),\qquad
 K_i(u)=R_i(u)-\mathsf P R_{i-1}(u)\quad(i\ge1),\\
 |K_i(u)|&\le C\,1_{\{u\ge c_0 i-2\}}\eta(u_+),\qquad
 \eta(v)=\exp(-c\ln^2(2+v)),\quad c_0=\mu\ln2 .
 \end{aligned}}\tag{1055}
$$
常数 $c>0$ 可取小，$u_+=\max(0,u)$。重要的是两种限制同时成立。若只知大 $u$ 的模 3 消项，许多剩余时间的误差仍可能在低区累加。

## 1　任意时间的区间消项

令 $d(y)=3\,1_{\{y\equiv2\bmod3\}}-1$。对 $Z\ge1$ 和任意整数 $k\ge0$，
$$
 \boxed{\displaystyle
 \left|\sum_{1\le y\le Z}d(y)1_{\{\tau(y)>k\}}\right|
                  \ll Z\,\eta(\ln Z).}\tag{1056}
$$
只需证充分大的 $Z$。取 $a=\lfloor\sqrt{\ln Z}\rfloor$。对任意 $0\le j\le a$，$T^j y\le2^a Z$，每点至多有 $2^a$ 个 $j$ 步原像。由 (663)，$\tau(y)\le a$ 者的总数至多
$C(a+1)2^a(2^a Z)^{1-0.046}\ll Z^{1-0.04}$。
若 $k<a$，故可把指示函数换成 1，再用 $d$ 的整周期和为零。若 $k\ge a$，可换成 $1_{\{\tau(T^ay)>k-a\}}$，也是同一误差。

最后这个函数只看 $z=T^a y$。给定 $b=A_a(y)$，把 $y\le Z$ 换成 $z\le3^b2^{-a}Z$。由 (300) 或 [式 (582) 后面的端点换法](relative-descent.md)，$0\le2^a3^{-b}z-y<2^a$，全体换出的点至多 $O(2^a)$，没有换入负源。固定正整数 $z$ 后，其 $d(y)$ 和正是 $D_{a,b}(z)$。这是因为 $z$ 每增加 $3^b$，每个相应的 $y$ 增加 $2^a$，而代表末点落在 $[1,3^b]$。

在 $1\le z\le3^b2^{-a}Z$ 上，每个模 $3^{b+1}$ 的格至多出现 $1+Z/(3\cdot2^a)$ 次。于是用 (582) 的绝对和，
$$
 \sum_{b=0}^a\sum_{1\le z\le3^b2^{-a}Z}|D_{a,b}(z)|
   \ll (2^a+Z)\exp(-c_1\ln^2(a+1)).
$$
取小 $c$ 即得 (1056)。这里 $k$ 不必由 $Z$ 预先规定。对于全部满足 $|f|\le1$ 的同一末点函数 $f(T^a y)$，列计数的界均有效。

## 2　先拆起点，再做全时间卷积

对 $i\ge1,\ Y=e^u$，将 $\tau(x)>i$ 换成 $\tau(Tx)>i-1$，只需付起点在 $B$ 的误差。偶起点严格给 $Y/2$ 的区间。奇起点给 $z\equiv2\bmod3,\ 1\le z\le(3Y+1)/2$，端点移动到 $3Y/2$ 至多改一个整数。去掉同余后，$Y^{-1}/3$ 正好是 $(3Y/2)^{-1}/2$。由 (1056) 和 (663)，对 $u\ge0$ 得 $|K_i(u)|\ll\eta(u)$，$K_0$ 直接由取整和 $B$ 的稀疏性得到。

另一方面，(662) 给 $\tau(x)>i\Rightarrow\ln x>c_0 i$。$R_i(u)$ 及 $\mathsf P R_{i-1}(u)$ 在 $u<c_0 i-2$ 同为零。这也处理了负数 $u$，证明 (1055)。迭代得
$$
 \boxed{\begin{aligned}
 R_t(u)&=(\mathsf P^t I)(u)+\sum_{i=0}^t(\mathsf P^{t-i}K_i)(u),\\
 (\mathsf P^j f)(u)&=\sum_s p_j(s)f(u-d_0 j+a_0s),\\
 p_j(s)&=2^{-j}\binom j{(j+s)/2},\qquad
 d_0=\ln(4/3)/2,\quad a_0=\ln3/2 .
 \end{aligned}}\tag{1057}
$$
不合格的格记零。此处卷积核来自不断减去**实际计数与两个更小时间计数的差**，每一层的差都保留在 $K_i$ 中。没有对固定 $x$ 的后续位赋予任何新概率。

若将 $\tau$ 换成 $H$，大起点模 3 的消项仍可做，但 $u<c_0 i-2$ 时误差为零这一条无法照搬。对很小的起点断言这样一个统一时限，已经会排除本项目在研究的所有潜在非主轨道。
