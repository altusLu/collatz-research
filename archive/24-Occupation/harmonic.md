# XXIV　T131　用一个非零频率分离逃逸贡献

[本轮总览](README.md) · [相位](phase.md) · [向量尾界](vector.md) · [均匀区间](raw.md)

沿用 $h=\ln3$、$\omega_r=2\pi r/h$、$\lambda_r=2^{i\omega_r}$、$P_{n,r}(y)=\sum_{T^n x=y}x^{-1+i\omega_r}$。$\mathcal N$ 表示全部非周期点，$\mathcal P$ 只含主环以外的环上点。定义
$$
 H_{n,r}=\frac1n\sum_{y\ge3}\frac{|P_{n,r}(y)|^2}{r_n(y)} .
$$
$H_{n,0}=\mathcal D_n/n$。对每个非零整数 $r$，
$$
 \boxed{\displaystyle
 \lim_n H_{n,r}=\lim_n\frac1n\sum_{y\in\mathcal N}|P_{n,r}(y)|^2
 =d_0^2\sum_{C\ {\rm 逃逸}} |p_{C,r}|^2 .}\tag{336}
$$
不同整数频率，包括零频率，其相应复内积的极限为零。各个频率的估计不要求对 $r$ 一致。取 $\delta=0.260$，$c=\cos(\pi\delta/h)$，有 $c^2>1/2$。由 (334)–(336) 和 [式 (220)](../22-Balance/limits.md) 得
$$
 \boxed{\displaystyle
 \lim H_{n,1}\le \lim\mathcal E_n^{\rm off}/n
      \le c^{-2}\lim H_{n,1}<2\lim H_{n,1}
       \quad\text{若最后一个极限为正}.}\tag{337}
$$
前两个弱不等式无条件成立。$H_{n,1}$ 可直接按前 $n$ 步计算回访数，再用 [T111](interval.md) 截到 $y\le2^n$。它只测量逃逸，无须先确认是否还存在其他周期。

## 1　带相位的核

令 $v_r(x)=x^{-1+i\omega_r}$，$\kappa_r=\lambda_r^{-1}Uv_r-v_r$，
$K_{n,r}=\sum_{j<n}\lambda_r^{-j}U^j$。有恒等式
$$
 \lambda_r^{-n}P_{n,r}=v_r+K_{n,r}\kappa_r,\qquad
 \kappa_r(x)=x^{i\omega_r}\kappa(x)+O_r(x^{-2}).
$$
第二式用 $3^{i\omega_r}=1$。偶原像给精确因子，奇原像 $(2x-1)/3$ 另乘 $(1-1/(2x))^{i\omega_r}$。由 [T112](vector.md)
$$
 \frac{\|K_{n,r}(\kappa_r1_{x>R})\|_{[n]}}{\sqrt n}
 \ll_r\eta(R).\tag{338}
$$
具体地，$x^{i\omega_r}$ 在每个倍增段上的总变差至多 $|\omega_r|\ln2$，故 (206) 的分部求和仍成立，$O_r(x^{-2})$ 绝对可和。时间权重的绝对值是 1，(276) 的访问计数仍给同样上界。特别地，先截断**有符号核**再对时间求和，不按原像单独取绝对值。

## 2　有限多个源

固定 $R$ 保留 $x\le R$ 的核。暂态上每个固定源至多访问同一点一次。若最终入环，有限首段的平方和为 $O_{r,R}(1)$。环长为 $l$ 时，任一环点的时间和沿公差 $l$ 累加。$r\ne0$ 时 $\lambda_r^l\ne1$，否则有 $2^{rl}=3^u$，不可能。故模长至多 $2/|1-\lambda_r^l|$。对固定 $R$ 这就足够。未固定 $R$ 时这个分母可能很小，必须先用 (338)，不能对所有环给同一个几何和常数。

对同一个逃逸分量取代表 $b$，在 $T^t b$ 上，有限源 $x$ 命中的时间为 $t-\chi_C(x)$。除去两端 $O_R(1)$ 个时刻，整个长为 $n$ 的共同段上的值正是 $\lambda_r^{-t}A_{C,r}(R)$，其中
$$
 A_{C,r}(R)=\sum_{\substack{x\le R\\x\in C}}\lambda_r^{\chi_C(x)}\kappa_r(x).
$$
归一化自内积趋于 $\sum_C |A_{C,r}(R)|^2$，不同频率的内积因公比不是 1 而趋零。对一个零频率与一个非零频率的环上交叉项，有限源的两种和分别为 $O_R(n)$ 和 $O_{r,R}(1)$，还有 $1/(nr_n(y))=O_R(n^{-2})$。去掉相位前因子 $\lambda_r^{-n}$ 不改变这些结论。无回访分母的非周期点内积同理。

## 3　确定每个系数并通过可数个分量

用 $\chi_C(Tx)=\chi_C(x)+1$ 按一步原像换元，记 $F(x)=1_C(x)e^{-i\omega_r\delta(x)}$，分量外取零。则
$$
 \begin{aligned}
 B(b)^{-i\omega_r}A_{C,r}(R)
 &=\sum_x (1_{\{Tx\le R\}}-1_{\{x\le R\}})F(x)/x\\
 &=\sum_{\substack{R<x\le2R\\x\ {\rm 偶}}}F(x)/x
   -\sum_{\substack{(2R-1)/3<x\le R\\x\ {\rm 奇}}}F(x)/x
 \ \longrightarrow\ d_0p_{C,r}.
 \end{aligned}\tag{339}
$$
$F(2x)=F(x)$，于是奇、偶两部分各有总自然均值的一半。用 (335) 及分部求和即得。

更强地，
$$
 \sum_{C\ {\rm 逃逸}}
 \left|A_{C,r}(R)-d_0 B(b_C)^{i\omega_r}p_{C,r}\right|
 \ll_r\eta(R),\tag{340}
$$
这里 $b_C$ 是各自选定的代表。对 $R<X$，在每个分量选单位复数 $\alpha_C$ 使
$\alpha_C(A_{C,r}(X)-A_{C,r}(R))$ 非负实。令 $g(x)=\alpha_C\lambda_r^{\chi_C(x)}$ 于该分量，周期分量上取零。则 $g(Tx)=\lambda_r g(x)$，所以可把 $g(x)$ 写成任意长的末点检验 $\lambda_r^{-j}g(T^jx)$。用 (206) 及第 1 节的分部求和得差的绝对值之和 $\ll_r\eta(R)$。对任何有限个分量先用 (339)，再取上确界得 (340)。故 (338) 足以由有限核恢复 (336)。没有用“每个分量都趋零”代替可数总和估计。

## 4　从任一有限时间给出上界

对 $m\ge1$ 和 $r\ne0$，(340) 还给出
$$
 \boxed{\displaystyle
 d_0\sum_{C\ {\rm 逃逸}}|p_{C,r}|
 \le \frac1m\|K_{m,r}(\kappa_r1_{x\le R})\|_1+O_r(\eta(R)).}\tag{341}
$$
事实上第 3 节的 $g$ 可使截断系数逐个为正，满足 $K_{m,r}^*g=mg$，这里对偶取双线性求和。对 $K_{m,r}$ 的结果再取 $\ell^1$ 范数即得。固定 $R$ 先让 $m\to\infty$ 时，右边首项恰趋于 $\sum_C|A_{C,r}(R)|$，由第 2 节直接逐段计数。对 $r=1$，左端至少 $c d_0\sum_{C\ {\rm 逃逸}}q_C$。

**界限。** (341) 提供有限检验，但只有 $R\to\infty$ 时误差才消失，常数也未数值化。即使第一频率消失，仍须独立处理额外周期。反过来，普通零频率的平方和不能仅由输入区间上的振荡来控制。
