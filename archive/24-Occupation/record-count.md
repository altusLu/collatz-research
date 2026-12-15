# XXIV　T481　两张素数幂余数表共同控制永久最小元的倒数尾

[总览](README.md) · [必有的刷新](height-record.md) · [末段加强](record-rotation.md) · [整数枚举](checks/records.cpp) · [计数核验](checks/records.py)

沿用 (1274)–(1276)。把空字算作第 0 层的记录。每次 (1274) 严格刷新，登记上一次记录 $(b',l)$ 和此次记录 $(a,h)$。令 $D(b',l;a,h)$ 为这对记录出现的模 $3^a$ 余数数目。每个余数只收一次，不按相同层可实现的不同字数收费。记 $C(h,a,d)$ 为第 $a$ 层刷到 $(a,h)$ 且随后 $d$ 层未刷新的模 $3^{a+d}$ 余数数目。于是
$$
 \boxed{\begin{aligned}
 C(0,0,0)&=1,\qquad C(h,a,0)=\sum_{b',l}D(b',l;a,h)\quad(a>0),\\
 C(h,a,d)&=3C(h,a,d-1)-\sum_j D(a,h;a+d,j),\\
 \sum_{0\le h\le K,\ 0\le a\le u}C(h,a,u-a)&=3^u\qquad(0\le u\le K).
 \end{aligned}}\tag{1277}
$$
最后一行中 $h$ 可以大于 $u$。每个提升类按最后一次刷新划分，直接给出递推与总数校验。下面以 $Q_b(X)=\sum_{m\in\mathcal M_b(\infty),\ m\ge X}1/m$ 记**永久最小元的尾和**，与出口短路和 $Q_{b,k}(B)$ 的下标不同。

## 1　记录以前的计数与此后的二进制延长

选 $d\in\{0,1,2,4\}$，$H=K-\lfloor d\log_2 3\rfloor$，取 $16\le K\le43$。为能查看至 $a+d$ 层需 $a+d\le K$，由 $a\le h\le H$ 保证。对 $1\le p\le480$ 置
$$
 \boxed{\displaystyle
 N_d(p,a)=
 \begin{cases}
 C(p,a,d),&p\le H,\\
 1_{\{3^a>2^p\}}\big(N_d(p-1,a)+N_d(p-1,a-1)\big),&p>H.
 \end{cases}}\tag{1278}
$$
越界项为零。对 $x\ge2^{48}$ 的永久最小元，有 $T_b^i x\ge x$。所以在 $1\le i\le480+28$ 上，若 $a_i$ 是前 $i$ 位奇步数，必有 $3^{a_i}>2^i$。确实 $|\ln(T_b^i x/x)-\ln(3^{a_i}/2^i)|\le 2iD/x$，其中 $D=|b|$。按 [整数核验](checks/records.py)，到 1100 为止不相等的 $3^u,2^v$ 的比值，大者至少超过小者的 $1+2^{-20}$ 倍，只需检查 $v$ 距 $u\log_2 3$ 最近的上下两个整数。此处的对数误差小于 $2^{-21}$。

按 (1276)，$N_d(p,a)$ 控制实际可有的 $(x\bmod2^p,x\bmod3^d)$ 组合数。$p\le H$ 时直接用记录。$p>H$ 时每次提升一个二进制位，同一三进制类恰有两种不同的二进制延长，第一个新奇偶位分别为 0 和 1。这里只做必要条件的上界，可以丢去未用的更晚刷新检验。

## 2　把每类的倒数放回原区间

对 $48\le m\le480$，$0\le s\le12$，取 $p=m-s,\ L=2^s$，写 $x=c+2^p(L+j)$，$0\le c<2^p,\ 0\le j<L$。给定一对余数后，$j$ 只取一个模 $3^d$ 类，把首项向左移到 0，得
$$
 \boxed{\begin{aligned}
 \sum_{\substack{x\in\mathcal M_b(\infty)\\2^m\le x<2^{m+1}}}\frac1x
 &\le 2^{-p}\!\sum_a N_d(p,a)
              \sum_{0\le i3^d<L}\frac1{L+i3^d},\\
 Q_b(2^{481})&\le\frac{2(966/1000)^{481}}{1-966/1000}.
 \end{aligned}}\tag{1279}
$$
无穷尾另算。对 $m\ge481$，用真实路径的前 $m$ 步得 $S_m\ge-2mD/2^m>-1$。整档字权下 $1_{\{S_m\ge-1\}}\le 2e^{S_m/2}$，按 (1266) 末步的估计逐档求和即可。

首行取 $d=0$ 时还能直接用起点的三进制条件。$x/b\equiv2\bmod3$ 会给更小的逆像 $(2x-b)/3$，$x/b\equiv4\bmod9$ 会给更小的 $(8x-5b)/9$，后者沿奇、奇、偶三步，先到 $(4x-b)/3$，再到 $2x$ 及 $x$。因 $x$ 很大，正性无碍。故 $x/b\bmod9$ 只能取 $E=\{0,1,3,6,7\}$。用
$$
 \max_{\gamma\bmod9}
   \sum_{\substack{0\le j<L\\ j\bmod9\in\gamma+2^{-p}bE}}
                \frac1{L+j}
$$
代替首行内层总和仍是上界。这里允许对不同低位类各自选最坏的平移。对每个 $m$，所有已证的上界都可取小，再按 $m$ 求和。
