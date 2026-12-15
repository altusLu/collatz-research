# XXIV　T406　负尾的长度校准，去掉实际入口分母仍只损失一格

[总览](README.md) · [原始负尾](negative-ratio.md) · [有限数据](negative-test.md) · [首达时差](clock-delay.md) · [代回原量](clock-energy.md)

取 $Y=2^l,\ N=\lfloor\beta l\rfloor,\ q=N-2\lfloor(N-r_N)/2\rfloor$，其中 $r_N=\lceil\sqrt{N\lfloor\log_2 N\rfloor}\rceil$。取 [式 (1053)](negative-test.md) 的 $t=h_+$，$M=\lfloor t/(\sqrt t+q)\rfloor$，$l$ 充分大。写
$$
 P_l^-=\Pr_Y\{S_N\le-q\},\qquad
 V_l=P_l^-/B(t,q),\qquad B(t,q)=2^{-t}\sum_{a\le(t-q)/2}\binom ta.
$$
则
$$
 \boxed{\begin{aligned}
 P_l^-&=\Pr_Y\{H\le t\}+O(p_t(q)),\\
 c\,U_M/M-C/M&\le 1-V_l\le C(1+U_M)/M,\qquad
 V_l\longrightarrow p .
 \end{aligned}}\tag{1064}
$$
$V_l$ 在有限层可以大于 1。这里的 $O(1/M)$ 是一次格点误差，不含依赖双对数逼近的损失。$V_l$ 只用第 $N$ 步时已经知道的总奇步数，分母是较短的**完整**字表。极限值 $p$ 为正整数中通往 1 的自然密度。

## 1　主分量的包含与漏项

由 (1053)，$\ln Y=d_0t+a_0q+\theta$，其中
$-\ln(121/81)<\theta\le2d_0-\ln(121/81)$。当 $H(x)>N$ 且有限，(399) 用在首次到达段给 $-S_N\le 2(d_0+0.379)/\ln3<1$。满足 $H\le N$ 且通过的点则由 (1052) 有 $H\le t$。

反过来，若 $H(x)=t-j$，$j\ge0$，没有通过，则 $g=H(x)-2A_{H(x)}(x)<q$。由 (1052)，
$$
 \boxed{\displaystyle
 x\le \exp(d_0(t-j)+a_0(q-1))
       \le C Y e^{-d_0j}.}\tag{1065}
$$
删去 $x<Yt^{-D'}$，$D'$ 取足够大。对其余的点按 $Ye^{-k-1}<x\le Ye^{-k}$ 分档。固定 $j,b$ 时 $\tau=t-j-H(b)$，只要用 (1062) 的窄区间上界，其中时差换成 $j+H(b)$。按 $b$ 相加，再按 $k\ge d_0j-O(1)$ 求和得到 $O(e^{-d_0j}p_t(q))$ 加任意指定的负幂误差。大入口和非单位仍先用 T405 的整体估计剔除。对 $j$ 累加，总漏项为 $O(p_t(q))$。若在 (1065) 前直接删去全部小于 $Y/t$ 的点，再对余下所有 $j$ 只用全区间上界，会多出一个对数因子。

## 2　从头控制未到 1 的无限时钟

对 $H=\infty$，(1043) 前后的估计给
$-S_N\le C+\gamma_*(N-\tau)_+/\kappa$，其中 $\gamma_*=\ln(10/9)/d_0<3/4$。这对暂未到任何环的点同样成立。通过的点故有 $\tau\le t'$，其中
$t'=N-\kappa q/\gamma_*+O(1)$，把常数往上取大再取整。选 $q'\equiv t'\bmod2$ 和 $|q'-q/\gamma_*|\le1$。由 (1059)，
$$
 \boxed{\displaystyle
 \frac{\Pr_Y\{S_N\le-q,\ H=\infty\}}{B(t,q)}
 \ll\frac{B(t',q')}{B(t,q)}
 \ll N^{-(\gamma_*^{-2}-1)/(2\ln2)}
       =o(1/M).}\tag{1066}
$$
确实 $q^2/N=\ln N/\ln2+O(1)$，$t,t'=N+O(\sqrt{N\ln N})$，用 (1061) 和 (1041) 后的相邻格估计。指数下界为 $(16/9-1)/(2\ln2)>1/2$。这里不要求无限时钟分量先有极限总密度，也没把一般非主路径当成已经在环上的路径。

合并前两节，(1061) 直接给 (1064) 的双侧界。极限可用 (1046) 和 $B(t,q)/B(N,q)\to1$。后一个比由 (1041) 后的相对高斯换元或 [T408](clock-leading.md) 得到。若只要求双侧界及式 (221) 的等价测试，不需要 (1046)，因为 $U_M/M\to d_0(1-p)$。

上述校准是为了看清有限时刻一次格点的代价。任意把 $t$ 改动有界个同奇偶步，(1064) 的精度不变。这里用 $h_+$ 是因为所有主分量的合格点都能在这个时钟以内找到，有限验证也可直接使用。
