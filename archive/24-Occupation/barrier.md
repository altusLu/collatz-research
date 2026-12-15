# XXIV　T267　所有时长的下降检验与真正的未来最小值

[总览](README.md) · [固定截停](rate-gate.md) · [统一逆层误差](barrier-error.md) · [只读主根](barrier-one.md)

取实数 $R\ge128$。令
$$
 A_R=\{b:T^j b>2^{-j/R}b\ \text{对一切 }j\ge1\},\qquad
 A_\infty=\{b:T^j b\ge b\ \text{对一切 }j\ge1\}.
$$
有限 $R$ 时只用检查 $j\le R\log_2 b$。$A_\infty=\bigcap_R A_R$，注意等号。令 $\tau_R,\psi_R$ 为对 $A_R$ 的首次截停时刻和落点。与 [T257](rate-gate.md) 的固定预算不同，本页只要存在一次合格下降，就继续走。

## 1　降速参数和数值最小值

有限 $R$ 时，从不在 $A_R$ 的点取第一个合格下降，段内任何中间点至段末仍有合格下降。段末正整数严格减小，故
$$
 \boxed{\begin{gathered}
 \tau_R(x)\le R\log_2 x,\quad
 T^{\tau_R(x)-j}x\ge2^{j/R}\psi_R(x)\quad(0\le j\le\tau_R(x)),\\
 \psi_\infty(x)=\min_{j\ge0}T^j x,\qquad
 \psi_S(\psi_R(x))=\psi_S(x)\quad(128\le R\le S\le\infty).
 \end{gathered}}\tag{690}
$$
无穷参数时，由正整数良序，最小值必在某一有限步首次取得。此前任何点都有严格更小的未来，故该时刻恰为 $\tau_\infty(x)$。最后一式来自 $A_S\subset A_R$，截停时刻也相加。对固定 $x$，$\psi_R(x)$ 最终等于 $\psi_\infty(x)$，因为在首次最小值以前只有有限多个点，均可用该最小值见证一次严格下降。并未给出这个阈值关于 $x$ 的一致上界。

记 $B_*=B_{1/128}$ 为 T257 的有限预算集，$\nu=w_{1/128}$。因为 $A_R\subset B_*$，定义
$$
 w_R=(\psi_R)_*\nu,\qquad 128\le R\le\infty .
$$
本页的 $w_R$ 只按本页的截停参数编号。它不是旧式 (199) 的窗口函数。由 (690)，
$$
 \boxed{\begin{gathered}
 w_R(G)=d_0 d(G)\quad(G\text{ 不变}),\qquad
 w_R((X,\infty))\le\nu((X,\infty))\ll X^{-0.046},\\
 w_S=(\psi_S)_*w_R,\quad
 \|w_R-w_\infty\|_1\longrightarrow0,\qquad
 w_R(1)\uparrow w_\infty(1)=d_0p .
 \end{gathered}}\tag{691}
$$
$\psi_R$ 不增大原数。给定 $x$ 的单位原子最终送到同一处，所以一次范数收敛由 $\nu$ 可和。1 在所有截停集合中，落到 1 的集合随 $R$ 增大。无穷参数时，落到 1 当且仅当实际轨道到 1。

## 2　与未来无关的反向权

对每个 $b\ge1$ 定义
$$
 u_{R,n}(b)=
 \sum_{\substack{T^n x=b\\
          T^{n-j}x\ge 2^{j/R}b\ (1\le j\le n)}}\frac1x .
$$
$R=\infty$ 时用严格 $T^{n-j}x>b$ 代替。每个固定 $n$ 的反向条件随 $R$ 放宽至严格大于 $b$，不是大于等于 $b$。所有项都是到 $b$ 的首次到达。对任意 $b$ 均有
$$
 \boxed{\begin{aligned}
 u_R(b)&=\lim_{n\to\infty}u_{R,n}(b),\qquad
      u_R(b)\ \uparrow\ u_\infty(b)\quad(R\to\infty),\\
 w_R(b)&=1_{A_R}(b)\,u_R(b),\\
 d_0(1-p)&=\sum_{b>1,\ b\in A_\infty}u_\infty(b).
 \end{aligned}}\tag{692}
$$

先对 $b\in A_R$ 证明第二行。反向条件恰好表示在第 $n$ 步首次进入 $A_R$ 并落在 $b$，必要性为 (690)，充分性用此前每点以 $b$ 作合格下降的见证。无穷参数同理。按首个 $B_*$ 点 $c$ 拆这个和，得到
$$
 u_{R,n}(b)=\sum_{c:\psi_R(c)=b} h_{*,n-\tau_R(c)}(c),
$$
负下标作零。$h_{*,i}$ 是 (664) 对 $B_*$ 的截停层。由 (665)、(663)，$\sum_c\sup_i h_{*,i}(c)<\infty$，可取极限，得 $w_R(b)$。

为处理未必在 $A_R$ 的 $b$，令 $t_b(x)$ 为首次进入 $[1,b]$ 的时间，允许无穷。改用集合
$$
 A_{R;b}=[1,b]\ \cup\
 \{x>b:T^j x>2^{-j/R}x\ \ (1\le j\le t_b(x))\}.
$$
取整点，$R=\infty$ 时右侧条件换成 $T^j x\ge x$。这批集合仍然嵌套。若在 $[1,b]$ 以上、第一次合格下降不晚于 $t_b$，则到该次下降前每点也满足相应要求。故 (690) 的分段证明照用，首达这个新集合并落于 $b$ 等价于 $u_{R,n}(b)$ 中的条件。无穷参数时通过连续严格下降直到进入 $[1,b]$ 或遇到没有更小未来的点，必然有限。

固定 $b$，$A_{128;b}$ 仍为幂次稀疏集。对第 $m$ 档且 $m$ 充分大，头 $\lfloor m/2\rfloor$ 步不可能到 $[1,b]$，可用 T257 的初等字权计数，每个字至多 $2^{m-\lfloor m/2\rfloor}+1$ 个整点。其首次截停时间 $O(m+1)$。由 T242 的 (622)–(624)，这个新集合的首达层收敛，且与极限的一次范数差按时间可和。因此各坐标上确界之和也有限。用它代替 $B_*$，重做上一段推送，即得任意 $b$ 的极限存在。对固定源，随着 $R$ 增大，至无穷参数截停以前的有限个点最终都不会提前截停，故落于 $b$ 的质量趋于无穷参数时的质量。单调性也可从 $u_{R,n}$ 先比较再取极限得到。最后一行用 (691)。

因此上式中的未知部分已分成两项性质。$u_\infty(b)$ 只由 $b$ 以前的逆路径定义，$1_{A_\infty}(b)$ 只问其未来是否始终不低于本身。非单位 $b$ 的逆权为零。每个额外分量的最小单位在 $A_\infty$ 中，且其正权至少为 $c/b$，因为它在 $B_*$ 中且投影保持自身。排除这种点仍是实质性的未解步骤。
