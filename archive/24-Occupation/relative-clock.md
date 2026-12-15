# XXIV　T433　把同一批起点的异时相遇直接用于周期和原平方和

[总览](README.md) · [代表倒数界](relative-root.md) · [原来的短时筛](tilt-direct.md) · [按时间排序计算](relative-sort.md)

用 (1135) 的 $B,D$ 和 (1126) 的参数 $Y,h_Y,c$。在 (1126) 的表中删除那些能在短时内与更小单位汇合的起点，得到
$$
 \boxed{\begin{aligned}
 \mathcal A_{R,t}
  &=\left\{b\in\mathcal B_{R,t}:
    \begin{array}{l}
       \text{不存在 } y<b,\ 3\nmid y,\ 0\le i,j\le t,\\
       T^i b=T^j y,\quad y(B+\max(i,j))^{32}\le b B^{32}
    \end{array}\right\},\\
 W&=\sum_{b\in\mathcal A_{R,t}}1/b,\qquad
 W^*=\sum_z\max_{b\in\mathcal A_{R,t},\,T^t b=z}1/b .
 \end{aligned}}\tag{1138}
$$
这里 $y$ 可以是任意较小的正单位，不要求先通过 (1126)。$\mathcal A_{R,t}$ 可以在 $t$ 较小时保留许多尚可继续删除的点。定义 $P_A$ 如 (1129)，用 $W^*$ 替换 $V^*$。则
$$
 \boxed{\begin{aligned}
 W\le V,\quad W^*\le V^*,\quad &P_A\ge P(R,t),\\
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
   &\ll \frac{1+t}n+
       \left(1+\frac{n}{P_A}1_{\{P_A<n\}}\right)(W+R^{-g})^2 .
 \end{aligned}}\tag{1139}
$$
(1133) 也可同时换为 $W,W^*$。只需对全部起点走同一个 $t$，不必为了使用 (1136) 算出完整的最小代表。

## 1　对固定权真正需要保留哪些源

若 $b\in\mathcal M$，$H(b)>t+h_Y$，则 $T^i b>Y$ 对 $0\le i\le t$。由 (1135) 后的实际高度下界，
$$
 3^{A_i(b)}2^{-i}\ge (T^i b/b)e^{-i/(3Y)}>2^{-i/c}
                               \qquad (1\le i\le t),
$$
用了 $1/(3Y)<(\ln2)/(7c)$。若还有 $b\le R$，则 $b\in\mathcal A_{R,t}$。故 $\omega\{H>t+h_Y\}\ll W+R^{-g}$。由 (1136) 和 (630) 的逐对论证，暂态已经满足 (1139)。这一步使用了每个代表接收的**全体**入口权上界，不能仅凭集合缩小就减小原量上界。

## 2　替代源未必在环上，仍能按末点只付一次

对任一非主周期点 $x\le R$，$b=b(x)$ 在相同分量中，因此 $H(b)=\infty$，且 $b\in\mathcal A_{R,t}$。取 (1135) 的一个见证 $i,j$，写 $d=i-j$。按 $(z,d)=(T^t b,d)$ 分组。每组至多一个实际周期点 $x$。事实上，任取两份同组见证，把轨道共同推到足够晚的时刻 $u$，则
$$
 T^u x=T^{u-d} b=T^{u-d-t}z
 \quad(u\ge i,\ u-d\ge t).
$$
于是两周期点在同一绝对时刻相等。所有周期点上的 $T^u$ 为单射，这才迫使它们从头就相等。未要求 $T^t b$ 已在环上，亦未假定两条路所用步数相同。

由 $|d|\le D(x/b)$，每个 $x$ 付 $1/x\le(1+|d|/B)^{-32}/b$。遍历所有末点和正负时差，
$$
 \boxed{\displaystyle
 \sum_{\substack{x\le R\\x\text{ 为非主周期点}}}\frac1x
     \le W^*\sum_{d\in\mathbb Z}(1+|d|/B)^{-32}
     \le (1+2B/31) W^*<4c W^*
          \quad(W^*>0).}\tag{1140}
$$
若 $W^*=0$，上界为零。按 (1130) 的第二行和 (1129) 立即得 $\ell\ge P_A$。所有非主周期分量共用的 $\omega$ 权至多 $\omega\{H>t+h_Y\}$，从而完成 (1139)。

## 3　消失的意义

若有非主分量，取其中最小的正单位 $b$。任何较小单位都不可能与它汇合，故 $b\in\mathcal M$ 且 $H(b)=\infty$。只要 $R\ge b$，便有 $W\ge W^*\ge1/b$。若所有整数都到 1，则 $W\le V$，可直接用 (1134) 的支配论证。所以 (1134) 的两条等价性对 $W,W^*$ 仍成立。这里只证明局部合并之后不会漏掉固定分量，尚未证明每个非主候选都能被删除。
