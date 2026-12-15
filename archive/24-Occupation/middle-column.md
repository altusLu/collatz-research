# XXIV　T520　只保留一个奇步数，逐点接住整个正向访问表

[总览](README.md) · [中心格](center-row.md) · [截停前](shell-before.md) · [一次越界](column-strip.md) · [大截距](intercept.md) · [一行的上界](middle-energy.md)

回到正号。给定整数 $m\ge1$，取 $N=2m^2,\ X=(4/3)^{m^2}$，始终只读奇输入数**恰等于 $m^2$** 的字。对 $y\ge3$，定义
$$
 \boxed{\begin{aligned}
 K_m(y)&=m\!\!\sum_{\substack{T^N x=y\\a_N(x)=m^2}}\frac1x,\qquad
 D_m^+(y)=\frac{m\,m_{N,m^2}(y)}{X y},\\
 L_m^+(y)&=m\!\!\sum_{\substack{T^N x=y,\ a_N(x)=m^2\\ 2x<X y}}\frac1x,\\
 \max(D_m^+(y),L_m^+(y))&\le K_m(y)\le 2D_m^+(y)+L_m^+(y).
 \end{aligned}}\tag{1394}
$$
本页的 $m_{N,m^2}$ 是 [式 (300)](fibres.md) 的余数重数。正代表及其提升都适用。这个奇步数给定以后，$e^{-\Delta_N(x)}=x/(X y)$，故最后一行是 (1382) 的逐项证明。$L_m^+$ 只用 (1379) 的名单中属于本行的部分，目标不受限时它也只含有限多个代表。

## 1　正向短段不作任何随机假设

用 (1109) 的入口 $B'$，令 $S_j^{\rm odd}(b)=2a_j(b)-j$。把 (899) 中按符号和分格的首达倒数写作 $h'_{t,b}(s)$。对任意固定 $A<\infty$，充分大的 $m$、$0\le j\le A m$、$b\in B',\ 3\nmid b$，有
$$
 \boxed{\displaystyle
 m\,h'_{N-j,b}(-S_j^{\rm odd}(b))\asymp_A\nu'(b).}\tag{1395}
$$
说明替换入口的细节。用 $B'$ 时，(667)–(668) 仍成立，见 (1109)。[T350 第 1 节](center-row.md) 中对误差行先按计数再取绝对值，只用 (582) 和这两式。事实上 (667) 按后段的奇步数分组，(582) 对前段的每个奇步数分列，(668) 删除的路径及分母误差逐源取绝对值，分格不增此上界。故 (899) 对 $h'$ 仍成立。(901) 给在 $|s|\le A m$、$s\equiv N-j\bmod2$ 的二项式格 $p_{N-j}(s)\asymp_A1/m$。误差至多 $O_A(1/(bm^2))$，由 $\nu'(b)\asymp1/b$ 得 (1395)。实际 $s=-S_j^{\rm odd}(b)$ 一定满足奇偶要求。

## 2　只补足入口以前的时间

令 $N_n'(y)=\sum_{j=0}^n (U^j\nu')(y)$，与 (1372) 的 $N_n$ 相同。对 $n\le A m$，
$$
 \boxed{\begin{aligned}
 N_n'(y)&\ll_A K_m(y),\qquad
 S_n(y)\ll_A D_m^+(y),\\
 \frac{\mathcal E_n}n
   &\ll_A\frac{1+\sum_{3\le y\le 2^n}K_m(y)^2}{n}.
 \end{aligned}}\tag{1396}
$$
固定一个 $T^jb=y$。在其前方接 (1395) 的所有首次截停路径，它们总共恰有 $m^2$ 个奇输入。若 $(j,b)$ 不同，拼出的原像集合不交，因入口时间等于 $N-j$，且落点为 $b$。即使同一个 $b$ 多次访问 $y$，这些权仍可全部加在 $K_m(y)$ 中。

只取从 $b$ 到 $y$ 的第一次访问时，后段修正由 (399) 控制，前段修正由 (667) 控制。两段相乘后仍保留真实倒数的固定正比例。这就给 $S_n(y)\ll_A D_m^+(y)$，允许前段曾到过 $y$，因为 $D_m^+$ 没有删去回访。最后由 (1355) 及 T111 处理全高度平方和。这里若在含回访的第一式直接以 $D_m^+$ 代 $K_m$，对固定额外环会漏掉重复的增长。
