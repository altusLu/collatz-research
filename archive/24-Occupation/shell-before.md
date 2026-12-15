# XXIV　T357　同一时刻的普通整数中，尚未到入口的部分不会产生临界碰撞

[总览](README.md) · [截停恒等式](stopped.md) · [中心格](center-row.md) · [未筛选碰撞](shell-pairs.md)

令 $B=B_{1/128}$，$\tau=\tau_{1/128}$。对所有正整数 $y$ 和整数 $s$ 记
$$
 Q_t(y,s)=\sum_{\substack{T^t x=y,\ \tau(x)\ge t\\ S_t(x)=s}}\frac1x,
 \quad Q_t(y)=\sum_s Q_t(y,s),\qquad
 e_t(y,s)=Q_t(y,s)-\tfrac12\big(Q_{t-1}(y,s-1)+Q_{t-1}(y,s+1)\big)
$$
其中 $e_t$ 只取 $t\ge1$。$Q_0(y,s)=1_{\{s=0\}}/y$。允许在最后一步恰入 $B$。则有
$$
 \boxed{\begin{aligned}
 \left\|\sum_s|e_t(\cdot,s)|\right\|_2&\le C\eta(t),\\
 M(y)&=\frac1y+\sum_{t\ge1}(1+t)^3\sum_s|e_t(y,s)|\in\ell^2,\qquad
 \sup_s Q_t(y,s)\le\frac{C M(y)}{\sqrt{1+t}}.
 \end{aligned}}\tag{922}
$$
此处 $\eta(t)=e^{-c\ln^2(2+t)}$。目标 $y$ 在入口外也要计，不能用 (899) 对全体末点求和。

## 1　把确定的奇步数带到截停算子内

在 (622) 的 $V$ 中给每次前移同时加上该步的符号 $2\,1_{\rm odd}-1$，记作 $\mathcal V$，它在位置与符号的联合一次范数中为压缩。逆添偶前驱没有误差，逆添奇前驱只在符号 $+1$ 上给
$$
 k(y)=\frac{3\,1_{\{y\equiv2\bmod3\}}}{2y-1}-\frac1{2y}
      =\frac{3\,1_{\{y\equiv2\bmod3\}}-1}{2y}+O(y^{-2}).
$$
因此 $e_{i+1}=\mathcal V^i(k\delta_{+1}-\mathcal U(v_B\delta_0))$，其中 $\mathcal U$ 是无截停的带符号前移，$v_B=1_B/y$。这是按**起点多走一步**比较，不能在未知的最后一步平均。

对 $k$ 先切 $I_l=(2^{l-1},2^l]$。写 $a=\lfloor\sqrt l\rfloor$。当 $i\ge a$，(624) 第 3 节的短段论证在**联合一次范数**仍给 $O(\eta(l))$。理由是其中的 (582) 已在每个总奇数步数上取绝对值，在固定总步数时该数决定最后符号和。区间端点的丢失、分母误差、提前遇到 $B$ 的删项均直接取绝对值。此后 $i-a$ 步用联合一次范数压缩。当 $i<a$，固定末点的全部符号格的绝对和至多为逐源绝对值的推送，故其二范数至多 $C2^{i/2}2^{-l/2}$。又 $i>128l$ 后该档完全消失。对 $l$ 求尾即得首项所需上界。单点 1 另计。对 $\mathcal U(v_B\delta_0)$，由 (663) 每档一次范数 $O(2^{-0.046 l})$，且只存活 $O(1+l)$ 步。合并得 (922) 第一行。

将递推展开为 $p_t(s)/y+\sum_{j\le t,u}p_{t-j}(s-u)e_j(y,u)$。用 $j\le t/2$ 时 $\sup p_{t-j}\ll(1+t)^{-1/2}$，较晚项直接用 $M$ 的权即可。由三角不等式 $M$ 平方可和。在任一固定稀疏集上还可用 (623) 的一次范数版本，以下只需二范数。

## 2　一个固定倍率区间只涉及常数个末格

固定 $D>1$。取任意实数 $X\ge1$ 和整数 $t\ge1$。对 $X<x\le DX,\ \tau(x)\ge t,\ T^t x=y$，有
$$
 \ln(x/X)=\ln(y/X)+d_0 t-a S_t(x)-\Delta_t(x),\qquad
 a=(\ln3)/2,\quad 0\le\Delta_t(x)\le C_{1/128}.
$$
末个界可将路径续到实际入口再用 (667)，不要求当前 $y$ 本身是入口。固定 $y$ 只可能有 $O_D(1)$ 个符号格。因此
$$
 \boxed{\displaystyle
 \sum_y\left(\frac{\#\{X<x\le DX:\tau(x)\ge t,\ T^t x=y\}}{X}\right)^2
       \ll_D \frac1{1+t}.}\tag{923}
$$
同一结论对区间内任一绝对值至多 $D/x$ 的权成立。在 $t\asymp m^2$ 的时刻，这是 $O_D(m^{-2})$，比后续逃逸分量若存在时产生的 $1/m$ 小一阶。这里从未把固定前缀后面的奇偶位当成独立抽取。
