# XVI　T44　正号均方差中哪些项不能抵消

[本轮总览](README.md) · [原式 (49)](../15-Tails/transfer.md) · [首次落点](passage.md) · [交替相位](phase.md)

取 $N=r-1,\ M=2^N,\ k=k_r,\ P=2^k,\ R=M/P$，$c$ 为同一完整前缀。均匀抽 $c$ 后，两端在本类均匀独立抽取。对任意实值函数写
$$
 \mathcal W(f)=\mathbb E(f(x)-f(x'))^2
 =2\langle\operatorname{Var}_c f\rangle,\qquad
 \bar f_c=\mathbb E_c f .
$$
$\sqrt{\mathcal W}$ 是半范数。目标是 $W_{r,h}=\mathcal W(A_h/h)$，其中 $h/r\to\infty$。令 $\lambda=\log_2 3,\ \alpha=1/\lambda,\ \rho=\alpha-1/2$。本页只用 $3x+1$。

## 1　有限时钟与末点高度的非负交叉项

记 $K$ 为首次到 1，允许无穷。取
$$
 t=\min(K,h),\quad u=t/h,\quad v=\log_2(T^t x)/(\lambda h).
$$
永远有 $0\le u\le1,\ v\ge0,\ uv=v$。最后一个等式来自 $t<h$ 时末点就是 1。$t$ 后至 $h$ 的奇输入数恰为 $\lceil(h-t)/2\rceil$。用 [XV 乘积式](../15-Tails/arithmetic.md) 得
$$
 \frac{A_h}h=\frac12+\rho u+v
 -\frac{\log_2 x+\sum_{y\ {\rm 奇},\,j<t}\log_2(1+1/(3y))}{\lambda h}
 +\frac{\xi}h,\qquad 0\le\xi\le1/2,
$$
求和按 $y=T^j x$ 的访问次数计。若奇数 $1\le y\le R_0$ 已验证全到 1，则 $3\le y\le R_0$ 在该段中各至多出现一次，1 不出现。置
$$
 d_0=\log_2(1+1/(3R_0)),\quad
 B_0=\sum_{3\le y\le R_0,\ y\ {\rm 奇}}\log_2(1+1/(3y)),\quad
 \varepsilon_h=\frac{N+B_0}{\lambda h}+\frac{d_0}\lambda+\frac1{2h}.
$$
误差落在一个宽度为 $\varepsilon_h$ 的区间内，因而平方根均方差至多 $\varepsilon_h/\sqrt2$。展开主项的方差有
$$
 \boxed{\left|\sqrt{W_{r,h}}-
 \sqrt{\rho^2\mathcal W(u)
 +4\rho\langle(1-\bar u_c)\bar v_c\rangle+\mathcal W(v)}
 \right|\le\varepsilon_h/\sqrt2 .}\tag{60}
$$
这个有限夹界无需外部输入。等式 $uv=v$ 固定了协方差的符号。未到 1 时留下的末点高度与等候时钟不能在类内靠负协方差相消。$R_0$ 固定时的 $d_0$ 并不随 $h$ 消失，因此下面改用真实周期频率。

## 2　长窗口只需 A 就能按分量替换

用 $C$ 表示异时相交的轨道分量，$C_1$ 含 1。令 $z_C=\min C$。对主分量设 $a_C=1/2$。对非主且最终周期的分量，设 $a_C$ 为一圈的奇输入比例。对不重复的逃逸分量，设
$$
 v_C(h)=\min\!\left(1-\alpha,\frac{\log_2(T^h z_C/z_C)}{\lambda h}\right),\qquad
 a_C(h)=\alpha+v_C(h).
$$
所有非逃逸分量置 $v_C=0$。逃逸项非负，因为 $z_C$ 是整个分量的最小整数。没有假定其增长速度收敛。

采用 [A 的任意发散门槛结论](https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/)。沿 $h/r\to\infty$ 有
$$
 \mathbb E\big|A_h(x)/h-a_{C(x)}(h)\big|^2=o(1).
$$
这里不必用 S 把时钟拉到临界时刻。对任意 $\epsilon>0$，存在固定 $B$ 使除去上极限至多 $\epsilon$ 的质量，起点在 $304r$ 个快捷步内到 $[1,B]$。否则可像 [T38 第一步](../15-Tails/components.md) 那样选一列区间端点，令缓慢发散门槛逐段取 $1,2,\ldots$，违反 A 的普通步时限 $436\ln x$。若普通步恰好停在跳过的偶中间值，补一次折半即可。

从有限多个 $y\le B$ 到代表元的共同轨道，各固定一对相交步数，两者之和的最大值记 $D_B$。平移窗口给出误差至多 $(304r+D_B)/h$。固定代表元若最终周期，频率误差趋零。若逃逸，奇输入不重复且至少为 3，修正对数之和为 $O(\ln(h+1))$，用乘积式可得 $A_h(z_C)/h=a_C(h)+o_C(1)$，截平到 1 不会增大误差。对有限个代表元取极限再让 $\epsilon\downarrow0$ 即可。这个结论没有断言每一个有限时钟都小于 $h$。

## 3　把不同分量的贡献分开

令 $\pi_{c,C}$ 为第 $c$ 类中分量 $C$ 的比例。第 2 节和半范数三角不等式给
$$
 W_{r,h}=\left\langle\sum_{C,D}\pi_{c,C}\pi_{c,D}
          (a_C(h)-a_D(h))^2\right\rangle+o(1).\tag{61}
$$
这里有序对在原类内计权。即便两个分量不同，若奇比例相同，式中这一项也为零。

写 $p_c=1-\pi_{c,C_1}$，$q_c$ 为非主周期分量总比例，$V(x)=v_{C(x)}(h)$，并设
$$
 D_r^\infty=2\langle p_c(1-p_c)\rangle,\quad
 J_r^*=\left\langle p_c^2-\sum_{C\ne C_1}\pi_{c,C}^2\right\rangle,\quad
 \delta_0=\alpha-1/\log_2(3+1/R_0).
$$
$J_r^*$ 是不同非主分量之间的配对质量，和外部假设 J 无关。非主周期乘积一圈回到原值，故其奇比例在 $[\alpha-\delta_0,\alpha)$。令
$$
 \mathcal H=4\rho\langle(1-p_c)\bar V_c\rangle+\mathcal W(V).
$$
有双向界
$$
 \boxed{\begin{aligned}
 W_{r,h}&\ge(\rho-\delta_0)^2D_r^\infty+\mathcal H-o(1),\\
 W_{r,h}&\le\rho^2 D_r^\infty+\mathcal H
       +4\delta_0\langle q_c\bar V_c\rangle+\delta_0^2 J_r^*+o(1).
 \end{aligned}}\tag{62}
$$
这里 $R_0\ge32$。验证时先把所有非主周期比例替换成 $\alpha$。用永久不达标签 $F$ 得 $\mathcal W(\rho F+V)=\rho^2D_r^\infty+\mathcal H$，因为 $FV=V$。再恢复真实周期比例 $\alpha-\delta_C$。

- 主分量与非主周期之间的平方差由 $\rho^2$ 降至 $(\rho-\delta_C)^2$，且 $0\le\delta_C\le\delta_0$。
- 非主周期与逃逸分量之间增加 $2\delta_C v_D+\delta_C^2$。两个方向之和的一次项至多 $4\delta_0\langle q_c\bar V_c\rangle$。
- 两个非主周期之间只增加 $(\delta_C-\delta_D)^2$。上面两种非主配对合计的二次项至多 $\delta_0^2 J_r^*$。同分量不贡献。

取 [XIV 已验证范围](../14-Variance/checks/windows.cpp) $R_0=2^{29}$，$\delta_0<3.566\times10^{-10}$。因此，**两个非主周期之间**对均方差主项的总贡献至多 $1.272\times10^{-19}$ 乘这类对的质量。**主分量和非主周期之间**的系数却在 $0.01714260027$ 与 $0.01714260038$ 之间。提高已核实的最小周期起点下界会压低前一项，却不能使后一项系数趋零。不能把前一项的极小常数写成 $o(1)$。

## 4　算术机制的边界

- 正号的 $1\leftrightarrow2$ 提供了基准 $1/2$，所有非主周期的一圈修正方向相同，并受已验证门槛约束。负号在 1 的基准为 1，其他周期乘积修正方向相反。
- $3x+5$ 在 $5\nmid x$ 内的主环比例是 $1/3$，实际有奇比例 $3/5$ 和 $17/27$ 的其他循环。小奇数反复出现，不能沿用 $R_0$。该系统的非主周期之间也有同频但不同环的例子。
- 式 (62) 不能排除主分量与另一个小分量的持续混合。即便所有逃逸的 $V$ 都趋零，这一问题仍在。[式 (56)](passage.md) 给出一条对混合质量本身的上界，排除了涉及过大最小元的部分。
