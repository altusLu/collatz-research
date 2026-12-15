# XXIV　T274　用同一个奇偶前缀条件标出逃逸与所有额外周期

[总览](README.md) · [零门槛的局限](ladder-escape.md) · [速率截停](rate-gate.md) · [正反两段的权重](tilted-weight.md) · [式 (221) 的上界](tilted-bound.md)

固定 $\mu=1/128$，$\lambda=\log_2 3$。对正向 $j$ 步记 $a_j^+(x)$ 为奇输入数，并令
$$
 M_j(x)=2^{\mu j}L_j(x)=3^{a_j^+(x)}2^{-(1-\mu)j},\qquad
 J_m=\{x:3^{128a_j^+(x)}>2^{127j}\ (1\le j\le m)\},\qquad
 J=\bigcap_{m\ge1}J_m .
$$
$M_0=1$。不同位置的 $M_j$ 永不相等。$J_m$ 是完整的奇偶字条件，读 $x\bmod 2^m$ 足够，不需要识别环或计算首次到 1 的时间。令 $Y=128$，也可取 $2^{48}$。对应 $h_Y=\max_{x\le Y}H(x)$ 的上界分别可取 75 和 2331，前者由[小范围整数复核](checks/ladder.py)给出，后者用 [式 (660)–(661)](clock48.md)。

## 1　一个受控的最小位置

若 $x,T x,\ldots,T^{N-1}x$ 都大于 $Y$，则对 $0\le j\le N$ 有
$$
 \boxed{\displaystyle
 M_j(x)=2^{\mu j} w_j(x)\frac{T^jx}{x}
     \ge 2^{j/256}\frac{T^j x}{x},\qquad
 t=\underset{0\le j\le N}{\arg\min}\ M_j(x)
 \ \Longrightarrow\
 \begin{cases}
 t\le256\log_2 x,\quad b=T^t x\le 2^{-t/256}x,\\
 b\in J_{N-t},\\
 M_i(T^{t-i}x)<1\quad(1\le i\le t).
 \end{cases}}\tag{707}
$$
因为每个奇步损失的自然对数是 $\ln(1+1/(3u))<1/(3\cdot129)<(\ln2)/256$，所以得到首式。$M_t\le M_0=1$ 且 $T^t x\ge1$，给出时间及高度界。后一段的任意前缀都是 $M_{t+i}/M_t>1$，前一段的任意非空后缀都是 $M_t/M_{t-i}<1$。没有从净增长推断逐段增长。

设 $C_1=\{H<\infty\}$。对 $x\notin C_1$ 全部未来点大于 $Y$，故 $M_j\to\infty$，可取无限时间的唯一最小位置。对 $x\in C_1$，到达 1 后每两步的乘子为 $2^{2/128}(3/4)<1$，故 $M_j\to0$。因此
$$
 \boxed{\begin{aligned}
 J&\subset C_1^c,\qquad
 x\notin C_1\ \Longleftrightarrow\ \exists t\ge0:\ T^t x\in J,\\
 \tau_J(x)&=\arg\min_{j\ge0}M_j(x)\le256\log_2 x
                         \quad (x\notin C_1),\\
 \tau_J(x)=t,\ T^t x=b\in J
 &\ \Longleftrightarrow\ 
 T^t x=b\in J,\quad M_i(T^{t-i}x)<1\quad(1\le i\le t).
 \end{aligned}}\tag{708}
$$
确实，最小位置以前每个点都有一次跌破门槛的未来时刻，最小位置本身则再也不跌破。反过来，最后一行右侧保证前面没有更早的 $J$ 点。每个非主分量都有三进制单位落在 $J$ 中，从一个已是单位的点出发用 (708) 即可。这里也包括绕额外环无数次的轨道，整个论证不需要环长估计。

## 2　一个仅用二进制低位的有限筛

$M_i>1$ 蕴涵真实值 $T^i x>2^{-\mu i}x$，所以 $J\subset B_\mu$。有限的 $J_m$ 不一定在 $B_\mu$ 内。置
$$
 D_m(Y)=\sum_{\substack{Y<b\le2^m,\ 3\nmid b\\ b\in J_m}}\frac1b.
$$
有
$$
 \boxed{\begin{aligned}
 \sum_{\substack{R<b\le2^m\\ b\in J_m}}1/b&\ll R^{-0.046}\quad(R\ge1),\\
 D_m(Y)&\longrightarrow \sum_{b\in J,\ 3\nmid b}1/b,\qquad
 D_{m+1}(Y)-D_m(Y)\le 2\cdot2^{-0.046(m+1)} .
 \end{aligned}}\tag{709}
$$
在 $2^{s-1}<b\le 2^s,\ s\le m$，先用 $s$ 位双射。能通过的字必有 $a_s^+>(1-\mu)s/\lambda$。对每个这样的字赋权 $(5/8)^{a_s^+}(3/8)^{s-a_s^+}$，总权不超过 1，单字权大于 $2^{-0.954s}$，见 [式 (663)](rate-gate.md) 的初等部分。故本档至多 $2^{0.954s}$ 个，倒数和至多 $2\cdot 2^{-0.046s}$。只有最新的一档可能增添质量。先截断再逐源取极限即得 (709)。

因此已知 $D_m(Y)$ 有极限，且趋零等价于 (221) 的消失。这一步本身尚未把 $D_m(Y)$ 与 $d_0(1-p)$ 的数值大小联系起来。下一页用 (708) 末行把全部非主质量分配到这些字上。
