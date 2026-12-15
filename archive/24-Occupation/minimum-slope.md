# XXIV　T500　把逃逸项压到一张三进制表里的最小值

[总览](README.md) · [权重分拆](power-repeat.md) · [完整上界](power-energy.md) · [低位代表](fibres.md) · [所有长度的刷新](minimum-orbit.md) · [两处极限](two-places.md)

仍为正号。对 $A_n(x)=3^{a_n(x)}2^{-n}$，定义
$$
 \boxed{\begin{aligned}
 \lambda_n(x)&=T^n x/A_n(x)
       =x+\sum_{\substack{0\le i<n\\T^ix\ {\rm 奇}}}
                        \frac{2^i}{3^{a_i(x)+1}},\\
 R_n&=\min_{x\ge1}\lambda_n(x)
     =\min_{\substack{0\le a\le n,\ 1\le u\le3^a\\ m_{n,a}(u)>0}}
                      2^n u/3^a,\\
 R_{n+1}&=\min\left(2R_n,\ \frac23
                 \min_{y\equiv2\ (3),\ y>0}\lambda_n(y)\right),
 \qquad 1=R_0\le R_n\le R_{n+1}.
 \end{aligned}}\tag{1334}
$$
逐步除掉斜率后，每个奇输入只增加所示正项。按 (300)，固定二进制字的最小值在首个正代表上取到，故上式只用三进制原像表的支撑。递推则从第一步的偶源 $2y$ 和奇源 $(2y-1)/3$ 得到。这个递推没有自动封闭，第二个最小值要限在指定剩余类；只用它不小于 $R_n$ 会丢失增长信息。

## 1　有限表上的最小值和整个幂和

对任意固定 $s>1$，记 $W_s(n)=\sum_{y\ge1}B_{s,n}(y)y^{-s}$。用 $\lambda_n(x)\ge\max(x,R_n)$ 有
$$
 \boxed{\begin{aligned}
 R_n^{-s}\le W_s(n)&=\sum_{x\ge1}\lambda_n(x)^{-s}
       \le\frac{s}{s-1}R_n^{1-s},\\
 \lim_n W_s(n)&=U_s(\infty),\\
 R_n\to\infty&\quad\Longleftrightarrow\quad
                  \text{没有逃逸轨道}.
 \end{aligned}}\tag{1335}
$$
右端上界是对非增函数 $\max(t,R_n)^{-s}$ 从 0 起的积分。任何最终落在环上的源，因整圈斜率严格小于 1，有 $\lambda_n(x)\to\infty$，包括主环的两个点及其全部前驱。所漏的 $y=1,2$ 两项按源用 $x^{-s}$ 支配便趋零。对逃逸源，(1283) 或 (394) 给 $\lambda_\infty(x)=x e^{\Delta_\infty(x)}<\infty$。用 (1326) 即得。

## 2　不通过幂和的粗上界，直接用最小值

取 $g=0.0626,\ 1<s\le1+g,\ K_n=4n^{11}$，有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll_s\frac{1+\sum_{j=1}^n R_j^{-2g}}n
                  +n\, C_s(K_n)^{1+1/(11s)} .}\tag{1336}
$$
沿用 (1329)。对 $H(x)>j+1$，若前 $j$ 个输入互异，则 $\Delta_j(x)<0.379$，所以 $x\ge e^{-0.379}R_j$。这些源的入口权总和为 $O(R_j^{-g})$。若有重复，则必在某个 $F_O(n)$ 中且 $\ell_O<j\le n$。它们的入口权总和的平方用 (1329) 首行控制一次，除以 $n$ 后算术平均仍至多是这笔费用。因 $n/\ell_O\ge1$，可合入 (1329) 最后一项。再用 (1328) 的周期证明即可。

相比直接把 $W_s(n)\ll R_n^{1-s}$ 代进 (1328)，(1336) 对互异路径保留了入口尾的平方。$C_s$ 项仍必需；单凭 $R_n$ 的增长无法排除非主环。

## 3　对最小值的一条有限下界

由 [T256](clock48.md) 有 $R_{2331}\ge2^{48}$。只需看 $x\le2^{48}$。对 $2^{43}<x\le2^{48}$，$2331-H(x)\ge128\log_2(2^{48}/x)$。到 1 后每两步至少乘 $4/3$，奇数个剩余步时额外的一步也乘 $4/3$，故
$\lambda_{2331}(x)\ge x(4/3)^{(2331-H(x))/2}\ge2^{48}$。对 $x\le2^{43}$，$H(x)\le998$，同法更强。此处用 $(4/3)^3>2$ 即够。这个有限下界只需既有的时限；从 $R_n$ 非减不能推出它无界。
