# XXIV　T255　由真实逆链构造入口权重的对数放大

[本轮总览](README.md) · [倒数上界](entrance-weight.md) · [逆链下界](entrance-floor.md) · [整数核验](checks/stopped.py)

[式 (637)](entrance-weight.md) 的两端相差三次对数。**不能对所有单位截停点一律用 $O(1/b)$ 作上界。** 以下构造同时保持 $b\equiv3\bmod4,\ b\equiv1\bmod3$，故即使加上 (648) 的开头模条件，仍有这个障碍。

令 $\lambda=\log_2 3$。任给固定 $0<\beta<1-6/(5\lambda)$，对每个充分大的整数 $m$，都有
$$
 \boxed{\displaystyle
 \#\left\{b\in B^\times\cap I_m:
   b\equiv7\bmod12,\ w(b)\ge c_\beta m/b\right\}
 \gg_\beta 2^{(1-6/(5\lambda)-\beta)m}.}\tag{659}
$$
没有声称这些点都在 $\mathcal M$，更没有声称它们不到 1。

## 1　用低二进制位保证截停

写 $X=2^m,\ L=\lfloor\beta m\rfloor,\ s=\lceil l_m/\lambda\rceil$，$l_m=m+\lfloor m/5\rfloor$。取
$$
 7X/8<b\le X,\qquad b\equiv-1\pmod{2^s}.
$$
头 $s$ 步为全奇输入，$T^s b+1=(3/2)^s(b+1)$。剩余各步即使每步都折半，至 $l_m$ 仍至少为 $3^s b/2^{l_m}\ge b$。所以 $b\in B$。

## 2　用低三进制位保持长逆链始终在同一高度量级

令 $a_0=a_1=0$，$a_j=1+\lfloor(j-2)/\lambda\rfloor$ 对 $j\ge2$。从 $z_0=b$ 开始，按 $a_j-a_{j-1}$ 为 0 或 1，分别置
$$
 z_j=2z_{j-1},\qquad
 z_j=(2z_{j-1}-1)/3 .
$$
每次选第二支恰新指定 $b$ 的一个三进制位。事实上已走完 $j-1$ 步时，$z_{j-1}=(2^{j-1}b-C)/3^{a_{j-1}}$，使它改变 $2^{j-1}$ 的倍数只需改变 $b$ 的 $3^{a_{j-1}}$ 倍数。故总共指定唯一一个模 $3^{a_L}$ 的类。第 2 步给 $3\mid 4b-1$，所以 $b\equiv1\bmod3$。合法的第二支原像必奇。

写 $u_j=2^j/3^{a_j}$。对 $j\ge2$ 有 $4/3\le u_j<4$，$u_1=2$。每次奇逆步所减 $1/3$ 传递到末尾的倍率是 $u_j/u_i\le3$，故 $0\le u_j b-z_j\le j$。于是
$$
 X<z_j\le4X\qquad(1\le j\le L).
$$
它们都在 $L$ 步内到达 $b\le X$，所需时间小于自身降档预算。因此 $z_j\notin B$，且都在到达 $b$ 以前不重复。两个模条件由互素性相容，模数 $2^s3^{a_L}\ll 2^{(6/(5\lambda)+\beta)m}$，故在给定区间内已有 (659) 右边那么多个整数。

## 3　另一个前驱逐步贡献

由 $Q=VQ$，每个奇逆步除了 $z_j$ 以外，还有前驱 $2z_{j-1}$。因为此时 $z_{j-1}\equiv2\bmod3$，另一个前驱是偶单位，不在 $B$，由 (634) 它的 $Q$ 至少为 $c/(2z_{j-1})$。因此
$$
 w(b)=Q(b)\ge Q(z_L)
       +\sum_{a_j>a_{j-1}}\frac{c}{2z_{j-1}}
       \gg a_L/X\gg_\beta m/b .
$$
这里使用的是实际整数的另一条支路，不能只看该点模 3 的单次选择。构造说明同时存在长正向升段、长近临界逆段以及许多侧支输入。尚未把三次对数与这一次对数之间的差距消掉。

[证书表](checks/spikes.csv) 在 $\beta=1/8$ 时列出 48 至 1024 位的十档构造。48 位的同余类在所选区间有 19 个解，最小为 246909079912447。每档核验两个端点的正向、逆向和全部侧支，解数由等差类直接计算。它不对 $c_\beta$ 作数值估计。
