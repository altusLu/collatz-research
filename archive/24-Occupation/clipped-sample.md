# XXIV　T308　原平方和只在超过样本数的访问量上另付回访代价

[总览](README.md) · [有界统计量](clipped.md) · [逐点比较](target-tail.md) · [正式访问表](sample-occupation.md) · [有限测试](excess-test.md)

给定 $n,X$ 和 $N_{n,X}(y)$，定义
$$
 b_y=N_{n,X}(y)/X,\qquad
 R_{n,X}=\frac1n\sum_{y\ge3}(b_y-1)_+,\qquad
 V_{n,X}=\frac1n\sum_{y\ge3}\min(b_y,1)^2 .
$$
(793) 的 $B_{n,X}=V_{n,X}+R_{n,X}$。若 $b_y>1$，则 $X$ 条轨道至少有一条两次访问 $y$，故该点一定在额外周期上。判断这个充分条件不需要知道最小周期。$R_{n,X}=0$ 不保证此时没有人重复，单条重复也可能被其他轨道没有到访抵消。

## 1　每一项的极限和相对误差

设 $\epsilon_X=(1+\ln X)^{-1/22}$，$e=X^{-g}+\ln(2X)/n$。对 $\varphi(t)=f(t),\, (t-1)_+$ 或 $\min(t,1)^2$，记
$$
 D_\varphi(m)=\frac1n\sum_{y\ge3}\varphi\big((L_n m)(y)/d_0\big),
 \qquad L_n m=\sum_{j=1}^n U^j m .
$$
取 $m_X=d_0 1_{[1,X]}/X$，有
$$
 \boxed{\begin{aligned}
 |D_f(\nu)-B_{n,X}|&\le C\epsilon_X B_{n,X}+C e,\\
 R_{n,X}&\ \longrightarrow\ \sum_{C\in\mathcal C}q_C,\qquad
 V_{n,X}\ \longrightarrow\ \sum_{C\in\mathcal X}q_C^2
                  \quad(X\to\infty,\ \ln X=o(n)).
 \end{aligned}}\tag{795}
$$
令 $\zeta=(\psi_\mu)_*m_X$。由 (781) 证明中的分解，$L_n\zeta$ 夹在 $(1\pm C\epsilon_X)L_n\nu$ 加减一个一次范数 $O(n X^{-g})$ 的非负误差之间。换成 $L_n m_X$ 再付一次范数 $O(\ln(2X))$。用 $f$ 不减、2-Lipschitz 且 $f(ct)\le c^2 f(t)$ 对 $c\ge1$ 成立，得第一行，有限小 $X$ 由 $X^{-g}$ 吸收。第二行用 (793) 的有限源证明，各函数都具有一致的 Lipschitz 界。**不能直接把第一行的相对界用于 $(t-1)_+$**，因为恰在 1 附近没有这样的乘法稳定性。

## 2　只对重环作单侧比较

存在绝对常数 $C$，对充分大的 $X$ 及任意 $n\ge1$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}{nd_0^2}\le\frac{\mathcal E_n}{nd_0^2}
  &\le (1+C\epsilon_X)B_{n,X}
      + C R_{n,X}+C e\\
  &\quad+\min\left\{\frac{Cn(R_{n,X}+e)^2}{102225496},\
                       Cn(R_{n,X}+e)^{21/10}\right\}.
 \end{aligned}}\tag{796}
$$
为避免在门槛 1 附近错误地吸收差值，须检查轻环的作用。令 $a_y=(L_n\nu)(y)/d_0$，环 $O$ 的分量密度为 $q$。非周期点上 $a_y\le1$，环上有
$$
 a_y\le q+\bar a_O,\qquad
 \bar a_O=\ell^{-1}\sum_{z\in O}a_z .
$$
这是每个源在环上各点访问次数只差至多一次。对 $\bar a_O\le4$，有 $a_y\le5$。在 $a_y\le1$ 时没有多余的平方，在 $a_y>1$ 时直接有 $a_y=f(a_y)$。因此在整批环上成立
$$
 a_y^2-f(a_y)\le5(a_y-1)_+
       \le 5(b_y-1)_++C\epsilon_X f(a_y)+E_y
$$
其中 $E\ge0$，$\|E\|_1\ll ne$，由第 1 节的一次范数比较。所以误差的相对部分可以放进第一项。

若 $\bar a_O>4$，取 $X$ 大使 $C\epsilon_X<1/4$，则
$$
 \sum_{y\in O}(b_y-1)_+\ge
 (1-C\epsilon_X)\ell\bar a_O-\ell-\sum_{y\in O}E_y
 \ge\tfrac12\ell\bar a_O-\sum_{y\in O}E_y .
$$
这些环的总 $L_n\nu$ 质量至多 $Cn(R_{n,X}+e)$。由 (681) 证明，$P_n-L_n\nu$ 在全体环上的一次范数有界，所以同一批环的总 $P_n$ 质量满足同阶界。现在按 (794) 最后一步对这些环直接用 $P_n$，含线性项和两种二次项。其余环 $a_y\le5$，改用 $P_n$ 的平方总误差有界，非周期部分用 (629)。由 (795) 得 (796)。

取 $X=(n+2)^9,\ g=0.0571$，或 $X=(n+2)^{11},\ g=0.046$，则 $n e^{21/10}=o(1)$。尤其如果在这些前向表上 $R_{n,X}=0$，此层上界只有 $(1+C\epsilon_X)B_{n,X}+o(1)$。这里没有要求已经知道全局不存在额外周期。若只用 $X=n$，(795) 仍成立，(796) 的加性误差经放大则不一定趋零。

## 自检回代　两项都用同一深度的普通逆像，漏算怎样影响原量

这节对照 [T176](mergers.md)、[T186](sparse-pairs.md)、[T307](clipped.md) 与 [T562–T563](discount-pairs.md)。直接用 $P_n$，不删回访，不改成三进制斜率，不预先对末点作周期分类。**只对同一深度读表**，选点另需短的正向计算。所得是 $B$ 与额外周期的总质量，后者还要付回访代价才能给原平方和的有限上界。

### 一步差为什么真的收敛

固定 $K\ge d_0$，有理运算时可取 $1/6$。为免和本页 (795) 的算子混淆，记
$$
 u(s)=\min(s,K)^2,\quad v(s)=(s-K)_+,\quad
 b(s)=s\min(s,K)=u(s)+K v(s),\qquad
 M_h(n)=\sum_{y\ge3}h(P_n(y)).
$$
置 $C_h(s,t)=h(s+t)-h(s)-h(t)$。用 $y_k=3k+2,\ a_k=2k+1,\ b_k=6k+4$，精确有
$$
 \begin{aligned}
 \Delta_h(n)&=M_h(n+1)-M_h(n)\\
 &=\sum_{k\ge1} C_h(P_n(a_k),P_n(b_k))-h(P_n(4)),\\
 \lim_n\Delta_u(n)&=B=d_0^2\sum_{C\in\mathcal X}q_C^2,\qquad
 \lim_n\Delta_v(n)=z_{\rm cyc}=d_0\sum_{C\in\mathcal C}q_C,\qquad
 \lim_n\Delta_b(n)=B+Kz_{\rm cyc}.
 \end{aligned}
$$
特别地 $K=d_0$ 时 $\Delta_b(n)=d_0^2[(n+1)Z_{n+1}-n Z_n]$。这不能只对 (793) 的极限作差。$M_h(n)$ 有限，因为三个函数均可由平方的常数倍控制。$x\ge3$ 中只有 $4\to2$ 漏出求和区，故换序有首式。不能先抹掉漏项，例如 $K=1/6$ 时 $v(P_0(4))>0$。

记 $d=\min(st,Ks,Kt)$，则
$$
 0\le C_b(s,t)\le 2d,\qquad 0\le K C_v(s,t)\le d,\qquad
 |C_u(s,t)|\le 2d.
$$
第一式把两个权 $s,t$ 分别乘截断前后的增量。第二式在 $s,t<K$ 时用 $(K-s)(K-t)\ge0$，其余直接算。第三式用前两式的非负性。$C_u$ 可为负。

- $y_k$ 非周期时两条臂均为首达层。由 [(460)](domination.md)，两臂的极限和为 $m(y_k)\le d_0$。两项 $C_u,C_v$ 的极限分别为 $2m(a_k)m(b_k),0$。支配用 [(478)](differences.md) 的 $A(a_k)A(b_k)$。
- $y_k$ 在额外环上时，设环内前驱为 $w$，环外前驱为 $z$。由 [(219)](../22-Balance/limits.md) 及正密度，$P_n(w)\to\infty$，$P_n(z)\to m(z)\le K$。两项的极限分别为 $-m(z)^2,m(z)$，用 $O_K(A(z))$ 支配。所有环外直接入口 $z\in\Gamma$ 上的该和有限。主环唯一环外入口 4 的极限扣款为 $m(4)^2,0$。

相加后由 [(462)](mergers.md) 及 $\sum_{z\in\Gamma_O}m(z)=d_0 q_C$ 得结论。额外环的每个入口在 $u$ 中恰抵去对应树的平方。这个抵消在极限中成立，不逐时刻成立。

**单层误报还有绝对总量界。** 当 $K>d_0$，
$$
 \sum_{n\ge0}\sum_{k:\,y_k\ {\rm 非周期}}
 C_v(P_n(a_k),P_n(b_k))<\infty .
$$
事实上 [(1521)](discount-pairs.md) 证明中未作平均前，已得到
$\sup_{y\ {\rm 非周期}}\sum_{j\ge1}(P_j(y)-m(y))_+\ll1$。因为 $Q+L_j\le m$，$Q_j-Q$ 的逐点绝对和一致有界，余项中每个源至多命中一次，代价至多 $\sum_i\|h_i-\nu\|_1$。一行有误报必须 $P_{n+1}(y_k)>K$，所以每个非周期行至多有 $O(1/(K-d_0))$ 个误报时刻。再乘 $A(a_k)A(b_k)/K$ 后用 (478)。对 4 的漏项同样只须有限个时刻。这只给误报**加权和**可和，不保证存在统一的最后一个误报时刻。原 (1522) 付出整段平均后能保证所有非周期误报最终同时消失。

### 一层至多查 $2\lfloor R\rfloor+1$ 个数

按 [(485)](sparse-pairs.md)，取 $U_{R,t}=\{T^j x:x\le R,\ 0\le j<t\}$。在 $\Delta_h(n;R)$ 中只留 $a_k,b_k$ **均在** $U_{R,2n}$ 的行，完整保留第 4 点的扣款。$R\ge3,\ n\ge1$ 时有
$$
 \boxed{\begin{aligned}
 0\le\Delta_b(n)-\Delta_b(n;R)&\ll_K R^{-0.06603},\\
 0\le K(\Delta_v(n)-\Delta_v(n;R))&\ll_K R^{-0.06603},\\
 |\Delta_u(n)-\Delta_u(n;R)|&\ll_K R^{-0.06603}.
 \end{aligned}}
$$
若合并点非周期，或所处环长 $\ell>n$，两臂在第 $n$ 层仍有 $P_n=f_n$，漏行用 [T188 末节](entry-pairs.md) 的第一行和 $d\le st$。其余行用 $d\le K P_n(z)$。若 $z$ 在 $U_{R,n}$，沿这条路径从 $z$ 再走 $\ell$ 步就到环内前驱，时间至多 $n-1+\ell\le2n-1$。故漏行必有 $z\notin U_{R,n}$，用 T188 对 $\Gamma$ 的界。只看 $U_{R,n}$ 时，最后到的环外入口未必有时间走完这段。筛出的行数由 (485) 控制，不包含逐点计算 $P_n$ 的成本。估计的常数未数值化。

[有理数核对](checks/audit.py) 中有个到最后一步才补齐的反例。用 $3x+5$ 对照，$R=3,n=5$，从 3 出发依次为 $3,7,13,22,11,19,31,49,76,38,19$。合并行为 $11,38\to19$。环长为 5，$11\in U_{3,5}$，但 $38\notin U_{3,9}$ 且 $38\in U_{3,10}$。这只检验选点逻辑，没有把正号系统的主环扣款搬到对照中。

### 回到 (221) 还差多少

写 $V=M_u(m),\,H=M_v(m)$。对于 $m\ge2$ 及任一已核准的额外环长下界 $\ell_*$（也可只取 1），
$$
 \boxed{\displaystyle
 \frac{\mathcal E_m(2^m)}m\le\frac{\mathcal E_m}m
 \le\frac V m+C_K\frac{H+1}m+
 \min\left\{\frac{H^2}{m\ell_*},\ C_K m(H/m)^{21/10}\right\}.}
$$
按 $s^2=u(s)+2K v(s)+v(s)^2$，只需处理最后一项。非周期点上 $L_m\nu\le d_0$，由 [(664)](rate-gate.md) 超额的平方和有界。逐环的 $P_m$ 振幅一致有界，见 (794) 的证明，故 $v(P_m)$ 也如此。令 $e_O=\sum_{y\in O}v(P_m(y))$，每圈的平方和至多 $e_O^2/\ell+C e_O$。这给第一种界。第二种界把 $e_O\le K\ell$ 的圈并入一次项，其余圈有 $\sum_{y\in O}P_m(y)\le2 e_O$。按 (794) 对整圈求和，每个到达时刻都计一次，得 $2 e_O\gg m(\ell\ln2-a\ln3)\gg m\ell^{-10}$，其中 $a$ 是一圈的奇步数。最后一步见 [T164](logarithms.md)。所以 $e_O^2/\ell\ll e_O^2(e_O/m)^{1/10}$，再求和即可。

计算 $V/m,H/m$ 时，可对 $1\le j<m$ 用同一张 $U_{R,2m}$ 选行，分别加总第 $j$ 层的两项差再除以 $m$。所选行包含各自所需的行，故误差各为 $O_K(R^{-0.06603}+1/m)$，含第 1 层初值。若选 $R=m^{7.22}$，$7.22\cdot0.06603\cdot2.1>1$，截尾本身经第二种放大后仍为 $o(1)$。**表内的 $H/m$ 仍要另控**。若只走极限路线，任意慢增的 $R(n)$ 可用，但要证明保留和相对第 4 点扣款的上极限不正。单层拆分没有证明这一方向。
