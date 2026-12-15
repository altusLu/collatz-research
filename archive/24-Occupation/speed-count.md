# XXIV　T393　一个只看奇步总数的整数事件，概率趋于全部非主密度

[总览](README.md) · [临界以前的界](speed-sample.md) · [原量删源](speed-cut.md) · [普通起点的相对误差](target-tail.md) · [平方上界](speed-bound.md)

给定正整数 $k$，取 $X_k=\lfloor(4/3)^{k/2}\rfloor$。令
$$
 \boxed{\begin{aligned}
 Z_k&=\frac{d_0}{X_k}\#\left\{1\le x\le X_k:
                         3^{A_{3k}(x)}>6^k\right\},\\
 a&=\ln2/\ln3-1/2=d_0/\ln3,\qquad
 \{3^{A_{3k}}>6^k\}=\{A_{3k}-3k/2>a k\}.
 \end{aligned}}\tag{1025}
$$
$X_k$ 可由整数平方根求，比较式只需整数运算。读到 $3k$ 停止，未要求判断此时到达哪里、有没有重复、何时到过 1。$d_0$ 是和入口总量一致的固定单位。以下 $s_j=\nu\{H>j+1\}$，$s_0$ 同样定义。

对任意固定 $0<\delta<1/2$，有 $C_\delta,c_\delta>0$ 使
$$
 \boxed{\begin{aligned}
 (1-C k^{-1/22})s_{\lceil(1+\delta)k\rceil}-C_\delta e^{-c_\delta k}
       &\le Z_k\\
       &\le (1+C k^{-1/22})s_{\lfloor(1-\delta)k\rfloor}
                                             +C_\delta e^{-c_\delta k},\\
 \lim_{k\to\infty} Z_k&=z=d_0(1-p).
 \end{aligned}}\tag{1026}
$$
这里 $p=d(C_1)$。指数误差针对时钟错位和远离门槛的错判。普通区间给入口的相对误差仍是幂次。尤其这里没有从有限观测估出 $Z_k$ 的极限为零。

## 1　入口后的两种实际路径

令 $t=\tau_\mu(x),\ b=\psi_\mu(x),\ \mu=1/128,\ l=3k-t$。由 (1017)，给定任意充分小的固定 $\eta>0$，除去至多 $O_\eta(e^{-c_\eta k})$ 的普通样本比例，有
$$
 |t-k|\le\eta k,\qquad \ln b\le\eta k,\qquad |A_t-t/2|\le\eta k .
$$
对 (1017) 可取 $n=k$ 并把其中 $\epsilon$ 取为足够小的常数乘 $\eta$。此后 $l=(2+O(\eta))k$。

若 $h=H(b)\le l$，入 1 以前没有重复的输入，故
$0\le\Delta_h(b)\le\frac13(1+\ln(h+1))$。入 1 后两步严格交替，奇步数与半数之差至多半步。因此
$$
 A_l(b)-l/2=a h-\frac{\ln b+\Delta_h(b)}{\ln3}+O(1).
$$
这包含 $h=0$。若 $H(b)>l$，允许此后永不入主环。此前输入即使出现 2 也不影响奇步上界，所有奇输入至少为 3。由 $T^lb\ge1$ 得
$$
 A_l(b)-l/2\ge a_3 l-\frac{\ln b}{\ln(10/3)},\qquad
 a_3=\frac{\ln2}{\ln(10/3)}-\frac12.
$$
关键的严格间隔为 $2a_3>a$，例如 $a_3>0.075,\ a<0.131$。两种情形合并，
$$
 \boxed{\displaystyle
 \{H(b)>\lceil(1+\delta)k\rceil+1\}
 \ \subseteq\ \{3^{A_{3k}(x)}>6^k\}
 \ \subseteq\ \{H(b)>\lfloor(1-\delta)k\rfloor+1\}}\tag{1027}
$$
在上述保留样本上成立。先取 $\eta$ 足够小，使误差小于 $a\delta/2$ 和 $(2a_3-a)/2$ 乘 $k$，再令 $k$ 充分大吸收 $O(1+\ln k)$。两端包含关系分别使用未达时的正下界和已经到 1 时的上界，不能把任意长重复段的对数修正写成 $O(\ln k)$。

## 2　普通样本不需要重新配权

对两端入口集合用 (773) 的普通起点版本，$\epsilon_{X_k}\ll k^{-1/22}$，$X_k^{-0.046}$ 指数小。加上 (1017) 的例外比例就得到 (1026) 前两行。因 $s_j\downarrow z$，最后一行由夹逼得到。这也说明固定的其他比例可行。只要总读取长度为 $\lfloor(1+B)k\rfloor$ 且 $B a_3>a$，同样结论成立，(1025) 的中心项要换成新长度的一半。

**系统区别。** 对正号主环，任何固定的 $H(b)$ 只对末段造成有界偏移。对正号永久非主路径，奇输入至少为 3 已足以给严格的线性差，无需巨大低位覆盖。对 $3x+7237$，119 环上每圈 804 步、402 个奇输入，无法给出 $a_3$ 这样的严格正差。对 $3x-1$，1 是奇固定点，已经到 1 以后的中心化计数同样不会有界。这里没有将任一系统的入口后续替换为独立投币。
