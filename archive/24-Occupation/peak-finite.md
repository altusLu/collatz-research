# XXIV　T225　有限深度的三进制最大值判据

[总览](README.md) · [高整数极限](peak-tail.md) · [奇步时钟](joint.md) · [原式 (221)](../22-Balance/limits.md)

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

## 2　每层只取一个最大值

任选 $Y_j,a_j,t_j\to\infty$ 的正整数序列。定义
$$
 M_j=\max_{\substack{3\le y\le Y_j\\T^{t_j}y\ge3}}
                    \frac{\rho_{a_j}(y)}y,\qquad
 L=\sup_{y:\ H(y)=\infty}G(y)
$$
空集取零，允许 $L=\infty$。则
$$
 \boxed{\begin{aligned}
 L&\le\liminf_j M_j\le\limsup_j M_j\le(5/c_*)L,\\
 [\text{式 (221) 消失}]&\Longleftrightarrow\
            \liminf_j M_j=0
       \Longleftrightarrow\lim_j M_j=0 .
 \end{aligned}}\tag{579}
$$
用 $\mathscr H_{a_j}$ 替代 $\rho_{a_j}$ 也成立，右端常数改为 $C_0$。这时只需实际逆字的整数斜率和除以 $2^{a_j}y$，没有无限几何指数。若使用非单位，其额外误差至多 $2^{-a_j}/3$。三个参数甚至都可取 $j$，不要求高度随深度呈指数增长。

**下界。** 任何固定 $H(y)=\infty$ 的点始终过筛，且最终被截点包含。对它用 (372) 再取上确界即可。若有额外环，$L\ge c_*$。若有逃逸，由 (576) 有 $L\ge d_0L_->0$。

**上界。** 对全部 $H(y)=\infty$ 的点直接用 (578)。在主分量上，
$\sup_{H(y)<\infty,\ T^t y\ge3}G(y)\to0$。事实上用 [T224 第 2 节](peak-tail.md) 排除固定有限起点的轨道以外的高点。剩余的主分量点只有有限多个，因这批起点中凡到 1 的轨道都只走有限步才第一次进入主环。低点也是有限多个，故被时钟逐个排除。用 (578) 得其有限层的上界也趋零。由 T110 证得等价性。

## 3　上界到原始增长系数

令 $B=\liminf M_j$。用 (575)–(577)、(220) 与 [T128](cycles.md) 得
$$
 \boxed{\displaystyle
 \lim_n\mathcal E_n^{\rm off}/n\le d_0 e^{0.147} B,\qquad
 \lim_n\mathcal E_n^{\rm cyc}/n^2
 \le\frac{d_0^2}{102225496}\,1_{\{B\ge c_*\}} .}\tag{580}
$$
若只想排除所有额外环，严格小于 $c_*$ 即足够。这个门槛尚未数值化。允许 $Y_j$ 很小只说明量词弱，不能把全部小目标有限次通过筛查解读为 $\liminf M_j=0$。且在全体到 1 时，单靠 $1/y$ 作权重也有类似的紧性检验。(578) 的额外信息在于斜率可以随深度和整数一起变大，仍不会给主分量制造虚假的极限高峰。
