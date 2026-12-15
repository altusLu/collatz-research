# XXIV　T298　单个速率入口的相对误差只由起点与目标的比值决定

[总览](README.md) · [速率截停](rate-gate.md) · [逆层的相对误差](rate-weight.md) · [普通样本](target-uniform.md) · [模 4 有限上界](critical-finite.md)

固定 $\mu=1/128$ 或 $1/65536$，记 $B=B_\mu,\ \psi=\psi_\mu,\ \tau=\tau_\mu,\ \nu=w_\mu$，$g=g(\mu)$ 取 (663) 的数值。给定 $b\in B$，置 $f_b(x)=1_{\{\psi(x)=b\}}$。它在 $B$ 外沿一步保持，在 $B$ 上可以有缺口。以下所有常数一致于 $b$。写
$$
 D(x)=3\,1_{\{x\equiv2\bmod3\}}-1,\quad
 u=\log_2(X/b),\quad \eta(u)=C_\mu\exp[-c_\mu\ln^2(2+u)] .
$$

## 1　相对位置决定了可用的消项长度

当 $X\ge2b$，对任意实区间 $I\subset(X,2X]$ 有
$$
 \boxed{\begin{aligned}
 X^{-1}\left|\sum_{x\in I}D(x)f_b(x)\right| &\le \eta(u)/b,\\
 X^{-1}\sum_{x\in I\cap B} f_b(Tx)&\ll_\mu b^{-1} 2^{-c_\mu u}.
 \end{aligned}}\tag{769}
$$
若 $x\in I,\ \psi(x)=b,\ t=\tau(x)$，(662) 和每步至多折半给
$$
 u\le t\le(u+1)/\mu .
$$
所以即使 $b$ 极大，求和也只需 $O_\mu(1+u)$ 个时刻。小 $u$ 的情形可由固定层原像个数直接控制。以下设 $u$ 足够大。

固定 $t$，取 $r=\lfloor\sqrt t\rfloor,\ k=t-r$，先处理靠近入口的 $k$ 步。固定奇输入数 $a$，令 $A=3^a2^{-k}$，$Z_a$ 为所有在第 $k$ 步首次进 $B$ 且落于 $b$ 的中间点 $z$，只计该 $a$。由 (667)，
$$
 A\le 2^{-\mu k},\quad Z_a\subset[(b-C_\mu)/A,b/A],\quad
 1/z\ll_\mu A/b,\qquad z\ge2^{\mu k}b.
$$
暂时不查远端 $r$ 步中的提前截停。固定这段奇输入数 $a'$，写 $\sigma=3^{a'}2^{-r}$，$z=\sigma x+R,\ 0\le R<3^r$。若用 $z/\sigma\in I$ 代替 $x\in I$，至多在两个端点附近的 $O(3^r)$ 个 $z$ 处不同，每个至多 $2^r$ 个原像，除以 $X$ 后代价 $O(2^{O(r)-u}/b)$。

替换后每个 $z$ 的有符号和正是 (582) 的 $D_{r,a'}(z)$。在 $z/\sigma\in I$ 时，$1/X\le2\sigma/z\ll_\mu\sigma A/b$。因为 $3^{r+1}\le1/A$，使用包含 $Z_a$ 的整个区间以及完整周期的绝对平均，
$$
 \frac1X\sum_{\substack{z\in Z_a\\z/\sigma\in I}}|D_{r,a'}(z)|
   \ll_\mu \frac{\sigma A}b\frac1A\frac{2^r}{3^{a'+1}}
                     e^{-c\ln^2(r+2)}
   \ll_\mu b^{-1} e^{-c\ln^2(r+2)}.
$$
这个平均不要求 $Z_a$ 内部均匀。

若有提前截停，一定有 $v\in B,\ T^j v=z,\ 1\le j\le r$。固定 $j$ 和这段的奇输入数，仿射式把 $v$ 放入长 $O_\mu(2^{O(r)}/A)$ 的一个区间。由 (663) 至多有 $O_\mu(2^{O(r)}A^{-1+g})$ 个，且每个至多 $2^r$ 个更早的源。对实际 $x\in I$ 有 $1/X\ll 2^{O(r)}/z\ll_\mu 2^{O(r)}A/b$，故总代价为 $O_\mu(2^{O(r)}A^g/b)$。最后对 $a,a',t$ 相加，多项式因子均可吸收。得到首行。

次行更加直接。此时 $Tx$ 在 $(X/2,4X]$ 中，对其首次入口按时间 $k$ 和奇步数分组，$k\ge u-1$ 且 $k\le(u+2)/\mu$。利用同一个 $Z_a$，只回推一步到 $x\in B$。由 (663) 只有 $O_\mu(A^{-1+g})$ 个选择，且 $1/X\ll_\mu A/b$。逐组相加即可。

## 2　有限的光滑取样

取 [式 (199)](../22-Balance/kernel.md) 的正权 $\lambda_R(x)=w_R(x)/x$，支撑在 $(R/2,3R/2]$，总和 $d_0+O(1/R)$。令 $\zeta_R=\psi_*\lambda_R$。对 $R\ge2b$，
$$
 \boxed{\displaystyle |\zeta_R(b)-\nu(b)|\le
                         b^{-1}\eta(\log_2(R/b)).}\tag{770}
$$
对 $f_b$ 用 (200)，再与 (626) 比较。$f_b(Tx)-f_b(x)$ 只支撑于 $B$，且 $b_R(b)=1$，故
$$
 \nu(b)-\zeta_R(b)=
 \sum_x\kappa(x)(1-b_R(2x/3))f_b(x)
 -\sum_{x\in B}\frac{1-b_R(x)}x f_b(Tx)-E_R(f_b).
$$
$E_R(f_b)\ll1/R$。首项按倍增段对 (769) 分部求和，因 $\kappa(x)=D(x)/(2x)+O(x^{-2})$；次项直接求和。两尾仍有同形的 $\eta$，可减小 $c_\mu$。对于单位 $b$，由 (665) 可把 (770) 除以 $\nu(b)$。这里只需要 $R/b$ 趋于无穷，不要求目标小于样本高度的某个固定次幂。
