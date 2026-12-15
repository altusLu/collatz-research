# XXIV　T418　固定二进制高度档和首次到 1 的步数，奇步数只能有一个值

[总览](README.md) · [首次实修正](sharper.md) · [负尾](negative-test.md) · [整数超线检验](small-count.md) · [全表核验](square-test.md)

设 $2^{l-1}\le x<2^l,\ H(x)=h<\infty$，令 $a=A_h(x)$。**上端点不含，幂点在下一档。** 取 $d=h-l+1$。有
$$
 \boxed{\begin{aligned}
 d&\ge0,\qquad 3^a\le2^d<\frac{242}{81}3^a<3^{a+1},\\
 a&=\left\lfloor d\frac{\ln2}{\ln3}\right\rfloor,\qquad
 S_t(x)=2a-h+((t-h)\bmod2)\quad(t\ge h).
 \end{aligned}}\tag{1100}
$$
由 (399) 对首达 1 使用，$x3^a\le2^h<(121/81)x3^a$。两边除以 $2^{l-1}$，关键是 $2\cdot121<3\cdot81$。取得 $a$ 只需整数比较。$h=0,1$ 同样成立。最后用到达后的交替补入奇偶格。若不知道首达前修正的一致上界，只用 $O(\ln h)$ 得不到此处的唯一性。

## 1　同一格还有横向和纵向限制

定义
$C_{l,h}=\#\{2^{l-1}\le x<2^l:H(x)=h\}$，无解时为零。记 $a=\lfloor\log_3(2^d)\rfloor,\ v=2^h/3^a$。则 $d\ge0$ 时
$$
 \boxed{\begin{aligned}
 x&\in[2^{l-1},2^l)\cap((81/121)v,v],\\
 C_{l,h}&\le\min\left\{\binom h a,\
 \left(\min(2^l-1,\lfloor v\rfloor)
      -\max(2^{l-1}-1,\lfloor81v/121\rfloor)\right)_+\right\},\\
 C_{l+1,h+1}-C_{l,h}
    &=\#\{2^l\le x<2^{l+1}:x\ {\rm 奇},\ H(x)=h+1\}.
 \end{aligned}}\tag{1101}
$$
固定输入字和末点 1 至多有一个原像，故有二项系数界。最后一行把所有偶起点除以 2，$d$ 不变。按给定 $d$ 向上走，计数不减。给定 $h$ 时所有起点都不超过 $2^h$，包括唯一的最大者 $2^h$。没有把未见过的首次层当作空层。

## 2　一次统计回读不同的检验

对 $R=2^L$，汇集 $l\le L$ 上的各格，再另加 $(x,h,a)=(R,L,0)$。记得到的 $(h,a)$ 计数为 $c_{h,a}$，允许有尚未到达的起点。写 $E_t(h,a)=2a-h+((t-h)\bmod2)$，则
$$
 \boxed{\begin{aligned}
 R\rho_j(R)&=R-\sum_{h\le j+1,a}c_{h,a},\\
 R Z(R)&=R-\sum_{\substack{h\le 5L,\ a\\25E_{5L}(h,a)\le L}}c_{h,a},\\
 \#\{x\le R:H(x)\le N,\ S_N(x)\le-q\}
 &=\sum_{\substack{h\le N,\ a\\h-2a\ge q}}c_{h,a}
       \qquad(N=\lfloor\beta L\rfloor,\ q\ge1,\ q\equiv N\bmod2).
 \end{aligned}}\tag{1102}
$$
第一行用 $\{1,2\}$ 的闭合，第二行用 (1097)，末行用 [T402 的首达条件](negative-test.md) 和 (1100)。末行故意保留 $H\le N$。在 $N<102225496$ 时由 (325)–(327) 及 (399)，$H>N$ 的路径在该段没有重复，$-S_N\le 2(d_0+0.379)/\ln3<1$，可以去掉这个限制。这覆盖已有的全部数表。一般 $N$ 如要从末行得到实际负尾，必须加上可能已绕过非主环的项。移动门槛时见 [式 (1066)](clock-shift.md)。前两行及受限的末行只须知道所列时间以内的首次层。对第二行，尚未达 1 的起点全部由减法补上，不能只数过线且已到达的起点。若已知全体 $H\le t$，则 $R J_t(R)=\sum_{h,a}c_{h,a}E_t(h,a)$。

此外 $H=N+2$ 恰好对应 $T^N x=4$，$H=N+3$ 恰好对应 $T^N x=8$，因为 1、2、4 的正整数前像分别只有 2、4、8。$H=N+4$ 已有 5 和 16 两个选择。取 $(h,a)=(2m,m)$ 则 $v=(4/3)^m$，所有起点都在 (902) 指定的半开区间。反过来 (902) 的该首达层若 $a\le m-1$，会违反 $x>(81/121)v$，若 $a\ge m+1$ 则 $x\le(4/3)^m/3$。因此当 $\lfloor(4/3)^m\rfloor\le R$ 时，$c_{2m,m}$ 恰给该行的起点数，倒数权仍需另算。
