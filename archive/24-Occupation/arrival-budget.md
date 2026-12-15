# XXIV　T463　用完整周期只估计平方偏差，到达总量保留在预算内

[总览](README.md) · [周期上界](harmonic-mean.md) · [第二项](harmonic-asymptotic.md) · [原窗口](time-transfer.md) · [反馈计数](arrival-feedback.md)

用 (1220) 的参数，另记 $b=1.099$。取 $d=19,\ 64\le K\le640$，$N\ge A_0>H_*+d$，$T=N+h+K<F$，要求 $M(T)\ln2>K\ln3$。$d+1=k_0<k_1<\cdots<k_m=K$，已知 (1190) 的各个 $U_{d,k_i}\le u_i$，记 $u=u_m$。定义
$$
 \boxed{\begin{aligned}
 \alpha&=(K-d)(1-K/(3R))/K^2,\qquad \gamma=2/K-\alpha,\\
 E_K&=3+a(H_*+K)+(a+b)K,\\
 B_0(T)&=1+\sum_{i<m}u_i\big(1+b(k_{i+1}-k_i)\big)
           +(u-1/K)\big(1+a(M(T)+K)\big)+\alpha E_K .
 \end{aligned}}\tag{1223}
$$
则
$$
 \boxed{\displaystyle
 \sum_{n=A_0}^N D_n(h)\le
 (1+10^{-9})\sqrt{(h+K-2)(h-1)S(T)\,[B_0(T)+\gamma S(T)]}.}\tag{1224}
$$
与 (1202) 相比，完整的起点高度只乘 $u-1/K$。余下的主要部分按**实际到达量** $S(T)$ 计。若只用 $S^+(T)$ 替换两处 $S(T)$，就会失去反馈时的一部分节省。

## 1　短周期嵌套

写 $f_i=\mathscr H_i,\ \psi=f_d^2/W_K$。在 (1195) 的证明中真正用到的 $b_s$ 只在 $H_*<s\le N+h-d$。令 $\mathcal A$ 是这些层中所有整数 $y$ 的并。要估计 $\sum_{y\in\mathcal A}\psi(y)/y$。其中 $y>R>3^{k_0}$。

* 在 $3^{k_i}<y\le3^{k_{i+1}}$，$\psi\le f_d^2/W_{k_i}$。对这个较短周期扩大到全部整数，按 (1195) 后的分部求和，贡献至多 $u_i(1+b(k_{i+1}-k_i))$。
* 在 $y\ge 2^{M(T)+K}$，用 $\psi\le f_d\le2^d$ 及 (1219) 的例外总权，贡献至多 $2^d\delta\le1$。
* 剩下 $3^K<y<2^{M(T)+K}$ 的部分记为 $\mathcal B\subseteq\mathcal A$。此处才用最长的完整周期。

## 2　中间段中的一次项需要保留符号

恒等式
$$
 \boxed{\displaystyle
 \psi=\frac{(f_d-W_K/K)^2}{W_K}+\frac2K f_d-\frac1{K^2}W_K}\tag{1225}
$$
的首项非负，平均为 $U_{d,K}-1/K$。这一项在 $\mathcal B$ 中除以 $y$ 后求和，扩大到整段至多为 $(u-1/K)(1+a(M(T)+K))$。第二项用 $f_d(y)/y\le P_d(y)$ 及 (1193)，总量至多 $2S(N+h)/K$。

最后一项需要下界。对每个 $d\le i<K$，取所有 $H_*+K<H(x)\le N+h$ 的源，先去掉 $x\ge2^{M(T)}$ 及 $x\le6^K$ 的部分。去掉的倒数和至多 $\delta+1+K\ln6$。剩下的 $y=T^i x$ 都满足
$$
 H_*<H(y)\le N+h-d,\qquad 3^K<y<2^{M(T)+K}.
$$
后一组来自 $x/2^i\le y\le2^i x$。沿途每个输入的余时都大于 $H_*$，因而大于 $R$ 的是输入本身。该源给 $f_i(y)/y$ 的贡献至少为 $(1-K/(3R))/x$，由实数修正 $e^{-\Delta}\ge1-\Delta$。又 $S(H_*+K)\le1+a(H_*+K)$，所以
$$
 \sum_{y\in\mathcal B}\frac{W_K(y)}{K^2y}
 \ge\alpha\,[S(N+h)-E_K].
$$
即使括号为负这个下界也成立。合并后 $S(N+h)$ 的系数是正数 $\gamma$，这时才上换成 $S(T)$。得 $\sum_{y\in\mathcal A}\psi(y)/y\le B_0(T)+\gamma S(T)$。其余 $h_s$ 最远只用到 $N+h+K-1-d<T$。将两者代入 (1195) 的换序证明，得到 (1224)。

这里保留了 $i\ge d$ 的负项，$i<d$ 直接舍去。若对任意稀疏的 $\mathcal B$ 把整个 $\psi$ 换成周期均值，或者把负项也扩大到全部整数，所得方向都没有保证。
