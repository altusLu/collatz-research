# XXIV　T435　先将两条轨道同时移至第 t 步，保留不同步相遇的全部质量

[总览](README.md) · [比值时限](relative-root.md) · [时差筛](relative-sort.md) · [单表上界](lag-energy.md)

以下 $t$ 随样本改变。为避免把不同步的两次见证直接相减，在无限正单位集合上先定义辅助顺序。对 $L\ge B$ 置 $D_L(r)=L(r^{1/32}-1)$，令
$$
 \boxed{\begin{aligned}
 y\preceq_{L,t} x\quad&\Longleftrightarrow\quad y\le x,\qquad
      T^{t+i}x=T^{t+j}y\ \text{对某 }0\le i,j\le D_L(x/y),\\
 b_{L,t}(x)&=\min\{y:y\preceq_{L,t} x\},\qquad
 \mathcal M_{L,t}=\{x:b_{L,t}(x)=x\}.
 \end{aligned}}\tag{1144}
$$
$t$ 是两端共用的一段，后面的 $i,j$ 仍分别计费。若再有 $T^{t+a}y=T^{t+d}z$，则 $T^{t+i+a}x=T^{t+j+d}z$。因此传递性成立，合并时不需要每次增加一个 $t$。这个定义没有将 $T$ 的同一步从等号两边约去。

## 1　有限的时差检验一定不会删掉真代表

若 $b\in\mathcal M_{L,t}$ 且 $H(b)>t+h_Y,\ b\le R$，则 $b\in\mathcal G_{R,t}$。确实，(1135) 允许的每个见证再前移 $t$ 步就给 (1144)，故 $\mathcal M_{L,t}\subset\mathcal M$。按 (1139) 前的论证已知 $b\in\mathcal B_{R,t}$。若短时内 $T^i b=T^j y$，$i,j\le t$，并满足时差检验，则将两边一起前移 $t-\min(i,j)$ 步，得到
$$
 T^{t+(i-j)_+} b=T^{t+(j-i)_+}y,\qquad |i-j|\le D(b/y)\le D_L(b/y).
$$
这与代表的最小性矛盾。

取 $L=B$，所有非主环点在 (1144) 下的代表仍在同一分量，且不大于原点。用 (1140) 的证明，按 $(T^t b,i-j)$ 分组，每组仍至多一个周期点。故
$$
 \boxed{\displaystyle
 \sum_{\substack{x\le R\\x\text{ 为非主周期点}}}1/x
      \le(1+2B/31)G\le4cG,\qquad
 \ell_C\ge P_G.}\tag{1145}
$$
这里 $P_G$ 为 (1129) 右端将 $V^*$ 换成 $G$ 的最小整数。若 $G=0$，第一项为零。周期下界没有因同时移位而多付一个 $t$。

## 2　非周期源必须另作估计

改取 $L=B+48t$，置 $K=1+t$，$b(x)=b_{L,t}(x)$，$\omega_t=(b_{L,t})_*\nu$，其中 $\nu$ 是 (1136) 前的固定入口权。则
$$
 \boxed{\begin{aligned}
 \omega_t(b)&\ll K^{2-g}/b,\qquad
    \sum_{b>R}\omega_t(b)\ll R^{-g},\\
 \sum_x\nu(x)\big(t+D_L(x/b(x))\big)&\ll K .
 \end{aligned}}\tag{1146}
$$
常数一致于 $t$。第三式用 $D_L(x/b)\le Lx^{1/32}$ 和 $g>1/32$。第二式用 $b(x)\le x$。第一式正是不能将汇合前的其他源丢掉的地方。

固定 $b=b(x)$、$F=2^h,\ Fb\le x<2Fb$ 和 (1144) 的一份见证。因
$D_L(2)\ge48t(\ln2)/32\ge t$，两条见证路径上的每一点都大于 $b/2$。否则第一条在位置 $a$ 有 $w\le b/2$，则
$$
 D_L(x/w)\ge D_L(x/b)+t\ge a .
$$
由 $T^a x=w$ 再同时前移 $t$ 步，可以删到 $w$。若第二条在位置 $a$ 有 $w\le b/2$，就用 $T^{t+i}x=T^{t+j-a}w$，两端时刻都不超过 $D_L(x/w)$，再前移 $t$ 步即可。两者都矛盾。只用 $L=B$ 而让 $t$ 任意大时，此处不能保证该高度下界。

两边总时长均为 $O(K F^{1/32})$。若 $b<K F^{1/32}$，原入口尾界给出
$\ll b^{-1}K^{1-g}F^{-g+(1-g)/32}$。否则 (1137) 证明中对数修正至多 $O(KF^{1/32}/b)=O(1)$，时差有 $O(KF^{1/32})$ 种，每种只需常数个奇步数差，每个区间长 $O(KF^{1+1/32})$。仍用**原**入口的局部稀疏性，所得质量至多
$C K^{2-g}F^{-329/160000}/b$。对 $h$ 求和即得 (1146)。两个辅助顺序的全部真代表都在同一张可计算的短时表内，故可分别用于周期和一般源。
