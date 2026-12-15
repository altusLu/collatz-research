# XXIV　T293　每个压缩步恰好多一个奇输入，只有两种上升分支

[总览](README.md) · [首次平衡](critical-balance.md) · [新时钟](critical-time.md) · [临界核](critical-kernel.md)

沿用 (752)–(753)，$r=3/4$。令 $R(x)=\psi(Tx)$ 对 $x\in\mathcal P$ 成立，取 1 为吸收点。所有 $\mathcal P$ 点都是 $3\bmod4$，因为前两步都必须是奇输入。设
$$
 \mathcal U=\{u\ge1:4u-1\in\mathcal P\},\qquad
 x=4u-1,\quad y=R(x),\qquad 2k+1=1+\tau(Tx).
$$
当 $y\ne1$ 时写 $v=(y+1)/4\in\mathcal U$，记 $\mathcal R(u)=v$。当 $y=1$ 时标为终止。

## 1　精确的取整公式

从 $Tx$ 开始 $S_i(Tx)=S_{i+1}(x)-1\ge0$。每次回到零就重新用同一事实，故 (753) 之前的拼段中不能有单个负步，全部都是平衡段。其连接仍是平衡段，长 $2k$。若 $y\ne1$，有
$$
 \boxed{\begin{aligned}
 v&=\left\lceil\frac{3^{k+1}}{2^{2k+1}}u\right\rceil,\\
 k\ge1\quad&\Longrightarrow\quad
 \tfrac18\le v-\tfrac32 r^k u\le\tfrac{1-r^k}2<\tfrac12 .
 \end{aligned}}\tag{754}
$$
第一步 $Tx+1=(3/2)(x+1)$。随后对坐标 $z+1$ 而言，奇步是精确乘 $3/2$，偶步乘 $1/2$ 再加 $1/2$。若 $k\ge1$，平衡段最后一步必为偶步，给下端的 $1/8$。上端用 (751) 首行再加 1、除以 4。因为 $v$ 是整数，间距严格小于 1，故向上取整正好。$k=0$ 时没有误差。终止时左侧坐标是 $1/2$，不可取整后继续迭代。

## 2　两种上升和其余严格下降

$\mathcal U$ 中 $u\ge7$，小于 7 的六个候选按 (752) 直接算。于是
$$
 \boxed{\begin{array}{c|c|c}
 k&\text{非终止时必需的同余}&v\\ \hline
 0&u\equiv0\bmod2&3u/2\\
 1&u\equiv7\bmod8&(9u+1)/8\\
 k\ge2&\text{还有 (754) 的间距限制}&v<u
 \end{array}}\tag{755}
$$
$k=1$ 时唯一平衡字是 $10$，两端间距相等。$k\ge2$ 时 $v<(27/32)u+1/2<u$。要决定实际分支必须运行 (753) 的有限判定。表中同余是发生上升的必要条件，并非满足同余就一定上升。例如 $x=55$ 给 $u=14$，实际 $R(55)=47$，$k=2$。

上升分支的像分别属于 $v\equiv0\bmod3$ 和 $v\equiv8\bmod9$，两者不交。故只看上升边时，每个点至多有一个前驱。若连走 $l$ 个上升步，令分支串为 $\epsilon_1,\ldots,\epsilon_l\in\{0,1\}$，$j=\sum\epsilon_i$。该串对初值只允许一个模 $2^{l+2j}$ 的余数，因为指定一步消耗 1 位或 3 位，商上的乘子 3 或 9 均为奇数，下一段所需的余数可唯一提升。故
$$
 \boxed{\displaystyle
 \#\{u\le2^m:\ u\in\mathcal U,\ \text{前 }l\text{ 步均上升}\}
       \le 2^m(5/8)^l\quad(3l\le m).}\tag{756}
$$
把各串对应类的大小相加，使用 $1/2+1/8=5/8$。在实际 $\mathcal U$ 上未必取满这些类。对任意更长的上升段，不能把 (756) 在已经全部指定的低位上重复使用。

## 3　压缩后仍保留整条正轨道的归属

每个点先由 (753) 进入 1 或 $\mathcal P$，此后 $R$ 一次越过的段恰为首个 $\mathcal P\cup\{1\}$ 返回段。故额外周期给一个 $\mathcal R$ 周期，逃逸给一条无重复的无穷正路径，反向亦然。特别地，不能用纯字模型随机选择 $k$。下一页将这个压缩时钟的尾与 (221) 的原量直接比较。
