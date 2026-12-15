# XXIV　T429　一次正向筛后的倒数和，接收全部未达入口

[总览](README.md) · [乘子最小位置](tilted.md) · [局部稀疏](adjusted-sieve.md) · [短周期](tilt-period.md) · [回到原量](tilt-direct.md)

正号快捷步，$A_i(x)$ 数头 $i$ 次输入中奇数的个数。固定
$$
 c=65536,\quad g=0.0626,\quad Y=2^{24},\quad h_Y=441,\quad
 M_i(x)=3^{A_i(x)}2^{-(1-1/c)i}.
$$
由 [T256](clock48.md)，$x\le Y$ 则 $H(x)\le h_Y$。可另用 $(2^{48},2331)$。定义一张只读实际起点前 $t$ 步的表，$R\ge3,\ t\ge1$。
$$
 \boxed{\begin{aligned}
 \mathcal B_{R,t}&=\{b\le R:3\nmid b,\quad
     3^{cA_i(b)}>2^{(c-1)i}\ (1\le i\le t),\quad
                      \min_{0\le i\le t}T^i b>Y\},\\
 V_{R,t}&=\sum_{b\in\mathcal B_{R,t}}1/b,\qquad
 V^*_{R,t}=\sum_y\max_{\substack{b\in\mathcal B_{R,t}\\T^t b=y}}1/b.
 \end{aligned}}\tag{1126}
$$
空格的最大值取零。$V^*$ 只在逐环比较时用。$V$ 必须保留每个起点，包括多条已经相遇的轨道。若只愿检验奇偶字，最低点条件可弱化为 $b>Y$，上界仍成立。下文的普通样本比较用原条件。

记 $\nu$ 为 [T428](adjusted-bound.md) 中 $B''$ 的固定入口权，$s_j''=\nu\{H>j+1\}$，$z=d_0(1-p)$，$p$ 为主分量密度。存在绝对常数 $\eta>0$，一致于 $R,t,j$ 有
$$
 \boxed{\begin{aligned}
 s_{t+h_Y+j}''&\ll V_{R,t}+R^{-g}+2^{-\eta j}\qquad(j\ge0),\\
 z&\ll V_{R,t}+R^{-g},\\
 t\ge L_{\lceil\log_2 R\rceil}\quad&\Longrightarrow\quad
 V_{R,t}^*\le V_{R,t}\ll
      R^{-1}\#\{1\le x\le R:T^t x\ge3\}.
 \end{aligned}}\tag{1127}
$$
$L_m=m+\lfloor8m/15\rfloor$。第一行没有将所有入口的误差乘上 $t$ 或档号。尤其按 $j$ 平方求和，最后一项只花常数。

## 1　把反向权重压入局部计数

对 $x\in B''$ 的单位且 $x\le R,\ H(x)>t+j+h_Y+1$，置 $N=t+j$。头 $N$ 步连同末点均大于 $Y$。取 $0\le i\le N$ 使 $M_i(x)$ 最小，记 $b=T^i x$。最小点唯一，因为 2 和 3 的正幂不能相等。和 (707) 相同，对任意 $1\le d\le i$，$M_d(T^{i-d}x)<1$。因 $(3Y)^{-1}<(\ln2)/(2c)$，实际乘积中的加法项不破坏一半速率，故
$$
 T^{i-d}x\ge 2^{d/(2c)} b,\qquad
 b\le x,\qquad M_e(b)>1\quad(1\le e\le N-i).
$$
$i\le j$ 时，$b$ 已在 (1126) 的表内。若 $i>j$，不要求剩余长度够读 $t$ 位。

固定 $i,b,a=A_i(x)$ 并令 $A=3^a2^{-i}$。每个可能的源满足 $A\le2^{-i/c}$，且
$$
 0\le \ln\frac b{Ax}\le \frac{C_c}b,\qquad
 C_c=\tfrac13\sum_{d\ge1}2^{-d/(2c)}.
$$
于是 $x$ 落在 $[(b-C_c)/A,b/A]$ 中且 $1/x\ll A/b$。按 (1122) 后得到的任意区间稀疏性和 $\nu(x)\ll1/x$，
$$
 \boxed{\displaystyle
 \sum_{\substack{x\text{ 如上，最小位置为 }i\\
                  T^i x=b,\ A_i(x)=a}}\nu(x)
   \ll \frac{A}{b}(1+C_c/A)^{1-g}
   \ll \frac{2^{-gi/c}}{b}.}\tag{1128}
$$
这一步不要求 $b$ 自身还是旧入口。对 $i\le j$，先对至多 $i+1$ 个 $a$ 求和，再对 $i$ 求和，得 $O(V_{R,t})$。

还有一个容易漏掉的问题。对 $i>j$ 时的 $b$ 直接求倒数和可能出现 $\ln R$。这时改为按**原始源**计数。由 $x\ge2^{i/(2c)} b>2^{j/(2c)}$，仅用 $\nu$ 的高处总尾即得 $O(2^{-gj/(2c)})$。再添 $x>R$ 的 $O(R^{-g})$，即得 (1127) 首行，可取 $\eta=g/(2c)$。令 $j\to\infty$ 得次行。

## 2　反向比较及极限

在第三行的时限下每个表内点都在 $B''$，因为正的加法修正只会提高实际高度。按 (1080) 的新入口版本，每个单位 $b$ 至少有 $c_0 R/b$ 个 $x\le R$ 首次到达 $B''$ 于 $b$。这些源在时刻 $t$ 不可能已到主环，且不同 $b$ 的源不相交。得到末行。若删掉最低点条件，$T^t b$ 未必还在主环外，不能原样用这一步。

对 $R\to\infty$ 且 $t\ge L_{\lceil\log_2 R\rceil}$，$V_{R,t}$ 趋于通过所有正向门槛且永不落到 $Y$ 以下或等于 $Y$ 的单位倒数和。确实可以用 $B''$ 上的可和倒数支配，每个固定点的资格有极限。该极限与 $z$ 双侧同阶，下界由 (1127)，上界用 $t=5\lceil\log_2 R\rceil$ 时的 (1081)，或直接在 $B''$ 上用 $\nu(b)\gg1/b$。非主分量的每个点都大于 $Y$。只保留 $b>Y$ 的版本也有同一极限，因为一旦到 1，以后每两步 $M$ 就乘上 $2^{2/c}(3/4)<1$。
