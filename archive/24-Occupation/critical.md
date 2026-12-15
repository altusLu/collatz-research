# XXIV　T118　一次临界尺度试验保留全部分量信息

[本轮总览](README.md) · [高斯权重的推导](window.md) · [回访计数](overlap.md) · [原消失判据](../22-Balance/limits.md)

## 1　可直接检验的结论

取 $X=e^{d_0 n+a\sqrt n+O(1)}$，固定 $a\in\mathbb R$，$Q_n=U^n\nu_X$，其中 $\nu_X$ 是 [式 (289)](window.md) 的有限正权。设 $C$ 为按轨道相交划分的分量，$q_C$ 为其自然密度，有周期时环长为 $l_C$。令 $\mathcal P$ 表示主环以外的环上点，$\mathcal N$ 表示全部非周期点，包含最终入主环的暂态点。则
$$
 \boxed{\begin{aligned}
 \lim_n\sum_{y\in\mathcal P}Q_n(y)^2
 &=\left(\int_a^\infty \phi_\sigma(t)\,dt\right)^2
       \sum_{\substack{C\ne C_1\\ C\ {\rm 周期}}}\frac{q_C^2}{l_C},\\
 \lim_n\sqrt n\sum_{y\in\mathcal N}Q_n(y)^2
 &= d_0\int_a^\infty \phi_\sigma(t)^2dt
       \sum_{C\ {\rm 逃逸}}q_C^2 .
 \end{aligned}}\tag{294}
$$
两个极限分别证明，第二式没有从第一式中相减。

若 $M=\lfloor c\sqrt n\rfloor$，常数 $c>0$，用 $r_M(y)=1+\sum_{1\le j<M}1_{\{T^jy=y\}}$。不需要识别任何无限轨道类型，有
$$
 \begin{aligned}
 \lim_n M\sum_{y\ge3}\frac{Q_n(y)^2}{r_M(y)}
 ={}&\left(\int_a^\infty\phi_\sigma(t)\,dt\right)^2
       \sum_{\substack{C\ne C_1\\ C\ {\rm 周期}}}q_C^2\\
 &+c\,d_0\int_a^\infty\phi_\sigma(t)^2dt
       \sum_{C\ {\rm 逃逸}}q_C^2 .
 \end{aligned}\tag{295}
$$
特别在中央高度 $a=0$，取
$$
 X=2^{\lfloor(1-\tfrac12\log_2 3)n\rfloor},\qquad
 M=\lfloor\sqrt\pi\,\sigma\sqrt n/d_0\rfloor .
$$
因 $\int_0^\infty\phi_\sigma^2=1/(4\sqrt\pi\,\sigma)$，恰有
$$
 \boxed{\displaystyle
 \lim_n 4M\sum_{y\ge3}\frac{Q_n(y)^2}{r_M(y)}
 =\sum_{C\ne C_1}q_C^2
 =\lim_n\frac{\mathcal D_n}{d_0^2 n}.}\tag{296}
$$
主环外的周期与逃逸现在各有相同系数。

## 2　只需一个完全均匀的二进制区间

令 $X$ 取上述二次幂，$N_n(y)=\#\{1\le x\le X:T^n x=y\}$。则
$$
 \boxed{\begin{aligned}
 [\text{式 (221) 的消失条件}]
 &\ \Longleftrightarrow\
 \liminf_n\frac{\sqrt n}{X^2}
                \sum_{y\ge3}\frac{N_n(y)^2}{r_M(y)}=0\\
 &\ \Longleftrightarrow\
 \liminf_n\frac{\sqrt n}{X^2}\sum_{y\ge3}N_n(y)^2=0 .
 \end{aligned}}\tag{297}
$$
这里最后一行只计一对初始独立均匀整数在**同一时刻**落到**同一主环外整数**的概率。须将它证明为 $o(n^{-1/2})$，仅证明 $o(1)$ 仍容许逃逸。两行的下极限都可换成极限趋零。

**证明。** 有逐点夹逼
$$
 \frac{h}{2}\nu_{X/3}\le X^{-1}1_{[1,X]}\le\frac{3h}{2}\nu_X,\qquad h=\ln3 .
$$
用 $U^n$ 保序，$X/3$ 和 $X$ 都对应 $a=0$，由 (296) 和 [式 (287)](overlap.md) 得第一行。普通平方和更大，故第二行充分。反过来，若 (221) 消失，则 [T110](../23-Internal/bridge.md) 排除非主分量，此时 $y\ge3$ 全部非周期，$r_M=1$。这一步只用 [T103–T104 的库内推导](../23-Internal/blocks.md)。未平滑均匀区间的精确系数另由 [式 (344)](raw.md) 给出，逃逸项一般还有频率修正。

## 3　两项极限的证明

记 $f_j=n^{-1/2}\phi_\sigma(a+d_0j/\sqrt n)$，$0\le j<n$，并令 $f_n=0$。对 $R\ge3$，$\lambda_R=w_R/x$，先把 $Q_n$ 换成
$$
 Z_{n,R}=\sum_{j<n}f_j U^j\lambda_R .
$$
由 [式 (279)](vector.md) 和 $K_k\kappa=P_k-v$，全体正整数上的普通范数误差满足
$\|K_k(\kappa-\lambda_R)\|_2\ll\ln(2R)+k\eta(R)$。用 $r_k(y)\le(1+k/M)r_M(y)$，有
$$
 \|K_k(\kappa-\lambda_R)\|_{[M]}
 \ll(1+k/M)^{1/2}\left(\ln(2R)+\sqrt k\,\eta(R)\right).
$$
对 $k<n$ 有 $|f_{k-1}-f_k|\ll_a n^{-1}(1+k/\sqrt n)e^{-c_a k^2/n}$，末项 $f_{n-1}$ 指数小。分部求和，再用 [式 (290)](window.md) 得
$$
 \begin{aligned}
 \|Q_n-Z_{n,R}\|_2
     &\ll_a o(n^{-1/4})+\ln(2R)/\sqrt n+\eta(R),\\
 \|Q_n-Z_{n,R}\|_{[M]}
     &\ll_{a,c} o(n^{-1/4})+\ln(2R)/\sqrt n+n^{-1/4}\eta(R).
 \end{aligned}
$$
第二行也控制限制在 $\mathcal N$ 的普通范数。先固定 $R$，待 $n\to\infty$ 再放大 $R$，足以计算 (294)–(295) 中三个范数的极限。也可用这些误差直接比较变化的 $R$，无须对所有小分量的合流时间作一致假设。

**逐对核算。** 固定 $R$，只剩有限多源。对给定 $x$ 令 $Z_x=\sum_{j<n} f_j \delta_{T^j x}$。不同分量没有公共点。在同一周期分量中，非周期的两条有限首段对 $\sqrt n\sum_{y\in\mathcal N}Z_x(y)Z_z(y)$ 至多贡献 $O_{x,z}(n^{-1/2})$。对主分量这已处理所有目标。对额外周期的每个环点，由步长 $l_C/\sqrt n$ 的黎曼和，
$$
 Z_x(y)\longrightarrow \frac1{l_C d_0}\int_a^\infty\phi_\sigma(t)\,dt .
$$
对各环点相乘相加给 $1/l_C$ 因子，乘 $M/r_M(y)$ 后其极限恰抵消这个因子。

同一逃逸分量的两条轨道在固定 $i_0,j_0$ 后重合。舍去有限首段只花 $O_{x,z}(n^{-1/2})$ 的归一化误差。因无重复，余下的内积乘 $\sqrt n$ 正是
$$
 \sqrt n\sum_{v\ge0}f_{v+i_0}f_{v+j_0}\longrightarrow
 \frac1{d_0}\int_a^\infty\phi_\sigma(t)^2\,dt ,
$$
下标越界取零。把常数平移除以 $\sqrt n$ 后趋零，高斯尾部可积。此时 $r_M=1$。

最后按 $\lambda_R(x)\lambda_R(z)$ 加权，每个分量给出 $\lambda_R(C)^2$。由 [T116](overlap.md) 中的 $\sum_C|\lambda_R(C)-d_0q_C|\ll\eta(R)$ 收尾，即得 (294)–(295)。注意在有限 $R$ 下使用的环长和相遇时刻并未推广为对无穷个分量一致的数值上界。

**仍待攻克。** 当 $x\le X$ 的初始二进制位已用尽，$T^n x$ 由同一个整数唯一确定。以超过 $\log_2 X$ 的新独立公平位替代剩余轨道，无法证明 (297)。这在有多个吸引分量的系统中尤其容易产生虚假的消失结论。
