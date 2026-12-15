# XXIV　T497　只用三进制权时漏掉整个非主周期，须把重复段逐层加回

[总览](README.md) · [沿源扣除](power-survival.md) · [同时控制互异路径](all-paths.md) · [对原量的上界](power-energy.md) · [符号对照](power-control.md)

保持 $s>1$。若直接求 (1322) 中的三进制权，不排除重复，得到
$$
 \boxed{\begin{aligned}
 U_s(n)&=\sum_{y\ge3}B_{s,n}(y)y^{-s}
        =\sum_{H(x)>n+1}x^{-s}e^{-s\Delta_n(x)},\\
 V_s(n)&=U_s(n)+C_s(n),\\
 C_s(n)&=\sum_{\substack{y\ge3,\ y\ {\rm 奇}\\\ell(y)<n}}
        g_s(y)y^{-s}a(y)^s\!
                 \sum_{0\le j<n-\ell(y)} B_{s,j}(y).
 \end{aligned}}\tag{1325}
$$
这里 $U$ 毫无首次到达限制，$\Delta_n$ 收取所有奇输入，包括重复。它每层的减少量等于 (1323) 中把 $I$ 换为 $B$ 的量。两种扣除之差非负，代入 (1322) 就是 $C_s(n)$。$C_s$ 单调不减，$U_s,V_s$ 均单调不增。有限 $n$ 时，周期项只有有限多个目标。一条长度 $\ell$、含 $r$ 个奇输入的字，若仿射式为 $(3^r x+c)/2^\ell$，则只能产生 $x=c/(2^\ell-3^r)$ 这一个周期目标。必须检查正整数性和最小周期，不能把同一周期的多次绕行再列一次。

## 1　分别看清两项的极限

令 $E$ 为全程无重复且不通往 1 的源，$P$ 为最终进入非主周期的源。在 $E$ 上用 $\delta_\infty=\Delta_\infty$，在 $P$ 上用 $\delta_\infty$ 只计进入周期以前和第一整圈。则
$$
 \boxed{\begin{aligned}
 U_s(\infty)&=\sum_{x\in E} x^{-s} e^{-s\Delta_\infty(x)},\\
 C_s(\infty)&=\sum_{x\in P} x^{-s}e^{-s\delta_\infty(x)},\\
 V_s(\infty)&=U_s(\infty)+C_s(\infty).
 \end{aligned}}\tag{1326}
$$
事实上，正号每圈必有奇步且会损失正量，故重复无限多圈给 $\Delta_\infty=\infty$。其余源用 (1323) 逐项比较，再以 $x^{-s}$ 支配即可。不排除周期时，仅证 $\liminf U_s(n)=0$ 不够。周期源留下的权重包括所有通往该圈的源，而非只看环上点。

## 2　计算扣除和时，目标尾可以对所有时间一致

写 $g_*=0.062605$，对 $Y\ge4$ 有
$$
 \boxed{\begin{aligned}
 \sum_{\substack{y>Y\\ y\ {\rm 奇}}}
       g_s(y)y^{-s}I_{s,j}(y)
 &\le \frac{s}{3Y^{s+1}}\!\left(\frac{1+3^s}{2^s}\right)^j
       +\frac1{3Y^s}\!\left(\frac{1+3^{s-1}}{2^s}\right)^j,\\
 \sum_{j\ge0}\sum_{\substack{y>Y\\y\ {\rm 奇}}}
       g_s(y)y^{-s}I_{s,j}(y)&\ll_s Y^{-g_*}.
 \end{aligned}}\tag{1327}
$$
首行用 $I\le B$，$g_s(y)\le s/(3y)$。每个长 $j$ 的字对模 $3^a$ 的一类有贡献，该类上的 $\sum_{y>Y}y^{-s-1}$ 至多 $Y^{-s-1}+Y^{-s}/(s3^a)$。对 $\binom ja$ 个字按 (300) 求和。右端的第一项不允许直接对所有 $j$ 求和。

第二行先改为逐源扣除。每个源实际被扣到的 $y>Y$ 全在一条互异的前缀中，进入低处再离开也无需另起一条。故该源的总扣除不超过
$x^{-s}(s/3)\sum_{y>Y,\ {\rm 首访}}1/y\ll_s x^{-s}Y^{-g_*}$，这里用 (1283) 的有限段版本再取上确界。对源求和得证。该幂次误差控制所有时间之和，前提是先扣掉非首次到达；不能用它来忽略未知的周期回补。

(1327) 控制的是**扣除地点**很高的部分。即使目标固定为 4，仍可能有很大的源很晚才首次到达。第二行没有给出这笔扣除随时间的尾速率，也不决定总扣除量。
