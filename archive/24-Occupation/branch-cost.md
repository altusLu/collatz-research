# XXIV　T439　沿较小整数归纳，相遇后只付正的净时差

[总览](README.md) · [无交表](first-branch.md) · [代回原量](cost-energy.md) · [入口](adjusted-bound.md) · [有限核验](checks/meeting.py)

用 $Y=2^{24},h_Y=441,c=65536,g=313/5000$。单位一律指正的模 3 单位。给定整数 $R>Y,t\ge1$，取
$$
 \boxed{\begin{aligned}
 M&=\min\big(\mathcal J_{R,t}\cup\{R+1\}\big)-1,\\
 e_t(b)&=\min_{\substack{y<b,\ 3\nmid y,\ 0\le i,j\le t\\
                  T^i b=T^j y=w,\quad w\ge3\ \text{或}\ j=0}}
     \big(i-j-\lfloor c\log_2(b/y)\rfloor\big)_+
       \qquad (Y<b\le M,\ 3\nmid b).
 \end{aligned}}\tag{1156}
$$
这里 $y$ 取正整数。$M$ 可由 (1150) 第一项直接读出。若只知道 $J$，可以改取 $M=\min(R,\lceil1/J\rceil-1)$，$1/0=+\infty$。下文任何更小的 $M\ge Y$ 也都适用。费用检验 $e_t(b)\le q$ 对非负整数 $q$ 只需检查是否有 $2^{i-j-q}y^c\le b^c$，负次幂可以移项。

## 1　每次比较都能向下归纳

当相遇在 $w=1,2$ 且 $j>0$ 时，改用 $y'=w,j'=0$ 仍是见证，故取小集合非空。保留的见证都满足
$H(b)\le H(y)+i-j$，只要 $H(y)<\infty$。对 $w\ge3$ 两边在相遇前都没到过 1，故有等号。对 $j=0$，从相遇点继续即可。如果在已经绕过主环的右路上照扣 $j$，则此式可能错误。

由 [T256](clock48.md) 和从小到大的归纳，
$$
 \boxed{\begin{aligned}
 H(x)&\le h_Y+c\log_2 x+\sum_{Y<b\le x,\ 3\nmid b}e_t(b)
                           \qquad(3\nmid x,\ 1\le x\le M),\\
 z&=\nu\{H=\infty\}\ll M^{-g},\qquad
 O\text{ 为非主环}\ \Longrightarrow\ O\subset(M,\infty).
 \end{aligned}}\tag{1157}
$$
具体地，对给出最小费用的见证有 $H(b)-c\log_2 b\le H(y)-c\log_2 y+e_t(b)$。中间没用到的正费用也可以一并加上。第二行用 (1124) 的固定入口权 $\nu$ 只支撑于单位，且有 $\nu(x>M)\ll M^{-g}$。环必全是单位。这里不要求每个小的非单位也已完成计算。

## 2　会增加费用的起点有多稀

记 $\lambda(b)$ 为与某个较小单位相遇所需的最小 $\max(i,j)$，没有见证时取无穷。设 $m=\lceil\log_2 b\rceil$，$L_m^{\rm read}=m+\lfloor8m/15\rfloor$。则
$$
 \boxed{\begin{aligned}
 0\le e_t(b)&\le\lambda(b)\le t,\qquad
 \lambda(b)\le400\ \Longrightarrow\ e_t(b)=0,\\
 t\ge L_m^{\rm read},\quad e_t(b)>0&\ \Longrightarrow\
 b\in B'',\qquad
 \#\{Y<b\le X:e_t(b)>0\}\ll X^{1-g}
            \quad(X\le M,\ t\ge L_{\lceil\log_2 X\rceil}^{\rm read}).
 \end{aligned}}\tag{1158}
$$
上界用首次见证，必要时把主环换成 $j'=0$。若 $\lambda(b)\le400$，在相应时限内取最小的 $y$。路径上每一点均不小于 $y$。若 $y\le b/2$，斜率预算足够，遇到主环时改取主环点也足够。否则令 $d=i-j$。$d\le0$ 时没有费用。对 $1\le d\le400$，用 (1151) 第一式与逐项有理比较
$\delta_d>7d/(10c)+800/(3Y)$，得 $c\ln(b/y)>d\ln2$。这比只检验 (1152) 中的 $32d/B$ 略强。$d=401$ 的右侧超过 $\delta_{401}$，这一比较到此为止。

最后，若 $b\notin B''$，则某个 $i\le L_m^{\rm read}$ 满足 $T^i b\le2^{-i/c}b$。用 $y=T^i b,j=0$ 就得到零费用。局部稀疏性按 (1124) 的证明。所有这些筛选均可在不知道 $H$ 的前提下完成。
