# XXIV　T443　任意大的首次相遇时刻都能发生，但净时差费用可以为零

[总览](README.md) · [两种同余](branch-lift.md) · [净时差](branch-cost.md) · [对照系统](branch-sign.md) · [复核](checks/branch.py)

单位起点 $b>Y$，以 $\lambda(b)$ 记两边都从第 0 步开始、首次看见与较小单位相遇的时限，即 (1158) 的最小 $\max(i,j)$。给定 $k\ge5$，置 $m=k-2,t=k-1,q=\lfloor t/\log_2 3\rfloor$。取
$$
 \boxed{\begin{aligned}
 b&=2^m u-1,\qquad 3^m u\equiv1\pmod4,\qquad b\equiv1\pmod{3^q},\\
 y&=3(b+1)/4-1,\qquad
 T^{k}b=T^{k-2}y=(3^m u-1)/4,\qquad
 \lambda(b)=k .
 \end{aligned}}\tag{1168}
$$
这是模 $2^k3^q$ 的一个完整同余类。因 $2^k3^q<4^k$，可在 $Y<b\le Y+4^k$ 中找到一例。事实上把较小单位改成任意较小正整数，首次时限仍是 $k$。

由 (1165)，$i\le m,\ j\le m+1$ 时绝无较小源。第 $m+1$ 步的 $w=(3^m u-1)/2$ 大于 $b$，且 $w\equiv1\bmod3$。到 $w$ 的最后一步只可能是偶步，因为奇步输出为 2 模 3。若从别处 $j\ge1$ 步到达 $w$，则在 $j-1$ 步已经到达 $2w=T^m b$，亦已排除。这样查清了整个时间方形，包括 $j>i$ 的一侧。

另一方面 $0<y<b,\ y\equiv2\bmod3$。从 $y$ 走 $m-2$ 个奇步得到 $3^{m-1}u-1\equiv2\bmod4$，再走一偶一奇就得到 (1168)。因 $y/b<3/4$ 且 $i-j=2$，此见证满足 (1141) 的时差检验，(1156) 中的净时差费用也为零。即使某些更小的数还没有见证，这个单点比较仍成立。首次相遇很晚并不强迫 (1160) 付很多费用。

## 1　固定时限会留下多少

对 $t\ge4$，令 $D_t=2^t3^{\lfloor t/\log_2 3\rfloor}<4^t$。直接在 (1165) 取 $m=t$，得到
$$
 \boxed{\begin{aligned}
 M(R,t)&\le Y+D_t-1,\\
 J(R,t)&\ge\sum_{l=1}^{\lfloor(R-Y)/D_t\rfloor}
       \frac1{Y+lD_t}
 \ \ge\ \frac1{D_t}\ln\frac{R}{Y+D_t} .
 \end{aligned}}\tag{1169}
$$
首行在 $R<Y+D_t$ 时也成立。最后一步用递减函数从 1 到 $\lfloor(R-Y)/D_t\rfloor+1$ 的积分。故若让 $R\to\infty$ 而 $4^t=O(\ln R)$，则 $J$ 不可能趋零。若要把 $M$ 推到 $R$，还须 $4^t>R-Y$。这两种要求不同。对 $t=5\lceil\log_2 R\rceil$，这些反例族的下界不阻碍 (1163)，也不保证 (1163)。

## 2　有限首达表可以缩短所需的三进制同余

若有整数 $Z,L\ge1$ 且 $H(x)\le L$ 对 $1\le x\le Z$ 成立，令 $\sigma=\lfloor(2/\log_2 3-1)L\rfloor$。证明 (1165) 时也可改用满足以下三式的正整数 $q'$ 代替 $q$，
$$
 \boxed{\displaystyle
 3^{q'}\ge 2^L,\qquad Z3^{q'}\ge2^t,\qquad
 2q'\ge t+\sigma .}\tag{1170}
$$
只须排除第 2 节 [T442](branch-lift.md) 中的长后缀。由 (1166) 得 $d=l-i\ge q'\log_2 3\ge L$，且 $1\le y_0\le2^{d+1}/3^{q'}\le Z$。前段必已到过 1，故其末点为 1 或 2，仍由后段第一步得出末点是 1、后段全奇。因此 $2q'-d=2A_{H(y_0)}(y_0)-H(y_0)\le\sigma$，最后用 $3^{A_H}y_0\le2^H$。这与 $d<t$ 矛盾。例如 $t=3000$ 时取 [T256](clock48.md) 的 $Z=2^{48},L=2331$，可取 $q'=\lceil2952/\log_2 3\rceil$。这一改进只使临时幸存者更容易被构造出来。
