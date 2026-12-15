# XXI　T82–T83　只用第三档的上界和充分判据

[本轮摘要](README.md) · [原第三档](../20-Flux/pairs.md) · [原算术和](../20-Flux/budget.md) · [两尺度下界](coupling.md)

在尺度 $i$ 取 $N=i-1$，$x$ 均匀于 $[1,2^N]$，$x'$ 在同一个模 $2^{k_i}$ 类独立均匀重抽，$k_i=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。只讨论 $k_i\le N$。$H$ 是首次到 1 的快捷步数，$C=\{H<\infty\}$。写
$$
 b_i=\lfloor\beta i\rfloor,\qquad
 w_i=\left\lfloor5\lceil b_i^{3/5}\rceil/2\right\rfloor,\qquad
 Q_i(x)=q_{b_i,w_i}({\rm odd}(x)),\qquad
 J_3(i)=\tfrac12\mathbb E|Q_i(x)-Q_i(x')|.
$$
本页 $Q_i$ 总指第三档，$q_{K,w}$ 是 [式 (158)](../20-Flux/budget.md) 的权重，两处宽度都用 $w$，奇目标上限 $K^3$。联合混合条件 Q 另用正体文字标明。

## T82　直接用算术和控制权重差，无外部输入

取 $K,w=\lceil K^{3/5}\rceil,M=\lfloor gK\rfloor$ 及 $\mathcal B_K$ 如 (157)。记 $s(r)=\lfloor0.89r\rfloor$，$\mathcal I_K=[\lceil M/2\rceil,M]\cap\mathbb Z$。则有
$$
 \boxed{\displaystyle
 \frac1{|\mathcal I_K|}\sum_{r\in\mathcal I_K}
 \{J_3(r)+J_3(s(r))\}
 \ \ll\ \left(1-\frac{\mathcal B_K}{d_0K}\right)_+ + K^{-2/5}.}
 \tag{179}
$$
相同上界适用于这段中两尺度和的最小值。平均控制没有宣称每个 $r$ 的界。在 $r\ge3M/5$ 的子段内，下述权重包含甚至逐项无损。

**证明。** 令 $v={\rm odd}(x)$。所有涉及的尺度满足 $M/3\le i\le M$，所以 $w_i\ge w$，$b_i\asymp K$。若 $b_i\ge K$，则 $Q_i(x)\ge q_{K,w}(v)$，因为每个保留条件都只放宽。若 $b_i<K$，对 $q_{K,w}(v)$ 计入的任何一项，由 (159) 前的对数等式有
$$
 gj=\log_2 v-(E_j-2j)-\log_2 z_j+L_j\le i+w+O(\ln K).
$$
而 $g b_i=2i+O(1)$，所以充分大 $K$ 下仍有 $j\le b_i$。只可能漏掉 $z_j>b_i^3$ 的非根项，每笔至多 $1/(3b_i^3)$。这给出
$$
 Q_i(x)\ge q_{K,w}(v)-O(K^{-2}),\qquad
 J_3(i)\le\mathbb E_i[1-Q_i(x)] .
 \tag{180}
$$
后一条用 $|a-b|\le(1-a)+(1-b)$ 及相同边缘。按 [式 (160)](../20-Flux/budget.md) 的 $\mathcal R_K$ 求和。对固定 $v$，
$\sum_{a\ge0}\sum_{N:2^N\ge2^av}2^{-N}\le4/v$。每个 $i$ 在大端出现至多一次、小端至多两次，且 $v\le 2^M$。故 (179) 的分子至多 $12\mathcal R_K+O(1/K)$，得证。没有将“有一笔可用”误作“全部权重已收回”。

### 单尺度的永久分量与有限迟到

记
$$
 p_{i,c}=\Pr(x\in C\mid x\bmod2^{k_i}=c),\quad
 p_i=\langle p_{i,c}\rangle,\quad V_i=\langle(p_{i,c}-p_i)^2\rangle,\quad
 \delta_i=\Pr(b_i+w_i/4<H(x)<\infty).
$$
对任意 $k_i\le N$ 都有无外部输入的估计
$$
 \boxed{\displaystyle
 \big|J_3(i)-\{p_i(1-p_i)-V_i\}\big|\le
 \mathbb E_i|Q_i(x)-1_C(x)|\le\delta_i+O(i^{-2}).}\tag{181}
$$

**证明。** 取 [式 (83)](../18-Front/height.md) 的好集，门槛为至少 $b_i^3$ 的一个多项式大小的 2 幂，再剔除 $x<2^NN^{-4}$ 和 $\nu_2(x)>4\log_2N$。总例外 $O(N^{-3})$。写 $x=2^a v$。若 $H(x)\le b_i+w_i/4$，则到 1 前及当次，任一 $z_j\le b_i^3$ 满足
$$
 b_i-O(\sqrt{i\ln i})\le a+E_j\le b_i+w_i/4,\qquad
 0\le H(z_j)\le w_i/4+O(\sqrt{i\ln i}).
$$
前一个下界用首次到更大门槛的时间。$\log_2 v=i-O(\ln i)$，故由
$$
 E_j-2j=-\frac g\lambda(E_j-\beta\log_2v)
              -\frac2\lambda\log_2z_j+\frac2\lambda L_j
$$
得到 $|E_j-2j|\le w_i$，并有 $j\le (b_i+O(w_i))/2\le b_i$。这里 $L_j=-\log_2 f_j=O(\ln i)$，到 1 前无重复。全部小目标均被计入。其他项单条轨道总损失 $O(i/b_i^3)$。对 $H=\infty$，$Q_i$ 严格为零。于是得到 (181) 的第二个界。三角不等式和同边缘给第一个，因
$\mathbb E|1_C(x)-1_C(x')|/2=\langle p_{i,c}(1-p_{i,c})\rangle=p_i(1-p_i)-V_i$。

在 Q 下，由 [式 (174)](renewal.md) 取 $u=N,D=i,a=1/4,w=w_i$，得到
$$
 \delta_i\ll_A L^{-A}+\rho_L(w_i/8)+e^{-c i^{1/5}},\qquad
 \boxed{J_3(i)=p(1-p)-V_i+o(1)\le p(1-p)+o(1).}\tag{182}
$$
这里 $p=\lim_K\mathcal B_K/(d_0 K)$ 由 [式 (178)](constant.md) 给出。若改用 [B 式 (2) 的有限迟到结论](../18-Front/pairs.md)，也有 $\delta_i=o(1)$，可保留 (181) 的 $p_i$，不必先用 Q 求密度。误差在类平均下消失，不推出每一类都接近标签。

## T83　原 S、J 下反例已迫使第三档单独分开

此处的 J 指[逆字计数条件](../12-Diagnostics/inputs.md)。不需 Q 或 B。采用 [XVI 的正号耦合](../16-Mixing/coupling.md)，大端 $r$ 取 $X,X'$，小端 $s=s(r)$ 取 $Y,Y'$。若有反例，按 [T58](../18-Front/pairs.md) 的固定目标构造，伴点事件
$$
 H(X')=\infty,\qquad H(Y')\le b_s+O(\sqrt r)
$$
有固定正概率 $\eta_0$。先用伴点联合律，再减去耦合失败与高度坏集，绝不在成功后重新声明独立。固定失败容许量 $\eta<\eta_0/2$。由 (181) 的快点证明，$Q_s(Y')\ge1-o(1)$，$Q_r(X')=0$。

取 [不重复段的统一乘积下界](../13-Branching/sign.md) $0<c_*\le1$。若 $Q_s(Y)\le1-c_*/2$，小端差至少 $c_*/3$。否则小端首次到 1 的那一笔必已计入。事实上只要有正权重就最终到 1，漏掉根项会损失至少 $c_*$。根项 $z_j=1$ 的总时钟恒等式遂给
$$
 H(Y)\le b_s+(\lambda/g)w_s+O(\ln s).
$$
匹配成功时 $T^{j_0+l}X=T^lY$，$b_r-j_0=b_s+O_\eta(\sqrt r)$，$l=\lfloor(r-1)/10\rfloor$。好集上两者都未提前到 1。于是
$H(X)\le b_r+(\lambda/g)w_s+O_\eta(\sqrt r+\ln r)$。
反代根项恒等式，连同 (83) 的下界，给大端首次到 1 时 $|E-2j|\le w_s+o(w_r)<w_r$，因为 $w_s/w_r\to0.89^{3/5}<1$。且 $j\le b_r$。所以 $Q_r(X)\ge c_*$，大端差至少 $c_*$。

标准大端配对与受固定倍数支配的小端配对因此满足
$$
 \text{有反例}\quad\Longrightarrow\quad
 \liminf_{r\to\infty}\{J_3(r)+J_3(s(r))\}>0 .\tag{183}
$$
这条充分性沿用 T58 的原条件，只要求第三档。没有用一个门槛取代 [式 (165)](../20-Flux/pairs.md) 对所有有限尺度联合事件的三档上界。
