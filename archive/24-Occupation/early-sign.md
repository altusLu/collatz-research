# XXIV　T415　在临界和提前时刻只取一次有符号总和

[总览](README.md) · [普通起点总和](ordinary-sign.md) · [入口前的首项](stopped-constant.md) · [提前时间分布](negative-clock.md) · [缺额上界](clock-energy.md)

取 $\mu=1/128$，(1085) 第二行的 $Y$ 取整数，$B=B(t,q)$，$M=\lfloor t/(\sqrt t+q)\rfloor$。以下用
$J=Y^{-1}\sum_{x\le Y}(2A_t(x)-t)$。每条整数恰走 $t$ 步，只关心全体奇步的总次数。无需逐个奇步数过阈值，无需再开一条较大时钟。则
$$
 \boxed{\begin{aligned}
 c U_M-C&\le J/B\le C(1+U_M),\\
 D&=\frac{(J)_+}{M B},\qquad s_M\le U_M/M\ll D+1/M,\\
 \frac{\mathcal E_t(2^t)}t\le\frac{\mathcal E_t}t
   &\ll D^2+tD^{21/10}+t^{-1/20}(1+q/\sqrt t)^{21/10}.
 \end{aligned}}\tag{1091}
$$
若只用 (1082)，除以稀有事件的比例 $B$ 会毁掉第一行中的常数。需要 (1085) 中的按比例缩小。实际的 $J$ 包括所有没到入口的整数。这里只取**整体和**的正部。

## 1　给每个剩余时长计一次

令 $N=t+\lceil\kappa q\rceil,\ \lambda=(N-t)/(\kappa\sqrt N)$。用 (1040) 的 $\varphi,\Psi,\epsilon_N$，定义
$$
 w_j=\Psi\left(\lambda+\frac j{\kappa\sqrt N}\right),\qquad W=\sum_{j\ge1}w_j .
$$
由 (1040)，在第 $j$ 项只保留 $H(b)\ge j$ 的入口，要求 $N-\tau\ge N-t+j\ge1$，其余门槛取无穷。于是
$$
 \boxed{\begin{aligned}
 L_t(Y)&=(1+O(\epsilon_N))\sum_{j\ge1}w_j\frac{\nu\{H\ge j\}}{d_0}
                                                   +O_A(t^{-A}),\\
 w_1&\asymp w_M\asymp B,\qquad W\asymp M B,\\
 W&=\kappa\sqrt N\,\big(\varphi(\lambda)-\lambda\Psi(\lambda)\big)+O(B).
 \end{aligned}}\tag{1092}
$$
先把 (1040) 的绝对精度增大两次幂，求 $1\le j\le t$ 的和。模型中再往后的总和指数小。用阶乘展开及 (1061)，$B\asymp e^{-q^2/(2t)}/(1+q/\sqrt t)$。而 $\lambda=q/\sqrt t+O((1+\ln t)/\sqrt t)$。由高斯积分
$\Psi(v)\asymp e^{-v^2/2}/(1+v)$ 对 $v\ge0$ 成立，在 $v$ 后加 $O(1/(1+v))$ 仍同阶，故 $w_j\asymp B$ 至第 $M$ 项。再往后有 $w_j\ll B e^{-c j/M}$，可分别按 $q\le\sqrt t$ 和 $q>\sqrt t$ 验证。末行用单调积分及分部积分。

因 $\nu\{H\ge j\}$ 不增，其前 $M$ 项和介于 $U_M$ 与 $U_M+2d_0$ 之间。用长为 $M$ 的连续分段，得 $c B U_M-O_A(t^{-A})\le L_t(Y)\ll B(1+U_M)$。在 (1089) 里面，还须将 $\ln(2b)$ 的误差乘上 $1_{\{\tau<t\}}$。它的期望是 $O(B)$，因为对 $b\le t^D$ 可按 (1040) 对各个水平集 $\ln(2b)>s$ 取门槛 $N-t+1$，积分到 $D\ln t+\ln2$，使用 $\sum_b\nu(b)\ln(2b)<\infty$。更高部分直接用 (771) 和 (663)，先取大 $D$ 即可。联合 (1085) 得第一行。由 (681)–(683) 先用
$\sum_{j\le t}s_j^2\le d_0U_M+t(U_M/M)^2,\ z\le U_M/M$，再代入即得末行。这里 $(1+M D)/t\ll t^{-1}+D^2$。

## 2　平方根归一化的两个端点

对每个固定 $j$，$w_j/W\to0$，而 $\nu\{H\ge j\}/d_0\to1-p$。因此 $L_t(Y)/W\to1-p$。同一估计给
$$
 \boxed{\begin{aligned}
 \xi(1-p)&\le\liminf_t J/W\le\limsup_t J/W\le1-p,\\
 [\text{式 (221) 消失}]&\iff\liminf_t J/W\le0 .
 \end{aligned}}\tag{1093}
$$
取 $q=t\bmod2,\ Y=\lfloor(4/3)^{t/2}\rfloor$，即 $W\sim\kappa\sqrt{t/(2\pi)}$。因此只需证明临界时刻的总和上界在某列为 $o(Y\sqrt t)$，或相应归一化下极限不大于零。此处也可换成 $Y=2^l,\ t=\lfloor\beta l\rfloor$。

**改用模 4 分数。** 从 $\sigma$ 换成 (763) 的 $s$，平均总分改变
$\mathbb E_Y(\sigma(T^t x)-\sigma(x))/2$。中心时刻用逐点界即可。$B\to0$ 时还可保留 (1091) 全部精度。确实
$$
 \mathbb E_Y\sigma(T^t x)=\mathbb E_Y(S_{(t+1)\wedge\tau}-S_{t\wedge\tau})
       +\mathbb E_Y[1_{\{\tau\le t\}}\sigma(T^t x)] .
$$
前一项由 (1085) 在 $(t,q)$ 和 $(t+1,q+1)$ 两次使用后为 $o(B)$，后一次的 $\theta$ 只变动常数，且 $B(t+1,q+1)=B(t,q)-p_t(q)/2$。后一项按 (1059) 为 $O(B)$，初始符号均值是 $O(1/Y)$。所以总误差为 $O(B)$，无需逐个上界为 1。

(1093) 的等价性用 T110。要直接从 (1091) 的有限上界消去重复项，沿一列 $D=o(t^{-10/21})$ 足够。已有 (1016) 对线性偏差的控制没有提供这里的平方根小量。
