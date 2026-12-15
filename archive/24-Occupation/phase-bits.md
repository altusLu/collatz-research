# XXIV　T366　从全部普通整数的一个末点读出相邻相位

[总览](README.md) · [临界排列](phase-score.md) · [标记列](marked-trit.md) · [轨道上界](phase-energy.md)

取 $Y\to\infty$，$N$ 为正整数，$|\ln Y-d_0N|\le C_0$，$m=\lfloor\sqrt{N/2}\rfloor$。令
$$
 \Omega(Y,N)=\frac1Y\sum_{1\le x\le Y}\omega(T^N x),\qquad
 K=\lceil2048\log_2(m+2)\rceil .
$$
选 $K$ 位逆字头部 $w$，入口极限权 $\nu_{b,w}$ 如 (877)，偏移 $R_K(w)$ 如 (667)。只在权非零时取
$$
 v_j(b,w)=\left[\frac{3(b-R_K(w))2^{N-j}}Y\right]_3,\qquad
 g(v)=\frac1{\sqrt\pi}\exp(-v^2/(4\kappa^2)).
$$
这些是真实入口的实坐标相位，$v_{j+1}=[v_j/2]_3$。有
$$
 \boxed{\displaystyle
 \Omega(Y,N)=\frac1{2m}
   \sum_{b,w}\nu_{b,w}\sum_{j\ge1}g(j/m)\,v_j(b,w)\,\omega(T^j b)
                   +O_{C_0}\left(\frac{\ln(2+m)}m\right).}\tag{945}
$$
前面的 $1/2$ 来自实际区间的长度。这里只用 $K=O(\ln m)$ 位头部，不对入口后第 $j$ 步的奇偶性作任何平均假设。

## 1　硬端点不能用 Lipschitz 界

写 $X=Y/3$。固定 $\tau(x)=t,\ \psi_\mu(x)=b,\ S_t(x)=s$，有
$$
 u_s=\ln(b/X)+d_0t-a s,\quad
 \delta_i=\ln(b/(b-R_i)),\qquad
 x/X=e^{u_s-\delta_t}.
$$
把 $1_{\{x\le Y\}}/Y$ 写成 $x^{-1}F(u_s-\delta_t)$，其中
$F(u)=e^u1_{\{u\le\ln3\}}/3$。对 $t\ge K$ 将 $\delta_t$ 换成 $\delta_K$。沿每条许可路径 $0\le\delta_t-\delta_K\le C2^{-K/128}=:\epsilon$，由 (662)、(667)。这不会引入 $x>Y$ 的点。因端点而删掉的整数必须在 $(Ye^{-\epsilon},Y]$，总权 $O(\epsilon+1/Y)$。其余每一点只需改变 $O(\epsilon/Y)$。**在按时间和入口分组之前**先付这一笔，故无须估计相位离端点有多远。

对固定头部有精确等式。当 $t=N-j$ 时，
$$
 \boxed{\displaystyle
 \sum_{s\equiv t\bmod2} F(u_s-\delta_K)=
       \frac13\left(v_j+\frac{v_j}3+\frac{v_j}{3^2}+\cdots\right)
       =\frac{v_j}2 .}\tag{946}
$$
确实 $s=t-2i$ 时 $e^{u_s-\delta_K}=(b-R_K)2^t3^{i-t}/X$。这是对全部同奇偶的整数格求和，实际不可达格在替换核之前质量为零。$F$ 右端含等号，与 $[\,\cdot\,]_3$ 的代表一致。

## 2　入口以前仍可去掉

$t\ge N$ 时按 (938) 的方法处理两个输入符号 $i=0,1$。这里 $t\le128\log_2 Y\ll m^2$。对 $r=t-N-i<4K$，用 (899) 的峰值上界，每个时刻的贡献 $O(1/m)$。实际可求和的格现在可能多于常数个，但 $\delta_K\in[0,C]$，故 $F(u_s-\delta_K)$ 一致被
$C e^{u_s}1_{\{u_s\le\ln3+C\}}$ 支配，其各格总和有固定上界。$r\ge4K$ 时用 (935)，指定 $K$ 位头部，且有贡献的格满足 $s\ge r/\kappa-O(1)$。对所有时刻和 $b$ 加总得到入口前总误差 $O((1+K)/m)$。其中 $O(K)$ 个近入口时刻按峰值估计。没有把每个 $x$ 的奇偶位改成独立抽取。

## 3　入口以后保留真实的相位

只计 $t=N-j<N$。先删 $b>e^m$，由 (663)、(665) 和 $1/Y\le1/x$，总误差指数小。对其余 $b$，若 $t<m^2/4$ 则 $x\le2^t b$，整批源的 $1/Y$ 总量指数小，这也处理 $t<K$。对应模型高斯项同样可略。对 $m^2/4\le t<N$ 使用 (929)，每格将 $h_{t,b,w}(s)$ 换成 $\nu_{b,w}p_t(s)$。

在 $-m\le u_s\le\ln3+C$ 上，$s=-j/\kappa+O(1+\ln b+|u_s|)$。所以 (929) 可用共同尾 $e^{-c(j/m)^2}$。由 (901) 与 (928) 证明中的导数计算，有
$$
 |m p_t(s)-g(j/m)|
 \le C\frac{(1+\ln b+|u_s|)(1+(j/m)^3)e^{-c(j/m)^2}}m+\frac C{m^2}.
$$
$N-2m^2=O(m)$ 不改变此误差。各格的 $F$ 上界带有向负无穷的几何衰减，连同 $1+|u_s|$ 仍可和。$u_s<-m$ 的实际和及主项合计仅付 $O(m^2 e^{-m})$，用 (665) 即可。由 $\sum_{b\in B}(1+\ln b)/b<\infty$，以上全部替换在原权下的总误差 $O((1+K)/m)$，允许对每个 $b,j$ 乘真实的有界分数。最后对每个头部用 (946) 并补上模型高斯尾，得 (945)。

此处没有在不连续端点直接应用 (930)。对普通起点而言，相位系数 $v_j/2$ 随访问时刻变动，无法由常数代替。
