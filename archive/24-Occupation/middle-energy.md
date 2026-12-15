# XXIV　T521　一个奇步数的一列重数，连同本行过半截距，控制整条式 (221)

[总览](README.md) · [固定奇步数](middle-column.md) · [入口以前](shell-before.md) · [单层全部字](intercept-energy.md) · [只看窄区间](middle-strip.md)

沿用 $N=2m^2,\ X=(4/3)^{m^2}$。$D_m^+(y)$ 完全由整数 $m_{N,m^2}(y)$ 决定。这里将 $m$ 取到无穷以后才求和。

## 1　统一支配的两个来源

存在 $M'\in\ell^2$，使
$$
 \boxed{\begin{aligned}
 D_m^+(y)&\ll M'(y)+\sum_{b\in B'}\frac{\sqrt{\ln(2b)}}b
                    \sum_{j\ge1:\, T^j b=y}e^{-\Delta_j(b)}
                        \qquad(y\ge3),\\
 \sum_{y\ge3}\frac{\sup_m D_m^+(y)}y&<\infty .
 \end{aligned}}\tag{1397}
$$
第一项取 (922) 的 $M$ 对入口 $B'$ 的版本。该式证明中只用按总奇步数保留的 (582)、入口稀疏性和 $\tau'(x)\le65536\log_2 x$，故 (1355) 的入口逐步适用。$m\sup_s Q_N'(y,s)\ll M'(y)$ 处理到末时仍未截停或恰在末时截停的原像。

其余源按 $t=N-j$ 时首次到 $b$ 分开。要进入中心行必须 $|S_j^{\rm odd}(b)|\le t$。若 $t\ge N/100$，由 (899) 有 $m h'_{t,b}(-S_j^{\rm odd}(b))\ll1/b$。若 $t<N/100$，由于末点至少为 3，后段所有输入都至少为 3。写 $d_0=\ln(4/3)/2,\ a=(\ln3)/2$，则
$$
 a S_j^{\rm odd}(b)=d_0 j+\ln(y/b)-\Delta_j(b)
        \ge (d_0-\ln(10/9))j-\ln b .
$$
所以 $\ln b\ge (d_0-\ln(10/9))j-a t\gg N$，用 $h'_{t,b}\ll1/b$ 即够。两种情形都可再乘后段的 $e^{-\Delta_j(b)}$，因为前段保留率不超过 1。这证明首行。

对任一固定 $b$，将连续偶输入归到紧接着的奇输入 $z$。该段倒数和连同 $1/z$ 至多 $2/z$，在这次奇步以前修正相同。又 $1/z\le4/(3z+1)$，于是
$$
 \boxed{\displaystyle
 \sum_{j\ge0}\frac{e^{-\Delta_j(b)}}{T^j b}
  \le 8\sum_{j\ge0}\big(e^{-\Delta_j(b)}-e^{-\Delta_{j+1}(b)}\big)\le8 .}\tag{1398}
$$
此处允许重复同一周期任意多次。用 $\sum_{B'}\sqrt{\ln(2b)}/b<\infty$ 和 $\ell^2$ 柯西即得 (1397) 末行。若全体最终到 1，则右端第一行作为 $y\to\infty$ 的函数也趋零，因为每个 $b$ 只贡献有限多个主环外点且每点至多一次。

## 2　第一项只取一列，第二项保留真实源

取 $n\le A m,\ 2\le Y\le 2^n$。记 $M_{m,n}(Y)=\max_{Y<y\le2^n}D_m^+(y)$，空最大值为零。则
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll_A\frac{1+Y^2}{n}+M_{m,n}(Y)
                   +\frac1n\sum_{3\le y\le 2^n}L_m^+(y)^2,\\
 \frac{\mathcal E_n}n
 &\ll_A o(1)+M_{m,n}(\sqrt n)
                   +\frac1n\sum_{3\le y\le 2^n}L_m^+(y)^2 .
 \end{aligned}}\tag{1399}
$$
在 $N_n'$ 的表上使用 (1396)，低处 $D_m^+$ 的平方和由 (1397) 如同 (1383) 一致为 $o(Y^2)$。高处令 $v=N_n'(y)\le C_A(2D_m^+(y)+L_m^+(y))$。则 $v^2\le 4C_A M_{m,n}(Y)v+C_A^2 L_m^+(y)^2$，因为 $2C_A vL_m^+(y)\le v^2+C_A^2 L_m^+(y)^2$。对 $v$ 求和至多 $(n+1)d_0$。最后用 (1355) 和 T111。这一步保留原访问表的一次和，直接对全部中心格作调和求和会损失因子。

取 $m=n$，(1399) 末行两个非负量同时沿一条无穷子列趋零，就能推出 (221)。反过来由 T110、(1380) 和 (1397)，若 (221) 成立则两项在整列上趋零。高处仍可能有一个真实小源长期带来正下界，完整周期均值不提供所需的最大值。
