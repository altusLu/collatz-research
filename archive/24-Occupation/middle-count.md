# XXIV　T539　用二项比例的两倍作门槛，只凭奇步数给原量上界

[总览](README.md) · [累计核](middle-green.md) · [完整符号和](middle-flow.md) · [暂态与回访](middle-bound.md) · [整数复算](middle-test.md)

这里的门槛可以完全有理地给出。给定 $n\ge1$，记 $N=2n^2,\ X=(4/3)^{n^2},\ p_N(0)=2^{-N}\binom{N}{N/2}$。置
$$
 \boxed{\begin{aligned}
 \mathfrak D_n&=\frac{1}{4n^2 p_N(0)}
   \sum_{1\le x<X}\frac{2p_N(0)-1_{\{a_N(x)=n^2\}}}{x},\\
 \mathfrak D_n&=\mathcal B_n+O(1/n),\qquad
 \mathcal B_n=\frac{\sqrt\pi}2
       \sum_b\nu'(b) B\big(H(b)/(\kappa n)\big)\downarrow z,\\
 F_n&\le\mathcal B_n\le(\pi/2)F_n,\qquad
 \sup_{j\ge n}\mathfrak D_j\le\mathfrak D_n+O(1/n).
 \end{aligned}}\tag{1451}
$$
$\mathfrak D_n$ 的分子是有符号和，对每个起点只取一个是非值。二项比例来自完整 $2^N$ 个字。这里把它乘 2，在远短于一个完整周期的区间上检验，不能以独立奇偶位模型代替。

由 (901)，$p_N(0)=1/(\sqrt\pi n)+O(n^{-3})$。又 $\sum_{x<X}1/x=2d_0n^2+O(1)$，由 (1448) 知 $P_n^0=O(n)$。所以
$\mathfrak D_n=d_0-\sqrt\pi P_n^0/(4n)+O(n^{-2})$。再用 (1448) 得次行。比较两条曲线，$v\ge0$ 时
$$
 \frac{(\sqrt\pi/2)B'(v)}{G'(v)}
      =\frac{\pi}2\int_0^\infty
                  \pi^{-1/2}e^{-v t/2-t^2/4}\,dt .
$$
右边由 $\pi/2$ 降到 0，且两函数在 0 与无穷分别同取 0 与 1。先从 0 积分得上界，再用导数之差只变一次号得下界。故 (1451) 成立。特别由 (1414) 得 $U_n^0\le\mathfrak D_n+O(1/n)$。

## 1　只读这一行就可以回代

写 $d_j=(\mathfrak D_j)_+$。取 $m=\lceil\sqrt n\rceil$，则
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\ll \frac1n+d_m^2+n d_n^{21/10},\\
 \frac{\mathcal E_n}n
 &\ll \frac1n+d_n+n d_n^{21/10}.
 \end{aligned}}\tag{1452}
$$
用 (1422) 处理 $\Pi A_n'$，先后取 $m$ 或 $n$。所有非主环的入口权之和至多 $z$。在 (1423) 的证明中用 $A_O(n)\le\nu'(C(O))$ 及 $\ell_O^{-1}\ll \nu'(C(O))^{1/10}$，环均值总计除 $n$ 后至多 $C n z^{21/10}$。由 (1355) 加回表误差。代入 $z\le\mathcal B_n\le d_n+C/n$，且 $F_j\le d_j+C/j$，得两式。若不用 (527)，把 $21/10$ 换成 2 即可。这是没有另读 (1418) 的回访项的版本，费用是回访因子现在也乘到了可能来自暂态和逃逸的缺额上。

## 2　待证方向可以写成下界

有
$$
 \boxed{\begin{aligned}
 \lim_n\frac{\sum_{x<X}1_{\{a_N(x)=n^2\}}/x}
                    {p_N(0)\sum_{x<X}1/x}&=2p\le2,\\
 \liminf_n \frac{\mathcal E_n(2^n)}n=0
 &\quad\Longleftrightarrow\quad
     \limsup_n\frac{\sum_{x<X}1_{\{a_N(x)=n^2\}}/x}
                      {p_N(0)\sum_{x<X}1/x}\ge2 .
 \end{aligned}}\tag{1453}
$$
由 (1447) 或 (1451) 及 T110。这给定了要达到的常数和方向。只需沿无穷子列接近 2；因为达到后 $z=0$，所有额外环项随之消失。若直接把 $d_n=o(1)$ 代入 (1452) 而不先消去环，则 $n d_n^{21/10}$ 不一定趋零。

完整二进制周期的**等权**比例恰为 $p_N(0)$。若把这一比例照搬到当前短区间及其倒数权下，式 (1453) 左边只会得到 1。该推理没有为真实比例提供误差，更不能据它否定目标常数。
