# XXIV　T311　首次到达权重的相对对数沿每条轨道精确相加

[总览](README.md) · [入口宽度](gate-width.md) · [第一次相遇](first-pairs.md) · [对数主项与常数](entropy-constant.md) · [分数幂](entropy-power.md)

取 $\mu=1/128$，沿用 (798) 的 $B,\nu,Q,\lambda,m,w_C$。对所有分量（含主分量）有 $\sum_C w_C=d_0$。定义
$$
 \mathcal H(Y)=\sum_{Tx\le Y}m(x)\ln\frac{m(Tx)}{m(x)},\qquad
 \mathcal H_Q(Y)=\sum_{\substack{Tx\le Y\\x\notin B}}
                Q(x)\ln\frac{Q(Tx)}{Q(x)} .
$$
分母为零时整项取零。每个和只读 $x\le2Y$，两种权重本身分别按 (460)、(623) 的极限定义。下文的熵都用自然对数。

## 1　怎样处理环上两条入边

两式的每一项都非负。对非周期目标 $y$，其到达集除单点外恰由各前驱的到达集不交组成，故 $m(y)=\sum_{Tx=y}m(x)$。若两支权重为 $a,b$，此处的贡献是
$$
 (a+b)\ln(a+b)-a\ln a-b\ln b .
$$
对周期目标，环内的前驱与目标都取 $w_C$，该入边贡献严格为零。若还有环外前驱，其权重 $s$ 给 $s\ln(w_C/s)$。例如 $y=2$ 时 $s=m(4)=w_{C_1}$，贡献也为零。**不能在周期上仍用非周期的二支公式。** 直接取相对对数不需要预先列出所有环。

对 $Q$，由 (798) 只计 $x\notin B$ 的输入，总量正好等于输出。再令
$$
 F(t)=t\ln t,\ F(0)=0,\qquad
 W(x)=Q(x)\ln(m(x)/Q(x)).
$$
则
$$
 \boxed{\begin{aligned}
 \mathcal H(Y)-\mathcal H_Q(Y)
    &=\sum_{y\le Y}W(y)-\sum_{\substack{Tx\le Y\\x\notin B}} W(x)
             +\sum_{Tx\le Y}\lambda(x)\ln\frac{m(Tx)}{m(x)},\\
 \mathcal H_Q(Y)&=\sum_{y\le Y}F(Q(y))-
                         \sum_{\substack{Tx\le Y\\x\notin B}}F(Q(x)).
 \end{aligned}}\tag{801}
$$
由 (798) 把 $m(x)$ 分成 $1_{\{x\notin B\}}Q(x)$ 与 $\lambda(x)$。这个分解在周期点上未必成立，但那里 $m(Tx)=m(x)$，相乘后仍是等式。第一部分扣去 $\mathcal H_Q$，用 $Q$ 的平衡式在输出端求和，即得 $W$ 的两项。次行是同一平衡式直接相加的结果。两行都是有限恒等式。

## 2　每条轨道只付从起点到整个分量的一次对数差

记 $C(b)$ 为 $b$ 的分量，并令
$$
 \mathcal T(Y)=\sum_{b\in B:\,\nu(b)>0}\nu(b)
  \sum_{\substack{j\ge0\\T^{j+1}b>Y}}
         \ln\frac{m(T^{j+1}b)}{m(T^j b)} .
$$
$\nu(b)>0$ 保证 $m(b)>0$。有
$$
 \boxed{\begin{gathered}
 \sum_x\lambda(x)\ln\frac{m(Tx)}{m(x)}
        =\sum_{b:\nu(b)>0}\nu(b)\ln\frac{w_{C(b)}}{m(b)}<\infty ,
 \qquad \mathcal T(Y)\downarrow0,\\
 \mathcal H(Y)-\mathcal H_Q(Y)
 =\sum_C F(w_C)-\sum_{b\in B}F(\nu(b))
             -\mathcal T(Y)+O(Y^{-0.014}).
 \end{gathered}}\tag{802}
$$
先展开 $\lambda$。环上每次贡献都是零，故可以把每个不同点一次改成按时间求和。其余点不会重复。对固定 $b$，$m(T^j b)$ 不减且趋于 $w_{C(b)}$。若最终入环则直接成立。若逃逸，每个同分量入口 $b'$ 最终都能到达所有足够晚的 $T^j b$。由 (798) 先对有限个 $b'$ 求下界，再取上确界，得到该极限。于是所有对数差沿路径望远镜相消。右边由 $\sum_b\nu(b)\ln(d_0/\nu(b))<\infty$ 控制，后者用 (663)、(665)。这也给出了 $\mathcal T$ 的单调极限，并保证 $\sum_C |F(w_C)|<\infty$，因为合并原子不增加熵。

(801) 第一行的两个 $W$ 和相减，由 $Y/2<x\le 2Y$ 的边界和 $B$ 上的项组成。前者用 (800)，后者可用同一个估计补足全部 $B$，得到 $\sum_{b:\nu(b)>0}\nu(b)\ln(m(b)/\nu(b))$。加上上一段的全程对数差，再扣去 $\mathcal T(Y)$，恰为 (802) 第二行。

因此第一处未控制的量在常数项里。到这里无需假设 $\mathcal T(Y)$ 有任何衰减速度，下一页将使用它的确定符号。
