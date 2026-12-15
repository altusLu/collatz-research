# XXIV　T536　固定周期的中心行有两种不同阶数，分界恰在奇步数占一半

[总览](README.md) · [正下界](middle-offset.md) · [正号环](middle-limits.md) · [四系统实测](middle-scan.md) · [全区间](middle-total.md)

沿用 (1439)–(1441)，$y\in O,\ r$ 是整圈奇输入数，$d=2r-\ell$，$N=2n^2$。对四种偏移的任何固定环均有
$$
 \boxed{\begin{aligned}
 d\ne0 &\quad\Longrightarrow\quad
      A_{D,n}(y)\longrightarrow \frac{\nu_D(C_D(O))}{|d|},\\
 d=0 &\quad\Longrightarrow\quad
      \frac{A_{D,n}(y)}n\longrightarrow
            \frac{4\nu_D(C_D(O))}{\ell\sqrt\pi},\\
 &\hspace{18mm}0<\nu_D(C_D(O))<\infty .
 \end{aligned}}\tag{1442}
$$
$\nu_D$ 是入口质量。把它写成自然密度乘常数时还须有相应的入口律，本页不依赖对偏移系统的此种表述。

## 1　按首次入口时间拆开

在 (922) 用 $T_D$ 和 (675) 的时限、稀疏集。正部奇前驱须满足 $2y>D$，差分系数仍是 $(3\,1_{\{2y\equiv D\bmod3\}}-1)/(2y)+O_D(y^{-2})$。在大档起点走 $\lfloor\sqrt m\rfloor$ 步时，所有实际末点及相应模 3 短段均足够高，正逆支合法，(582) 的绝对平均只按 $D^{-1}$ 置换。提前截停止、区间端部及分母误差按 (675) 的论证估计。故 (922) 的联合二范数证明以及 (1410) 的部分和证明都适用。特别是固定 $y$ 的 $\tau_D\ge N$ 部分为 $O_{D,y}(1/n)$。

其余按 $T_D^j b=y,\ 1\le j\le N$，相加 $h^D_{N-j,b}(-s_j^D(b))$。每个给定 $b$ 若访问该点，访问时刻组成等差数列 $j=j_0+v\ell$，$s_j^D=s_{j_0}^D+vd$。用 (1439) 及二项尾，单次至多
$$
 \frac{C_D}{b}\left((1+t)^{-1/2}\exp\{-c(s_j^D)^2/(1+t)\}
                              +\eta(t)\right),\qquad t=N-j.
$$
这也包含 $t=0$。当 $d=0$，全和至多 $C_D n/b$。当 $d\ne0$，全和至多 $C_{D,O}/b$。后者用对所有实数 $v$ 成立的界
$$
 \boxed{\displaystyle
 \sup_{v\in\mathbb R}\sum_{t\ge0}
      \frac1{\sqrt{1+t}}\exp\!\left(-c_0\frac{(t-v)^2}{1+t}\right)
          <\infty\qquad(c_0>0).}\tag{1443}
$$
因 $s_{N-t}^D$ 在所用的访问时刻是 $t$ 的仿射式，斜率为 $-d/\ell$。当 $v>2$ 且 $v/2<t<2v$，分母与 $v$ 同阶，用高斯和；其余部分对大 $t$ 均有指数尾。因 $\sum_{b\in B_D}1/b<\infty$，两种极限可分别逐入口取。

## 2　同一入口的格点求和

若 $d=0$，目标格 $-s_j^D$ 不变。沿 $t$ 的公差 $\ell$，奇偶条件自动成立。用 (1439)、(901)，$t\ge1$ 的主项为 $\nu_D(b)\sqrt{2/(\pi t)}$，总误差 $O_{D,b,O}(\ln(2+N))$。公差为 $\ell$ 的 $t^{-1/2}$ 和除 $n$ 趋于 $2\sqrt 2/\ell$。这给 (1442) 第二行。

若 $d\ne0$，固定 $b$ 后，$j=O(n)$ 部分直接由 (1439)、(901) 得主项 $\nu_D(b)g(s_j^D/n)/n$，总误差趋零。对 $K n<j\le N/2$ 的尾，主控函数为 $C_{D,b,O}n^{-1}e^{-c_O(j/n)^2}$，另有可忽略的 $\eta(t)$。若 $j>N/2$，则 $|s_j^D|\gg_O N$，格子非空还要 $t\ge |s_j^D|$，故此部分也趋零。令 $K\to\infty$，正向相邻两次访问的格高之差为 $d$，积分给出 $\nu_D(b)/|d|$。求和后用 (1441) 证明两种情形的系数都严格为正。

## 3　符号会漏掉什么

记 $e_O=\#\{y\in O:\omega_D(y)\ne0\}$。这是整圈出现相同相邻奇偶位的次数。由 $\sum_O\omega_D=d$，
$$
 \boxed{\begin{aligned}
 d\ne0:\quad &\sum_{y\in O}\omega_D(y) A_{D,n}(y)
       \longrightarrow \operatorname{sgn}(d)\nu_D(C_D(O)),\\
 d=0:\quad &\frac1n\sum_{y\in O}\omega_D(y) A_{D,n}(y)\longrightarrow0,\qquad
 \frac1n\sum_{y\in O}|\omega_D(y)| A_{D,n}(y)
       \longrightarrow\frac{4 e_O}{\ell\sqrt\pi}\nu_D(C_D(O)).
 \end{aligned}}\tag{1444}
$$
后一种情形只说明带符号的线性主项相消，不能直接把未除 $n$ 的和判成零。完全交替要求奇点每两步按 $z\mapsto(3z+D)/4$ 迭代。若能成环，必有 $z=D>0$，且环正是 $\{D,2D\}$。所以 $d=0$ 与 $e_O=0$ 在正偏移下是两个不同的约束。
