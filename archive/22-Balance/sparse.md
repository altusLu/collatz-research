# XXII　T96–T97　只测一个预先指定的稀疏集合

[摘要](README.md) · [有限核](kernel.md) · [传递估计](transport.md) · [复算](checks/marks.py)

[T92](energy.md) 用两端倒数乘积。这里用一次和，代价是限制末点。集合和权重都用有限规则给出，判定某个整数时不需要知道它是否最终到 1。

## T96　下降失败的点

固定 $\delta=1/64$。对 $y\ge3$，记 $m=\lfloor\log_2 y\rfloor$，定义
$$
 B=\{y\ge3:T^l y>2^{-\delta l}y\ \text{对每个 }1\le l\le m\}.
 \tag{223}
$$
一个点不在 $B$ 且大于 2 时，取首次不等式失败的 $l$，就获得一个下降块，每步平均对数下降至少 $\delta$。在 $B$ 中只走一步，至多上升 $\log_2(5/3)$。

**稀疏性无外部输入。** 在 $B$ 中前 $m$ 步所有输入大于等于 $2^{(1-\delta)m}$。仿射展开给
$$
 \log_2(T^m y/y)=-m+(\log_2 3) A_m(y)+O(m2^{-(1-\delta)m}),
$$
其中 $A_m$ 为前 $m$ 个输入的奇数个数。充分大时必须 $A_m>0.62m$，因 $0.62\log_2 3<1-\delta$。在 $[2^m,2^{m+1})$，完整的 $m$ 位字等频。因此
$$
 \#(B\cap[1,Y])\ll Y^{H_2(0.62)},\qquad
 \sum_{y\in B}\frac{\ln(2y)}y<\infty .\tag{224}
$$
$H_2$ 为二元熵，$H_2(0.62)<0.96$。这里仅对起点区间作一次完整字计数。

**长时间没有入环就必须频繁经过 $B$。** 若 $H(x)>n$，前 $n$ 个状态都大于 2。从第零步开始，按上述规则拼块，直至拼出的总长度 $N\ge n$。最后一个下降块即使越过 $n$ 也完整记入。若选了 $s$ 个上升候选，则它们均在时刻 $n$ 以前，且
$$
 0\le\log_2 T^N x\le\log_2 x-\delta N+
       (\delta+\log_2(5/3))s .
$$
所以
$$
 1_{\{H(x)>n\}}\le
 \frac{\delta+\log_2(5/3)}{\delta n}
       \sum_{j<n}1_B(T^j x)+\frac{\log_2 x}{\delta n}.
 \tag{225}
$$
上式不要求每个 $B$ 点之后的单步都上升。分块的选择完全确定。

令 $U_n=P_n(1_B)=\sum_{y\in B}P_n(y)$，其中 $P_n$ 是 [式 (208)](transport.md) 的单层逆像倒数和。对有界测试 $1_B$ 将 (211) 相加，由 (200) 得
$$
 \left|U_n-\sum_{j<n}L_R(1_B\circ T^j)\right|
 \ll_A 1+\ln R+n\epsilon_A(R).
$$
因此在 Q 下，由 (201)–(202) 和 (225)，对整数 $t\ge n$，任意 $A>0$ 和 $0<\varepsilon<1$，
$$
 \boxed{\displaystyle
 S_t(Y)\le(1+64\log_2(5/3))\frac{U_n}{n}
          +O_{\varepsilon,A}\big(n^{-1+\varepsilon}+\epsilon_A(Y)\big).}\tag{226}
$$
这里取 $\ln R=n^\varepsilon$，在 $\epsilon_{A'}(R)$ 处另选充分大的 $A'$。剩下的问题是能否证明 $U_n$ 沿一列次线性。仅仅知道 (224) 还不能将 $P_n(y)$ 换成 $1/y$。

## T97　给稀疏集合加整数权重，恢复精确系数

加入第二个可检验的集合
$$
 D=\{y\ge3:\ \exists x,j\in\mathbb N,\ \max(x,j)\le8\lfloor y^{1/4}\rfloor,\ T^j x=y\}.
$$
这里 $x,j$ 都从 1 开始。$D$ 在 $[1,Y]$ 内至多有 $64Y^{1/2}$ 个元素。因子 8 使小尺度也能实际测试这项条件，换成任意固定正整数都可。令 $M=B\cup D$，$\tau(y)$ 为首次到 $M\cup\{1,2\}$ 的步数。每个非标记点都可接一个下降块，故
$$
 0\le\tau(y)\le64\log_2 y,\qquad
 W(y)=1_{\{y\ge3\}}+\tau(Ty)-\tau(y)\ge0.
 \tag{227}
$$
若拼块中途先遇标记，实际用时更短。除 $M$ 外 $W$ 为零，在 $M$ 上 $W(y)=1+\tau(Ty)$。这是固定的整数权重，不随 $n$ 改变。由 (224) 有 $\sum_y W(y)/y<\infty$。

为什么要加 $D$？直接累加 (227) 会遇到末端的 $\tau(T^n x)$。如果 $T^n x\ge\max(x^4,n^4,3)$，该末点已经在 $D$ 中。否则由 (227) 得 $\tau(T^n x)\ll\ln(2xn)$。于是对每个正整数 $x$，
$$
 \sum_{j<n}W(T^j x)=\sum_{j=1}^n 1_{\{H(x)>j\}}+O(\ln(2xn)).
 \tag{228}
$$
没有对逃逸速度作任何假设。

令 $Z_n=P_n(W)$。在 Q 下有
$$
 \boxed{\begin{aligned}
 \frac{Z_n}{n}
 &=\frac1n\sum_{j=1}^n(d_0-h_{j+1})+O_\varepsilon(n^{-1+\varepsilon}),\\
 \lim_n Z_n/n&=d_0q,\qquad
 h_k=\sum_{H(x)=k}1/x .
 \end{aligned}}\tag{229}
$$

**证明。** 对 $j<n$ 用 (209)、(211)，取 $\ln R=n^{\varepsilon/3}$，先得
$$
 Z_n=Z_0+\sum_{x\ge1}\kappa(x)b_R(2x/3)\sum_{j<n}W(T^j x)
         +O_A(n^2\epsilon_A(R)).
$$
由 (228)，替换内部和的绝对误差至多
$C\sum_x b_R(2x/3)\ln(2xn)/x=O((1+\ln R)(1+\ln R+\ln n))$。
再用 [式 (196)](../21-Clock/trace.md) 及全核自然和 $\sum\kappa=d_0$，对每个 $j$ 有 $M_R(u_j)=d_0-h_{j+1}+O_A(\epsilon_A(R))$，常数一致。选充分大的 $A$ 后除以 $n$ 即得第一式，第二式由 (197) 得出。

**有限上界。** 同样对 $W$ 用 (200)–(211) 望远镜求和，末端 $V_R(W\circ T^n)$ 的绝对值至多 $O((1+\ln R)(1+\ln R+\ln(n+1)))$，因为 $W(T^n x)\le1+\tau(T^{n+1}x)$。修正项合计 $O(n(1+\ln R+\ln(n+1))/R)$，由 (200) 的逐项估计。结合 (228) 与 $u_t\le n^{-1}\sum_{j=1}^n u_j$，得到
$$
 S_t(Y)\le Z_n/n+O_{\varepsilon,A}(n^{-1+\varepsilon}+\epsilon_A(Y))
 \qquad(t\ge n).\tag{230}
$$
若要改成有限和，可只加到 $y\le2^{100n}$。由 (208)、(224) 和 $H_2(0.62)<0.96$，余量至多 $O((n+1)3^n2^{-4n})$。这个截断只为给出有限表达式，规模不适合大 $n$ 的穷举。

### 可以单独剔除的部分

对同样的 $B$ 或 $M$ 中任一固定有限批**非周期点**，由 (212) 其总权重是 $O(1)$。更一般地，若 $A_n\subset M$ 只含非周期点、含至多 $o(n/\ln n)$ 个且均不超过 $n^C$，则 $\sum_{y\in A_n} W(y)P_n(y)=o(n)$。真正未控制的是环上点和随深度不断变化的一批末点。在 (230) 中用全体 $W$ 时，目标 $Z_n=o(n)$ 仍然开放。
