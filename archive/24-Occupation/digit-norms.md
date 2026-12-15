# XXIV　T381　把逆字中接近满熵的位按一次和结算

[总览](README.md) · [条件熵](digit-convolution.md) · [整数逆字](fibres.md) · [精确指数](digit-pressure.md)

取固定 $0<p<1,\ q=1-p,\ 1<r<\infty$。令 $m_{n,a}$ 为 (300) 的逆字重数，读成 $G_a=\mathbb Z/3^a\mathbb Z$ 上的函数，$G_0$ 是单点。置
$$
 f_{n,a}=p^a q^{n-a}m_{n,a},\qquad
 N_r(f)=3^{a(1-1/r)}\|f\|_r\quad(f\text{ 在 }G_a\text{ 上}),\qquad
 D_n(p,r)=\sum_{a=0}^n N_r(f_{n,a}).
$$
$\|f_{n,a}\|_1=\binom na p^a q^{n-a}$。这些权重只给有限字计数，不为实际轨道假设任何延续规律。

对 $f\ge0$ 取位集 $I\subset\{0,\ldots,a-1\}$，按低位在最外层取混合范数。位 $i$ 上的指数 $r_i$ 在 $I$ 内为 1，其余为 $r$。从最高位向最低位依次用 $\ell^{r_i}$ 折叠。记
$$
 N_I(f)=3^{(a-|I|)(1-1/r)}
               \|f\|_{\ell^{r_0}\cdots\ell^{r_{a-1}}}.
$$
特别地，$N_\varnothing=N_r$，全体位取一次和时 $N_I=\|f\|_1$。这一范数满足三角不等式，且对模 $3^a$ 的任意单位仿射变换不变。后者是因为给定低位时，其下一位只发生排列，所有低位相同的元素仍在同一组中。

## 1　概率控制混合范数的损失

取 $\xi$ 支撑在 $f>0$ 上，$\widehat f=f^r/\|f\|_r^r$。有
$$
 \boxed{\begin{aligned}
 \ln N_I(f)\ \ge\ \ln N_r(f)&-\frac1r D(\xi\|\widehat f)\\
 &-(1-1/r)\sum_{i\in I}(\ln3-H_\xi(X_i\mid X_{<i})).
 \end{aligned}}\tag{987}
$$
在每个条件分支用
$\ln\|v\|_s\ge\sum_j P(j)\ln v(j)+H(P)/s$，由相对熵非负。逐层得到未归一化对数范数下界
$\mathbb E_\xi\ln f+\sum_i H_\xi(X_i\mid X_{<i})/r_i$。若各项都用 $r$，此量等于 $\ln\|f\|_r-D(\xi\|\widehat f)/r$。加上归一化即得。由 (984)，若有指数多个不同的平移且卷积损失只有次指数，能把正比例的长位块改成一次和，只付 $o(a)$ 的对数损失。

## 2　按前段奇步数切开

从目标反向读字。对靠近目标的前段 $w$，长 $s$，有 $a$ 个奇步，记前向仿射式为 $(3^a x+C_w)/2^s$。对目标低位 $u\bmod 3^a$ 合法即 $2^s u\equiv C_w\bmod 3^a$。若目标为 $u+3^a v$，过前段后的正整数原像在后段所用模数上等于
$$
 2^s v-B_w,\qquad B_w=(C_w-2^s u)/3^a .
$$
若整段恰分成这样长 $s,t$ 的两段，各有 $a,b$ 个奇步，则其向量在低位 $u$ 上为
$$
 \boxed{\displaystyle
 p^a q^{s-a}\!\sum_{w:\,2^s u\equiv C_w\ (3^a)}
                 f_{t,b}(2^s v-B_w).}\tag{988}
$$
后 $b$ 位的任何一种上述混合范数都对这个仿射变换不变。先在 $v$ 上用三角不等式，再在 $u$ 上取范数，两段各自贡献一个因子。特别地
$$
 \boxed{\displaystyle
 1\le D_{s+t}(p,r)\le D_s(p,r)D_t(p,r),\qquad
 \rho=\lim_n\frac{\ln D_n(p,r)}n
      =\inf_{n\ge1}\frac{\ln D_n(p,r)}n .}\tag{989}
$$
下界来自 $N_r\ge\|\cdot\|_1$，上界先对同一个总奇步数合并各分段数，再求总和。极限由按固定长度分块后令块长增大得到。

## 3　块的时间长度不固定

取 $a\ge1$，设 $I$ 为不交的长 $h$ 位块的并。按是否属于 $I$ 将全部三进制位分为 $k$ 个连续段，$k\le 2a/h+1$。对每个逆字，依次在用完各段指定个数的奇步后立即切开，最后一段包括余下的偶步。各段时间长度 $n_i$ 至少为该段位数，和为 $n$。固定一组长度时，放宽为每段只需有指定的奇步总数，仍是非负上界。

给定 $\epsilon>0$，由 (989) 有 $D_t\le C_\epsilon e^{(\rho+\epsilon)t}$，可令 $C_\epsilon\ge1$。重复 (988) 的范数估计，每个全取一次和的段贡献至多 1，其余段用 $D_{n_i}$。所有取一次和的段的总时间至少 $|I|$。故
$$
 \boxed{\displaystyle
 N_I(f_{n,a})\le \binom{n-1}{k-1} C_\epsilon^{\,k}
                    \exp\big((\rho+\epsilon)(n-|I|)\big).}\tag{990}
$$
对固定 $\epsilon$，取 $h$ 充分大时，前两因子的对数除 $n$ 的上极限可任意小，这由 $\binom Nj\le(eN/j)^j$ 直接得到。若 $I$ 是看过当前低位后才重新选择的位置，便没有同一份分段长度表。这正是 (986) 中须先固定 $Y$ 的原因。
