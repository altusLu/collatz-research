# T225 · 只用式 (578) 的支配估计

> 分库摘编　T225 · 只用式 (578) 的支配估计。原稿中的轮次、脚本路径和历史依赖沿用原记法。


取 [T142](joint.md) 的 $\rho_a(y)=3^a\Pr(B_a^*\equiv y\bmod3^a)$。对 $a\ge1$ 及正整数 $y$ 有
$$
 \rho_a(y)=\sum_{e\ge1,\ 2^ey\equiv1\ (3)}
        3\cdot2^{-e}\rho_{a-1}((2^e y-1)/3),\qquad \rho_0(y)=1 .
$$
求和对 $2\cdot3^{a-1}$ 个连续指数分块后是几何级数，因为后面的点质量只看模 $3^{a-1}$。故每项可用有理数有限计算，并不保证计算便宜。

## 1　小深度不会在极限小的整数上制造任意高峰

令 $c_*=\inf_{3\nmid z}\mathscr H(z)>0$，$G(y)=\mathscr H(y)/y$。则
$$
 \boxed{\displaystyle
 \sup_{a\ge1}\rho_a(y)\le(5/c_*)\mathscr H(y),\qquad
 \sup_{t\ge0}\mathscr H_t(y)\le C_0\mathscr H(y)
          \quad(3\nmid y).}\tag{578}
$$
第一式对全部 $y$ 成立，第二式限于单位。说明第一式。对逆字的最后一个几何指数 $e$，若 $z=(2^e x-1)/3$ 为非单位，则同样合法的 $e+2$ 给出 $4z+1$，是单位，质量恰为原来的 $1/4$。固定此前逆字，这是从非单位末端到单位末端的单射。因而全部合法逆字中，按斜率计至少 $1/5$ 的权重以单位收尾。将上述递推迭代 $a$ 次，把末端的常数 1 换成 $\rho_b$，便得 $\rho_{a+b}$。先固定 $a$，对非负项用有限部分和再取上确界，令 $b\to\infty$ 及用 (372)，得到 $\mathscr H(y)\ge(c_*/5)\rho_a(y)$。不需对末端整数同时有一致收敛。

对第二式，若 $y$ 非周期，则 $\mathscr H_t(y)/y\le f_t(y)\ll m(y)\ll G(y)$，用 (460)、(574)。若 $y\in O$，按首次到达和多走的圈数求和，
$$
 \mathscr H_t(y)/y\le
     \sum_{0\le j\le t/\ell_O} e^{-j\Delta_O} f_{t-j\ell_O}(y)
 \ll m(y)/(1-e^{-\Delta_O})\ll G(y).
$$
这里不需要一个对环长一致的收敛速度。对非单位，$\mathscr H_t(y)=2^{-t}$ 但 $\mathscr H(y)=0$，因此第二式不能原样照搬。
