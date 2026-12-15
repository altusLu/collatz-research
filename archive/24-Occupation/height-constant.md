# XXIV　T471　出口反查有一个四套系统共用的常数

[总览](README.md) · [高度图](height-minima.md) · [完整字的条带](strip-pressure.md) · [回到实际整数](height-trace.md)

取一条长度 $j$ 的正向二进制字 $w$。对 $i=0,\ldots,j$ 记其**末尾** $i$ 位的仿射式为 $A^{[i]}x+b\beta^{[i]}$，其中 $A^{[0]}=1,\beta^{[0]}=0$，$\beta^{[i]}$ 按偏移 1 计算。记 $A(w)=A^{[j]}=3^{a(w)}/2^j,\ \beta(w)=\beta^{[j]}$，
$$
 d(w)=\min_{0\le i\le j} A^{[i]} .
$$
写 $z$ 为一个完整三进制余数。$z\equiv\beta(w)\pmod{3^{a(w)}}$ 按 2 的幂可逆来读。对 $1/2\le t\le1$ 定义
$$
 \boxed{\begin{aligned}
 F_k(t,z)&=\max_{\substack{|w|\le k,\ t\le d(w)\\
              z\equiv\beta(w)\bmod 3^{a(w)}}} A(w),\\
 \mathscr C_k&=\tfrac12\int_{2/3}^1\langle F_k(t,z)\rangle\,dt/t,\qquad
 \mathscr C=\lim_k \mathscr C_k .
 \end{aligned}}\tag{1247}
$$
$z$ 只需读到模 $3^k$，空字给 1。若 $t>1$ 置 $F_k=0$。这是一个随 $k$ 不减的有限计算，断点全为有理数，积分是对数的有理线性组合。分母为 2 的因子来自只取奇出口。

## 1　实数条件与同余条件各自的作用

对真实目标 $y$ 令 $z=b^{-1}y$ 取三进制余数。整段可逆的同余条件正是 (1247) 所写。确实若整字整除，则每个末段也满足相应同余，因为剩余的高位项含 $3^{a(\text{末段})}$。逐步逆奇支通过了除 3 的整除条件后，商为奇数；逆偶支自动给偶数。是否仍为正整数且不超过高度 $B$ 要另查。暂时只保留斜率，把 $y/B$ 看作 $t$，要求每个逆状态 $y/A^{[i]}\le B$，正好是 $t\le d(w)$。这些有限条件中 $b$ 只改变了三进制余数标签。

## 2　最大值可以先限于条带

对任一实现最大值的字，任意末段仍是候选。写 $S_i$ 为按正向次序的前缀对数斜率，则 $A^{[j-i]}=\exp(S_j-S_i)$。最大值不小于每个末段，且每个末段斜率至少是 $t$，故
$$
 \boxed{\displaystyle 0\le S_i\le S_j+\ln2\qquad(0\le i\le j).}\tag{1248}
$$
若再规定 $3^{a(w)}\le U$，$U\ge1$，这一结论不变，因为末段的模数不会更大。对所有 $t\ge1/2$，都可把不满足 (1248) 的字预先移去。对单个字，斜率乘以其同余类份额恰为 $2^{-j}$。于是由 (1246) 有
$$
 \boxed{\begin{aligned}
 0\le\mathscr C-\mathscr C_k
   &\ll r^k\exp(-c k^{1/3}),\\
 \sup_{1/2\le t\le1}\langle F_k(t,z)\rangle
   &\le\sum_{j=0}^\infty r^j=\frac1{1-r}.
 \end{aligned}}\tag{1249}
$$
第一行按长度大于 $k$ 的所有条带字直接求和。第二行只需 (1244) 中末步 $S_j\ge0$。两者均未要求相容的逆字彼此独立。

## 3　限制大模数所付的均值

记额外限制 $3^{a(w)}\le 2B$ 后的函数为 $F_k^{[B]}$，$k=\lfloor\log_2 B\rfloor$。从 $F_k$ 删掉的部分，其平均值不超过
$$
 \sum_{j=0}^k (2^j/B)^{1/4}
  \mathbb E_{1/2}[e^{S_j/4}1_{\mathcal A_j}]
       \ll r^k e^{-c' k^{1/3}},
 \qquad \mathcal A_j\text{ 取 }C_0=\ln2.
$$
的确，删去字有 $(3^a/B)^{1/4}\ge1$。最后用 (1246) 和 $2^{1/4}r>1$。将 $j$ 在 $k/2$ 分开，短端有几何节省，长端保留 $e^{-c' k^{1/3}}$。上式一致于 $t\in[1/2,1]$。它只是一条均值估计。对具体整数 $y$ 不能据此删去大模数，下面另行核算。
