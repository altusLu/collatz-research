# XXIV　T360　同一时刻的全体末点表与确定的高斯时间核只差常数二范数

[总览](README.md) · [普通区间](shell-pairs.md) · [全轴递推](shell-before.md) · [窄带消项](critical-strip.md) · [精确极限](shell-limit.md)

令 $m$ 为正整数，$X=(4/3)^{m^2}$，$N=2m^2+\lfloor\lambda m\rfloor$，$\lambda$ 为固定实数。改用固定有理分段权
$$
 W(v)=\begin{cases}
 (v-1)/2&1\le v\le3,\\
 (9-v)/6&3<v\le9,\\
 0&\text{其他}.
 \end{cases}
$$
对 $1\le v\le3$ 有 $W(v)+W(3v)=1$，故 $\sum_{i\in\mathbb Z}W(3^i v)=1$ 对任意 $v>0$ 成立，且 $\int W(v)\,dv/v=\ln3$。取
$$
 \boxed{\begin{aligned}
 g_\lambda(u)&=\pi^{-1/2}\exp\big(-(u-\lambda)^2/(4\kappa^2)\big),\\
 A_m(y)&=m\sum_{T^N x=y}\frac{W(x/X)}x,\qquad
 K_m=\sum_{j\ge1}g_\lambda(j/m)U^j\nu,\\
 \|A_m-K_m\|_2&\le C_\lambda .
 \end{aligned}}\tag{928}
$$
全体整数目标都在二范数内。$A_m$ 只用真实迭代，是有限有理表，$\lambda$ 只决定整数时刻。$K_m$ 是在同一组入口后把权分摊到各时刻，完全保留随后发生的轨道合并。注意 $A_m$ 和 $K_m$ 的一次质量一般并不接近。尚未到入口的源能有很大的一次质量。

## 1　保留短逆头部的全轴单格估计

沿用 (877) 的 $k$ 位逆头部 $w$ 和 $\nu_{b,w}$。令 $h_{t,b,w}(s)$ 为 (899) 中再指定该头部的倒数和。固定 $c_0>0$，若 $c_0m^2\le t\le 3m^2,\ k\le m$，则
$$
 \boxed{\displaystyle
 \sum_w|h_{t,b,w}(s)-\nu_{b,w}p_t(s)|
  \ll_{c_0} \frac{(1+k)e^{-cs^2/t}}{b t}+\frac{\eta(t)}b .}\tag{929}
$$
在 (877) 第 1 节的整轴递推中，以 $i=2k$ 层的实际质量作为初始向量，绝对和 $\ll1/b$。其后各层 $i$ 的误差在所有头部与末格上绝对和 $\ll\eta(i)/b$，减小指数常数即可。解递推的每个核为 $p_{t-i}(s-u)$，$|u|\le i$。与 $p_t(s)$ 比较，先删 $i>t/2$ 的误差。若 $|s|>\max(4k,\sqrt t)$，也删 $i>|s|/2$，代价仍 $O(\eta(t)/b)$，不触及初始向量。由 (900) 证明中的双格差及二项尾，对每个保留项有
$$
 |p_{t-i}(s-u)-p_t(s)|\ll i t^{-1}e^{-cs^2/t}.
$$
确实此时沿格段移动不超过 $i$ 次，远离中心时高度始终至少 $|s|/2$。在 $|s|\le\max(4k,\sqrt t)$ 时指数因子有固定正下界。对初始向量付 $O(k/(bt))$ 乘高斯尾，对后续项用 $\sum i\eta(i)<\infty$。极限质量余项也可删。得 (929)。

## 2　固定时间，消去奇数步数格之间的相位

设 $1\le j\le N,\ t=N-j$，固定 $b\le e^m$。令
$$
 a_{m,j}(b)=m\sum_{\tau(x)=t,\ \psi_\mu(x)=b}\frac{W(x/X)}x .
$$
有贡献必有 $t\ge c_0m^2$，可取 $c_0=1/4$，因为 $x\le 2^t b$。对每个 $s\equiv t\bmod2$ 置
$$
 u_s=d_0(t-2m^2)-\tfrac{\ln3}2\,s+\ln b,\qquad
 \delta_i=\ln(b/(b-R_i)),
$$
$R_i$ 为逆读前 $i$ 位给出的实偏移。于是 $\ln(x/X)=u_s-\delta_t$。由 (662)、(667)，$\delta_0=0$，$0\le\delta_i-\delta_{i-1}\ll2^{-i/128}/b$。只移动这段逆头部，令 $W_i=W(e^{u_s-\delta_i})$。所有有贡献的 $s$ 都在 $0\le u_s\le\ln9+C$ 内，至多常数个。对每一条实际路径有
$$
 W_t=W_0+\sum_{i=1}^m(W_i-W_{i-1})+O(2^{-m/128}/b),\qquad
 |W_i-W_{i-1}|\ll2^{-i/128}/b .
$$

分别用 (929) 的 $k=0$ 及 $k=i$，真实的末格质量换成 $\nu_{b,w}p_t(s)$。写 $v=j/m$。因 $s=(\lambda m-j)/\kappa+O(1+\ln b)$，$b\le e^m$，乘 $m$ 后此替换对每个 $b,j$ 的总误差为
$$
 O_\lambda\left(\frac{e^{-cv^2}}{bm}+\frac{\eta(m)}b\right).
$$
已用 $\sum(1+i)2^{-i/128}<\infty$。由 (901)，在这些格上还有
$$
 \left|m p_t(s)-g_\lambda(v)\right|
  \ll_\lambda \frac{(1+\ln b)(1+v^3)e^{-c v^2}}{m}+\frac1{m^2}.
$$
把 $s/m$ 换成 $(\lambda-v)/\kappa$ 时偏差至多 $C(1+\ln b)/m$，把 $t/m^2$ 换为 2 时偏差至多 $C_\lambda(1+v)/m$。对两个变量各取一次导数，因 $t/m^2\ge c_0$ 且高度移动量有界，得到该式。$O(m^{-2})$ 是绝对余项，允许在 $O(m^2)$ 个时刻求和。

现在才对 $s\equiv t\bmod2$ 求和。$s$ 变 2 使 $e^{u_s}$ 除以 3，故 $W_0$ 的总系数为 1，对每个固定头部 $W_i-W_{i-1}$ 的总系数为 0。无实际质量也无极限质量的头部略去。头部只要有质量，其 $\delta_i$ 就由 $b$ 与头部决定。这一步没有改变整数轨道中的偏移。

## 3　一次误差与二次误差分开

前一节给
$$
 \boxed{\displaystyle
 \sum_{j\ge1}\sum_b |a_{m,j}(b)-g_\lambda(j/m)\nu(b)|\ll_\lambda1,}\tag{930}
$$
其中 $j>N$ 令 $a_{m,j}=0$。确实 $\sum_{b\in B}(1+\ln b)/b<\infty$，$b>e^m$ 的全部实际贡献由 (665)、(663) 给 $O(m^3 e^{-c m})$，模型尾也可删。$t<c_0m^2$ 及 $j>N$ 的模型项只剩高斯远尾。按各自 $j$ 前推 (930)，一次误差不增加。再由 (923) 处理 $\tau\ge N$，乘 $m$ 后其二范数 $O(1)$。合并证明 (928)。

这里只利用固定逆头部的实际三进制消项及常数个相邻格，未使用连分数间距、低区验证或关于首达主环的猜想。
