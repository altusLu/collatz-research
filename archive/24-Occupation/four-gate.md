# XXIV　T421　在较长的速率入口上把四块指数接入式 (221)

[总览](README.md) · [四块计数](four-blocks.md) · [短时限的原入口](rate-gate.md) · [低区上界](low-repeat.md) · [指定子列](high-period.md)

本页另设
$$
 \mu=1/65536,\quad g=0.062,\quad m(x)=\lceil\log_2 x\rceil,\quad
 L_m=m+\lfloor m/3\rfloor,\qquad
 B'=\{x:T^i x> 2^{-\mu i}x\ (1\le i\le L_{m(x)})\}.
$$
记 $\tau'$ 为首次到达，$\psi'$ 为落点。令 $h'_j(b)=\sum_{\tau'(x)=j,\ \psi'(x)=b}1/x$。有
$$
 \boxed{\begin{aligned}
 \#(I\cap B')&\ll(1+|I|)^{1-g-0.00001},\\
 \nu'(b)&=\lim_j h'_j(b)\asymp 1/b\quad(b\in B',\ 3\nmid b),\\
 \nu'(b)&=0\quad (3\mid b\text{ 或 }b\notin B'),\qquad
 \left\|P_n-\sum_{j=1}^n U^j\nu'\right\|_2\ll1 .
 \end{aligned}}\tag{1109}
$$
$I$ 是任意实区间，$U$ 沿 $T$ 前推。这里不需对任何旧表更改入口定义。

## 1　逐项核对改动

* 在长不超过 $2^s$ 的区间内先数 $x>2^{s-1}$。至少可读 $L_s$ 步，每一步输入大于 $2^{s-1-\mu L_s}$，对数实修正为 $O(L_s 2^{-s+\mu L_s})$。于是 (1106) 可取 $D=\mu L_s+2$。较小起点逐档以同一方法计，取 $s=\lceil\log_2(1+|I|)\rceil$，得首行。
* $L_m$ 非减且每档至多增 2，(662) 的最短下降段证明逐点适用。特别在截停前倒数第 $i$ 个点高度至少为 $2^{\mu i}\psi'$，且 $\tau'(x)\le\mu^{-1}\log_2 x$。
* [式 (664)](rate-gate.md) 的证明只用速率和任意区间稀疏性，故得末行的表比较及 $\nu'(G)=d_0 d(G)$ 对不变集成立。[式 (667)–(668)](rate-weight.md) 的切点分别用上述速率和首行，仍有 $b|h'_j(b)-\nu'(b)|\ll e^{-c\ln^2(2+j)}$。单位下界可更直接地取原 (665) 中首次落在 $b\in B'$ 的路径。因 $B'\subset B_\mu$，在此以前未到原入口，当然也未到新入口。非单位仍只沿偶前驱。
* 逐入口的 (769)–(771) 用到的区间稀疏性、时限及相对收敛现已具备。因而 (773) 及 (1080) 均适用，分别有 $O(R^{-g})$ 的总尾误差及单位上双侧比较。$g$ 比实际节省小 $0.00001$，所以乘对数和取 $R^{1-\delta}$ 的小幅移位都可吸收。若只需 (1080)，用 (770) 的光滑下界及起点本身即可。

## 2　整表上界的数值变化

按 (1073)–(1078) 原样切开，写 $r=r_{n,R},\ k=5\lceil\log_2 R\rceil,\ \rho=\rho_k(R)$。对 $R\ge\max(3,n)$，
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\ll (1+r)\big(\rho^2+k/n+R^{-0.124}\big)
                          +n^{1.938}R^{-1.062}+n^{-1},\\
 R=n^2\quad&\Longrightarrow\quad
 \frac{\mathcal E_n}n\ll(1+r)\rho^2+r n^{-0.248}+n^{-0.186}.
 \end{aligned}}\tag{1110}
$$
同样可换成 (1097) 的 $Z(R)$。首行取 $R=\lceil n^{1.825}\rceil$ 时，孤立的高处项为 $O(n^{-0.00015})$。指数边界为 $1.938/1.062=323/177$。若只保留第一种 (1095) 的计分时钟，也能用 $g=0.062$，因为 (1082)–(1089) 的证明不变，且 $65536\log_2(n^2)=o(\sqrt n)$。

## 3　不另查重复的版本

沿用 [式 (782)](sample-occupation.md) 的等权全表 $Z_{n,R}^0$，每个起点仍走 $n$ 步，包括全部回访。对 $A=\mathcal E_n/n$ 或 $\mathcal E_n(2^n)/n$，
$$
 \boxed{\displaystyle
 |A-Z_{n,R}^0|\ll(1+\ln n)^{-1/22}(1+Z_{n,R}^0)
 \quad\begin{cases}
 R=\lceil n^{7.69}\rceil&\text{所有充分大层},\\
 R=\lceil n^{5.38}\rceil&n=v^3,\ v\text{ 如 (615)} .
 \end{cases}}\tag{1111}
$$
首行在 (781) 取 $L=\lfloor R^{0.00615}\rfloor$，则 $10\cdot0.00615<0.062$，$7.69(0.124+0.00615)>1$。次行取 $\lfloor v/2\rfloor$，$3\cdot5.38\cdot0.062>1$。其余按 (615) 和 (782) 移项、平方。此处的样本多于 (1110)，却无需把回访次数单独列为输入。两种上界都尚未给出式 (221) 所需的极限。
