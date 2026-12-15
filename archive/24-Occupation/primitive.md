# XXIV　T503　四次和只按本层新增的频率递推

[总览](README.md) · [低位四重和](four-moment.md) · [三进制六重和](ternary-six.md) · [整数复核](primitive-ring.md) · [两头读同一个字](primitive-cut.md)

以下为有限字的计数工具。给 $0,1$ 权 $1-p,p$，$1/2<p<1$。为两种进位分别定义概率表 $\mu_{q,n}$，$q=2,3$，长度零均为点质量。

* $q=2$ 时，取 $n$ 位形式字，令 $j_i$ 为第 $i$ 个 1 的位置，位置从 0 起，次序从 1 起。按乘积权统计 $-\sum_i2^{j_i}3^{-i}\bmod2^n$。
* $q=3$ 时，取 $n$ 个独立间隔 $e_i$，质量 $p(1-p)^{e_i-1}$，按乘积权统计 $\sum_{i=1}^n3^{i-1}2^{-(e_1+\cdots+e_i)}\bmod3^n$。

两类表均只用各自的形式字，且向较小模数投影恰是原来的浅表。令 $\widehat\mu_n(u)$ 为相应模 $q^n$ 的特征和，采用正号指数，不除以群大小。暂省下标 $q$，写
$$
 \boxed{\begin{aligned}
 K_0&=1,\quad K_n=\sum_{u\bmod q^n}|\widehat\mu_n(u)|^4,\qquad
 P_n=\sum_{\substack{u\bmod q^n\\q\nmid u}}|\widehat\mu_n(u)|^4=K_n-K_{n-1}
                    \quad(n\ge1),\\
 P_{t+r}&\le K_t P_r\qquad(t\ge0,\ r\ge1).
 \end{aligned}}\tag{1343}
$$
本页 $P_n$ 专指新增频率的质量，与原量里的原像权 $P_n(y)$ 不同。只用 $K_n$ 分组会在每个长组重新付一次低阶频率的代价。

## 1　分离两层频率

两种随机字均有同一结构。已读的 $t$ 位或 $t$ 个间隔记为 $\omega$。在模 $q^{t+r}$ 下，其值为
$$
 b(\omega)+q^t c(\omega)X_r.
$$
这里 $X_r$ 独立，分布为 $\mu_r$；$b$ 用原来的低段公式，但按大模数求值；$c$ 分别是 $3^{-\#1(\omega)}$ 和 $2^{-\sum_{i\le t}e_i}$，均为单位。故 $b\bmod q^t$ 的分布是 $\mu_t$。这一步没有先固定总奇步数或总长度。

把频率写成 $w+q^r v$，其中 $q\nmid w$，$w\bmod q^r,\ v\bmod q^t$。展开特征和四次方，取四份前段 $\omega_i$，前二取正、后二取负。先对 $v$ 正交求和，只保留 $\sum_\pm b_i\equiv0\bmod q^t$，给因子 $q^t$。对固定四份前段，余下相位取绝对值，对 $w$ 用 Hölder：
$$
 \boxed{\displaystyle
 \sum_{w\bmod q^r,\ q\nmid w}\prod_{i=1}^4
             |\widehat\mu_r(c_i w)|
       \le P_r,\qquad
 q^t\Pr\left(\sum_\pm b_i=0\bmod q^t\right)=K_t .}\tag{1344}
$$
第一项是由于各 $c_i$ 分别置换同一组单位频率。再对前段积分得到 (1343)。三进制时各几何间隔虽无上界，所有概率和绝对收敛。只有后一段的频率可以在这里限为单位，第一段仍须付 $K_t$，不能擅自换成 $P_t$。

## 2　一层新增量控制所有长表

若某个 $h\ge1$、$0<d<1$ 满足
$$
 \boxed{\begin{gathered}
 c=q^{1-d},\qquad P_h\le(c-1)c^{h-1},\\
 K_n\ll c^n,\qquad
 \sup_{\substack{z\bmod q^n\\q\nmid a_1a_2a_3a_4}}
 \Pr\left(\sum_{i=1}^4 a_i X_n^{(i)}=z\bmod q^n\right)\ll q^{-dn}.
 \end{gathered}}\tag{1345}
$$
这里第二行是第一行的结论，四份 $X_n$ 独立。确实对 $n\ge h$ 有
$K_n\le K_{n-1}+P_h K_{n-h}$。取初值常数为 $\max_{0\le j<h} K_j c^{-j}$，归纳代入即得。最后用模 $q^n$ 的特征和反演和四次 Hölder。固定小 $h$ 时常数可以很大，本页只给长字的指数，不去改动已经向外取整的有限数值界。
