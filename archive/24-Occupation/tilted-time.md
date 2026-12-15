# XXIV　T276　纯乘子筛与未达尾之间只有一个确定的时钟比例和可和误差

[总览](README.md) · [前向筛](tilted.md) · [反向权重](tilted-weight.md) · [原量的上界](tilted-bound.md) · [主环缺额](deficit-layer.md)

沿用 $\mu=1/128,\ \nu=w_\mu$，取 $Y=128$。记
$$
 d=\tfrac12\log_2(4/3),\qquad \alpha=1-\mu/d,\qquad
 S(u)=\sum_{H(x)>u}\nu(x),\qquad s_j=S(j+1).
$$
这里 $\alpha$ 约为 $0.96235$。定义两个和，其中 $\beta_m$ 完全有限，两个方向各读 $m$ 位，
$$
 B_m^*=\sum_{\substack{Y<b\le2^m\\ b\in J_m}}\Phi(b),\qquad
 \beta_m=\sum_{\substack{Y<b\le2^m\\ b\in J_m}}\Phi_m(b).
$$
暂且保留 $3\mid b$，极限权在这些位置为零。令 $\eta_m=C\exp[-c\ln^2(2+m)]$，不同式子允许调节常数。

## 1　对每个有限筛点，沿实际轨道数严格新低

取 $b\in B_\mu,\ b>Y$，则
$$
 \boxed{\displaystyle
 \Phi(b)=\sum_{x\in B_\mu}\nu(x)
   \#\{t\ge0:T^t x=b,\ M_t(x)<M_i(x)\ (0\le i<t)\}.}\tag{713}
$$
零时刻也算。对 $\Phi_N$ 中的路径在首次 $B_\mu$ 处切开，后段必须满足上式的严格新低条件。反之，接在 $x$ 以前的每一段至 $x$ 的非空后缀，按 (662) 实际下降至少达标，其乘子带倾斜后严格小于 1。与后段相乘，仍严格小于 1。因此右侧若把每次记录的 $\nu(x)$ 换成 $h_{\mu,N-t}(x)$，并只计 $t\le N$，就精确得到 $\Phi_N(b)$。首次 $B_\mu$ 位置唯一，切口互斥。

记 $l(x)=\log_2(2x)$。凡计入 (713) 的时刻，都有
$$
 t\le256l(x),\qquad b\le2x.
$$
在非主分量用 (707) 的首式和 $M_t\le1$ 即得。在主分量因 $b>Y$ 必有 $t<H(x)$，由 (399) 到首次 1 的整段损失小于 $0.379$，故 $M_t\ge 2^{\mu t-1}b/x$。由此用 (663)、(665) 知可按 $C1_{B_\mu}(x)l(x)/x$ 控制取极限，得 (713)。不需要假设整个 $J_m$ 都属于 $B_\mu$。

## 2　为什么出现这个时间比例

对 $h=H(x)<\infty$，从主环的奇偶交替直接得到
$$
 \boxed{\displaystyle M_{h+k}(x)=\frac{w_h(x)}x\,
           2^{d h-(d-\mu)(h+k)}(\sqrt3)^{k\bmod2}
                    \quad(k\ge0),\qquad 1/2<w_h(x)\le1.}\tag{714}
$$
若 $b>Y$ 且 $b\in J_m$，则 $H(b)>\alpha m$。确实，若 $H(b)\le m$，由 $M_m(b)>1$ 和 (714) 有 $2^{d(H(b)-\alpha m)}>b/\sqrt3>1$。若未到 1，结论自动成立。于是 (713) 中每个对该 $b$ 贡献的 $x$ 都满足 $H(x)>\alpha m$。

只先计 $b\le2^{\lfloor5m/6\rfloor}$，保证 $l_{m(b)}\le m$，故 $b\in B_\mu$。删去的尾由 (709)、(710) 为 $O(2^{-c_0m})$。同一个 $x$ 如果贡献了两个时刻 $t<t'$，则 $t'-t>m$。否则 $T^t x\in J_m$ 强迫 $M_{t'}>M_t$，与严格新低相反。因此在 $m\ge512l(x)$ 时每个 $x$ 至多贡献一次。所有 $m<512l(x)$ 的源即使按 $1+256l(x)$ 次计入，总贡献也至多 $C2^{-c_0m}$，由 (663)、(665) 及适当减小 $c_0>0$ 得出。

反向设 $m\ge512l(x)$ 且 $H(x)>\alpha m+512l(x)$。若 $H=\infty$，取 (708) 的最小位置。若 $h=H(x)<\infty$，取 $[0,h]$ 上 $M$ 的最小位置 $t$。同上 $t\le128l(x),\ b=T^t x\le2x$。因为 $h-t>75$，有 $b>Y$，而 $2x\le2^{\lfloor5m/6\rfloor}$。若 $t+m>h$，在 $h\le j\le t+m$ 用 (714) 得
$$
 M_j(x)\ge 2^{d(h-\alpha(t+m))}/(2x)>1 .
$$
最后一步用 $d(512-128)>1$。故即使头 $m$ 步已碰到主环，从 $b$ 出发仍全程通过检验。最小位置以前的每个点都符合 (713) 所需的后缀条件。综上这些 $x$ 全部贡献一次。

## 3　有限时间的两侧控制

记 $\Gamma_m=\sum_{\alpha m<H(x)\le\alpha m+512l(x)}\nu(x)$。则
$$
 \boxed{\begin{aligned}
 S(\alpha m)-\Gamma_m-C2^{-c_0m}
       &\le B_m^*\le S(\alpha m)+C2^{-c_0m},\\
 |\beta_m-B_m^*|&\le \eta_m,\qquad
 \sum_{m\ge1}|\beta_m-S(\alpha m)|<\infty,\\
 S(\alpha m+a)&\le\beta_m+\eta_m+C2^{-c_0 a}\qquad(a\ge0).
 \end{aligned}}\tag{715}
$$
首行由以上两侧计数得出。$\sum_m\Gamma_m\ll\sum_x l(x)\nu(x)<\infty$，因为每个有限的 $H(x)$ 只落入 $O(l(x))$ 个短窗。第二行用 (709)、(710)。末行在反向证明中只损失 $512l(x)>a$ 或 $512l(x)>m$ 的源，两者均用指数尾。特别地 $\beta_m\to z$，且 $z\le\beta_m+\eta_m$。后者还可由 (709)–(711) 直接给出。

这个比较的方向与精度都有用。若只用有限筛内的正权而忽略重复记录，会漏掉同一条轨道在远隔时刻重新出现的可能。若把 $\alpha$ 直接取成 1，则没有计入已经上主环、乘子尚未跌破界线的那一段。
