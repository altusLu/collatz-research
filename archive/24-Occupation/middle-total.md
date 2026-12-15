# XXIV　T537　只数奇步数恰好占一半的起点，可以读出所有平衡环

[总览](README.md) · [每环系数](middle-resonance.md) · [中心符号](middle-sign.md) · [精确误差](middle-green.md) · [对照核验](middle-scan.md)

沿用 (1442) 的偏移及入口。称 $2r=\ell$ 的周期为平衡环。置 $N=2n^2,\ X=(4/3)^{n^2},\ q=3^{n^2}$。记 $\mathcal B_D$ 为所有平衡环，$z_B(D)=\sum_{O\in\mathcal B_D}\nu_D(C_D(O))$。

## 1　不要求有正的奇步数差

$$
 \boxed{\begin{aligned}
 D=-1&\ \Longrightarrow\ \mathcal B_D=\varnothing,\\
 D>0,\quad O\in\mathcal B_D
 &\ \Longrightarrow\quad \min O\le D,\qquad
 \min O=D\ \Longrightarrow\ O=\{D,2D\}.
 \end{aligned}}\tag{1445}
$$
负号的每个奇步修正为负，无法补足平衡时乘子 $(3/4)^r<1$ 的损失。正偏移平衡时，所有奇点的 $\ln(1+D/(3y))$ 平均恰为 $\ln(4/3)$，故有奇点不大于 $D$。若全环不低于 $D$，每个奇点都等于 $D$，结论成立。于是平衡环必为有限多个。正号只有主环平衡。

定义 $A_{D,n}(f;I)=\sum_{x\in I,\ s_N^D(x)=0}f(T_D^N x)/x$，取 $f=1,\ |\omega_D|$ 或 $\omega_D$。令 $\bar f$ 为模 4 平均，$\bar f_O$ 为环平均。则
$$
 \boxed{\begin{aligned}
 \frac{A_{D,n}(f;[1,2^N])}n
    &\longrightarrow\frac{\bar f\ln3+4\sum_{O\in\mathcal B_D}
                         \bar f_O\,\nu_D(C_D(O))}{\sqrt\pi},\\
 \frac{A_{D,n}(f;[1,X))}n
    &\longrightarrow\frac{4}{\sqrt\pi}
                       \sum_{O\in\mathcal B_D}\bar f_O\,\nu_D(C_D(O)).
 \end{aligned}}\tag{1446}
$$

## 2　未到入口的背景项

完整区间改成按 $1\le y\le q$ 取末点，代价 $O_D(2^{-n^2})$。每个实际起点有 $x=X(y-D\beta)$，$0\le\beta<q/2^{n^2}$，不一致的起点只能落在 $2^N$ 两侧宽 $|D|2^{n^2}$ 的小段中。由 (1410) 及 (1442) 的未入门估计，在这个末点截断上，$\tau_D\ge N$ 的贡献为
$$
 p_N(0)\sum_{y=1}^{q} f(y)/y+O_D(1/n)
       = n\bar f\ln3/\sqrt\pi+O_D(1/n).
$$
这里 (1410) 的证明允许任意有界模 4 函数，包括常数 1，因为被消去的是差分源的模 3 系数。只在直接求初始项时才需要保留模 4 平均。若改用 $x<X$，速率界 (667) 使 $y=(x/X)e^{\Delta_N^D(x)}$ 一致有界。可把路径延至实际入口，逐步修正同号且绝对值总和有界。故由 (922) 的版本，未入门项仅 $O_D(1/n)$。

## 3　只有平衡环能在此归一化下留下质量

对已入门源，先固定 $b$。按 (1439)，所有 $j=1,\ldots,N$ 的贡献绝对值总和至多 $C_D n/b$，除 $n$ 可用可和的 $C_D/b$ 支配。若该入口最终入非平衡环，有限暂态及 (1443) 给 $o_b(n)$。若它永不重复，则 $T_D^j b\to\infty$，每步的对数修正趋零，故
$a s_j^D(b)=d_0 j+\ln(T_D^j b/b)-\Delta_j^D(b)\ge d_0 j-o_b(j)$。
按 (1439) 对 $j\le N/2$ 用高斯界，对 $j>N/2$ 用格支撑及高斯尾，总和 $O_{D,b}(1)$。这两类均可取绝对值，也就允许任意起点截断。

只余平衡环。对固定 $b$，首次入环以后，$\Delta_j^D(b)$ 按圈增加 $\ell d_0$。因此除了有限多个 $j$，所有合格拼接都已满足 $x<X$，因前段修正非负，环本身有限。非空情形只有 $D>0$。按 (1442) 的第二行逐入口计算即可。这样也处理了 $x<X$ 可能切掉的非周期初段。

正号取 $f=1$，入口质量为 $d_0p$，得完全不检查末点的等价判据
$$
 \boxed{\displaystyle
 \lim_n \frac1n\sum_{\substack{1\le x<X\\a_{2n^2}(x)=n^2}}\frac1x
     =\frac{4d_0p}{\sqrt\pi}
     \le\frac{4d_0}{\sqrt\pi},\qquad
 \text{取等号}\quad\Longleftrightarrow\quad
          \liminf_n\mathcal E_n(2^n)/n=0 .}\tag{1447}
$$
只对 $[1,X)$ 的中心格给出一般性的正比例下界还不够，需要达到整个常数。
