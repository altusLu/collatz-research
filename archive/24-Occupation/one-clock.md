# XXIV　T508　周期权改按一整圈的首访平均，只需看到第 n 步

[总览](README.md) · [先前的延后时钟](power-energy.md) · [最大斜率](minimum-slope.md) · [新入口](primitive-energy.md) · [不同幂次](power-range.md)

还是正号。取 $g=0.066$，先令 $1<s\le1+g$。$\ell(y)$ 是 $y$ 的最小正周期，非周期点取无穷。记 $O$ 为非主环，$\ell_O=|O|$，$t_O(x)$ 是第一次进入该环的时间。对 $\beta\ge0$，在第 $n$ 层定义
$$
 \boxed{\begin{aligned}
 J_s(n;O)&=\frac1{\ell_O}
         \sum_{y\in O}y^{-s}\sum_{j=0}^{n-1} I_{s,j}(y),\\
 J_{s,\beta}(n)&=\sum_{\ell_O\le n} \ell_O^{-\beta} J_s(n;O),\\
 e^{-0.147s}\sum_{t_O(x)+\ell_O\le n}x^{-s}
   &\le J_s(n;O)\le \sum_{t_O(x)<n}x^{-s}.
 \end{aligned}}\tag{1358}
$$
这些和只涉及有限字。可按 (1325) 后的整除条件先枚举所有最小周期不超过 $n$ 的周期点，去掉 1 和 2，再用 (1322)。$I$ 是首访原像权，同一源对一个点至多计一次。若 $t_O(x)+\ell_O\le n$，则在 $0,\ldots,n-1$ 中已走到该环上每个点。它到各点的首访斜率幂除以末点的 $s$ 次幂都在 $[e^{-0.147s}x^{-s},x^{-s}]$ 中。未走遍的源仍满足上界。故 (1358) 也适用于一圈损失任意小的环，不必等损失累计到固定比例。

## 1　先分源，再展开内积

从 (1355) 的入口表分出
$A_O(n)=\{x:t_O(x)+\ell_O\le n\}$，
其余源记为 $G(n)$。这样做的原因是早入环与迟入环的两源在同一环上可以相遇。单凭其中一源尚未走满一圈，不能把两源内积里的重复一并去掉。先用向量不等式 $\|a+b\|_2^2\le2\|a\|_2^2+2\|b\|_2^2$，再分别计算。

对 $G(n)$，每个源在时刻 $1,\ldots,n$ 的主环外访问表均无重复，故两表内积至多为两者较短时长。对 $A_O(n)$，一个点至多出现 $1+n/\ell_O\le2n/\ell_O$ 次，表的长度至多 $n$。属于不同环的两份表不能共有任何点。于是
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll\frac1n+\frac1n\sum_{j=1}^n
          \nu'(G(n)\cap\{H>j+1\})^2+
               \sum_{\ell_O\le n}\frac n{\ell_O}\nu'(A_O(n))^2,\\
 \frac{\mathcal E_n}n
 &\ll_s\frac{1+\sum_{j=1}^n R_j^{-2g}}n+n\,J_{s,1}(n).
 \end{aligned}}\tag{1359}
$$
对第一类按 (1336) 的证明，时刻 $0,\ldots,j-1$ 输入互异且 $H>j+1$ 时 $x\ge e^{-0.379}R_j$。用 (1355) 即得。对后一类按 (1329) 的柯西和 (1358)。此处没有使用 (434) 的对数间距下界，也没有把时限加到 $4n^{11}$。不涉及 $n$ 步以后的回访判定。

## 2　把逐层的最小值进一步减到单个时刻

对 $1\le k\le n$，$R_j$ 非减，故
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
   &\ll_s k/n+R_k^{-2g}+n\,J_{s,1}(n),\\
 \liminf_n\mathcal E_n(2^n)/n=0
   &\quad\Longleftrightarrow\quad
 \liminf_{n\to\infty}\left(R_{\lfloor\sqrt n\rfloor}^{-2g}
                          +n\,J_{s,1}(n)\right)=0 .
 \end{aligned}}\tag{1360}
$$
右向左由上界。左向右用 [T110](../23-Internal/bridge.md)、(1335)。若只想识别反例类别，$J_{s,1}(n)$ 不减，哪怕出现一个非主环，$n$ 超过其最小周期后就有一笔固定正权。若无非主环，才只剩 $R_k$ 需要趋于无穷。取有理数 $s$ 时，每个 $R_k$ 和 $J_{s,1}(n)$ 都可以用有限整数及有理幂次比较，仍未证明上述下极限等于零。
