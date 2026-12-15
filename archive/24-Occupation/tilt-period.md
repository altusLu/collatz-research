# XXIV　T430　同一张短时表内，每个末点只付一次，就能限制未知环长

[总览](README.md) · [短时表](tilt-push.md) · [高处环长](high-period.md) · [整表估计](tilt-direct.md)

沿用 (1126) 的 $c,Y,R,t,V^*_{R,t}$。记 $a_j$ 为满足 $3^{a_j}<2^j$ 的最大整数。定义
$$
 \boxed{\begin{aligned}
 d_j&=1-3^{a_j}/2^j,\qquad
 P(R,t)=\min\left\{j\ge1:
       d_j<\frac{a_j}{3R}+\frac{4c}{3}V^*_{R,t}\right\},\\
 O\text{ 为非主周期轨道}\quad &\Longrightarrow\quad |O|\ge P(R,t).
 \end{aligned}}\tag{1129}
$$
这是正有理数比较。由于 $a_j\to\infty,\ d_j<1$，最小值存在。若只用到时钟 $n$，可在 $j=n$ 后结束，尚未找到则已知 $P>n$。可将 $P$ 与已有全局周期下界取大。这里并没有要求这个周期位于 $R$ 以上，也没有要求先枚举其轨道。

## 1　环上的正向最小位置仍在同一圈内

取非主环 $O$，长度 $\ell$，奇输入数 $a$。环上都是模 3 单位，因为每圈有奇步，奇步输出为单位，单位前向封闭。各点都大于 $Y$。用 (1127) 证明中 $M_i$ 的高度下界，有 $M_i(x)\ge 2^{i/(2c)}T^ix/x\to\infty$，故可取所有时间的唯一最小位置 $i=i(x)$。令 $b=T^i x$，则 $M_e(b)>1$ 对每个 $e\ge1$ 成立，并且 $x\ge 2^{i/(2c)}b$。若 $x\le R$ 则 $b\le R$，所以 $b\in\mathcal B_{R,t}\cap O$。

固定 $b,i$，在所有周期点的并集上至多有一个 $x$，因为每个环上 $T$ 为置换，不同环不交。再用同一理由，$T^t$ 在全部这些 $b$ 上也是单射。令 $\mathcal O$ 为任意一批不同的非主环，$\Delta_O=\ell\ln2-a\ln3$。则
$$
 \boxed{\begin{aligned}
 \sum_{O\in\mathcal O}\ \sum_{\substack{x\in O\\x\le R}}\frac1x
 &\le \frac{V^*_{R,t}}{1-2^{-1/(2c)}}\le 4c V^*_{R,t},\\
 \sum_{O\in\mathcal O}\left(\Delta_O-\frac{a(O)}{3R}\right)_+
 &\le \frac{4c}3 V^*_{R,t}.
 \end{aligned}}\tag{1130}
$$
第一行用 $1-2^{-u}\ge u/2$ 对 $0\le u\le1$，后者由凹性得到。第二行用 $\Delta_O=\sum_{x\in O,\ x\ {\rm 奇}}\ln(1+1/(3x))$。大于 $R$ 的每个奇点付 $1/(3R)$，较小者由首行控制。对单圈有 $a\le a_\ell,\ d_\ell\le1-3^a/2^\ell<\Delta_O$。故 (1129) 成立。即使很多候选同步汇合，也只要在各自的末点格上保留**最小起点**。这一点来自周期点的单射性，不适用于 (1128) 的一般源。

## 2　在有理逼近分母处的可见门槛

对任一既约分数 $u/v$ 满足 $|u/v-\log_2 3|<1/v^2$，取 $R=v^2$。对 $1\le j\le v/2$，按 (1114) 前的证明有
$j-a_j\log_2 3\ge1/(2v)$。因此 $d_j\ge1/(4v)$，而 $a_j/(3R)\le1/(6v)$，得到
$$
 \boxed{\displaystyle
 V^*_{v^2,t}\le\frac{1}{16cv}
 \quad\Longrightarrow\quad P(v^2,t)>v/2 .}\tag{1131}
$$
这条数值条件不含未算出的常数，不需要把任何起点实际走到 $v/2$ 步。若希望免去按末点分组，用 $V$ 代替 $V^*$ 即可，所得门槛较强。门槛失败并不表示检测到了一圈。

不使用 (1131) 的简化也可以逐个 $j$ 检验 (1129)。还可将 $d_j$ 换为 $\sum_{i=1}^h d_j^i/i$，因为这是 $-\ln(1-d_j)$ 的严格下界。正部求和保证许多假想短环不能各自重复使用同一组低点。
