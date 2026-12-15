# XXIV　T182　两支乘积的双重绝对收敛与原量二阶差

[本轮总览](README.md) · [首达总变差](variation.md) · [环外增量](mergers.md) · [乘积判据](first-pairs.md) · [有限窗口](forward-pairs.md)

记 $a_k=2k+1,\ b_k=6k+4$，$k\ge1$。在这些点上定义交换 $s(a_k)=b_k,\ s(b_k)=a_k$，其余点不定义，涉及这些点的 $h(s(y))$ 一律读成零。用 $f_n(y)$ 表示首达层，置
$$
 A(y)=\frac1y+\sum_{n\ge0}|\nabla f_n(y)|.
$$
则 $A\ge f_n,m$，且
$$
 \boxed{\displaystyle
 \sum_{k\ge1}A(a_k)A(b_k)<\infty,\qquad
 \sum_{z\in\Gamma} A(z)<\infty .}\tag{478}
$$
这里 $\Gamma$ 是全体周期的环外直接入口。第一式允许将两个 $A$ 分别展开，**两个时间独立求和**。这是关于求和指标的自由度，与后续奇偶位的独立性无关。

## 1　沿任一条轨道，另一支的前驱可以重复几次

用 [式 (475)](variation.md) 定义
$$
 \|h\|_*=\sup_{w\,\text{满足 (475) 且 }D=1}
                  \sum_y w(y)|h(y)|.
$$
下文的 $\gamma=1-g$ 满足 $1/2<\gamma<1$。由 (476)，并对 $1/y$ 按倍增段使用 (475) 第二式，$\|A\|_*\ll1$，且 $\|1_{\{y>R\}}/y\|_*\ll R^{-g}$。

**一条轨道的空间计数。** 任意起点 $x$ 均有 $\sum_{y\in\mathcal R(x)} y^{-\gamma}\ll1$。若轨道不重复，见 [式 (444)](moving.md)。若有入环前的尾段和整个周期，对每个 $j$，$T^j$ 在不同点集 $\mathcal R(x)$ 上重数至多 $j+1$。环外末点最多一个原像，环上末点除一个环内原像外，只有入环前最后 $j$ 个尾点有资格。故在 [式 (432)](budget.md) 的证明中，将成功项的吸收系数改成
$\sum_{m\ge m_*}m^{-4\gamma}\sum_{j=1}^{l_m}(j+1)$，它仍可取到小于 $1/2$。余下失败点照旧。特别地，$\#(\mathcal R(x)\cap[1,Y])\ll Y^\gamma$，常数与 $x$ 无关。

**另一支的重数。** 令 $S_x=\{s(y):y\in\mathcal R(x),\,s(y)\ \text{有定义}\}$。因 $s$ 单射，且 $y$ 与 $s(y)$ 之比在 $[1/4,4]$ 内，$\#(S_x\cap[1,Y])\ll Y^\gamma$。对任意 $u$ 还有
$$
 \#(S_x\cap\mathcal R(u))\le3.
$$
分三组看。若 $Ty$ 非周期，另一支 $s(y)$ 的前驱集随 $\mathcal R(x)$ 上的 $y$ 两两不交。一旦从某个 $s(y)$ 走到 $Ty$，以后只走同一条后缀，不会再从另一支进入其上的非周期点，也不可能返回先前的非周期点。若 $y$ 非周期而 $Ty$ 周期，这在一条轨道上至多一次。若 $y$ 已在环上，另一支必在 $\Gamma$，另一条轨道至多经过一个这样的入口。

## 2　两次使用同一个限额

因此 $1_{S_x}$ 满足 (475) 且 $D\ll1$。又 $1_{\{y\le Y\}}$ 满足 (475) 且 $D\ll Y^\gamma$，第一式用上面的单轨道计数，第二式用 $\min(Z,Y)\le Y^{1-\gamma}Z^\gamma$。所以任意 $h$ 满足
$$
 \sum_{y\in\mathcal R(x)}|h(s(y))|\ll\|h\|_*,
 \qquad
 \sum_{y\le Y}|h(s(y))|
     \le\sum_{z\le4Y}|h(z)|\ll Y^\gamma\|h\|_* .
$$
将 $w(y)=|h(s(y))|$ 再用于另一个函数 $u$，得到
$$
 \boxed{\displaystyle
 \sum_{k\ge1}\big(|u(a_k)h(b_k)|+|u(b_k)h(a_k)|\big)
          +|u(4)h(4)|\ll\|u\|_*\,\|h\|_*.}\tag{479}
$$
点 4 可单独用单点指标。取 $u=h=A$ 即得 (478) 第一式。对第二式，$1_\Gamma$ 满足 (475)，因为一条轨道至多经过一个入口，且 $z\in\Gamma,\ z\le Y$ 时 $Tz$ 是不超过 $2Y$ 的周期点，原像至多两个，故由 (432) 完成计数。

## 3　对原量的后果

令 $W_n=2\sum_{k\ge1}f_n(a_k)f_n(b_k)-f_n(4)^2$，$W=\lim_n W_n$ 为 [式 (466)](first-pairs.md)。则
$$
 \boxed{\begin{aligned}
 \sum_{n\ge0}\sum_{k\ge1}
       |\nabla(f_n(a_k)f_n(b_k))|&<\infty,\\
 \sum_{n\ge0}|\nabla W_n|+
 \sum_{n\ge0}|\nabla^2\mathcal E_n^{\rm off}|&<\infty .
 \end{aligned}}\tag{480}
$$
第一行由乘积差分后取绝对值，对 $n$ 的和至多为 $2A(a_k)A(b_k)$。同理，$f_n(y)^2$ 的总变差至多 $2A(y)^2$。在 [式 (463)](mergers.md) 里，只出现非周期点上的 $P_n=f_n$，故可直接代入 (478)。若没有额外周期，则原量本身即 $\mathcal E_n^{\rm off}$。一般情形不能把环内反复绕圈的 $P_n$ 用 $A$ 支配。

对 [式 (473)](alignment.md) 还得到 $\sum_{k\in\mathcal K_1}d_k^{-1}\sum_{n\ge0}|F_n(k)-F_{n-d_k}(k)|<\infty$，因长度为 $d_k$ 的平移差可拆成相邻差，另计初值。没有得到去掉 $d_k^{-1}$ 后仍可和。

(478)–(480) 允许在 $W$ 中按两个时间分别展开首达层的差分，或沿任意一条时间子列逼近。仅有绝对收敛还不能确定 $W\le0$。下一页将大源的贡献改写成有限正向计算，保留同一个误差控制。
