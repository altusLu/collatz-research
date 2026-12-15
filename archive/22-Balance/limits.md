# XXII　T93–T95　额外周期和逃逸分别产生什么量级

[总览](README.md) · [有限平方和界](energy.md) · [单点传递](transport.md) · [对照复算](checks/energy.csv)

本页采用 Q。以下用分量表示正整数轨道相交的等价类，允许不同时间到达同一点。每个分量 $C$ 有自然密度 $q_C$，见 [T79](../21-Clock/renewal.md)。主分量 $C_1$ 的密度是 $p$。所有其他分量的总密度 $q=1-p$。周期分量 $C$ 的环长记为 $l_C$。逃逸分量中没有重复点，轨道离开每个有限集。

**密度的可加性需要证明。** 由 [式 (200)–(202)](kernel.md) 及 [式 (206)](transport.md)，对任一不变集合 $G$，
$$
 L_R(1_G)=d_0\,d(G)+O_A(\epsilon_A(R)),
$$
常数与 $G$ 无关。取 $G$ 为所有最小元大于 $2R$ 的分量之并，左边为零。故这些分量的总密度为 $O_A(\epsilon_A(R))$。余者只有有限多个，令 $R\to\infty$，有 $q=\sum_{C\ne C_1}q_C$。不能仅从各自有自然密度推出此式。

## T93　随逆深度移动的单点

若 $v$ 的轨道 $z_j=T^j v$ 不重复，所在分量为 $C$，则
$$
 \boxed{\displaystyle P_n(z_j)\longrightarrow d_0q_C
 \quad\text{当 }\min(j,n-j)\to\infty .}\tag{218}
$$
此处 $P_n$ 来自 [式 (208)](transport.md)，允许 $j$ 任意依赖于 $n$。在边缘 $n-j=O(1)$ 不能套用此极限。

**证明。** 固定 $R$。对 $x\le R$，若 $x\notin C$，永远不会经过 $z_j$。若 $x\in C$，固定一对相遇时刻 $T^a x=T^b v$，则充分大 $j$ 下 $H_{z_j}(x)=j+a-b$，因为没有重复。故在上述范围内，(212) 中的有限和最终恰等于 $\sum_{x\le R}\kappa(x)1_C(x)$。又 $z_j\to\infty$。再让 $R$ 增大，统一余项消失，极限即为 $d_0q_C$。这一步同时使用了完整的正负号和首次到达的一致尾界。

若 $a$ 位于一个周期 $C$ 上，环长 $l$，令 $h_k(a)=\sum_{H_a(x)=k}1/x$。对 $k\ge0$，
$$
 h_{k+1}(a)=\sum_{H_a(x)\le k}\kappa(x)+\frac{1_{\{k<l-1\}}}{a}.
$$
这是对有限首次到达集合按一步原像换元，末项补回根 $a$ 本身尚未回返的情形。由 (207) 先截断再取极限，$h_k(a)\to d_0q_C$。因此
$$
 P_n(a)=\sum_{0\le j\le n/l}h_{n-jl}(a),\qquad
 P_n(a)/n\longrightarrow d_0q_C/l .\tag{219}
$$
一个固定的非周期点则由 (212) 给出 $P_n(a)=O(1)$，即使它最终进入某个周期也如此。

## T94　平方和的两个精确系数

令 $\mathcal E_n^{\rm cyc}$ 只对主环以外的**环上点**求 $P_n(y)^2$，$\mathcal E_n^{\rm off}$ 对全部非周期点求和。两者相加是 [T92](energy.md) 的 $\mathcal E_n$。则
$$
 \boxed{\begin{aligned}
 \lim_{n\to\infty}\frac{\mathcal E_n^{\rm cyc}}{n^2}
 &=d_0^2\sum_{C\ne C_1,\ C\ {\rm 周期分量}}\frac{q_C^2}{l_C},\\
 \lim_{n\to\infty}\frac{\mathcal E_n^{\rm off}}n
 &=d_0^2\sum_{C\ {\rm 逃逸分量}}q_C^2 .
 \end{aligned}}\tag{220}
$$
这里的第二个式子并未从总平方和里直接减去一个带 $o(n^2)$ 误差的主项。

### 非周期点

先截断在 $y\le16^n$。截断外平方和 $O((9/16)^n)$，而
$$
 \sum_{y\le16^n}P_n(y)\le\sum_{x\le32^n}\frac1x=O(1+n),
$$
因为 $T^n x\ge 2^{-n}x$。固定整数 $R$，保留
$$
 B_{n,R}=\{T^j x:1\le x\le R,\ 0\le j<n\}.
$$
不在此集内的非周期点都大于 $R$，且 [式 (212)](transport.md) 给出 $P_n(y)\le1/R+O_A(\epsilon_A(R))$。用最大值乘上述一次和，所漏平方和除以 $n$ 后至多为 $O_A(1/R+\epsilon_A(R))+o(1)$。

固定 $R$ 时，有限条最终周期轨道只留下有限多个非周期点，贡献除以 $n$ 后消失。同一逃逸分量的有限条轨道最终相遇，故其在 $B_{n,R}$ 的并与一条代表轨道的前 $n$ 点只差 $O_R(1)$ 个点。由 (212) 一致有界，(218) 在中间段一致收敛。先去掉首尾各固定个点，再扩大去掉的长度，即得该分量贡献除以 $n$ 趋于 $d_0^2q_C^2$。最后令 $R\to\infty$ 得第二式。

### 周期点

固定 $R$ 时，最小元不超过 $R$ 的周期分量只有有限个，用 (219) 逐个求和。其余分量之并记为 $G_R$，密度趋零。在 $y\le16^n$ 内，这些环上点的 $P_n$ 一次和至多为
$\sum_{x\le32^n}1_{G_R}(x)/x$。固定 $R$ 后除以 $n$，其上极限至多为 $d(G_R)\ln32$，由自然密度分部求和。平方和不超过一次和的平方，截断外仍用前述几何尾界。令 $R\to\infty$ 得第一式。

## T95　原上极限的等价判据

只用 Q 就有
$$
 \boxed{\displaystyle
 \limsup_{\min(t,Y)\to\infty}S_t(Y)\le0
 \quad\Longleftrightarrow\quad
 \liminf_n\frac{\mathcal E_n(2^n)}n=0
 \quad\Longleftrightarrow\quad
 \mathcal E_n=o(n).}\tag{221}
$$
中间条件足够，由 (213) 已证。反过来原上极限不正时有 $q=0$。由 (220)，非周期部分为 $o(n)$。对于额外环上点，仅由第一行得到 $o(n^2)$ 还不够。取 $G=\{H=\infty\}$，(202) 给 $L_R(1_G)\ll_A\epsilon_A(R)$。因 $w_R$ 在 $[3R/4,5R/4]$ 上有固定正下界，按比值 $3/2$ 取几何级数的 $R$，可用 $A=2$ 求和，得 $\sum_{x\in G}1/x<\infty$。所有落在额外环上的源都在 $G$，故这部分平方和受该有限和的平方控制。最后一个条件显然推出中间条件。这里不必预设每个周期的前驱密度严格为正。

若另用 [P](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，每个非空分量在其轨道上都有固定奇单位目标。普通步转为快捷步只略过奇输入之后的偶数，经过该奇目标的性质保留，因此该分量密度为正。此时任一额外周期都会产生二次量级，任一逃逸分量都会在非周期点上产生线性量级。两种来源不能靠符号互相抵消。

### 没有额外周期时，甚至可去掉一步增长的平均

假设只有主环，仍允许逃逸，则
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}\left(2\sum_{k\ge1}P_n(2k+1)P_n(6k+4)-P_n(4)^2\right)
 =d_0^2\sum_{C\ {\rm 逃逸分量}}q_C^2 .}\tag{222}
$$
为证明极限存在，令 $f_n(y)=1_{\{y\ge3\}}(P_{n+1}(y)+P_n(y))$。由 (212) 一致有界，利用 (209) 或先作有限截断再展开，
$$
 \mathcal E_{n+1}-\mathcal E_n=\sum_x\kappa(x)f_n(T^n x).
$$
在 $x>2^{4n}$ 部分，$T^n x\ge x/2^n$ 与 (208) 给绝对和 $O((6/16)^n)$。在 $R<x\le2^{4n}$ 用 (206)–(207)，缓冲步数至多 $n$，得 $O_A(\epsilon_A(R))$。对固定 $x$，若最终入主环，检验值最终为零。若逃逸，$P_n(T^n x)$ 和 $P_{n+1}(T^n x)$ 都随 $n$ 不减，因为每个旧的逆像多走一步后仍被保留，且由 (212) 一致有界。故先固定 $R$ 取极限，再让 $R$ 增长，差分极限存在。由 (220) 与 Cesàro 平均确定其值，结合 (216) 得证。

**未完成的步骤。** (222) 有明确的无额外周期前提。仅证明两支乘积和有界可排除二次增长，仍允许严格正的线性增长。无此额外前提时要攻的是 (217)。
