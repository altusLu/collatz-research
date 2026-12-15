# XXIV　T557　完整有符号和的极限，每个额外环的损失至少与环长成正比

[总览](README.md) · [符号和与上界](nearest-bound.md) · [实修正分布](offset-law.md) · [每圈正权](ring-floor.md) · [有限分量](middle-limits.md)

设 $O$ 为额外最小周期，长 $\ell$，奇输入数 $a$，一圈修正 $\delta=\ell\ln2-a\ln3$，整个分量记为 $C(O)$。$u=\ln(3/2),\ h=\ln(5/2),\ w=h-u=\ln(5/3)$。沿用 (1496) 的 $b_j,L_j$，入口用 $\nu=w_{1/128}$。存在如下非负实数，
$$
 \boxed{\begin{aligned}
 B_O&=\sum_{b\in B\cap C(O)}\int
 \sum_{j\ge0}(-1)^{b_j+1}1_{\{u\le L_j-r<h\}}\ d\Lambda_b(r),\\
 0.071\,\nu(C(O))\,\ell/\delta
 &\le B_O\le0.567\,\nu(C(O))\,\ell/\delta,\qquad B_O\gg\ell .
 \end{aligned}}\tag{1505}
$$
因此有扩展实数极限
$$
 \boxed{\displaystyle
 \lim_{k\to\infty}J_k=d_0p-\sum_O B_O,\qquad
 \lim_k J_k=-\infty\quad\Longleftrightarrow\quad
                   \text{存在无限多个额外环}.}\tag{1506}
$$
无额外环时，若有逃逸，仍只能达到 $d_0p<d_0$。有有限多个额外环时，每个环都在这个值上继续扣分。下界中的绝对隐常数没有给出数值，不能据此把环长换成某个未经计算的十进制损失。

## 1　先数一个分量的每个相位

对每个 $b$ 及 $0\le r<10^{-6}$，到环前 $L_j-r$ 太大，环上每一点的首次出现也从门槛以上开始。随后每隔 $\ell$ 步减 $\delta$。因此每个相位在宽 $w$ 的区间内出现 $w/\delta$ 次，误差绝对值至多 1。由 (1480)，$a/\ell>5/8$。先合并一个周期各相位的符号，得到
$$
 \boxed{\displaystyle
 \left|\sum_{j\ge0}(-1)^{b_j+1}1_{\{u\le L_j-r<h\}}
            -(2a-\ell)w/\delta\right|\le\ell .}\tag{1507}
$$
$w/4-\delta>0.071$，$w+\delta<0.567$，用 $\Lambda_b$ 的支撑和总质量给 (1505) 的两侧。再由 (613) 对整圈相加，除以时钟令其趋于无穷，得 $\nu(C(O))\gg\delta$，故最后一个下界与所选环无关。

## 2　固定环时可恢复硬端点的极限

把 $O_k-E_k$ 限制于 $C(O)$。对每个给定 $b,j$ 用 (1462)，区间是 $\{r:u\le L_j-r<h\}$，格高为 $-s_j(b)$，时间为 $2k-j$。除以 $p_{2k}(0)$ 后极限正好是上述区间的 $\Lambda_b$ 质量。对固定 $O$，每个 $b$ 可参与的位置数至多 $\ell(1+(w+10^{-6})/\delta)$，与入环时刻无关。还须对所有入口取同一支配量。若 $\ln b\le d_0 k$ 且实际有贡献，$x\le2^{2k-j} b$ 与 $x\ge3X/2$ 给 $2k-j\gg k$，由 (899) 每个位置的归一化质量至多 $C/b$。若 $\ln b>d_0 k$，由 (665) 至多 $C\sqrt{\ln(2b)}/b$。两者由 (663) 可求和。故该环的差趋于 $B_O$。

## 3　无限多个环的交换顺序

有限多个环时直接相加即可。无限多个时先固定任意有限子族，取它的补集。式 (1499) 对补集的证明不变，因 (1498) 的配对始终在同一入口内，全部尾的绝对上界也不增。补集对 $O_k-E_k$ 的贡献至少为 $-C_Ak^{-A}$。故整行 $J_k$ 的上极限至多为 $d_0p$ 减去已选各环的 $B_O$。由 (1505) 有限部分和无界，便得 (1506)。这里没有假设所有相位的到达时间一致，也没有把依赖于 $\ell/\delta$ 的逐环支配常数直接加到无穷。

## 自检　极限放大为何伴随很晚的首次可见

设有额外环 $O$，沿用 $\ell,a,\delta$，记 $z_O=\nu(C(O))=d_0q_{C(O)}$，$D=0.055703$。这里比较两种检验在同一条环上的**首次出现时间**。$N_O$ 是 [式 (1379)](intercept.md) 的名单中首次有末点在 $O$ 的层数。对 $y\in O$，$k_y$ 是 [式 (1493)](nearest-row.md) 中首次有一项末点为 $y$ 的行号。$k_O=\min_{y\in O} k_y$。这里只判断至少有一项，不能把它当成整行已经有可测的净差。

### 逐环夹住第一次出现

写 $L_y=\ln(2y/5)$。由 (1475)，$y>2^{53}$。不需要任何逆权收敛速度，有
$$
 \boxed{\begin{aligned}
 \frac{\ell}{\delta}(\ln2-D)&<N_O
          \le\left\lfloor\frac{\ell\ln2}{\delta}\right\rfloor+1,\\
 a\left(\left\lfloor\frac{L_y-D}{\delta}\right\rfloor+1\right)
   &\le k_y\le a\left(\left\lfloor\frac{L_y}{\delta}\right\rfloor+1\right).
 \end{aligned}}
$$
第二行把 $y$ 取为 $\min O$ 时也夹住 $k_O$，因为下端随 $y$ 不减。两个端点的比小于
$(L_y+D)/(L_y-D)<1.00312$，用的是 $\delta<D$ 及 $L_y>\ln(2^{54}/5)$。这给出了上下界的相对宽度。没有假定最小环点一定最先被看见。

**两个下界。** 从源出发，把到末点 $y$ 的路径在首次命中它时切开。首段输入互异，全部在已验证高度以上，由 [(1490)](history-gap.md) 其修正小于 $D$。以后走 $m$ 个整圈，总修正小于 $D+m\delta$。对 (1379) 必超过 $\ln2$，且总步数至少 $m\ell$。对 (1493) 则
$$
 \Delta_{2k}(x)=\ln(y(4/3)^k/x)>L_y,\qquad k\ge ma .
$$
最后一项使用的是**奇步数**，只用 $2k\ge m\ell$ 会损失常数。

**两个上界。** 在环上各点开始各走 $N$ 步，修正的平均为 $N\delta/\ell$。取第一行右端时平均严格大于 $\ln2$，故至少一个起点进入名单。对第二行，取
$$
 m=\lfloor L_y/\delta\rfloor+1,\qquad
 k=ma,\qquad t=m(2a-\ell)>0,\qquad x=2^t y .
$$
先走 $t$ 个偶步到 $y$，再绕 $m$ 圈。总步数 $2k$，奇步数 $k$，且
$$
 x/(4/3)^k=y e^{-m\delta}\in [(5/2)e^{-\delta},5/2)\subset[3/2,5/2).
$$
所以该项实际出现，正好符合 (1493) 的开闭端点。在最小环点处，该点必为奇数，给出负号的一项。没有任何奇偶位重抽。

### 以同一个量度量损失及等待

若已证对该分量任意 $n$ 步有 $\sum_{i<n,\ x_i\ {\rm 奇}}R/x_i\le cn+(1-c)L$ 且所有输入大于 $R$，重复走整圈再除以圈数，得
$$
 \frac{\delta}{\ell}\le\frac{c}{3R},\qquad
 \frac a\ell=\frac{\ln2-\delta/\ell}{\ln3}>0.6309297\quad(R\ge2^{53},\ c\le1/4).
$$
由 (1507)，
$$
 \boxed{\begin{aligned}
 \frac{B_O}{z_O}
 &\ge\left[(2a/\ell-1)\ln(5/3)-D\right]\frac{\ell}{\delta}
      >0.078\,\frac{\ell}{\delta},\\
 N_O&>\frac{3R\ln2-(1-c)L}{c},\\
 k_O&>0.6309297\left(\ln(2R/5)-D\right)\frac{3R}{c},\\
 \frac{2k_O}{N_O}
 &>\frac{2(0.6309297)(\ln(2R/5)-D)}{\ln2+c/(3R)}>65 .
 \end{aligned}}
$$
$N_O$ 的下界用 (1379) 对整段的严格不等式。比值的分母用逐环**上界**。$2k_O$ 与 $N_O$ 才是同一快捷步单位。

| 使用的覆盖与费用 | $N_O$ 大于 | $k_O$ 大于 | $B_O/z_O$ 大于 |
|---|---:|---:|---:|
| [T547](dual-clock.md) 与 [53 位普通费用](quarter.md)，$R=2^{53},\ c=1/4,\ L=213$ | $7.49\cdot10^{16}$ | $2.438\cdot10^{18}$ | $8.43\cdot10^{15}$ |

这些数由 [price.py](checks/price.py) 用有理区间向外核对。另用 $3x+13$ 的一个 8 环逐相位验证偶步构造，例取 $y=211,\ m=86,\ k=430,\ x=2^{172}y$。这是对构造的整数测试，正号的首达上界没有移植到别的系统。

### 不知道环长时，两种有限检验可以怎样互查

令 $v=\min O$。一圈有 $a$ 个奇输入，故 $\delta\le a/(3v)$。又 $\ln2/\ln3<\ln2-D$，从 $N_O$ 的逐环下界得
$$
 3v\le a/\delta< N_O .
$$
因此在上面构造的 $k=a(\lfloor L_v/\delta\rfloor+1)$ 行，
$$
 k_v\le k<N_O\left(\ln(2N_O/15)+D\right)<N_O\ln(N_O/7).
$$
最后用 $D<\ln(15/14)$。这给一个**不含未知环参数的有限比较**。对整数 $N\ge8$，
$$
 \begin{aligned}
 \mathcal A_N\ne\varnothing
  &\ \Longrightarrow\ O_k>0\ \text{对某个 }2\le k<N\ln(N/7),\\
 E_k+O_k>0
  &\ \Longrightarrow\ \mathcal A_{\lfloor 2k/65\rfloor}\ne\varnothing .
 \end{aligned}
$$
第一行用 $v$ 为奇数，第二行用名单一旦入表便不退出。两条蕴含对**同一条环**都有效。$O_k$ 是 (1493) 中奇末点的非负项之和，与环名 $O$ 有别。只给 $J_k$ 的数值不能由此检出某一环。

两个方向本身只需 (1475)、(1490) 及逐步 $c=1,L=0$ 的平凡费用。确实此时 $1/(3R)$ 也足以保证 $a/\ell>0.6309297$ 及比值大于 65。上表对时间和损失的更大绝对下界才需要额外扫描。

**如何判读。** 在上表给出的行号以内，$J_k=C_k^{(1)}$ 无条件成立。即使存在额外环，这段计算也只能看到主环的首达项。极限中，$B_O$ 却把同一环在 [(1522)](discount-pairs.md) 中的响应 $z_O$ 放大许多倍。放大与延迟同由 $\ell/\delta$ 决定。这个倍数的明示下界不需要把 (613) 的常数数值化，仍没有给 $z_O$ 与环位置无关的数值下界。只想排查环时，(1379) 更早出现且名单单调。研究 (1506) 时应估完整和的下界，有限层的安静不能作为无环的证据。
