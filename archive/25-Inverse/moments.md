# XXV　A　固定奇步数的逆树矩谱与大列计数

[本轮审阅](README.md) · [相邻两位进位与最小列](carry.md) · [Lean 有限模型](checks/Tree.lean) · [有限核验](checks/audit.py)

**摘要。** 在奇素数 $d$ 的快捷映射中，固定总步数 $n$ 和奇步数 $a$。我们计算完整模 $d^a$ 周期上每一实阶非负矩的指数。高阶矩的线性区来自两段不同比例的字。还计算在指数尺度上接近最大值的余数类数。所有断言均允许 $a$ 随 $n$ 变化，只需 $a/n$ 有极限。

**已有工作与范围。** [Garcia-Labiad，2026-11-17，预印本](https://zenodo.org/records/24295035) 命题 4.1 和定理 1.5 已包含 $d=3$ 的卷积恒等式和几何间隔律正矩谱。其定理 1.3 还对所有模 3 单位目标处理了不分奇步数的最小列。这里把[早期固定深度证明](../24-Occupation/digit-pressure.md)改用间隔律表述，给出双向换元，再处理固定奇步数、线性区下界和接近极值的类数。下文给出推导，引用用于归属和比较。没有对这些推导作首发认定。

## 1　对象与结果

奇素数 $d\ge3$ 固定。正整数上 $T(x)=x/2$（偶），$T(x)=(dx+1)/2$（奇）。记 $A_n(x)$ 为前 $n$ 个输入中的奇数个数。定义
$$
 \begin{gathered}
 m_{n,a}(y)=\#\{x>0:T^nx=y,\ A_n(x)=a\}, \\
 m^*_{n,a}(y)=\#\{x\text{ 如上}:d\nmid x\}.
 \end{gathered}
$$
均值 $\langle\cdot\rangle$ 取完整周期等权平均。自然对数下置
$$
 \begin{gathered}
 H(x)=-x\ln x-(1-x)\ln(1-x),\quad D(x)=H(x)-x\ln d,\\
 A(t)=\ln(1+e^t/d).
 \end{gathered}
$$
约定 $0\ln0=0$，零阶幂是正支撑的指示函数。

**T564。** 设 $0\le a\le n$ 且 $a/n\to\alpha$。记 $\tau_\alpha(s)=\lim n^{-1}\ln\langle m_{n,a}^s\rangle$。当 $s>1$ 时，取正根 $t_s$ 满足 $A(st_s)=sA(t_s)$，置 $u_s=A'(t_s),\,v_s=A'(st_s)$。则
$$
 \boxed{\begin{aligned}
 \tau_\alpha(s)&=\min\{sD(\alpha),D(\alpha)\} &&(0\le s\le1),\\
 \tau_\alpha(s)&=
 \begin{cases}
 sD(\alpha),&0\le\alpha\le u_s,\\
 s(A(t_s)-\alpha t_s),&u_s\le\alpha\le v_s,\\
 D(\alpha),&v_s\le\alpha\le1
 \end{cases} &&(s>1).
 \end{aligned}}\tag{1526}
$$
同式适用于 $m^*$。例如 $d=3,s=2$ 的分界为 $1/2,3/4$，中段为 $2(\ln2-\alpha\ln3)$。也有
$\lim n^{-1}\ln\#\{1\le y\le d^a:m_{n,a}(y)>0\}=\min\{H(\alpha),\alpha\ln d\}$。

### 代表、奇偶字、剪枝

每个长 $n$ 的字恰对应一个 $1\le c\le2^n$。若 $a=A_n(c)$，则
$$
 T^n(c+2^n j)=u+d^a j,\qquad u=T^nc\in[1,d^a]\quad(j\ge0).
$$
对 $n=0$ 成立。每次延长，两个代表的旧末点是 $u,u+d^a$，一奇一偶。偶者折半不超过 $d^a$，奇者至多 $2d^a-1$，奇步后不超过 $d^{a+1}$。用同一奇偶字逐步消去分母即得提升公式。因而每个字在一个模 $d^a$ 余数上对**所有正目标**贡献一次，$m$ 的周期整除 $d^a$，且 $\sum_{1\le y\le d^a}m_{n,a}(y)=\binom na$。

加 $d^a$ 后来源加 $2^n$。故 $m^*$ 的周期整除 $d^{a+1}$，$0\le m^*\le m$，且
$$
 \sum_{j=0}^{d-1}m^*_{n,a}(y+jd^a)=(d-1)m_{n,a}(y).
$$
每一组至少有一个提升保留 $(d-1)/d$ 比例。对每个固定非负阶，两个矩相差至多常数倍，极大值也相差至多常数倍。对第 5 节的阈值计数，若 $n>0$，则
$$
 L_n^*\left(\ell+\frac{\ln((d-1)/d)}n\right)\ge L_n(\ell),
 \qquad L_n^*(\ell)\le dL_n(\ell).
$$
不能删去阈值平移。取 $d=3,n=5,a=1$，原最大列为 3，剪枝后为 2。先固定指数容差再取深度极限，这项平移才可忽略。单位来源始终保持单位。此处未从三列之和推断任意一列的下界。

## 2　可同时用于正负幂的有限群引理

在 $\mathbb Z/d^m\mathbb Z$ 上从低位读起。设 $\pi$ 是至少 $e^{\delta m}$ 个不同点上的均匀概率，$f\ge0$ 非零，$g=f*\pi$。取 $s>1$ 或 $s<0$，后者要求 $f>0$。记 $S_s(f)=\sum f^s$，$f_{[s]}=f^s/S_s(f)$，$K=\ln(S_s(f)/S_s(g))\ge0$。

若 $K=o(m)$，则有与块长无关的 $c=c(\delta,d)>0$，使对每个预先固定的块长 $h$，存在不相交的长 $h$ 块，并集 $I$ 满足 $|I|\ge cm$，以及概率 $\xi$ 满足
$$
 \boxed{\quad {\rm KL}(\xi\|f_{[s]})=o(m),\qquad
 \sum_{i\in I}\big(\ln d-H_\xi(X_i\mid X_{<i})\big)=o(m).\quad}\tag{1527}
$$
这里 $H$ 也表示有限分布熵，$\mathrm{KL}(P\|Q)=\sum P\ln(P/Q)$。

令 $Z=X+Y$。正幂时取联合律 $P(x,y)=f(x)\pi(y)g(x+y)^{s-1}/S_s(g)$，则 $P_Z=g_{[s]}$。展开对数并消去 $\mathbb E\ln(f(X)/g(Z))$ 得
$$
 {\rm KL}(P_{X,Y}\|f_{[s]}\otimes\pi)
 +(s-1){\rm KL}(P_{Z,Y}\|g_{[s]}\otimes\pi)=K.
$$
负幂时直接令 $(Z,Y)\sim g_{[s]}\otimes\pi$，$X=Z-Y$。此时第一项为
$K-s\mathbb E\ln(f(X)/g(Z))\le K$，因为给定 $Z$ 后 Jensen 给期望对数不大于零。于是两个方向的相对熵均为 $o(m)$。正幂分解与上述预印本式 (8) 等价，负幂可对照其命题 5.1。

按位分解第一项，得 $\mathrm{KL}(P_Y\|\pi)=o(m)$，所以 $H_P(Y)\ge\delta m-o(m)$。在 $P$ 下观察 $Y_{<i}$，用 $\pi$ 的条件首位熵代替 $P_Y$ 的，所有位置的期望误差绝对值之和为 $o(m)$。理由是条件相对熵之和为 $o(m)$，固定有限字母表上，相对熵趋零使概率差趋零，熵连续。前者由 $x\ln(x/y)-x+y$ 的非负性、下半连续性和紧性得到。称 $\pi$ 条件首位熵至少 $\delta/4$ 且后面够放长 $h$ 块的位置合格。合格位置数的期望至少为 $\delta m/(2\ln d)$，这里及下文取充分大的 $m$。

给定 $X,Y$ 的低 $i$ 位等同于给定 $Z,Y$ 的低 $i$ 位。接下来长 $h$ 块上仍有 $Z'=X'+Y'+e\bmod d^h$，进位 $e$ 已知。两个方向的条件块相对熵分别以 $f_{[s]},\pi$ 和 $g_{[s]},\pi$ 的条件块乘积为参照，求期望再对起点求和均为 $o(m)$，每位至多计 $h$ 次。若两者精确为零，合格位置上的 $f_{[s]}$ 条件块必均匀。因为 $\pi$ 支撑中有两个值首位不同，平移后给出同一 $Z'$ 律，而两值之差生成全群。固定 $h$ 后取收敛子列，紧性给出误差趋零时同样的熵结论。故在合格起点上，$f_{[s]}$ 条件块的满熵缺额总期望为 $o(m)$。

再把第一项按完整 $Y$ 分解，得 $\mathbb E_Y{\rm KL}(P_{X|Y}\|f_{[s]})=o(m)$，因而按前述重叠计数，给定**全部** $Y$ 的 $X$ 条件块也只有 $o(m)$ 总缺额。以正概率有至少 $\delta m/(4\ln d)$ 个合格起点，在此事件上选一个 $y$ 同时使两项非负误差之和为 $o(m)$。取 $\xi=P_{X|Y=y}$。按起点模 $h$ 取合格块最多的一组，熵链式公式给出 (1527)。

### 应用到局部条件分布

设概率 $\nu_m$ 相容，且给定任意正质量低位余数后，接下来 $j$ 位的律均为 $\nu_j$ 的仿射单位像的混合。令 $v_j=d^j\nu_j$，
$B_s(j)=\ln\langle v_j^s\rangle$。正幂允许零，负幂要求每个格子均为正。凸性给 $B_s(j+k)\le B_s(j)+B_s(k)$。所以 $B_s(j)=\beta j+o(j)$，$\beta=\inf_j B_s(j)/j\ge0$，由按固定长度分段再处理尾段即得。负幂另假设 $-\langle\ln v_j\rangle=o(j)$。

**推论。** 若 $\beta>0$，把 $v_m$ 的任意仿射单位像同上述 $\pi$ 卷积，$K\ge\epsilon m$ 对充分大 $m$ 一致成立，$\epsilon>0$ 只依赖该族、$s,\delta$。

反设有子列 $K=o(m)$。令 $f$ 为该像。由 (1527)，
$$
 \beta m+o(m)=H(\xi)-m\ln d+s\,\mathbb E_\xi\ln f.
$$
将等式右侧按 (1527) 选中的块和其间空档分解。对长 $j$ 的一段，给定低位后写 $w$ 为参照律的条件密度，$P$ 为 $\xi$ 条件律。该段贡献为 $H(P)-j\ln d+s\mathbb E_P\ln w$，由相对熵非负至多为 $B_s(j)$。选中的长 $h$ 块可以更好地估计。正幂时 $\mathbb E_P\ln w\le h\ln d-H(P)$，所以这些块总贡献至多 $o(m)$。负幂时固定 $h$ 后 $\ln w$ 一致有界，(1527) 允许把 $P$ 换成均匀律，总误差 $o(m)$。而 $-\langle\ln w\rangle\le-\langle\ln v_h\rangle=o(h)$，这里先固定 $h$ 再令 $m$ 趋于无穷。

给定 $\varepsilon>0$，各空档至多贡献 $(\beta+\varepsilon)j+C_\varepsilon$，空档共至多 $m/h+1$ 个。先取 $\varepsilon<c\beta/4$，再取充分大的固定 $h$，选块的负幂费用及 $C_\varepsilon/h$ 都可分别压到 $c\beta/4$ 以下（按每位计）。总贡献比 $\beta m$ 小一个固定的正比例，矛盾。

## 3　间隔律和固定深度的对应

令 $0<p<1,q=1-p$。独立抽取正整数 $g_i$，概率为 $p q^{g_i-1}$。记 $L_j=\sum_{i\le j}g_i$，
$Y_k=\sum_{j=1}^k d^{j-1}2^{-L_j}$，$\nu_{k,p}$ 为 $Y_k\bmod d^k$ 的概率。分母按模取逆。这里只对全部逆字赋权，未对给定起点的后续位作独立假设。前 $k$ 个间隔之后余项为 $d^k2^{-L_k}Y'_m$，撇号表示独立同律拷贝。给定低 $k$ 位后取混合，正好满足第 2 节推论的局部条件。

用概率均值范数 $\|w\|_s=\langle|w|^s\rangle^{1/s}$。对 $s>1$，
$$
 \boxed{\begin{aligned}
 \lim_k\|d^k\nu_{k,p}\|_s^{1/k}
 &=\max\left\{1,\left(\frac{d^{s-1}p^s}{1-q^s}\right)^{1/s}\right\},\\
 \lim_n\left\|\sum_{a=0}^n (dp)^a q^{n-a}m_{n,a}\right\|_s^{1/n}
 &=\max\{1,(q^s+d^{s-1}p^s)^{1/s}\}.
 \end{aligned}}\tag{1528}
$$

**第一式。** 记 $N_k=\|d^k\nu_{k,p}\|_s=e^{\beta k/s+o(k)}$。均值为一，且把同格概率的 $s$ 次幂拆开只会变小，所以 $\beta\ge\max\{0,\ln(d^{s-1}p^s/(1-q^s))\}$。反设严格大于，选小常数 $\delta>0$ 使后一对数加 $(s-1)\delta$ 仍小于 $\beta$。

在第 $k$ 个间隔处分开，按时长 $L=L_k$ 和低 $k$ 位 $x$ 分组，组内字等权。固定足够大的常数 $C$，使 $\Pr(L>Ck)\le d^{-2k}$，这由 $\mathbb E e^{tL}=(pe^t/(1-qe^t))^k$ 对小 $t>0$ 及 Markov 得到。取整数 $R>C\log_d2$，接读 $m=Rk$ 位。对 $L\le Ck$，同组不同字对应不同平移 $(Y_k-x)/d^k\bmod d^m$。确实 $B_k=2^L Y_k$ 为奇整数，$0<B_k<2^L d^k$；由 $B_k=d^{k-1}+2^{g_k}B_{k-1}$ 的二进制赋值逐个恢复末间隔，到最后用总长恢复 $g_1$。相同平移会令两个 $B_k$ 模 $d^{k+m}$ 同余，因而相等。

一个组在低位的总概率为 $w$ 时，其高位条件律为 $2^{-L}\nu_{m,p}$ 的像与均匀平移的卷积，这里的 $2^{-L}$ 作用于自变量所在群。长尾各组贡献的范数之和至多 $d^{k(1-1/s)}d^{-2k}N_m$。其余对每个 $L$ 分别算低位 $s$ 次和。少于 $e^{\delta k}$ 个字的小组在所有 $x,L$ 上合计满足
$$
 d^{(s-1)k}\sum_{\rm small} w^s
 \le e^{(s-1)\delta k}\left(\frac{d^{s-1}p^s}{1-q^s}\right)^k .
$$
它们的高位范数至多 $N_m$。大组由第 2 节推论至多 $e^{-\epsilon m/s}N_m$，低位部分对每个 $L$ 至多 $N_k$。最后仅需对 $O(k)$ 个长度用三角不等式。三部分给 $N_{k+m}\le e^{-\epsilon' k}N_kN_m$，与极限矛盾。

**换元。** 从目标逆读，每一段先反走 $g-1$ 个偶步再反走一个奇步，所得为 $(2^g y-1)/d$。所有 $a$ 段合法当且仅当 $y\equiv Y_a\bmod d^a$。先检查最低位再逐段除去即可。多余的偶步可以任意接在来源端，故
$$
 \nu_{a,p}=p\sum_{n\ge a}p^a q^{n-a}m_{n,a}.
$$
首因子 $p$ 抵消全部偶步补长的几何和，包含 $a=0$。

对任意 $L>\max\{1,(q^s+d^{s-1}p^s)^{1/s}\}$，取 $p'=1-q/L$。由上式逐项有
$$
 (dp)^a q^{n-a}m_{n,a}\le L^n(p/(L-q))^a d^a\nu_{a,p'}/p'.
$$
第一式给右端除以 $L^n$ 后的范数关于 $a$ 可和，故得第二式上界。下界用均值和 $m^s\ge m$。反过来，已知第二式对所有参数成立时，对
$\sum_a z^a d^a\nu_{a,p}$ 展开换元式，按 $n$ 先求范数。把权 $(q,zp)$ 同除以 $q+zp$ 再用第二式，当
$0<z<\min\{1,(1-q^s)^{1/s}/(pd^{1-1/s})\}$ 时级数收敛。非负性逐项给第一式上界，配合原有下界即得。故这两个正矩指数表达了同一信息。

## 4　取出精确奇步数，证明 T564

将 (1528) 第二式的两个权换成 $1,e^t/d$ 并恢复总因子，得到
$\lim n^{-1}\ln\langle(\sum_a e^{ta}m_{n,a})^s\rangle=\max\{sA(t),A(st)\}$。
只取一项得上界
$$
 \inf_{t\in\mathbb R}\{\max(sA(t),A(st))-s\alpha t\}.
$$
差 $A(st)-sA(t)$ 在 $t\le0$ 为负，在正半轴严格递增到 $(s-1)\ln d$。分侧求导，利用 $\inf_t(A(t)-xt)=D(x)$，即得 (1526) 的三段，端点用单侧极限。

均值 $\binom na/d^a$ 的对数除以 $n$ 趋于 $D(\alpha)$，由二项分布在众数处的概率介于 $1/(n+1)$ 与 $1$ 得出。Jensen 和整数性分别给出左右两段的匹配下界。中段需要对同一个精确 $a$ 证明下界。令 $n=n_1+n_2$，$a=a_1+a_2$，沿正向顺序切成两段，只数各段恰有 $a_i$ 个奇步的字。固定 $y$ 的低 $a_2$ 位，每个合法末段在高 $a_1$ 位变化时给中间目标的仿射排列，斜率为 $2^{n_2}$。所以先平均高位再用 Jensen，
$$
 \boxed{\displaystyle
 \langle m_{n,a}^s\rangle\ \ge\
 \left(\frac{\binom{n_1}{a_1}}{d^{a_1}}\right)^s
 \langle m_{n_2,a_2}^s\rangle
 \ \ge\
 \left(\frac{\binom{n_1}{a_1}}{d^{a_1}}\right)^s
 \frac{\binom{n_2}{a_2}}{d^{a_2}} .}\tag{1529}
$$
在开中段取 $n_1/n\to(v_s-\alpha)/(v_s-u_s)$，$a_1$ 为 $n_1u_s$ 最近整数，$a_2=a-a_1$，则 $a_2/n_2\to v_s$。由于 $sD(u_s)$ 和 $D(v_s)$ 正是同一直线的两端，(1529) 逐层匹配上界，不需要假定各列独立。

对 $0\le s<1$，凹性与整数性给上界。取 $r>1$ 用 Hölder 在 $s,r$ 之间插到 1，得下极限至少为
$D(\alpha)-(1-s)(\tau_\alpha(r)-D(\alpha))/(r-1)$。说明最后的商在 $r\downarrow1$ 时趋于 $\max\{D(\alpha),0\}$ 即可。设 $\alpha_0$ 是 $D$ 唯一的正零点，$t_0$ 满足 $A'(t_0)=\alpha_0$，则 $t_0>0$。因为
$\partial_k(A(kt)/k)=-D(A'(kt))/k^2$，有 $t_0/r<t_r<t_0$，故 $u_r,v_r\to\alpha_0$。在临界点本身，用上界取 $t=t_0$，两支分别为零和 $O((r-1)^2)$。这也涵盖 $s=0$ 的支撑计数。

## 5　最大值、近最大值与上尾

**T565。** 令 $M=M(\alpha)=\lim n^{-1}\ln\max_y m_{n,a}(y)$，$L_n(\ell)=\#\{1\le y\le d^a:m_{n,a}(y)\ge e^{n\ell}\}$。有
$$
 \boxed{\begin{aligned}
 M(\alpha)&=\begin{cases}D(\alpha),&0\le\alpha\le1/d,\\
 (1-\alpha)\ln(d/(d-1)),&1/d\le\alpha\le1,\end{cases}\\
 \lim_{\epsilon\downarrow0}\lim_{n}^{\pm}\frac{\ln L_n(M-\epsilon)}n
 &=\min\{\alpha,(1-\alpha)/(d-1)\}\ln d .
 \end{aligned}}\tag{1530}
$$
记号 $\lim_n^\pm$ 表示分别取上、下极限，两者给同一答案。更一般地，对 $0\le\ell\le M$，
$$
 \boxed{\displaystyle
 \lim_{\epsilon\downarrow0}\lim_{n}^{\pm}\frac{\ln L_n(\ell-\epsilon)}n
 =\alpha\ln d+\inf_{s\ge0}\{\tau_\alpha(s)-s\ell\}.}\tag{1531}
$$
剪枝版本把周期换成 $d^{a+1}$，结论不变。$\epsilon$ 不能随意提前取零。例如指数相同的两列仍可相差一个多项式因子。

**证明。** 最大值的对数除以 $n$ 夹在矩的对数除以 $ns$ 和该量加 $(a/n)\ln d/s$ 之间。记 $t_c=\ln(d/(d-1))$。由于 $A(t_c)=t_c$ 及 $A(st_c)<st_c$，有 $t_s>t_c$，于是
$$
 A(t_s)-t_s=-\ln d/s+o(1/s),\qquad
 t_s=t_c+\frac{d\ln d}{(d-1)s}+o(1/s).
$$
这里用到 $A'(t_c)=1/d$。故 $u_s\to1/d$，$v_s\to1$，取 $s\to\infty$ 得 $M$。Markov 给 (1531) 右端为上界。特别在 $\ell=M$，用以上展开取大阶，恰给 (1530) 的上界，$\alpha=1$ 用 (1526) 右段。

若 $\alpha\le1/d$，用均值丢掉 $e^{n(M-\epsilon)}$ 以下的列后，以最大列除剩余总量即可。若 $1/d<\alpha<1$，取全部偶步 $e=n-a$，先配 $b=\lfloor e/(d-1)\rfloor$ 个奇步。首段长 $e+b$、比例趋于 $1/d$，有 $d^b e^{-o(n)}$ 个在指数尺度上接近最大值的类（对任意固定正容差）。每个类选正代表 $z$，并在类内加 $d^b$ 的倍数使 $(d-2)z+1\equiv0\bmod 2^{a-b}$。这恰使余下 $a-b$ 步全奇，因为每次奇步使 $(d-2)z+1$ 乘 $d/2$。这些类的末点模 $d^a$ 互异，由末点差为 $d^{a-b}(z-z')/2^{a-b}$ 可见。所得指数至少为 $(1-\alpha)\ln d/(d-1)$，且首段最大值的对数除以 $n$ 趋于 $M$。$\alpha=1$ 取一个非空列即可。

最后，$\ell\le D_+=\max(D(\alpha),0)$ 时用一阶总量。$D_+=0$ 时就是支撑计数。$D_+>0$ 时，在 $s=1$ 的幂加权概率下，低于 $D_+-\epsilon$ 或高于 $D_++\epsilon$ 的对数列值所占质量指数小，分别由小于 1 的阶与右导数得到。若 $D_+<\ell<M$，凸函数 $\tau_\alpha$ 在 $s>1$ 可微。确实 $s(v_s-u_s)t_s'=A(t_s)-v_st_s$，中段对 $s$ 的导数为 $A(t_s)-\alpha t_s+s(u_s-\alpha)t_s'$，在两个分界上分别等于 $D(\alpha)$ 和零。右初始导数为 $D_+$，极限导数为 $M$。取 $\tau'_\alpha(s)=\ell$。在权重正比于 $m^s$ 的概率下，$|\ln(m)/n-\ell|>\epsilon$ 的概率指数小，分别用 $s\pm h$ 两阶和充分小的固定 $h>0$ 得到。用区间内的单列上限 $e^{ns(\ell+\epsilon)}$ 除总权即得下界。由凸性在 $\ell=M$ 时下确界等于 $s\to\infty$ 的极限，证明完成。

## 6　与旧目标的关系

1. 对 $a$ 取最大再付 $n+1$ 得 $\max_y\sum_a m_{n,a}(y)=(1+1/d)^{n+o(n)}$，因为 $D$ 在 $1/(1+d)$ 取最大。剪枝同指数。
2. 对 $d=3$，令 $C(a,b)=\sum_{y=1}^{3^a}m_{n,a}(y)m_{n,b}(y)$（$a\ge b$），$F=\sum_a C(a,a)+2\sum_{a>b}3^{b-a}C(a,b)$，$W=\sum_a\sqrt{C(a,a)}$。Cauchy 给 $W^2/(n+1)\le F\le W^2$。取 $p=1/(1+\sqrt3)$，$s=2$，则 (1528) 第二式每个分项范数为 $q^n\sqrt{C(a,a)}$，范数之和与和的范数之比在 $[1,n+1]$。从而 $(F/2^n)^{1/n}\to2/3+1/\sqrt3$，恢复[高源配对](../24-Occupation/pair-exponent.md)。
3. 换成奇偏移 $b$ 且 $\gcd(b,d)=1$ 时，同字公式为 $T_b^nx=(d^a x+bC_w)/2^n$。允许整数来源时，完整周期上的整组列只需同时把目标乘 $b^{-1}\bmod d^{n+1}$。正整数来源的计数对充分高的正目标也有此性质，对任意正目标只能据此作上界。例 $d=3,b=5,n=a=1$，目标 1 的形式前驱为 $-1$，目标 4 的前驱为 1。若 $b>0$，目标为 $by$ 时有精确缩放，因为 $b\mid T_b(x)$ 当且仅当 $b\mid x$。所以最大值指数和完整周期的计算仍无法区分 $+1,+5,+7237$；负偏移在正目标上反向始终保持正。固定小目标的统一下界须另证，见[进位稿](carry.md)。
