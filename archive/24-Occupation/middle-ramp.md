# XXIV　T528　用半截距给分，周期从下逼近，逃逸从上逼近

[总览](README.md) · [起点分界](middle-split.md) · [头部估计](shell-profile.md) · [半截距](intercept.md) · [有限上界](middle-bound.md)

保持 (1409) 的同一行、同一符号、同一批代表。用一个连续的有理权重代替硬切 $x<X$。置 $f(v)=(1-2e^{-v})_+$，
$$
 \boxed{\begin{aligned}
 R_n^0&=\sum_{\substack{1\le x\le 2^N\\s_N(x)=0}}
       \frac{\omega(T^N x)}x
           \left(1-\frac{2x}{X T^N x}\right)_+,\qquad
 J_n^0=U_n^0-R_n^0,\\
 R_n^0&=\rho_n+O(n^{-1}),\qquad
 J_n^0=F_n-\rho_n+O(n^{-1}),\\
 0\le \rho_n&\uparrow z_{\rm per},\qquad
 F_n-\rho_n\downarrow z_{\rm esc}.
 \end{aligned}}\tag{1418}
$$
这里 $\rho_n$ 在下文由逐入口不减函数给出。$R_n^0$ 自身带符号，不宣称逐层单调。只有 (1379) 的正代表可能给非零分，所有此类源已经回返，且 $\tau'<N$。等式 $x/(X T^N x)=e^{-\Delta_N(x)}$ 只在所选行使用。

## 1　保留入口前的修正

只看 $b\in B'$ 且通向非主环。对固定 $k$ 位逆头部 $w$，用 (929) 对 $B'$ 的极限质量 $\nu'_{b,w}$。这些非负质量按延长头部相容，和为 $\nu'(b)$，因为每个有限层的分类具有此性质。记 $\delta_k(w)$ 为这 $k$ 步实际对数修正，$\delta_0=0$。由 (662)、(667) 的速率证明，$0\le\delta_k-\delta_{k-1}\ll 2^{-k/65536}/b$。置
$$
 \boxed{\begin{aligned}
 B_j(b)&=\lim_{k\to\infty}\sum_{|w|=k}\nu'_{b,w}
                 f\big(\delta_k(w)+\Delta_j(b)\big),\\
 \nu'(b)f(\Delta_j(b))&\le B_j(b)\uparrow \nu'(b)\quad(j\to\infty),\\
 R_n^0&=\frac1n\sum_b\sum_{j\ge1} B_j(b)\,
                g(s_j(b)/n)\omega(T^j b)+O(n^{-1}).
 \end{aligned}}\tag{1419}
$$
对其他 $b$ 约定 $B_j=0$。首行极限由相容性和有界单调性成立。次行用 $\Delta_j$ 不减且绕圈时趋向无穷。不能直接丢弃 $\delta_k$ 后仍写等号。

给出末行的误差细节。按 (1403) 拆 $\tau'=t=N-j$，只保留通向非主环者，对 $b>e^n$ 用该页的绝对尾。其余只需 $t\ge N/100$，另付指数小的高斯尾。在给定 $j$ 上，权 $f(\delta_t+\Delta_j)$ 展成初值及逆头部的逐次增量，截到 $k=n$。因 $f$ 的利普希茨常数为 1，第 $k$ 个增量和未用尾分别至多 $C2^{-k/65536}/b$ 和 $C2^{-n/65536}/b$。这里即使固定入口前有近乎临界的原像，也不影响增量界。

对各增量使用 (929)，初值用 $k=0$。改用 $B'$ 时，如 (1395) 和 (1405)，(667)–(668) 所用的短段在最后指定的逆头部之外，长段每个中间点唯一指定该头部。故按所有头部取绝对值仍成立，起始 $2k$ 层的总质量也仍为 $O(1/b)$。使用 $\sum_k(1+k)2^{-k/65536}<\infty$，替换后得到 $p_t(-s_j)B_j(b)$，误差至多
$$
 \frac Cb\left(n^{-2}e^{-c(j/n)^2}+\eta(t)+2^{-n/65536}\right).
$$
按 (1405) 换成 $g(s_j/n)B_j(b)/n$，上述误差连同换核误差对 $b,j$ 求和为 $O(1/n)$。这是用同一头部的实际原像测度，未拆成独立的前后两段。

## 2　从每次增加权重的时刻起作两步相消

在下式单独置 $B_0(b)=0$。令 $\lambda_i(b)=B_i(b)-B_{i-1}(b)\ge0$。取
$$
 \boxed{\displaystyle
 \rho_n=\sum_b\sum_{i\ge1}\lambda_i(b)
             \left(1-G\left(\frac{(s_i(b))_+}{n}\right)\right).}\tag{1420}
$$
展开 $B_j=\sum_{i=1}^j\lambda_i$ 后，对每个 $i$ 从 $j=i$ 起用 (1413) 的证明。因永不入主环，终端为 1，起端是 $G(s_i/n),G(s_{i+1}/n)$ 的平均。用 $|s_{i+1}-s_i|=1$ 以及 $s_i\ge-c_2\ln(2b)$，可换成 (1420) 的非负自变量，误差 $O((1+\ln(2b))/n)$。所有换序合法，因为每个 $b$ 的高斯绝对和为 $O(n+\ln(2b))$，$\sum_i\lambda_i(b)\le\nu'(b)$。由 (1355) 得 (1418) 的首个误差。各项不减，极限按 $\sum_i\lambda_i$ 相加恰为 $z_{\rm per}$。最后用 (1414) 相减。

这个拆法在任何有限层都不需要输入环表或入口表。若无额外环，$R_n^0$ 在每一层都严格为零。若仅有额外环而没有逃逸分量，$J_n^0$ 仍可能趋零，故不能单独用后者排除周期。
