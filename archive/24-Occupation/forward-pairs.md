# XXIV　T183–T184　用有限正向首访夹住全部乘积与向下波动

[总览](README.md) · [双重可和](differences.md) · [原始核](../22-Balance/kernel.md) · [乘积判据](first-pairs.md) · [整数复核](checks/arrivals.py)

令 $J_j h(y)=\sum_{H_y(x)=j}h(x)$，$J_{<n}=\sum_{0\le j<n}J_j$，$\mathcal R(x)$ 只列不同的点。对 $R\ge3$ 取 [式 (199)](../22-Balance/kernel.md) 的
$$
 b_R(x)=\min(1,R/x),\qquad v_R(x)=b_R(x)/x,\qquad
 \lambda_R(x)=w_R(x)/x .
$$
$\lambda_R$ 非负，支撑在 $(R/2,3R/2]$，总量 $d_0+O(R^{-1})$。置
$$
 L_{R,n}=J_{<n}\lambda_R,\qquad Y_{R,n}=J_n v_R .
$$
前者只须向前走 $n-1$ 步，按每个源计首次到达，随 $n$ 单调。后者不能忽略，但只在一个准确时刻收费。$n=0$ 取 $L_{R,0}=0$。

## T183　首达层上同时对所有时间有效的正向表示

有非负函数 $D_R$ 满足，使用 [式 (479)](differences.md) 的范数，
$$
 \boxed{\displaystyle
 |f_n(y)-L_{R,n}(y)-Y_{R,n}(y)|\le D_R(y)\quad(n\ge0),\qquad
 \|D_R\|_*\ll\eta(R).}\tag{481}
$$
特别地，$L_{R,\infty}=\sum_x\lambda_R(x)1_{\mathcal R(x)}$ 满足 $|L_{R,\infty}-m|\le D_R$。这一步用 $v_R$ 绝对可和及每点只计首次到达，所以 $Y_{R,n}(y)\to0$。$L_{R,\infty}$ 并非已知能以规定步数算完的量。

**证明。** 沿用 [式 (455) 前](positive.md) 的换元，但这里截断幂次为 1。写
$$
 \kappa=(U-I)v_R+\lambda_R-e_R+a_R,\qquad
 a_R(x)=\kappa(x)(1-b_R(2x/3)),
$$
其中 $e_R$ 非负且 $\|e_R\|_1\ll1/R$。将 [式 (477)](variation.md) 从 0 加到 $n-1$，对 $v_R$ 也作同样的首次到达换元。两个回返修正相减后得到精确式
$$
 f_n(y)=L_{R,n}(y)+Y_{R,n}(y)
       +\frac{1-b_R(y)}{y}1_{\{\ell_y>n\}}
       +J_{<n}(a_R-e_R)(y).
$$
因此可取 $D_R(y)=1_{\{y>R\}}/y+\sum_{j\ge0}|J_j a_R(y)|+J_{<\infty} e_R(y)$。首项的范数 $\ll R^{-g}$。第二项由 (476) 的区间版给 $\ll\eta(R)$，因为单调乘子可以写成上尾指标的非负平均。末项用每条轨道的 (475) 第一式，至多 $\|e_R\|_1$。这证得 (481)。对所有 $n$ 用了同一个误差函数。

## T184　所有分叉的向下波动总额

用一个坐标列出每次合并，另设坐标 0 给出 4 的平方。对非负函数 $u$ 记
$$
 B_0(u)=u(4)^2,\qquad B_k(u)=2u(a_k)u(b_k)\quad (k\ge1).
$$
设 $I$ 是任意 $N$ 个不同的非负整数，**位置和间隔不限**。则
$$
 \boxed{\displaystyle
 \sum_{n\in I}\sum_{k\ge0}|B_k(f_n)-B_k(L_{R,n})|
     \ll \ln(2R)+N\eta(R).}\tag{482}
$$
还有一个无需选择 $R$ 的单侧结果
$$
 \boxed{\begin{aligned}
 \sum_{n\in I}\sum_{k\ge0}
      \left(B_k(f_n)-\inf_{j\ge n} B_k(f_j)\right)
       &\ll \exp(C\sqrt{\ln(2N)}),\\
 \sum_{n\in I}\sum_{z\in\Gamma}
      \left(f_n(z)-\inf_{j\ge n}f_j(z)\right)
       &\ll \exp(C\sqrt{\ln(2N)}).
 \end{aligned}}\tag{483}
$$
每个被减项都可分别改为极限并对差取正部。由 (483) 对任意 $s>1$，括号中差额对坐标求和后的时间序列属于 $\ell^s$。事实上按大小取前 $N$ 项，或先在任意有限时间段排序，第 $N$ 项不超过 $C'\exp(C\sqrt{\ln(2N)})/N$，再对 $s$ 次幂求和。这里没有得到 $s=1$。

**证明。** 取 $A$ 如 (478)，$M=A+D_R$。由 (481)，$0\le L_{R,n},f_n,Y_{R,n}\le M$。每一项乘积差拆成两个因子之一的差乘另一个因子的上界。对 $k$ 求和，至多为
$$
 2\sum_y (D_R(y)+Y_{R,n}(y))\,w(y),\qquad
 w(y)=M(s(y))+1_{\{y=4\}}M(4).
$$
如 [T182 第 2 节](differences.md)，$w$ 满足 (475) 且常数有界，因为 $\|M\|_*\ll1$。故 $D_R$ 的损失每次为 $O(\eta(R))$。而
$$
 \sum_{n\ge0}\sum_y Y_{R,n}(y)w(y)
   =\sum_x v_R(x)\sum_{y\in\mathcal R(x)}w(y)
   \ll\|v_R\|_1\ll\ln(2R).
$$
这比按两个因子分别花一次 $\ln R$ 更小，得到 (482)。

对任意 $j\ge n$，有 $f_n-f_j\le Y_{R,n}+2D_R$，因为 $L_{R,n}$ 不减，$Y_{R,j}\ge0$。再次拆乘积，每项仍有前段同样的上界且与 $j$ 无关，可逐坐标取下确界。对 $\Gamma$ 只用一次差，$1_\Gamma$ 也满足 (475)。最后选 $\ln R=\exp(C_1\sqrt{\ln(2N)})$，$C_1$ 充分大使 $N\eta(R)\ll1$，即得 (483)。

### 为什么尚不能判定式 (221)

令 $W_n=\sum_{k\ge1}B_k(f_n)-B_0(f_n)$。从 (482) 可在任意长度 $N$ 的窗口把它的平均换成完整有限正向计算，误差为 $O(\ln(2R)/N+\eta(R))$。若取起始时刻趋于无穷，或从零起令 $N$ 增长，最终目标仍是 $W\le0$。在 (483) 中，被高估的合并量可控，**被低估的主根平方**却以相反符号进入 $W_n$。也不能推断每个远处的孤立时刻都满足 $O(1/n)$ 的误差。整个证明只用真实整数的首达时间，不为同前缀之后的轨道补随机位。
