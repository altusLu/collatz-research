# XXIV　T288　前缀筛通过数的精确渐近轮廓与取整振荡

[总览](README.md) · [全程前缀](ballot-wall.md) · [真实延长](ballot-extension.md) · [高档项](ballot-shell.md) · [有限余项](ballot-high.md)

以下给出 $N_n$ 自身的主项。保留 [T284](ballot-wall.md) 的记号，取固定无理数 $1/2<\rho<1$，$\gamma=1-H_\rho$。这里不需要 $\lambda\rho<1$，但与 (735) 合并时必须满足它。方法与随机游走的 Wiener–Hopf 分解有关，可参照[关于持续概率的综述第 4 页](https://www.math.univ-paris13.fr/~quentin.berger/documents/MAS2022.pdf#page=4)。下面只用有限字与形式级数。

## 1　唯一最小位置给出精确递推

令 $N_0=1$，$C_k=\sum_{j>\rho k}\binom{k}{j}$。有
$$
 \boxed{\displaystyle
 \sum_{n\ge0}N_n z^n=\exp\!\left(\sum_{k\ge1}\frac{C_k}k z^k\right),
 \qquad n N_n=\sum_{k=1}^n C_k N_{n-k}.}\tag{742}
$$
给每字权 $z^n u^a$。在任一字的部分和 $a_i-\rho i$ 的唯一最小位置切开。反读前一段则全部非空前缀严格为负，后一段全部严格为正，反向拼接唯一。故所有字的二元生成函数 $1/(1-z(1+u))$ 等于负、正两类字的生成函数之积，空字在两边均允许。取形式对数。正类对数的每个单项仍有 $a-\rho n>0$，因为这个条件对连接封闭，负类同理。只取正侧单项，置 $u=1$，即得指数公式。微分后比较系数得递推。

## 2　确定取整造成的非恒定因子

写 $r=(1-\rho)/\rho,\ u_n=2^{-H_\rho n}N_n$，
$$
 B(x)=\frac{r^{1-\{x\}}}{(1-r)\sqrt{2\pi\rho(1-\rho)}},\qquad
 G_\rho(x)=\sum_{j\ge0}u_j B(x-\rho j).
$$
这里 $\{x\}$ 取 $[0,1)$ 内的小数部分。则 $G_\rho$ 有界且下确界严格为正，并有
$$
 \boxed{\displaystyle
 N_n=\frac{2^{H_\rho n}}{n^{3/2}}
        \left(G_\rho(\rho n)+O_\rho(n^{-1/2})\right),\qquad
 \pi_n=\frac{2^{-\gamma n}}{n^{3/2}}
        \left(G_\rho(\rho n)+O_\rho(n^{-1/2})\right).}\tag{743}
$$
先用二项式首个合格项 $j_0=\lfloor \rho k\rfloor+1$。由 Stirling 公式对有界偏移 $j_0-\rho k$ 展开，
$$
 2^{-H_\rho k}\binom k{j_0}
   =\frac{r^{j_0-\rho k}}{\sqrt{2\pi k\rho(1-\rho)}}(1+O_\rho(k^{-1})).
$$
余下第 $i$ 个后继项相对首项的比至多 $r^i$，且与 $r^i$ 之差为 $O_\rho(r^i i(i+1)/k)$。这是把相邻项比 $(k-j)/(j+1)$ 与 $r$ 逐个比较，乘积相对损失至多各因子的相对损失和，超出 $k$ 的项按零计。因此
$$
 b_k=\sqrt{k}\,2^{-H_\rho k} C_k=B(\rho k)+O_\rho(k^{-1}).
$$
把 $z$ 从下方送到 $2^{-H_\rho}$，因 (742) 指数内的和为 $\sum b_k/k^{3/2}<\infty$，得 $\sum u_j<\infty$。特别地 $G_\rho$ 一致收敛，$u_0=1$ 给正下界。

把 (742) 改写成 $n^{3/2}u_n=\sum_{j<n}(1-j/n)^{-1/2} b_{n-j}u_j$。当 $j\le n/2$，右边这部分为 $O_\rho(1)$。当 $j>n/2$，若先前 $u_j\le A(j+1)^{-3/2}$，则这部分为 $O_\rho(A n^{-1/2})$。先取充分大的起始下标，再增大 $A$ 覆盖所有小值，归纳得到 $u_j\ll_\rho(j+1)^{-3/2}$。重新代入，后段为 $O_\rho(n^{-1/2})$。前段把 $(1-j/n)^{-1/2}b_{n-j}$ 换成 $B(\rho n-\rho j)$，误差由 $\sum_{j\le n/2}(j+1)u_j/n\ll_\rho n^{-1/2}$ 支付。补上 $G_\rho$ 的尾也只需同样代价。这证明 (743)。

## 3　为什么不能合并成单一常数

$B$ 在每个整数处向下跳，其余位置连续。由于 $\rho$ 无理，$j>0$ 对应的各项在 0 处连续且级数一致收敛，故 $G_\rho(0-)-G_\rho(0+)=B(0-)-B(0+)>0$。$\{\rho n\}$ 在两侧都可任意接近 0，故 $n^{3/2}2^{\gamma n}\pi_n$ **没有单一极限**。这与 (740) 按真实 $\pi_n$ 归一化后存在精确常数不冲突。

结合 (738)，在允许的 $t$ 范围内实际继续通过的比例等于
$$
 \boxed{\displaystyle
 2^{-\gamma t}\left(\frac n{n+t}\right)^{3/2}
   \frac{G_\rho(\rho(n+t))}{G_\rho(\rho n)}
       (1+O_\rho(n^{-1/2})).}\tag{744}
$$
例如当 $\lfloor\rho(n+1)\rfloor=\lfloor\rho n\rfloor$ 时，所有达标字的两种延长都达标，真实条件比例恰为 1。把每一步都替换为固定小于 1 的常数会在这些层上直接失败。
