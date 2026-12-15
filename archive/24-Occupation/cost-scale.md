# XXIV　T441　只查最小未相遇点，用两种时限分别处理暂态和完整绕圈

[总览](README.md) · [净时差上界](cost-energy.md) · [计重门槛](branch-energy.md) · [整数间距](logarithms.md) · [有限时钟的盲区](branch-lift.md)

以下仍取 $g=313/5000$。写 $M(R,t)$ 为 (1156) 的左端。对于两次可以完全不同的扫描，写 $M=M(R,t),\ N=M(S,u)$。由 (1159) 的证明有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll \left(\frac tn\right)^{2g}+M^{-2g}
                  +\frac n{L(N)}1_{\{L(N)<n\}}N^{-2g}.}\tag{1162}
$$
不要求 $M\le N$，也不要求 $t\ge L_{\lceil\log_2 M\rceil}^{\rm read}$。若满足后一个要求，第一项的指数可提高为 $626/4687$。只在 (1160) 中用第一张表，在 $z$ 与环长上用第二张表。因而第二张表所用的时间 $u$ 完全没有出现在暂态费用里。第二张表也可换成任意已经证明其中单位都到 1 的区间 $[1,N]$。

## 1　同一张表的较松门槛

对 $L(N)$ 的判据 (1112)，用 (434) 得 $L(N)\gg N^{1/11}$。事实上若 $j$ 通过判据，则 $j^{-10}\ll j\ln2-a_j\ln3<a_j/(3N)\le j/(3N)$。置
$\alpha=2g+1/11=5943/27500$。于是
$$
 \boxed{\begin{aligned}
 K&=\max\{R^{-1},J(R,t)\},\qquad
 \frac{\mathcal E_n}n\ll (t/n)^{2g}+K^{2g}+nK^\alpha ,\\
 t\to\infty,\quad tK^\alpha\to0
   &\ \Longrightarrow\
   \frac{\mathcal E_n}n\longrightarrow0
     \quad\left(n=\left\lfloor\sqrt{t K^{-\alpha}}\right\rfloor\right).
 \end{aligned}}\tag{1163}
$$
用 $N=M$ 及 $M\gg K^{-1}$ 即可。任意 $K$ 超过 1 时不使用第二行的取整方式。第一行中还可直接用 $1/M$ 代替 $K$。一个具体的充分条件是 $R\ge t^5,\ J(R,t)\le t^{-5}$。这时取 $n=\lfloor t^{107/100}\rfloor$，第一项为 $O(t^{-0.008764})$，第三项为 $O(t^{-0.0105})$。例如时限取五倍位数时，只要求表的倒数和不超过位数的负五次幂乘固定常数，选取的原量层数也相应变小。

## 2　对数逼近分母及独立时限

若 $M\ge v^2$，$v$ 为 (1114) 中的分母，$L(M)\ge L(v^2)>v/2$。取 $u=t,S=R$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
     &\ll (t/n)^{2g}+v^{-4g}+n v^{-(1+4g)},\\
 M\ge v^2,\quad t=o(v^{1+4g})\quad
     &\Longrightarrow\quad
     \frac{\mathcal E_n}n\to0\quad
     (v\to\infty,\ n=\lfloor\sqrt{t v^{1+4g}}\rfloor).
 \end{aligned}}\tag{1164}
$$
首行可选 $n=\lfloor v^{5/4}\rfloor$，此时只要 $t=o(v^{5/4})$。与 (1154) 比，这里把第一处未相遇点推到 $v^2$ 以后，允许花更长的时间。两种条件各有用途。

如果仅知某些 $M(S,u)\to\infty$ 而不控制 $u$，取 $N=M(S,u)$，$n=\lfloor N^{1/5}\rfloor$。在 (1162) 的第一张表中取 $R=\max(Y+1,n)$、$t=\lceil\sqrt n\rceil$。任意固定有限段最终都已在某张第二表见证过，故第一表的 $M\to\infty$，最后一项也为 $O(N^{1/5-\alpha})$。这样即使没有相遇速度，也能从两次扫描直接推到消失上界。反过来，若有非主分量，最小单位一直限制着所有表的 $M$。结合 [T110](../23-Internal/bridge.md)，无界增长本身仍是等价难点。这里没有由有限记录断言其无界。
