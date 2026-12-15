# XXIV　T143　同时保留逆字的实偏移

[本轮总览](README.md) · [整数收敛](joint.md) · [主分量的统一间隙](primary.md) · [单根矩上界](moments.md)

公开讨论 [Joint Collatz affine law 第 9.2 节](https://rstation.ai/r/collatz/posts/33) 在指定整数的三进制收缩邻域中考虑实偏移，式 F3 给出按深度平均的测度极限。[第 176 稿定理 2](https://rstation.ai/problems/collatz/papers/176) 处理奇目标的普通逐层标量。下面保留实坐标，在两种时钟下直接给出逐层的有界 Lipschitz 检验与增量和。证明依靠 [式 (358)](loss.md) 和 [式 (372)](joint.md)，不采用外部定理，也不对文献优先权作判断。

## 1　同一个有限逆字的两种长度

固定正整数 $y$。若 $T^i x=y$，置
$$
 A_{i,x}=3^{A_i(x)}2^{-i},\qquad R_{i,x}=y-A_{i,x}x .
$$
倒着从 $y$ 读字，$A$ 是前向斜率，$R$ 是实偏移，$0\le R<y$。按快捷层数和几何字长度分别定义
$$
 \mu_{n,y}=\sum_{T^n x=y}A_{n,x}\,\delta_{R_{n,x}},\qquad
 \nu_{k,y}=3^k\mathbb E\!\left[1_{\{B_k^*\equiv y\ (3^k)\}}\delta_{B_k^*}\right].
$$
本页 $\delta_t$ 表示在实数 $t$ 的单位原子。两者的质量分别是 $\mathscr H_n(y),\rho_k(y)$。$\nu_{k,y}$ 在固定 $k$ 仍容许无界的总除法数，每个合法逆字质量是 $A_k^*$。

设 $\|m\|_{\rm BL}$ 为在 $|f|\le1$、Lipschitz 常数至多 1 的实函数上取 $|m(f)|$ 的上确界。有
$$
 \boxed{\begin{aligned}
 &\sum_{n\ge0}\|\mu_{n+1,y}-\mu_{n,y}\|_{\rm BL}
    +\sum_{k\ge0}\|\nu_{k+1,y}-\nu_{k,y}\|_{\rm BL}<\infty,\\
 &\lim_n\mu_{n,y}(f)=\lim_k\nu_{k,y}(f)=:\eta_y(f).
 \end{aligned}}\tag{373}
$$
第二行对 $[0,y]$ 上任何连续 $f$ 成立。收敛的范数是有界 Lipschitz 对偶范数，不能换成原子测度的总变差范数。常数允许依赖目标。

## 2　只在实偏移改变的位置展开

沿逆字增加一步，若新的前驱 $x$ 偶，$R$ 不变。若 $x$ 奇，$R$ 从 $R_{i,x}-A_{i,x}/3$ 增到 $R_{i,x}$。故令
$$
 d_{i,x}(f)=A_{i,x}\{f(R_{i,x})-f(R_{i,x}-A_{i,x}/3)\}\quad (x\ {\rm 奇}).
$$
约定负下标的 $\mathscr H$ 和 $\rho$ 均为零。对全部 $i\ge1$ 和 $T^i x=y$ 的奇 $x$ 求和，有
$$
 \begin{aligned}
 \mu_{n,y}(f)&=f(0)\mathscr H_n(y)
      +\sum_{i,x}d_{i,x}(f)\,\mathscr H_{n-i}(x),\\
 \nu_{k,y}(f)&=f(0)\rho_k(y)
      +\sum_{i,x}d_{i,x}(f)\,\rho_{k-A_i(x)}(x).
 \end{aligned}\tag{374}
$$
对第二式，每个以奇前驱结束的逆前缀恰好由 $A_i(x)$ 个完整几何指数给出。固定它以后，余下总质量是该奇前驱上的 $\rho_{k-A_i(x)}(x)$。最后一层即使 $3\mid x$ 也应保留 $\rho_0(x)=1$。两式都从 $f(R)$ 沿同一逆路径望远镜相加。非负 $R$ 的增量之和至多 $y$，所以对 Lipschitz 检验的展开可交换求和。

令
$$
 M(x)=1+\sum_{j\ge0}\big(
      |\mathscr H_{j+1}(x)-\mathscr H_j(x)|+|\rho_{j+1}(x)-\rho_j(x)|
                       \big).
$$
由 (358)、(372)，$\sum_{x\ge1}M(x)/x^2<\infty$。$M(x)$ 同时控制两条从零延拓的序列的总变差，含从 0 到首项的跳跃。另一方面，固定 $x$ 后，$T^i x=y$ 至多有一次，除非 $y$ 在环上。若在环上，斜率按每圈的 $r=3^a/2^l<1$ 成等比递减。因 $A_{i,x}x\le y$，对每个 $s>1$ 得
$$
 \sum_{\{i\ge1:T^i x=y\}} A_{i,x}^{\,s}
 \le C_{s,y}(y/x)^s ,
$$
非周期点可取 $C_{s,y}=1$。于是
$$
 \sum_{i,x}\sup_{\|f\|_{\rm Lip}\le1}|d_{i,x}(f)| M(x)
 \le\tfrac13\sum_{i,x}A_{i,x}^2 M(x)<\infty .
$$
此处 $\|f\|_{\rm Lip}$ 只指 Lipschitz 常数。对 (374) 的每个平移序列计算增量，右侧给出与检验函数无关的可和上界。两种极限都是
$$
 \eta_y(f)=f(0)\mathscr H(y)+\sum_{i,x}d_{i,x}(f)\mathscr H(x).
 \tag{375}
$$
先得 (373) 对 Lipschitz 函数成立，再以分段线性函数逼近连续函数，因总质量有界得到其余结论。

## 3　若保留无限实尾段

可将 $\nu_{k,y}$ 中的原子位置改为 $B_\infty^*=\sum_{j\ge1}A_j^*/3$，同余条件仍只需头 $k$ 层。对固定 $0<q<1$，
$$
 \mathbb E(3\,2^{-e_1})^q=\frac{3^q}{2^{1+q}-1}<1 .
$$
该式由 $(1+3^q)/2<2^q$ 得出，故用次可加性有 $\mathbb E(B_\infty^*)^q<\infty$。固定前缀后，实位置增加 $A_k^*$ 乘独立同分布的实尾。对全实轴上有界 Lipschitz 检验，$|\Delta f|\le2|\Delta t|^q$，于是此替换在所有 $k\ge1$ 上的误差范数之和至多
$$
 C_q\sum_{i,x} A_{i,x}^{1+q}<\infty.
$$
每个 $k$ 的完整几何前缀恰在 $i,x$ 的求和中出现一次，按上一节的幂次和界即可。因此保留无限尾的版本也逐层收敛到相同结果，且有 (373) 的增量结论。此说明只适用于全轴上的有界检验。下页求多项式矩使用支集有界的有限实偏移，不能把无界多项式直接施加到无限实尾。
