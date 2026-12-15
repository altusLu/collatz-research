# XXIV　T242　在首个未按时降档的点截停，时间误差可求和

[本轮总览](README.md) · [下降失败点](six-blocks.md) · [有符号列](relative-descent.md) · [固定正源](entrance-law.md) · [相交上界](square-tail.md)

[式 (453)](positive.md) 已把随前移长度改变的正源分离出来。本页要把正源**固定为同一份**，并让它支撑在稀疏、逐点可判定的集合。继续用 $U$ 表示沿 $T$ 推送，$v(x)=1/x,\ \kappa=Uv-v$。

## 1　每条轨道在有限时间内遇到这批点

取 $I_m=(2^{m-1},2^m]$，$m\ge1$，$l_m=m+\lfloor m/5\rfloor$，令
$$
 B=\{1\}\cup\bigcup_{m\ge1}
   \{x\in I_m:T^j x>2^{m-1}\quad(1\le j\le l_m)\}.
$$
集合 $B$ 是 [式 (590)](six-blocks.md) 的 $\mathcal B_m$ 之并再加 1。$B$ 中全是奇数。令 $\tau(x)=\min\{i\ge0:T^ix\in B\}$，$\psi(x)=T^{\tau(x)}x$。对 $x\in I_m$ 有
$$
 \boxed{\begin{gathered}
 \tau(x)\le\sum_{j=1}^m l_j\le m(m+1),\qquad \psi(x)\le2^m,\\
 \psi(x)=b\quad\Longrightarrow\quad
         T^i x>b/2\quad(0\le i\le\tau(x)),\\
 \#(B\cap[1,X])\ll X^{1-g_6-\epsilon_0}
             \quad(g_6=0.0571,\ \epsilon_0>0).
 \end{gathered}}\tag{621}
$$
**证明。** 若 $x\notin B$，在 $l_m$ 步内必到下档。到下档前不可能遇见严格更高档的 $B$ 点，否则从那个点到这次降档所用步数小于等于它自己的预算，与它属于 $B$ 矛盾。故或已在本档截停，或从更低档继续，归纳得前两项。对路径中任一时刻重用它，得到中间一行，包括 $b=1$。最后由 (587) 的证明，(589) 是严格不等式，可固定足够小的 $\epsilon_0>0$ 后仍吸收 $o(m)$。对各档相加即可。这里截停不等于已到 1。

## 2　截停以前的推送

定义 $Vf=U(1_{B^c}f)$。与 [T138](loss.md) 的损失算子不同，这里只在 $B$ 上完全截停。写
$$
 Q_i=V^i v,\quad h_i=1_B Q_i,\quad v_B=1_B v,\qquad
 Q_{i+1}-Q_i= V^i\kappa - V^i Uv_B .
 \tag{622}
$$
于是 $Q_i(y)$ 收入 $\tau(x)\ge i,\ T^i x=y$ 的倒数和，$h_i$ 只收入 $\tau(x)=i$。有固定非负 $Q\in\ell^2$，对任意 $\rho\in(0,1),\ K\ge1$ 及 $\#(S\cap[1,Y])\le K Y^{1-\rho}$，一致有
$$
 \boxed{\displaystyle
 \|Q_i-Q\|_2+\sum_{y\in S}|Q_i(y)-Q(y)|
 \ll_{\rho,K} \exp[-c_\rho\ln^2(i+2)].}\tag{623}
$$
$S$ 可取 $B$、全体周期点，也可为任一正向轨道上互异点的集合。最后两者的稀疏性由 [式 (444)](moving.md) 的下降吸收证明，单条路径也可在首次重复以前截开，再加整圈。对一条不重复的有限前段，末尾在每个档内至多多出 $l_m$ 个可能越过末端的点，按 $2^{-m(1-g)}l_m$ 求和仍有界。

## 3　先证双重绝对收敛

写 $\kappa_m=1_{I_m}\kappa$。对充分大 $m$ 取 $a=\lfloor\sqrt m\rfloor$，$X=2^{m-1}$。先有
$$
 \|U^a\kappa_m\|_1\ll e^{-c\ln^2(m+2)} .
$$
具体地，在 [式 (582)](relative-descent.md) 用 $a$ 代替该页的 $b$。对任意子区间 $J\subset I_m$，检验 $d(x)=3\,1_{\{x\equiv2\ (3)\}}-1$ 在每个末点的和。固定奇步数 $s$ 和末点 $z$，将 $x\in J$ 换成 $2^a3^{-s}z\in J$，合计至多 $O(2^a)$ 个边界源。此时可用完整的列 $D_{a,s}(z)$，每个模 $3^{s+1}$ 余数至多 $1+X/2^a$ 个实际 $z$。对 $z$ 取绝对值后再按 $s$ 上界，(582) 给 $\ll Xe^{-c\ln^2(m+2)}$。对 $1/(2x)$ 分部求和，再加 $O(X^{-1})$ 的分母修正即得。

前 $a$ 步提前经过 $B$ 的绝对源质量至多
$$
 \frac{C}{X}\sum_{j<a}2^j\#\{b\in B:b\le(2X+1)(3/2)^j\}
 \ll 2^{-g_6 m+O(\sqrt m)}.
$$
于是对 $i\ge a$，$\|V^i\kappa_m\|_1\le\|V^a\kappa_m\|_1\ll e^{-c\ln^2(m+2)}$，因 $V$ 是一次范数压缩。对 $i<a$，二范数用每点至多 $2^i$ 个原像，得 $\|V^i\kappa_m\|_2\ll 2^{i/2}X^{-1/2}$。在 $S$ 上的一次范数用上面的提前经过计数把 $B$ 换成 $S$，只取第 $i$ 项，至多 $O_K(2^{-\rho m+O(\sqrt m)})$。

由 (621)，$i>m(m+1)$ 时 $V^i\kappa_m=0$。因此
$$
 \boxed{\displaystyle
 \sum_{i\ge0}\left(\|V^i\kappa_m\|_2+
   \sum_{y\in S}|V^i\kappa_m(y)|\right)
       \ll_{\rho,K} e^{-c_\rho\ln^2(m+2)}.}\tag{624}
$$
第 1 点单列。这里是先对同档同一末点同一时刻消项，再对档、时刻和稀疏集取绝对值。不能对每个源一开始就取绝对值。

## 4　时间也可作截断变量

取 $i$ 大，若 $j\ge i$ 且 $V^j\kappa_m$ 有贡献，则 $m\gg\sqrt i$。把 (624) 对这些档求和给 (623) 右端。对 $V^j Uv_B$，$b\in B\cap I_m$ 前移一次至多进入 $I_{m+1}$ 的高度，故仍须 $m+1\gg\sqrt i$，每个 $b$ 至多计 $O((m+2)^2)$ 次。用 (621) 的倒数尾，所有 $j\ge i$ 的一次范数之和 $\ll e^{-c\sqrt i}$。由 (622) 求尾得 (623)，$v$ 自身平方可和且在任一这种 $S$ 上绝对可和。$i$ 较小时调常数。

[式 (476)](variation.md) 给一般首达层按源大小的绝对收敛。当截停点稀疏且有 (621) 的有限时限时，这里还给了**按时间**的超多项式尾。下一页用它抽出一份与时钟无关的正源。
