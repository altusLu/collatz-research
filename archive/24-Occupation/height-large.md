# XXIV　T473　实际短路的大模数部分，只读起点可供给的整段位数

[总览](README.md) · [条带](strip-pressure.md) · [小模数](height-trace.md) · [完整分量的极限](height-defect.md)

对每个出口 $y$，记 $x=m_k(y)$，$j=j(y)$ 为从它到 $y$ 的步数，$\ell=\lfloor\log_2 x\rfloor$。仍取 $k=\lfloor\log_2 B\rfloor$。有绝对 $c>0$ 使
$$
 \boxed{\begin{aligned}
 \sum_{y\in\mathcal S_b(B),\ j(y)>\ell}\frac1{m_k(y)}
        &\ll_b r^k e^{-c k^{1/3}},\\
 Q_{b,k}(B)&=\kappa_b\mathscr C+
       O_b\!\left(B^{-g_0}e^{-c(\ln B)^{1/3}}\right).
 \end{aligned}}\tag{1253}
$$
第一行会覆盖其他一些字。事实上当 $3^{a_j}>2B$ 时，$3^{a_j}x/2^j=y-b\beta_j\le B+D(3/2)^k<2B$，所以 $x<2^j$。于是 $Q_{b,k}-Q_{b,k}^{\le}$ 介于零和第一行之间，配合 (1250) 即得第二行。

## 1　真实路径先给前缀限制

写 $x_i=T_b^i x$。由 (1242) 的极小性，$x\le x_i\le B$。用 (1243) 及逐步乘积，对全部 $0\le i\le j$，
$$
 \left|\ln(x_i/x)-S_i\right|
  \le \sum_{\substack{h<i\\ x_h\ {\rm 奇}}}
                  \left|\ln(1+b/(3x_h))\right|
       \ll_b k/x=o(1).
$$
这里不能仅用 $|\beta_i|\le(3/2)^k$ 断言它比 $x$ 小。若 $j>\ell$，置 $l=k-\ell\ge1$。从 $y>B/2,\ x<2^{\ell+1}$ 得 $S_j\ge l\ln2-O(1)$。因 $j-\ell\le l$，余段无论怎样选择都至多增加 $l\ln(3/2)$。故存在固定 $C_0$ 使
$$
 \boxed{\displaystyle
 -C_0\le S_i\le l\ln2+C_0\quad(0\le i\le\ell),\qquad
 S_\ell\ge l\ln(4/3)-C_0 .}\tag{1254}
$$

## 2　整档计数，付回缺少的位数

不同出口对应不同的 $x$。只使用 $2^\ell\le x<2^{\ell+1}$ 的前 $\ell$ 位，这一档在奇偶字上恰是完整表。对奇偏移 $b$，给定前 $i$ 位的任一代表加 $2^i$，前 $i$ 位不变，第 $i$ 步的像增加奇数 $3^{a_i}$，故下一位反转，归纳即得。这里允许把非单位一并纳入上界。

用 $1/x\le2^{-\ell}$ 及 (1246) 第二行，对该档的全部权有
$$
 \boxed{\displaystyle
 \sum_{\substack{y:\ j(y)>\ell\\2^\ell\le m_k(y)<2^{\ell+1}}}
                 \frac1{m_k(y)}
 \ll_b r^k \left(\frac{(3/4)^\theta}{r}\right)^l
                 e^{-c(k-l)/(1+l)^2}.}\tag{1255}
$$
当 $l\ge k^{1/3}$ 时括号内严格小于 1，余下为几何尾。当 $l<k^{1/3}$ 时最后一因子已不超过 $e^{-c' k^{1/3}}$，再将几何级数求和。得 (1253)。整个论证中，第 $\ell$ 位以后只用过每步增幅的确定性上界。
