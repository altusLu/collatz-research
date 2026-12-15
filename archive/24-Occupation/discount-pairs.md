# XXIV　T559–T563　两支逆像的合并与奇步损失，分别控制逃逸和回访

[总览](README.md) · [整数斜率和](loss.md) · [损失](loss-limit.md) · [高处极限](peak-tail.md) · [有限深度支配](peak-finite.md) · [首达乘积](first-pairs.md) · [原系数](../22-Balance/limits.md)

先对每个奇输入 $a$ 及其同末点的偶输入 $3a+1$ 计算三进制斜率和，得到逃逸系数的双侧估计。额外环在这一步全抵消，所以再用不扣除实修正的倒数和做独立检查。最后的 (1524) 保留两项在原时钟下的代价。

## T559　在实际三进制逆权上，合并增量扣去奇步损失正好只留下逃逸

用正号，$d_0=\ln(4/3)/2$。写
$$
 G(y)=\mathscr H(y)/y,\qquad
 g(x)=1_{\{x\ {\rm 奇}\}}/(3x+1),\qquad V(x)=(1-g(x))G(x).
$$
本节 $V$ 是非负数列。由 (357)，$G(y)=\sum_{Tx=y}V(x)$。取任意非负凸 Lipschitz 函数 $F$，$F(0)=F'(0+)=0$，定义
$$
 \boxed{\begin{aligned}
 C_F(y)&=F(G(y))-\sum_{Tx=y} F(V(x))\ \ge0,\\
 L_F(y)&=F(G(y))-F(V(y))\ \ge0,\\
 \sum_y C_F(y)-\sum_y L_F(y)
   &=\sum_{C\ {\rm 逃逸}} F(d_0m_{C,-}).
 \end{aligned}}\tag{1511}
$$
两个非负级数分别收敛。$m_{C,-}$ 沿用 (363)。其中 $d_0m_{C,-}$ 是在这个分量上沿逃逸尾保留下来的质量。只要 $G$，两组局部项就能分别写出，求和时不用识别哪些点在环上。

### 1　先把一个逆树的远端给清楚

令 $B_y=\{x:\exists j\ge0,\ T^jx=y\}$，$m(y)=d_0d(B_y)$。若 $y$ 非周期，记 $Z_l=\{x:T^lx=y\}$。则
$$
 \boxed{\begin{aligned}
 \sum_{x\in Z_l}m(x)=m(y),\qquad
 &\max_{x\in Z_l}m(x)\longrightarrow0,\\
 \sum_{v\in B_y} C_F(v)&=F(V(y))+\sum_{v\in B_y} L_F(v).
 \end{aligned}}\tag{1512}
$$
每层逆子树不交，只漏前面有限多层的点，故首式由 (460) 成立。对最大值，固定 $D$。在从 $x\le D$ 出发的有限多条正向路上，能到达 $y$ 的点都在这些路第一次到达 $y$ 以前或恰在该点。因 $y$ 非周期，合计只有有限多个。余下点 $v$ 有 $m(v)\le 1/D+C\eta(D)$，由 [T224 第 2 节](peak-tail.md) 对 $m$ 的估计。令 $l$ 先趋于无穷再令 $D$ 趋于无穷，即得次式。不能将上式的最大值直接推广到所有逃逸路径上的高点。

在第 0 到 $l-1$ 层相加 $C_F-L_F$，中间的边严格相消，留下 $F(V(y))-\sum_{Z_l}F(V(x))$。最后一和趋零，因为 $0\le V(x)\le G(x)\le m(x)$ 由 (574)，且 $F(s)=o(s)$。全部 $L_F$ 之和至多 $\operatorname{Lip}(F)\mathcal L$，由 (361)–(363) 有限。因此可以把非负的 $C_F$ 逐层加完，得 (1512)。

### 2　环和无重复的尾段要分别计算

对任一分量 $C$，有
$$
 \boxed{\displaystyle
 \sum_{y\in C} C_F(y)=\sum_{y\in C}L_F(y)+
 \begin{cases}
  0&C\ {\rm 周期},\\
  F(d_0m_{C,-})&C\ {\rm 逃逸}.
 \end{cases}}\tag{1513}
$$
对环外的直接入口 $z$，即 $z$ 非周期但 $Tz$ 在环上，先对 $B_z$ 用 (1512)。环上将 $C_F-L_F$ 相加，环内边消去，剩下的正好是这些 $-F(V(z))$。所有环外点由这些互不相交的树穷尽。

在逃逸分量中任选 $x$，$B_{T^j x}$ 递增且并为整个分量。由 (576)，$G(T^j x)\to d_0m_{C,-}$，且 $T^j x\to\infty$，$V$ 也有同一极限。两侧分别取极限即可。最后 $\sum_C d_0 m_{C,-}\le d_0$（只对逃逸分量），故总的右边有限，得到 (1511)。

本节的条件 $F'(0+)=0$ 有实际作用。若取 $F(s)=s$，(1512) 中远端整层会保留质量 $m(y)$。确实，对 $x\in Z_l$ 用 (573) 得 $m(x)-V(x)=\mathcal L(B_x)$。这些不交树的并包含于深度至少 $l$ 的部分，损失总和有限，所以 $\sum_{Z_l}V(x)\to m(y)$。另一个条件是控制大值时只需付一次量级的损失。直接取全轴平方还需检查未知环上 $gG^2$ 的可和性。

## T560　一个绝对收敛的三进制有符号和夹住式 (221) 的非周期系数

固定 $K=1/6>d_0$，取 $F(s)=s^2-(s-K)_+^2$。记
$$
 A(a)=G(a),\quad B(a)=G(3a+1),\quad r_a=\frac{3a}{3a+1},\qquad
 W(a)=r_a A(a)+B(a)\qquad(a\text{ 正奇数}).
$$
$W(a)=G((3a+1)/2)$。T560–T561 用 $A,B,W$ 表示这三个数。定义
$$
 \boxed{\begin{aligned}
 D(a)&=F(W(a))-F(A(a))-F(B(a)),\\
 S&=\sum_{a\ge1,\ a\ {\rm 奇}}D(a)
   =\sum_{a\ge3,\ a\ {\rm 奇}}D(a)-G(4)^2
   =d_0^2\sum_{C\ {\rm 逃逸}}m_{C,-}^2,\\
 0\le S&\le\lim_n\mathcal E_n^{\rm off}/n
                         \le e^{0.111406}S .
 \end{aligned}}\tag{1514}
$$
所有有两个前驱的位置由 $(a,3a+1)$ 恰取一次。把该处的 $C_F$ 与奇前驱的 $L_F$ 放在同一行，$F(r_a A)$ 消去，就得到 $D(a)$。(1511) 保证绝对收敛。$a=1$ 时 $G(2)=G(1)$，故仅留下 $-F(G(4))=-G(4)^2$，因 4 非周期。另一方面 $m_{C,-}\le q_C$，逃逸路全高于 $2^{53}$ 且无重复，(1490) 给 $m_{C,-}\ge e^{-0.055703}q_C$。用 (220) 得末行。若不用这一档的计算，可把指数换为 (576) 给出的 $0.294$。

### 1　只用有限余数，不必判断是否回返

对输入表 $h$ 将上式的 $A,B$ 换为 $h(a)/a,\ h(3a+1)/(3a+1)$，仍以同一加法定义 $W$，记结果为 $D_h(a)$。允许 $h=\mathscr H_l$ 或 $h=\rho_l$，分别是 (357)、(372) 的有限三进制表。则
$$
 \boxed{\displaystyle
 \sum_{a\text{ 奇}}|D_h(a)-D(a)|\longrightarrow0,\qquad
 \sum_{\substack{1\le a\le M\\a\text{ 奇}}}D_h(a)
       \longrightarrow S
       \quad(\min(l,M)\to\infty).}\tag{1515}
$$
可以让 $M$ 任意慢地增长。特别注意 $W$ 使用同一份表的两支合计，有限 $l$ 时不将它换成同一层在末点的值。

记 $\mathcal C(u,v)=F(u+v)-F(u)-F(v)$。由 $F''(s)=2\,1_{0<s<K}$ 几乎处处成立，对矩形积分有
$$
 \boxed{\displaystyle
 \min(u,K)\min(v,K)\le\mathcal C(u,v)
                \le2\min(u,K)\min(v,K).}\tag{1516}
$$
将两边长度先截到 $K$，在此矩形内用中心反射，至少一半的面积在 $s+t\le K$。这也覆盖某一边长为零的情形。

对单位 $a$，(578) 分别给有限 $A,B$ 以极限值的常数倍上界。将 $D_h$ 分成 $\mathcal C(r_a A,B)$ 与 $-[F(A)-F(r_a A)]$。前者由 (1516) 以极限的相应合并项支配，后者的绝对值由 $C g(a)G(a)$ 支配，两种都可和。若 $3\mid a$，则 $\rho_l(a)=0$（$l\ge1$），$\mathscr H_l(a)=2^{-l}$。后者给合并总量至多 $C2^{-l}\sum_{a\ {\rm 奇}}G(3a+1)/a=O(2^{-l})$，由 (358)。损失总量也为 $O(2^{-l})$。逐点极限给 (1515)。

与 (467) 相比，(1514) 不必先做首次到达筛选，保留所有环的反复访问并在每一步扣除平移。其代价是任一周期分量在这整个有符号和中恰好给零。仅证 $S\le0$ 只能排除逃逸。本页 T562 将单列周期项。

## T561　单个负项需要怎样的三进制异常，额外环为什么一定产生负项

沿用 (1514)，$a$ 正奇，$b=3a+1,\ y=b/2,\ K=1/6$。取 $c_*=\inf_{3\nmid z}\mathscr H(z)>0$，见 [式 (574)](peak.md)。

### 1　两支都在环外时的符号

若 $y$ 非周期，两个前驱也非周期，所以 $G(y),G(a),G(b)\le d_0<K$，整行全在平方区。直接展开得
$$
 \boxed{\begin{aligned}
 D(a)&=\frac{6\mathscr H(a)}{b^2}
       \left[\mathscr H(b)-\left(1+\frac1{6a}\right)G(a)\right],\\
 D(a)<0&\quad\Longrightarrow\quad
 3\nmid a,\qquad G(a)>\frac{6a}{6a+1}c_* .
 \end{aligned}}\tag{1517}
$$
当 $3\nmid a$ 时，首行方括号严格为负也是充要条件。它在 $a$ 与 $3a+1$ 两个相关的整数上同时读取三进制逆权。不能把第二个因子换成完整余数平均 1。

故这类负项全在**固定有限多条正向路**上。用 (576) 证明中的有限源覆盖，取 $D_0$ 充分大，使从 $x\le D_0$ 出发的路以外，非周期点的 $G$ 小于 $6c_*/7$ 即可。若无逃逸，就只剩有限多个这样的负项。更一般地，若沿逃逸路径反复出现 (1517) 的负项，则该分量有 $d_0m_{C,-}\ge c_*$。这种分量至多 $\lfloor d_0/c_*\rfloor$ 个。这里的常数尚未数值化。

### 2　整条环上必须扣掉所有直接入口

令 $O$ 为任意最小周期，$\Gamma_O=\{z\notin O:Tz\in O\}$。不论其前驱如何排列，都有
$$
 \boxed{\displaystyle
 \sum_{\substack{a\ {\rm 奇}\\ (3a+1)/2\in O}}D(a)
       =-\sum_{z\in\Gamma_O}G(z)^2<0 .}\tag{1518}
$$
在环上求和 $F(G(y))-\sum_{Tx=y}F(G(x))$，只有一个偶前驱的位置恰好给零，其余位置就是 $D(a)$。内部抵消后只剩负的入口项。每个入口都非周期。环至少有一个奇点 $a$，其 $3a+1$ 是环外的模 3 单位，故严格性来自 (574)。由相同的前驱计数或 (1512)，整批环外树的贡献恰为右边的相反数。

### 3　用负部上界周期的二次增长系数

写 $z_O=d_0 q_{C(O)}$，$\ell_O$ 为环长。由 (574)、(1490)，每个直接入口有 $G(z)\ge e^{-0.055703}m(z)$，这里限额外环。各入口的 $m$ 之和为 $z_O$，个数至多 $\ell_O$。故
$$
 \boxed{\begin{aligned}
 \lim_n\frac{\mathcal E_n^{\rm cyc}}{n^2}
     &=\sum_{O\ {\rm 额外}}\frac{z_O^2}{\ell_O}\\
     &\le e^{0.111406}
      \sum_{\substack{a\ge3,\ a\ {\rm 奇}\\(3a+1)/2\ {\rm 在环上}}}
                     (-D(a))_+\\
     &\le e^{0.111406}\sum_{a>2^{53},\ a\ {\rm 奇}}(-D(a))_+ .
 \end{aligned}}\tag{1519}
$$
第二步是柯西不等式及 (1518)。末步用 (1475)，任一通向额外环的前驱自身都不在已验证区。小的负部只能给小的二次系数。若能排除这片高处的负项，并证明 $S\le0$，就能得到式 (221) 消失。但 (1517) 不能用于环上末点，亦未证明主分量内的高点完全没有负项。下节给出无须这种额外假设的局部周期检验。

## T562　用普通倒数和的两个前驱辨认全部额外周期

取同一个有理门槛 $K=1/6$，另用
$$
 \boxed{\begin{aligned}
 W_n(y)&=\frac1n\sum_{t=n}^{2n-1}P_t(y),\\
 c_K(u,v)&=(u+v-K)_+-(u-K)_+-(v-K)_+,\\
 \Pi_n&=\sum_{a\ge3,\ a\ {\rm 奇}}c_K(W_n(a),W_n(3a+1))\ \ge0 .
 \end{aligned}}\tag{1520}
$$
这里不乘斜率扣除因子。$c_K$ 非负且至多 $\min(K,u,v)$。只要 $u+v\le K$ 就是零。每个固定 $n$ 都只需有限项。例如对 $y>2\cdot3^{2n}$ 的目标，逆深度 $t+1\le 2n$ 的实截距至多 $3^{2n}$，每个逆像倒数至多 $2(3/2)^{2n}/y$，个数至多 $2^{2n}$，故 $y>12\cdot3^{2n}$ 可略。这里用的是末点 $y=(3a+1)/2$ 上的平均 $P_{t+1}(y)$。

用 $\mu=1/128$，$\nu=w_\mu,\ L_t=\sum_{j=1}^t U^j\nu$。$Q$ 为 (623) 在此入口下的极限，$Q=\!U(1_{B_\mu^c}Q)$，$1_{B_\mu}Q=\nu$。对非周期点 $y$ 同时有
$$
 \boxed{\begin{aligned}
 Q(y)+L_n(y)-e_n(y)&\le W_n(y)\le m(y)+e_n(y),\\
 \sup_{y\ {\rm 非周期}}e_n(y)+
               \sum_{z\in\Gamma}e_n(z)&\ll1/n,\qquad e_n\ge0 ,
 \end{aligned}}\tag{1521}
$$
$\Gamma$ 包含所有直接环外入口。窗口整体往后平移一步也有相同估计。

**证明。** 对固定非周期点，$m(y)=Q(y)+\sum_{j\ge1}(U^j\nu)(y)$。这是 (664) 取极限，每个 $b$ 至多访问一次，用 (665)、(663) 支配。故只需控制 $P_t-Q-L_t$ 的平均绝对误差。$Q_t-Q$ 对全部 $t$ 的逐点绝对和一致有界，在 $\Gamma$ 上也绝对可和，由 (623) 及环点和一步原像的稀疏性。余项是 $\sum_{i<t}U^{t-i}(h_i-\nu)$。对每个 $i$，$j=t-i$ 从 1 到无穷时，单个源至多一次到指定非周期点，亦至多一次到 $\Gamma$ 整体。故把两种代价在全部 $t$ 上相加，最多 $2\sum_i\|h_i-\nu\|_1<\infty$。除以 $n$ 即得 (1521)。

由 $m(y)\le d_0<K$，充分大的 $n$ 上，(1520) 的非周期末点**同时全为零**。若在环上，有且只有一条环内前驱，另一条若存在即为 $z\in\Gamma$。这时 $W_n(z)<K$。环内前驱只要 $W_n\ge K$ 就恰给 $W_n(z)$，对任一固定环最终如此，由 (219)。对每个 $z\in\Gamma_O$，(1521) 和 $Q(z)+L_n(z)\uparrow m(z)$ 给 $W_n(z)\to m(z)$。先保留有限多个环给下界，再用 $0\le c_K\le W_n(z)$、(1521) 对 $\Gamma$ 的总误差及 $\sum_{z\in\Gamma_O}m(z)=z_O$，得到
$$
 \boxed{\displaystyle
 \Pi_n\to z_{\rm cyc}:=\sum_{O\ {\rm 额外}} z_O,\qquad
 z_{\rm cyc}=0\quad\Longleftrightarrow\quad
      \Pi_n=0\ \text{对所有充分大的 }n .}\tag{1522}
$$
门槛大于 $d_0$ 和整段平均同时使用。没有证明从某个已知的显式时刻开始可作这种判定。

## T563　把两种局部量一同代回原平方和

写 $G_n(y)=\mathscr H_n(y)/y$，沿用 (1514) 的 $F$，取
$$
 \boxed{\begin{aligned}
 X_n&=\frac1n\sum_{1\le y\le 2^n}F(G_n(y)),\\
 X_n&=\frac1n\sum_{y\ge1}F(1/y)
    +\frac1n\sum_{j=0}^{n-1}\sum_{a\ {\rm 正奇}}D_{\mathscr H_j}(a)
       +O(n^2(3/4)^n)
   \ \longrightarrow S .
 \end{aligned}}\tag{1523}
$$
(357) 把 $F(G_{j+1})$ 在每个末点展开。有一个偶前驱而无奇前驱的位置直接相消。余下的正好是 (1515) 的两支。单层的 $F$ 和有限，因为 $F(G_j)\le P_j^2$。对 $y>2^n$ 用 (273)，最后用 (1515) 的算术平均。

对某绝对常数 $C$ 和 $\ell_*=272500658$（或取 1）有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le C(X_n+\Pi_n+1/n)\\
 &\quad+\min\left\{
  \frac{(n\Pi_n+C)^2}{n\ell_*},
             Cn(\Pi_n+C/n)^{21/10}\right\}.
 \end{aligned}}\tag{1524}
$$

**先看倒数和有界的部分。** 在所有 $y\ge3$ 上有 $G_n(y)\gg\min(P_n(y),1)$。非周期点由 (1490) 直接得到。在额外环 $O$ 上，若 $n<\ell_O\lceil1/\Delta_O\rceil$，首次到目标以后至多补这么多圈，全部修正仍有绝对上界。若时间更长，只取最后 $\ell_O\lceil1/\Delta_O\rceil$ 个可能的首次入环时刻。对每个环上奇点 $u$，从环外 $3u+1$ 进入，恰有 $\lceil1/\Delta_O\rceil$ 个时刻能走到指定 $y$。具体地，令 $r=\lceil1/\Delta_O\rceil$，在 $n-r\ell_O<t\le n$ 中取满足 $T^{n-t}(Tu)=y$ 的 $t$。在 (607) 中取 $Y=3u+1$ 和时刻 $t-1$。这些源的首次入环时刻为 $t$，最后的环外点为 $3u+1$，所以不同 $(t,u)$ 互不重叠。每组如 (613) 给出 $\gg1/(3u+1)$ 的倒数和。到 $3u+1$ 时无重复，随后至多走 $\lceil1/\Delta_O\rceil$ 圈再多一圈，扣除后仍保留固定比例。求和用 $\sum_{u\in O,\ u\ {\rm 奇}}1/(3u+1)\gg\Delta_O$。于是只要 $P_n(y)$ 有某个绝对上界，就有 $P_n(y)^2\ll F(G_n(y))$。

**大值能用 (1520) 支付。** 由 (664)，$\sup_{t,y}|P_t(y)-L_t(y)|\le C_0$。非周期点 $L_n\le d_0$。每条环的 $L_n$ 在环上振幅不超过 $d_0$，因为每个源在不同相位的计次至多差 1。只挑平均值 $L_n(O)/\ell_O>K+C_0+d_0$ 的额外环，未挑中的点全部适用上一段。挑中的环在每点都有 $W_n\ge K$，因为 $L_t$ 逐点不减。

对挑中的环，$W'_n=UW_n$ 也在每点至少为 $K$。记 $\Phi(s)=(s-K)_+$，$\Pi_n(O)$ 只收 (1520) 中末点在 $O$ 的项。下式第一行对每个额外环都成立，第二行只对挑中的环成立。符号 $P_t(O)$ 表示对环内求和。
$$
 \begin{aligned}
 n\Pi_n(O)
 &=n\sum_{y\in O}\big(\Phi(W'_n(y))-\Phi(W_n(y))\big)
       -n\sum_{z\in\Gamma_O}\Phi(W_n(z))\\
 &= P_{2n}(O)-P_n(O)-n\sum_{z\in\Gamma_O}\Phi(W_n(z)).
 \end{aligned}
$$
第一行逐末点扣除前驱，第二行用 $n(W'_n-W_n)=P_{2n}-P_n$。由 (1521)，全部入口扣项乘 $n$ 后总计 $O(1)$。每个源一经入环就不离开，故 $L_{2n}(O)-L_n(O)\ge L_n(O)$。由 [(681) 的证明](deficit-square.md)，$P_t-L_t$ 限于全部环的一次范数一致有界。于是只对挑中的环写 $p_O=P_n(O)$，有
$$
 \sum p_O\le \sum\big(P_{2n}(O)-P_n(O)\big)+O(1)\le n\Pi_n+C .
$$
每环 $P_n$ 的振幅至多 $d_0+2C_0$，故平方和至多 $p_O^2/\ell_O+C p_O$。或者由 [(793)–(794)](clipped.md) 证明中的 $p_O\gg n\Delta_O$ 及 (527)，用 $1/\ell_O\ll(p_O/n)^{1/10}$。两种相加后除 $n$，用 (273) 补 $X_n$ 截掉的尾，得 (1524)。有限多个小时刻可调大常数。

$$
 \boxed{\displaystyle
 \liminf_n\mathcal E_n(2^n)/n=0
 \quad\Longleftrightarrow\quad
 \liminf_n(X_n+\Pi_n)=0
 \quad\Longleftrightarrow\quad S\le0,\ z_{\rm cyc}=0 .}\tag{1525}
$$
中间的下极限其实是 $S+z_{\rm cyc}$。为零时由 (1522) 可把整个回访项删去，再由 (1523)–(1524) 得原式。反向用 T95、T110。新得到的是 (1517)–(1519) 的负项约束和 (1521) 的一致误差。**未证** $S\le0$，也未证 $\Pi_n$ 最终为零。仅将原判据分写为这两个条件，不降低这两个条件各自的证明负担。

### 自检　截至同一步能否比 T307 更容易

沿用 [T307](clipped.md) 的 $f(t)=\min(t^2,t)$ 和 $Z_m=m^{-1}\sum_{y\ge3}f(P_m(y)/d_0)$。上标 $\rm cyc$ 只取额外环点。先对原组合逐项比较，
$$
 \begin{aligned}
 d_0 Z_n &\le C X_n+\Pi_n+C/n,\\
 X_n &\le 2K d_0 Z_n+C/n,\qquad
 \Pi_n\le 2d_0 Z_{2n}^{\rm cyc}+C/n .
 \end{aligned}
$$
第一行对挑中的环用 $d_0 f(P_n/d_0)\le P_n$ 及上面的 $\sum p_O\le n\Pi_n+C$，其余点用 $d_0 f(P_n/d_0)\le P_n^2/d_0\ll F(G_n)$。高处截尾由 (273) 给总计 $O(1)$。反向因为 $G_n\le P_n$、$F(s)\le\min(s^2,2Ks)$ 且 $d_0<K$，故 $y\ge3$ 处有 $F(G_n)\le 2K d_0 f(P_n/d_0)$。$y=1,2$ 的 $G_n$ 由 (358) 一致有界。

对 $\Pi_n$，由 (1521) 可只算额外环，有限多个小时刻计入常数。上面的环上恒等式第一行给
$$
 n\Pi_n(O)\le\sum_{\substack{y\in O\\W'_n(y)>K}} P_{2n}(y).
$$
当 $P_{2n}(y)\ge d_0$ 时，右项恰为 $d_0 f(P_{2n}(y)/d_0)$。其余入选点都有 $W'_n-P_{2n}> K-d_0$。因 $L_t$ 逐点不减且 $P_t-L_t$ 在全部环上的一次范数一致有界，$(W'_n-P_{2n})_+$ 在全部环上的一次范数也一致有界。故此类点总共只有 $O(1)$ 个。

**把两张表的最晚读数对齐。** 取 $m\ge2,\ n=\lfloor m/2\rfloor$，周期窗口只用 $n,\ldots,2n-1$。有
$$
 \boxed{\begin{aligned}
 d_0 Z_m &\le C X_m+\Pi_n+C/m,\\
 X_m+\Pi_n &\le \tfrac73 d_0 Z_m+C/m .
 \end{aligned}}
$$
第二行由上面的逐项界得到。若 $m=2n+1$，在 $2n Z_{2n}^{\rm cyc}$ 中把 $P_{2n}$ 换成 $L_{2n}$ 用 (681)，再用 $f$ 不减得 $\le m Z_m^{\rm cyc}+O(1)$，且 $Z_m$ 一致有界。系数为 $2+2K$。

为证第一行，这次选出 $W_n$ 在其上处处至少为 $K$ 的额外环。$W'_n$ 在这些环上也处处至少为 $K$。记 $p_O=P_m(O)$。有
$$
 \sum_{\rm 选中}p_O\le2\sum_{\rm 选中}\big(P_{2n}(O)-P_n(O)\big)+O(1)
        \le 2n\Pi_n+O(1).
$$
第一步用 $L_{2n}(O)\le2(L_{2n}(O)-L_n(O))$、(681) 和 $\|L_{2n+1}-L_{2n}\|_1=d_0$。第二步仍须由 (1521) 支付环外入口的超额。

对其余额外环，写 $D=0.055703$。由 [(613)](ring-floor.md) 和 $\Delta_O\le D$，有
$c'\lfloor n/\ell_O\rfloor\Delta_O<K$，故 $n\Delta_O/\ell_O<D+K/c'$。任一到环上 $y$ 的 $m$ 步路径，直到首次到 $y$ 的输入互异，随后恰走整圈。由 [(1490)](history-gap.md)，
$$
 \Delta_m(x)\le D+m\Delta_O/\ell_O\le D+3(D+K/c').
$$
于是 $G_m(y)\gg P_m(y)$，从而 $d_0 f(P_m(y)/d_0)\ll F(G_m(y))$。非周期点的比较同前。加总并截尾即得第一行。这里的常数未数值化，不依赖单个分量的密度或入环时间。

### 未截平方和还需要一笔晚入环费用

$F$ 在 $K$ 以上为一次函数。即使 $G_m\gg P_m$，也不能就此把 $P_m^2$ 换成 $F(G_m)$。只看时间分布即可看出区别。取 $n=h^3,\ \ell=h$，在 $\ell$ 个位置均分总量 $v(t-2n+h^2)_+$，其中 $0<v<K$。每个位置在窗口内的均值小于 $K$，第 $2n$ 步截过的总量除以 $2n$ 是 $O(1/h)$，但未截平方和除以 $2n$ 恰是 $v^2/2$。这是逐尺度的标量测试，未构造整数轨道。

改用 [T421](four-gate.md) 的长入口权 $\nu'$，$\widetilde L_j=\sum_{i=1}^j U^i\nu'$。令 $\sigma(b)$ 是 $b$ 在**正时刻**首次位于额外环的时刻，不发生时为无穷。置
$$
 \rho_m=\sum_{n<\sigma(b)\le m}\nu'(b),\qquad g=0.06603 .
$$
则
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_m}m
 &\le C(X_m+\Pi_n+\rho_m+1/m)\\
 &\quad+\min\left\{\frac{(m\Pi_n+C)^2}{m\ell_*},
                 C m(\Pi_n+C/m)^{21/10}\right\},\\
 \sum_{j\ge1}\rho_{2^j}&\le d_0,\qquad
 \sum_{m\ge2}\rho_m/m<\infty,\qquad
 \rho_m\ll (X_m+1/m)^{g/(1+g)} .
 \end{aligned}}
$$
其中 $\rho_m\to0$，因为它不超过 $\nu'$ 在 $n<\sigma<\infty$ 上的质量。这里同样保留了原式 (1524) 的回访项，只需要截止到 $m$ 的表。最后一个幂界可以代替未知的 $\rho_m$，不声称代替后的量可和。

**证明。** 选中环按刚证的 $p_O$ 总界和 (1524) 的最后一步处理，非周期点仍由 $X_m$ 控制。余下每个环 $O$ 有一点 $W_n<K$。由 (1109) 的一致二范数误差及 $\widetilde L_t$ 每环振幅至多 $d_0$，
$$
 \frac1n\sum_{t=n}^{2n-1}\widetilde L_t(O)\le C\ell_O .
$$
每个走向此环的源，自 $\sigma$ 起对 $\widetilde L_t(O)$ 的贡献是 $\nu'(b)k_t$，$k_t=(t-\sigma+1)_+$。记 $\bar k=n^{-1}\sum_{t=n}^{2n-1}k_t$。分早晚两组。

- $\sigma\le n$ 时 $k_m\le3\bar k$。故早组在第 $m$ 层总量不超过 $C\ell_O$，逐点量 $e(y)$ 由振幅知一致有界。于是 $e(y)^2\ll f(P_m(y)/d_0)+|\widetilde L_m(y)-P_m(y)|^2$，按 $e(y)\le2P_m(y)$ 与否即得。第一项在这些环上已由 $F(G_m(y))$ 控制，第二项全体求和 $O(1)$。
- $n<\sigma\le m$ 时 $k_m^2\le4n\bar k+5$，因为 $2n\bar k=k_{2n}(k_{2n}-1)$ 且 $k_m\le k_{2n}+1$。设这些源的总权为 $r_O$、第 $m$ 层环上总量为 $b_O$。柯西给 $b_O^2\le r_O(4Cn\ell_O+5r_O)$。逐点振幅至多 $r_O$，故平方和至多 $b_O^2/\ell_O+r_O b_O\ll m r_O$。

合并两组再付 (1109) 的有界平方误差即得上界。对每个有限 $\sigma$，只在 $\sigma\le m<2\sigma$ 计费，故两种求和界均成立。最后，这些晚源的前 $n$ 个正时刻全是非周期点。由非负性及 (1109)，
$$
 n\sum_{n<\sigma(b)\le m}\nu'(b)^2
 \le\sum_{y\ {\rm 非周期}}\widetilde L_m(y)^2
 \ll 1+m X_m .
$$
对 $b\le R$ 用 (1109) 中的 $\nu'(b)=0$ 或 $\nu'(b)\gg 1/R$。对 $b>R$ 直接用 [式 (1355)](primitive-energy.md)。故 $\rho_m\ll R(X_m+1/m)+R^{-g}$，优化 $R\ge1$ 即得。若只用 (1109) 可改取 $g=0.062$。

**结论。** 把两支读数与旧表对齐后，对有界量只差常数倍与 $O(1/m)$。对未截原量，晚入环可单独支付，已经入环后的反复访问仍会放大。此处没有证明 $Z_m$ 趋零，也没有给 $X_m+\Pi_m$ 和 $Z_m$ 用同一个下标的双向有限估计。

### 再与 T178 对到每一行，外面的正负项合计还剩多少

取正整数 $R$，保留从 $[1,R]$ 出发最终能经过的**所有**点
$$
 U_R=\{T^jx:1\le x\le R,\ j\ge0\},\qquad
 E_R=\mathbb N\setminus U_R,\qquad
 \partial E_R=\{w\in E_R:Tw\in U_R\}.
$$
这里 $U_R$ 可能无穷，不能假定这张表可以在给定时限内列完。设 $y=(3a+1)/2$，按**合并点 $y$** 选行。在这个无限时限下，$y\in E_R$ 等价于 $a,3a+1$ **都**在 $E_R$，用前向闭合，且 $y\le R$ 时 $a\le R$。这与漏掉任一臂就删行的 [T186](sparse-pairs.md) 有别。写 $d_y=D(a)$，没有奇前驱时 $d_y=0$。设 $z_C=d_0q_C$，$s_C=d_0 m_{C,-}$（逃逸时），$g_1=0.06603$。记
$$
 S_R^{\rm out}=\sum_{y\in E_R} d_y,\qquad
 W_R^{\rm out}=\sum_{\substack{a\ {\rm 奇}\\(3a+1)/2\in E_R}}2m(a)m(3a+1).
$$
由绝对收敛，两者均无求和顺序问题。$W_R^\circ$ 表示从 $W_R^{\rm out}$ 减掉**整批未触及的额外周期分量**在 [(466)](first-pairs.md) 中的量，即对每个 $\min C>R$ 的周期分量减 $2z_C^2+\sum_{z\in\Gamma_C} m(z)^2$，包括环外树。

有下列一致比较，
$$
 \boxed{\begin{aligned}
 S_R^{\rm out}
   &=\sum_{w\in\partial E_R}G(w)^2
        +\sum_{\substack{C\ {\rm 逃逸}\\\min C>R}}s_C^2,\\
 W_R^\circ
   &=\sum_{w\in\partial E_R}m(w)^2
        +\sum_{\substack{C\ {\rm 逃逸}\\\min C>R}}z_C^2,\\
 0\le W_R^\circ-S_R^{\rm out}&\ll R^{-g_1} W_R^\circ,\qquad
 \frac1R\ll S_R^{\rm out}\le W_R^{\rm out}\ll R^{-2g_1}.
 \end{aligned}}
$$
特别地，即使先让所有外部正负项相抵，这种切法也不能得到 $o(1/R)$ 的净尾。这比只算漏掉的正项多了一步。对 [T186](sparse-pairs.md) 那种要求**两条臂都被访问**的切法或有限 $n$ 的轨道集，没有在这里证明同样的有符号下界。

**整树相消。** 有 $d_y=F(G(y))-\sum_{Tx=y}F(G(x))$，单前驱时由 (357) 确为零。$E_R$ 分为各 $w\in\partial E_R$ 的不交前驱树 $B_w$ 及整块未触及的分量。前者的点都非周期。沿每棵树逐层相消，(1512) 的第一行使末层平方和趋零，只留 $G(w)^2$。对 $m$ 用 $m(y)=\sum_{Tx=y}m(x)$，同样计算得到 $m(w)^2$。其余分量用 (1513)、(466)–(469)。边界树两两不交还给 $\sum_w m(w)\le d_0$，先在任意有限子族上使用密度即可。

**非周期行在高处几乎相同。** 用 [T421](four-gate.md) 的 $B',\nu'$，以 $Q_j',Q'$ 表示这一入口下的 [(623)](stopped.md) 的截停前向量及其极限。对任何非周期 $v\in E_R$，
$$
 m(v)=Q'(v)+r(v),\qquad
 r(v)=\sum_{i\ge1}(U^i\nu')(v),\qquad
 \sup_{v\in E_R}Q'(v)\ll R^{-1}e^{C\sqrt{\ln R}} .
$$
这里 $U$ 单独出现时是前推算子。分解同 (1521)，每个源只能经过该点一次。为核对 $Q'$ 的界，在 (623) 取 $j=\lceil e^{C_0\sqrt{\ln R}}\rceil$，$C_0$ 足够大，使逐点误差小于 $R^{-2}$。若 $T^jx=v\in E_R$，以前每个点必都大于 $R$。故 [(274)](interval.md) 给 $Q_j'(v)\le(j+1)(1+j/3)/R$。这一估计对所有 $v\in E_R$ 都成立。由 [(1355)](primitive-energy.md)，$r(v)\le\nu'\{b>R\}\ll R^{-g_1}$，且
$$
 \sum_{w\in\partial E_R}r(w)\le \nu'\{b>R\}\ll R^{-g_1},
$$
因为进入 $U_R$ 后永不退出。

把 [(1283)–(1285)](all-paths.md) 中的入口换成 $B'$，只需 (1355) 的 $O(Y^{1-g_1})$ 计数和 (662) 的短段下降。截断对数的同一证明给出高于 $R$ 的任一互异段修正总和 $O(R^{-g_1})$。到达非周期 $v\in E_R$ 的整条路都满足条件。故
$$
 (1-O(R^{-g_1}))m(v)\le G(v)\le m(v)\ll R^{-g_1}.
$$
对完全留在外面的逃逸分量也有 $s_C=(1+O(R^{-g_1}))z_C$。这证明框中相对误差。逐行更有，若 $y\in E_R$ 非周期，$b=3a+1$，
$$
 0\le 2m(a)m(b)-D(a)\ll R^{-g_1}\,2m(a)m(b).
$$
确实 $D(a)=2r_aG(a)G(b)-(1-r_a^2)G(a)^2$，而 $m(b)\gg1/b$，$1-r_a=1/b$。若 $3\mid a$ 则两项同为零。故这些行在充分大的 $R$ 时没有负项。即使 $y$ 在一条低源轨道上，只要 $y\in C_1$ 且 $y\to\infty$，同一比值也趋于 1（只取分母非零的行）。因为对每个固定 $R$，$U_R\cap C_1$ 只有有限个点。最后一句没有给出随 $y$ 的有效速度。

**哪部分真正花掉幂次。** 在边界处单独写出
$$
 \Theta_R=\sum_{w\in\partial E_R}\big(m(w)^2-r(w)^2\big),\qquad
 W_R^\circ=\Theta_R+\sum_{w\in\partial E_R}r(w)^2+
                     \sum_{\substack{C\ {\rm 逃逸}\\\min C>R}}z_C^2 .
$$
其中 $\Theta_R\le 2d_0\sup_{E_R}Q'\ll R^{-1}e^{C\sqrt{\ln R}}$。后两项合计 $\ll R^{-2g_1}$，由边界一次和及 $\sum_{\min C>R}z_C\le\nu'\{b>R\}$。补回整批外部周期的 $W$ 也只增加 $O(R^{-2g_1})$。下文证明 $\Theta_R\gg1/R$，所以这一部分的幂指数已确定为 $-1$。若要进一步接近这个指数，应先估 $r(w)$ 在不同首个入口间如何分布，并对未触及的真实分量另计。

**为什么必有这么多边界权。** 下面只作整数计数。取 $J=1024,\ Y=2^{16}R$。充分大 $R$ 时，$[1,Y]$ 中除去少于 $Y/10000$ 个点外都有 $T^Jx\le 2^{-32}x$。确实，在完整 $2^J$ 个余数上斜率超过 $2^{-64}$ 的比例至多
$$
 \left(2^{1/32}\frac{1+\sqrt3}{2\sqrt2}\right)^J<(99/100)^J<1/20000.
$$
这是斜率平方根的等权平均与门槛的比。末尾不满一段的 $2^J$ 个点及吸收截距 $<3^J$ 所需排除的有限小点都可吸收。没有在条件 $x\in U_R$ 下抽奇偶位。

从 $U_R$ 删去一个大小 $h\le JR=Y/64$ 的集合 $H$ 后，$T^J$ 在余下点上单射。按起点依次加入此前未见的轨道段，碰到已见点或本段重复点就停，无重复则留无穷段。各段不交，删去每个有限段的末 $J$ 个位置（不足则全删），其余点的 $J$ 步像仍在各自的段内且互异。取 $\phi(x)=(\log_2(Y/x))_+$，则
$$
 \sum_{x\in U_R\setminus H}[\phi(T^Jx)-\phi(x)]
 \le\sum_{x\in H}\phi(x)
 \le h\log_2(eY/h)\le 8Y/64 ,
$$
零项按连续延拓。第二步按最小的 $h$ 个正整数估计，$\ln(h!)\ge h\ln h-h$。和只有有限个非零项。$x>Y$ 的增量非负，$x\le Y$ 的合格点增量至少 32，不合格点增量也至少 $-J$。于是
$$
 \frac{\#(U_R\cap[1,Y])}{Y}
 \le\frac1{64}+\frac{8}{32\cdot64}+\frac{1+J/32}{10000}<\frac1{32}.
$$
所以至少 $Y/2$ 个模 3 单位 $x\le Y$ 在 $U_R$ 外且 $T^Jx\le R$。它们必在 $J$ 步内通过某个 $w\in\partial E_R$。同一个 $w$ 最多接收 $1+2+\cdots+2^{J-1}$ 个这样的 $x$。每个所获的 $w$ 有 $m(w)\ge m(x)\gg1/Y$，用 [(460)](domination.md)。因此有 $\gg R$ 个边界点满足 $m(w)\ge c/R$。其中 $r(w)>c/(2R)$ 的至多 $O(R^{1-g_1})$ 个。其余各有 $Q'(w)\ge c/(2R)$，给出
$$
 \Theta_R\ge\sum_{w\in\partial E_R}Q'(w)^2\gg1/R .
$$
故框中下界也成立。这里的常数很小，没有用有限覆盖向外推算数值。

**对式 (221) 的实际含义。** 内部的和恰为
$$
 \sum_{y\in U_R}d_y=
 \sum_{\substack{C\ {\rm 逃逸}\\\min C\le R}}s_C^2
            -\sum_{w\in\partial E_R}G(w)^2 .
$$
右端可以一直为负，也可以被某一条固定逃逸路翻成正值。改用局部负号真正消去的是整块周期。仅靠未访问部分的正负抵消得不到内部和的无界尺度上界，也不能用该式判断未知轨道的归宿。
