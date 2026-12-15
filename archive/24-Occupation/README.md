# XXIV　式 (221) 实际进度与判据自检

[按作用筛选](../index.html#progress) · [453 项逐项对照](checks/progress.csv) · [双轨清单](../TRACKS.md) · [原始目标](../22-Balance/limits.md) · [最后一条推导](discount-pairs.md) · [复核程序](checks/audit.py)

**2026-12-15 阶段结论　式 (221) 未证，本轮到 T563 收束。** 现有推导能将额外周期和逃逸分开，能在给定区间证出许多低能量层，尚未证明这两类贡献有任一类消失。这个缺口与正整数考拉兹猜想等价。阶段自检已合并回原条目，保留历史证明，未为同一门槛另立编号。

**后续复核。** [XXV 审阅与停算记录](../25-Inverse/README.md)更正了部分逆树结果的外部对照和两种时限的比较。[固定奇步数矩谱](../25-Inverse/moments.md)、[同一前缀的双环证书](../25-Inverse/carry.md)及[同一窄区间里的时差界](../25-Inverse/window.md)保留在新目录，以下自检仍按第 XXIV 轮收束时的范围统计。

| 需要判断 | 自检结论 | 查账入口 |
|---|---|---|
| 400 多份文稿里有多少是改写 | 425 份研究文稿共 453 项。164 项涉及等价检验。其中 12 项直接改写，37 项换了观测量但未见估计节省，50 项主要简化测量，65 项确实减少一部分估计负担 | [逐项依据](checks/progress.csv) · [按主作用筛选](../index.html#progress) |
| 还能否靠固定表继续压低门槛 | 以 53 位、费率 $1/4$ 为例，现有参数能证至少千层低于 $4.630\cdot10^{-6}$。固定系数后，哪怕放宽分段与费用，降至 $4.623\cdot10^{-6}$ 已无法由相同规则推出。两端差约 $0.15\%$ | [正向数表](endpoint.md) · [反向证明](arrival-feedback.md) |
| 哪些工作值得保留 | 同前缀传递已查明真正的极限，截去重复访问可分开测量两项，保留奇步实修正可见局部负号。有效的方向必须多给一条约束，能排除某个固定反例 | [T206](one-scale.md) · [T308 末节](clipped-sample.md) · [T560–T561](discount-pairs.md) |
| 公开数据是否领先 | 整数覆盖和环长下界明显领先。最接近的同步、下降、碰撞能量文献有不同的抽样、时钟或量词。未找到同一完整逆像平方和的消失证明 | [下文的公开对照](#公开结果的可比范围) · [环长换算](dual-sweep.md) |

**停止继续调参的理由。** [T464 的反向证明](arrival-feedback.md) 对原规则给出必要条件 $r^3 R\gg c(h-1)^2$。$R$ 是已覆盖半径，$c$ 是高处每步费率，$h$ 是余时分段的界。即使重选窗口，在相同半径和不趋零的费率下也有正门槛。这里限制的是**能由这套推理推出的结论**，没有证明真实能量的正下界。若今后只改变量名、重排同一计数、提高固定半径或微调分段，不宜计作向消失证明迈进。

## 公开结果的可比范围

截至 2026-12-15 作针对性核查。下面的比较不计入零外部依赖的证明，未复跑外部的大规模枚举或形式化工程。

| 来源 | 公开结果 | 与式 (221) 的关系 |
|---|---|---|
| [Barina 2025](https://link.springer.com/article/10.1007/s11227-025-07337-0) · [验证项目](https://pcbarina.fit.vutbr.cz/) | 公开项目显示已覆盖所有小于 $2075\cdot2^{60}$ 的正整数。计算比较只用论文已经给出的 $x<2^{71}$ | 对整数覆盖确实更强。[路径纪录](https://pcbarina.fit.vutbr.cz/path-records.htm)记录峰值，不能把 $2^{71}$ 填进要求统一首次到 1 时限的 (1475) 或 (1321) |
| [Hercher 2023 推论 29](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf#page=20) | 使用上述覆盖满足其计算前提，额外环的奇输入数必须大于 $1.375\cdot10^{11}$ | 用 (1480) 的相邻分数[核算](dual-sweep.md)，可取快捷环长 $\ell\ge217976794617$，得 $A<9.492\cdot10^{-14}$。仍容许 $A>0$，没有给 $B=0$ |
| [Tao 的下降定理](https://arxiv.org/abs/1909.03562) · [Mazur 的自然密度预印本](https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf) | 前者为对数密度，后者给自然密度及对数时间。目标高度可任意慢地趋于无穷 | 不能改成固定目标 1。把一个固定的非主分量最小元置于阈值下仍满足下降要求 |
| [ProofAtlas 固定目标前驱](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) | 每个固定的模 3 单位目标有正下密度的前驱，若到 1 的上密度为 1 就全体到 1 | 验证了本库所用归约的关键方向。正密度没有给满密度。库内路线见 [T110](../23-Internal/bridge.md) |
| [Petojević、Tamura 预印本](https://arxiv.org/abs/2611.39424) | 平衡同步的未汇合概率上界依赖位移的对数，固定非零位移可按 $n^{-1/2}$ 下降 | 代入指数大的同前缀位移只给常数量级。原抽样下若有固定分量，主分量与它的交叉项仍为正 |
| [rStation 第 146 稿](https://rstation.ai/problems/collatz/papers/146) | 研究三进制 Syracuse 律模 $3^n$ 的碰撞能量，文稿给出线性量级 | 测度、末点和权重均不同，原稿也明示未给逐个整数的迹值。不能据此判断这里的 $B$ |

本次只比较了能具体对接本库的陈述，没有对所有预印本给出正确性或优先权判定。[第 XX 轮检索记录](../20-Flux/sources.md)保留更早的取舍。

## 原目标只记两笔账

在正整数上取偶步 $T(x)=x/2$、奇步 $T(x)=(3x+1)/2$。记
$$
 P_n(y)=\sum_{T^n x=y}\frac1x,\qquad
 \mathcal E_n(M)=\sum_{3\le y\le M}P_n(y)^2,\qquad
 \mathcal E_n=\mathcal E_n(\infty).
$$
只去掉主环点 1、2，保留所有暂态点及可能的额外环点。写 $p=d(C_1)$，$q_C=d(C)$，$d_0=\tfrac12\ln(4/3)$，$z=d_0(1-p)$。记 $\mathcal C$ 为额外周期分量，$\mathcal X$ 为逃逸分量，$\ell_C$ 为最小环长。按 [T94–T95](../22-Balance/limits.md) 与 [T110](../23-Internal/bridge.md)，
$$
 A=\lim_n\frac{\mathcal E_n^{\rm cyc}}{n^2}
   =d_0^2\sum_{C\in\mathcal C}\frac{q_C^2}{\ell_C},\qquad
 B=\lim_n\frac{\mathcal E_n^{\rm off}}{n}
   =d_0^2\sum_{C\in\mathcal X}q_C^2 .
$$

| 已知 | 对 $\mathcal E_n(2^n)/n$ 的含义 | 欠缺 |
|---|---|---|
| $A>0$ | 归一化后仍按 $An+o(n)$ 增长 | 排除每一个额外环 |
| $A=0$ | 由每个分量正密度知环项恒为零，原量归一化后趋向 $B$ | 仍须证明 $B=0$ |
| $A=B=0$ | 由[高度截尾](interval.md)和两项极限得到全序列消失 | 这行是待证情形 |

固定一个非主分量就有 $q_C\gg1/\min C>0$，不允许用一批大最小元的总尾把它抹去。因此以下都是同一个最终目标，不能算多次成功。
$$
 \liminf_n\mathcal E_n(2^n)/n=0
 \ \Longleftrightarrow\ A=B=0
 \ \Longleftrightarrow\ p=1
 \ \Longleftrightarrow\ \text{每个正整数都到 1}.
$$
原[式 (198)](../21-Clock/trace.md) 的完整有符号和极限就是 $z$。待证方向为上极限不正。[T221](raw-prefix.md) 是式 (570)–(571) 的条目编号，和式 (221) 分开看。

## 453 项中有多少在重复同一门槛

按 T111–T563 各一票。164 个条目涉及 153 份文稿，其中 146 项指向完整目标，18 项只判一侧。**按最窄口径，12 项的最终门槛可直接改写得到。** 加上换了统计量但本次未找到额外估计节省的 37 项，共 49 项。若只关心还需证明的主项，再把主要节省测量工作的 50 项合入，共 99 项。余下 65 项至少消去一项估计、分离一种贡献或削弱所需前提。这里没有一项单独证明 $A=0$ 或 $B=0$。

**按文件数再查一次。** 425 份文稿中，144 份的全部登记条目都是某类判据，9 份同时含判据和其他条目，272 份不含这四类判据。若要求一份文稿的全部登记条目都归入“直接改写”，仅 11 份。允许“换观测量”后为 42 份。按文件统计时 [T559–T563](discount-pairs.md) 只算一份，且兼有多个作用。上述计数都不含本页、程序、运行摘要和数据。即使只含一条直接改写的推论，正文仍可能证明了不平凡的有限上界，**不能把 11 或 42 当成可删文件数**。

| 与原目标的关系 | 直接改写 | 换观测量 | 简化测量 | 减少估计负担 | 小计 |
|---|---:|---:|---:|---:|---:|
| 明示全判据 | 11 | 17 | 32 | 29 | 89 |
| 可直接推出全判据 | 1 | 17 | 15 | 24 | 57 |
| 只判逃逸 | 0 | 2 | 3 | 8 | 13 |
| 只判额外环 | 0 | 1 | 0 | 4 | 5 |
| 合计 | 12 | 37 | 50 | 65 | 164 |

**如何复查。** [逐项表](checks/progress.csv) 写出核对式、对照条目、理由、原登记边界和文件名。明示含正文分别给出正反向的情形。第二行收录直接给出零点的极限、确定的门槛或双侧夹逼，允许使用已知正密度、非负性、原文明确调用的极限及主分量标签。需要再猜速率、另加矩条件、只给充分条件或须另拼一条实质性估计的，均不计为完整等价。特殊分量的两个单侧类别指各自问题的充要检验。这里的“只判”按该条主结果选取。仅估计删掉的补集而未把保留量单立为检验的条目不算，例如 [T115](descent.md)。若允许读者自行取补、再接任意旧判据，就没有唯一计数。

- **直接改写**指门槛可从原有统计经双射、重标、按分量搬移或直接拼接得到。列的是这条等价推论，不能据此删除同页证明。逐项为 [T281](mod4-mass.md)、[T352](center-energy.md)、[T375](harmonic-word.md)、[T394](speed-bound.md)、[T407](clock-energy.md)、[T475](height-energy.md)、[T485](qualified-time.md)、[T486](edge-death.md)、[T498](power-energy.md)、[T539](middle-count.md)、[T544](terminal-bound.md)、[T563](discount-pairs.md)。例如 (910) 取自 (903)，(1029) 取自 (1026)，(1330) 取自 (1323)–(1324)，(1453) 给 (1447) 换了分母。
- **换观测量**允许推导本身很难，例如 [分量熵](entropy-constant.md)。换成另一种全分量函数后，仍要排除同一固定质量。**简化测量**要求可指认减少了哪些层、末点、标签或样本。如 [T165](short.md) 只计算所需末点的数目，求每点逆像另计。[T369](phase-odd.md) 只读一位，响应下界却带入口权。**减少估计负担**要求有能验明的误差、量词、符号或支持集改进，实例见下文。四列按主要作用互斥归类，属于研究判断，没有证明某个等价命题在逻辑上更易。
- 按主要欠缺归并，主份额 61 项，碰撞与峰值 24 项，原量比较 20 项，代表与存活 19 项，分项检验 12 项，前缀与分歧 5 项，分量熵与幂和 5 项，逃逸 13 项，额外环 5 项。主份额包括 $p$、$1-p$ 及它们的双侧可比量。归类看最终要求，有限层的权重和收敛速度可能不同。
- 另外 289 项中，部分估计或结构 166 项，配套工具 70 项，有限核验 34 项，对照或反例 19 项。它们不进入 164 项的分母。有限证书支持一般定理时按条目主结论归类。复核程序检查分节、台账、引用及以上计数。该统计不代表逐行独立重证了全部推导。

## 哪些困难确实被移除了

| 位置 | 已取得的控制 | 还不能推出什么 |
|---|---|---|
| [T154](index-lemma.md)、[T155](two-primes.md) | 原二维子空间定理特例 X 有库内推导，强指数计数可在库内追到有理点指数引理 | 得到的是充分大时的分离，尚无可与当前有限覆盖拼接的明确起点 |
| [T205](prefix-labels.md)、[T206](one-scale.md)、[T207](one-moment.md)、[T220](raw-transfer.md) | 当 $k\le(1-\epsilon)N$ 且同类内独立抽商，分量标签有乘积极限。同刻前缀误差低于临界阶，T28、T58、T77 在 (533) 口径共享 $p(1-p)$，T43 可去第二小尺度 | 若有固定 $D$，类内共存量反而趋向 $p q_D>0$。这排除了用前缀把固定分量分开的办法。未用后续奇偶位独立，也不能外推到指定单类或 $N-k=o(N)$ |
| [T255](entrance-spikes.md)、[T257](rate-gate.md)、[T258](rate-weight.md)、[T259](rate-sum.md) | 旧入口权确有放大。改按速率停止后，逐单位有统一倒数双侧界，原量可用同一张倒数表控制 | 入口稀疏不决定任何固定入口最终到哪 |
| [T263](deficit-layer.md)、[T265](deficit-shift.md) | $d_0-h_{j+1}=s_j+e_j$，$\sum_j\lvert e_j\rvert<\infty$，$s_j\downarrow z$。任意平移的层差均方已经消失 | 平移消掉常数本身。所有晚窗到目标的均方仍趋于 $z^2$ |
| [T387](source-exponent.md)、[T390](speed-sample.md)、[T392](speed-cut.md) | 删高源时包括交叉项。临界前线性偏差指数小，原量可缩到临界以下且真实超线的整数 | 超过可读位数后不能重抽，过线者的实际同末点重量未被压住 |
| [T515](intercept.md)、[T552](history-gap.md)、[T555](nearest-weight.md)、[T557](nearest-limit.md) | 首达的实修正小于主环一圈。过半截距不会误报暂态，最近整数符号的偶项不能抵消全部奇项 | (1506) 给 $J_k\to d_0p-\sum_O B_O$，每个额外环都有损失。这里要证的是**下界** $\limsup J_k\ge d_0$，已有的上界方向相反 |

一个检查符号的办法是把 $s_j$ 暂时设为固定的 $z_*>0$。平移差、逐层变化和任意阶的过冲都可为零，晚窗的均方却为 $z_*^2$。这只检验推理是否充分，没有构造一条真实的反例轨道。类似地，[T278](mod4-score.md) 的模 4 分数能区分两个对照环，[T281](mod4-mass.md) 却证明正号两张筛表逐分量保留相同质量。不能靠换筛后相减获得净节省。

### 65 项具体省掉了什么

下表把最后一列按最主要的改进分组，括号中是条目数。**不能当成 65 个彼此独立的突破口。** 条目中同时有若干改进的只列一次。点击编号即为原文。

| 所省工作 | 条目 | 省去或已控制 | 对下一步的影响 |
|---|---|---|---|
| 有限表和误差（8） | [T119](source.md) [T168](additive.md) [T243](entrance-law.md) [T249](root-screen.md) [T259](rate-sum.md) [T300](target-tail.md) [T392](speed-cut.md) [T431](tilt-direct.md) | 把源、峰值或全表换成能逐项比较的有限表，另算误差 | 固定反例仍可在保留表增长。优先复用 T259、T392 |
| 分开两类主项（19） | [T116](overlap.md) [T131](harmonic.md) [T136](bands.md) [T137](bands.md) [T139](loss-limit.md) [T153](sharper.md) [T166](projection.md) [T224](peak-tail.md) [T306](excess-gap.md) [T307](clipped.md) [T308](clipped-sample.md) [T497](power-repeat.md) [T508](one-clock.md) [T516](intercept-energy.md) [T527](middle-split.md) [T528](middle-ramp.md) [T531](middle-loss.md) [T560](discount-pairs.md) [T562](discount-pairs.md) | 隔离周期或逃逸，削去小值、过早回访及重复计数的影响 | 不能用一支的消失代替另一支。重点核对 T560、T562 与 T307 |
| 校准缺额与时钟（15） | [T140](loss-limit.md) [T173](principal-gap.md) [T244](square-tail.md) [T263](deficit-layer.md) [T265](deficit-shift.md) [T276](tilted-time.md) [T297](critical-sum.md) [T335](critical-window.md) [T374](harmonic-bit.md) [T399](negative-law.md) [T400](negative-ratio.md) [T401](negative-bound.md) [T405](clock-delay.md) [T553](nearest-row.md) [T557](nearest-limit.md) | 把偏差与主份额、首达、存活量直接比较，控制时钟误差 | 很小的过冲仍容许固定缺额。T557 另有极强的环放大和极长的检测延迟 |
| 分叉、前缀与取极限顺序（8） | [T177](mergers.md) [T178](first-pairs.md) [T179](first-pairs.md) [T188](entry-pairs.md) [T195](edge-bound.md) [T206](one-scale.md) [T207](one-moment.md) [T221](raw-prefix.md) | 固定截点再取极限，删去附加尺度，或消掉前缀传递误差 | 固定分量的乘积仍在。T206、T207 不支持再把前缀加长就能消项的推断 |
| 代表、尾与相遇时限（11） | [T250](root-gap.md) [T267](barrier.md) [T273](ladder-escape.md) [T274](tilted.md) [T289](ballot-high.md) [T438](branch-energy.md) [T441](cost-scale.md) [T474](height-defect.md) [T484](qualified-roots.md) [T489](height-corrected.md) [T496](power-survival.md) | 只需处理代表，显式扣除背景、限制候选或取消统一速率 | 单个代表的消失不能由尾界支付。T484 能定量比较四个系统 |
| 逐路的必要条件或排误报（4） | [T417](small-count.md) [T500](minimum-slope.md) [T501](minimum-orbit.md) [T515](intercept.md) | 对每个未达者、逃逸射线或疑似环点强加可核对限制 | T417 还需压低超线频率。T501 的竞争须超过短前缀。T515 仍须排除全部层的检测 |

### 多小的反例会被读成多大的偏差

设非主总密度 $q=1-p$。同一正质量在不同判据中的大小并不一致。把 [T506 的计数](primitive-test.md) 回代 [T230](relative-kernel.md) 后，对任何一批分量有
$$
 \sum_{\min C>R}q_C\ll R^{-g},\qquad
 c\left(\sum_{C\in\mathcal A}q_C\right)^{1+1/g}
 \le\sum_{C\in\mathcal A}q_C^2
 \le \left(\sum_{C\in\mathcal A}q_C\right)^2,\qquad g=0.066048 .
$$
原因是 $q_C<t$ 必须有 $\min C>c_0/t$。阈值取得合适时，至多一半质量落在很小的分量。这个比较适用于无穷多分量，常数未数值化。

| 观测量 | 若只有一个非主分量且密度为 $\epsilon$，极限有多大 | 判读 |
|---|---|---|
| [式 (198)](../21-Clock/trace.md)、[T206](one-scale.md) | $d_0\epsilon$、$(1-\epsilon)\epsilon$ | 两者都与非主总份额同阶，$p$ 有统一正下界 |
| [T116](overlap.md)、[T178](first-pairs.md) | $d_0^2\epsilon^2$、介于 $d_0^2\epsilon^2$ 与 $3d_0^2\epsilon^2$ | 除掉了回访放大，但多个小分量分摊时更难测 |
| [T307](clipped.md) 的 $Z_n$ | 额外环给 $\epsilon$，逃逸给 $\epsilon^2$ | 与最新两支检验的灵敏度相同，见下文 |
| 原量两个系数 | 环给 $d_0^2\epsilon^2/\ell$，逃逸给 $d_0^2\epsilon^2$ | 超长环的二次系数可以很小，固定时段很难看见 |

上表只移入一个假想分量以核对各系数。一般情形下，若无额外环，由上式得到 $c q^{1+1/g}\le B\le d_0^2 q^2$。这里 $1+1/g$ 约为 $16.14$。只知一个很小的有限层数值，连它与极限之间的误差都还未控制，无法据此确认 $q=0$。

**有限层的灵敏度顺序可能倒过来。** [T557 末节](nearest-limit.md) 证明，对同一假想额外环 $O$，若 [T515](intercept.md) 首次检出它的层数为 $N_O$，而 [T553](nearest-row.md) 首次有一项来自它的行号为 $k_O$，则按快捷步数有 $2k_O/N_O>65$。逐环首现行号的上下界之比小于 $1.00312$。一旦 T515 在第 $N$ 层非空，T553 也一定在某个 $k<N\ln(N/7)$ 的行上出现同一环的负项。见证是先走纯偶步到最小环点，再绕整圈。反过来，[T557](nearest-limit.md) 的极限损失 $B_O$ 大于 T562 给该环权重的 $8.43\cdot10^{15}$ 倍。等待和放大都与环长除以一圈实修正成正比。排查周期先用 T515，不能用 T553 的有限空窗支持无环。这里说的是首次出现单项，整行可能还有抵消。

## 三处仍有独立算术内容的缺口

**1　把额外环与逃逸分开，先看两支谁付损失。** 对照 [式 (793)](clipped.md) 写 $Z=\sum_{\mathcal C}q_C+\sum_{\mathcal X}q_C^2$。在 [T559–T563](discount-pairs.md) 中，局部有符号和 $S$ 只读逃逸，$\Pi_n$ 只在极限读额外环。由 (1514)、(1522)、(1523) 立刻有
$$
 e^{-0.111406} d_0^2 Z\ \le\
 \lim_n(X_n+\Pi_n)=S+d_0\sum_{\mathcal C}q_C\ \le\ d_0 Z .
$$
新的[有限层对照](discount-pairs.md)还把最晚读数对齐。取 $m\ge2,\ n=\lfloor m/2\rfloor$，则
$$
 d_0 Z_m\le C X_m+\Pi_n+C/m,\qquad
 X_m+\Pi_n\le \tfrac73 d_0 Z_m+C/m .
$$
新旧表都只读到 $m$。这里比较的是截过回访的有界量。证明用环上的 $P_{2n}(O)-P_n(O)$ 支付检出的回访，保留入口扣项。没有把有限层比较偷换成“若极限正就调整常数”。

对**未截的原量**，同一截止时刻还能使用 (1524)，其中 $X$ 取 $m$，$\Pi$ 取 $n$，步数系数取 $m$，另付 $C\rho_m$。$\rho_m$ 是 T421 的正源在 $(n,m]$ 才首次进入额外环的总权。已证 $\sum_{j\ge1}\rho_{2^j}\le d_0$、$\rho_m\to0$，且 $\rho_m\ll(X_m+1/m)^{0.06603/1.06603}$。所以这笔延迟费用不会给极限增加常数。仍留下含 $m(\Pi_n+C/m)^{21/10}$ 的回访项。隐常数未数值化。

**哪些计算可以省掉。** [T308 自检回代](clipped-sample.md)直接把 T307 的两部分作相邻层差，证明它们各自收敛。对 $K=1/6$，用 $u(t)=\min(t,K)^2,\ v(t)=(t-K)_+$，只读同一深度 $n$ 的普通 $P_n$。按 T186 选出从 $[1,R]$ 在前 $2n$ 个时刻见到两臂的合并行，至多查 $2\lfloor R\rfloor+1$ 个逆像值。求每行合并前后的函数值之差，再减第 4 点的流出，未选行误差对 $n$ 一致为 $O(R^{-0.06603})$。全表两项差分别趋于 $B$ 与 $z_{\rm cyc}$，非周期的越阈误报在全部层加权可和。这个读法省去窗口平均和三进制斜率表，失去 T562 对误报最终全无的保证，也没有 T560 的局部负号信息。单点逆像仍可能很贵。只为分开主项时先用它，要研究算术符号再回 T560。

值得单查的是 (1517) 在非周期末点对 $\mathscr H(3a+1)$ 与 $G(a)$ 的同点约束，以及 (1518) 对每个额外环强制出现的负部。**不能把 (1517) 用在环上。** 在环上应估 (1519) 的负部，在逃逸路上要给整个 $S$ 反向上界。排除所有高处负项是更强的充分条件。[T515](intercept.md) 可交叉检查额外环，空一层不够。这里的 $S$ 与式 (198) 的双参数和有不同零点。

**2　先区分普遍换元，再研究有限不下降的限制。** 对 [式 (593)](relative-kernel.md) 的完全不变集 $G$，记 $N(t)=\#(G\cap[1,t])$，$L(t)=\sum_{x\le t,\ x\in G}1/x$，$u=(2t-1)/3$，$t$ 取正整数。直接换掉唯一奇前驱，并用 $1_G(2x)=1_G(x)$ 得
$$
 \begin{aligned}
 \sum_{y\le t,\ y\in G}(3\,1_{y\equiv2\ (3)}-1)&=3N(u)-3N(u/2)-N(t),\\
 \sum_{y\le t,\ y\in G}\kappa(y)
 &=\tfrac12\{L(u)-L(u/2)\}-\tfrac12\{L(t)-L(u)\}.
 \end{aligned}
$$
这里 $\kappa(y)=3\,1_{y\equiv2\ (3)}/(2y-1)-1/(2y)$。两段极限相减正是 $d_0d(G)$。这解释了为何对完整不变集只做模 3 换元，仍然会读到原密度。

若把 $G$ 换成 $H>j$，写 $L_j(v)=\sum_{x\le v,H(x)>j}1/x$，则在 $j\ge1$ 时有
$$
 \sum_{\substack{y\le t\\H(y)>j}}\kappa(y)
       =L_{j+1}(u)-\tfrac12 L_j(u/2)-\tfrac12 L_j(t).
$$
因为 $H(Tx)>j$ 等价于 $H(x)>j+1$，其中 $x=1$ 处要用 $j\ge1$。把第一项的 $j+1$ 改成 $j$ 会多算 $\sum_{x\le u,H(x)=j+1}1/x$，这一层在 $u\ge2^{j+1}$ 时就是 $h_{j+1}\to d_0 p>0$。参见 [式 (196)–(198)](../21-Clock/trace.md)。因此在完整和里漏掉一次时钟移动，会改掉极限常数。

真正有内容的是 (593) 第二行。本次把 [T506](primitive-test.md) 回代 [T230 末节](relative-kernel.md)，将上端点从 $v^{18}$ 降到 $v^{15.15}$，同时收紧不下降筛选。若 $v=\min G$ 很大，则
$$
 \sum_{\substack{v\le x\le v^{15.15}\\ x\in G\cap F^*}}\kappa(x)
   =d_0d(G)+o(d(G)).
$$
$F^*$ 要求在比位长任意固定幂更长的时间内仍未进入该档门槛以下。误差中 $v^{-15.15g}=o(1/v)$ 用到 $15.15g=1.0006272>1$。这缩小了必须估计的集合，仍需在保留 $G$ 标签时排除正偏差。即使得到对充分大 $v$ 的矛盾，还要有效化门槛并覆盖剩余有限区间。

**这一路线有一个更强的反向检验。** 若只把永久分量换成高度 $B\ge Z\,2^{\sqrt{\log_2 Z}}$ 的单个图内分量，$Z=v^{15.15}$，并把时限取为位长的 $4/3$ 倍，那么对任何仍存在的此类分量，保留和同样等于 $(d_0+o(1))N(Z)/Z$。这里 $v$ 是图内最小元，$N$ 按图内计。因而用有限标签对所有大 $v$ 压到小量，会连同“在高度 $v^{15.15+o(1)}$ 内就已和较小点相遇”一起证明。延长到 $F^*$ 的时限，两种读数相差的主项只可能来自 $v\le x\le v^{1+o(1)}$ 的源，先经唯一出口越界，再回落到 $v$ 以下。它是有符号项。[证明与小图反例](relative-kernel.md)给出该项的绝对上界和适用范围。

**3　让同一个整数同时通过所有前缀。** [T480](height-record.md)–[T482](record-rotation.md) 给分量最小整数的短前缀必要条件和倒数尾。[式 (1338)](minimum-orbit.md) 对逃逸分量还选出一条所有前缀都取到最大逆斜率的路。有希望使用的是同一源的二进制延长与三进制竞争，不能让不同长度各自换一条最优字。须分清最小整数和最小修正源，后者不必是前者。[T518](intercept-carry.md) 的进位排斥不同偏移的原始代表，[T534](middle-carry.md) 说明排斥本身并未压低正号无进位的质量。[T501](minimum-orbit.md) 不覆盖周期。[T438](branch-energy.md)、[T441](cost-scale.md) 取消统一相遇速度后，仍要每个固定起点最终能与更小者相遇。[T442](branch-lift.md)–[T444](branch-sign.md) 阻止用固定短时限代替这个量词。

**本次自检发现了一条具体限制。** [T480 末节](height-record.md) 给出一族可证明到 1 的正整数，满足 $2^k\mid x+1,\ 3^m\mid x-1$。前 $k$ 步全奇。在每个 $j\le k$ 上，所有通往 $T^j x$ 且奇步数 $\le j+m$ 的逆路，不论多长，起点都不小于 $x$，斜率都不超过这条前缀。取 $m=k$ 即同时通过全部短前缀比较。还可指定 $T^k x=2^\ell$。由 (390)，当 $k,m$ 是位长的充分小固定比例时，任何非空的此类同余筛中，主分量比例仍趋于 $p$。所以仅让相邻层采用相容的二、三进制余数也不够。需要使用**同一个正整数的大小约束或超出这一范围的竞争路**。这不排除更长窗口有用。

**已能把对照系统分开到什么程度。** 在 [T482 末节](record-rotation.md) 的统一时限下，对每个 $B\ge171$，$0\le\Xi_1(B)-1\le0.00652911934193$。$\Xi_b(B)-\Xi_1(B)$ 在 $b=-1,5,7237$ 分别大于 $0.25229,0.38426,0.32680$。这里算的是图中通过时限检查的最小元倒数和，正号上界用到已覆盖小区间和整个高处的尾估计。这个差距不能排除一个极大的固定最小元。

## 一次反向检验，为什么已有两条尾界不能直接拼起来

在 [T178](first-pairs.md)–[T179](first-pairs.md) 中，主分量的两支首达乘积已恰好用完 $m(4)^2$。设 $\mathcal J$ 是任意至多 $R$ 个分叉，甚至允许事先知道每个极限值再挑选。令 $R$ 为正整数，$a_k=2k+1,\ b_k=6k+4$。在 $k=3,6,\ldots,6R$ 这 $2R$ 个位置上两支都是模 3 单位，且 $a_k\le13R,\ b_k\le40R$。所以由 [式 (460)](domination.md) 至少漏掉
$$
 2\sum_{k\notin\mathcal J}m(a_k)m(b_k)
 \ \ge\ \frac{c^2}{260R},
 \qquad m(y)\ge c/y\quad(3\nmid y).
$$
这是对**全部正项遗漏**的下界，不能算成非主分量下界。即使把已知主分量单独标出，也能由 (470) 的同一证明，在 $[K,2K]$ 取 $K$ 为 $R$ 的充分大固定倍数，得到漏掉的主分量权 $\gg1/R$。因为其中 $k\equiv0\bmod3$ 且在主分量的数目为 $(p/3+o(1))K$，$p>0$。

[T186](sparse-pairs.md) 的筛最多留 $R$ 个分叉。[式 (488)](entry-pairs.md) 及其末节的自检把总遗漏压到 $O(R^{-0.06603})$，两臂都漏时为 $O(R^{-0.13206})$。同样点数下，不能期待把**未经扣除的整尾**改成 $o(1/R)$，也不能把源半径当作 (470) 的高度截点。真正还缺的是保留表符号在无界多个尺度的上界，或对主分量作可计算的配对扣除。已有尾界足够让误差趋零，不能自行决定保留表的符号。

**新链是否避开了这个问题。** 对 T560 的 $D(a)$，保留从 $[1,R]$ 出发所有能走到的合并点，外面的有符号和记为 $S_R^{\rm out}$。本次在 [T563 末节](discount-pairs.md) 证明
$$
 \frac1R\ll S_R^{\rm out}\ll R^{-0.13206}.
$$
这次是**抵消完的净尾**。外面每一行非周期合并点的 $D(a)$ 都等于 T178 那一行乘 $1+O(R^{-0.06603})$。把外面整块额外周期分量的贡献从 T178 中扣掉后，两种尾的相对误差也是这一阶。边界树的平方和中，涉及首次速率入口之前的那部分已夹在 $c/R$ 与 $e^{C\sqrt{\ln R}}/R$ 之间。更大误差可能来自入口后的集中。这里的保留集可能无穷，不能按 T186 的有限行数使用。新符号确实消去周期，却不能靠高处普通行之间相消获得 $o(1/R)$。

## 后续成果的判别标准

优先在原文补定量改进和反例。单独改名、换分母、换采样时钟时，把旧量、变换和仍缺的不等式并排记录即可。对新上界分别问三个问题。

1. 代入一个固定但极小的 $q_D>0$，是否逼出与已证事实的矛盾，还是让新量也停在正数？
2. 是否只消掉了过冲、前缀传递误差、大最小元尾或有限阶段的误报？若回访项含 $nD_n^{21/10}$，单凭 $D_n=o(1)$ 不能把这个乘积删掉。
3. 证据是否用到了正号特有的算术约束，能否在 $3x-1,3x+5,3x+7237$ 已知反例上定位具体失效的步骤？[T417](small-count.md) 和 [T519](intercept-test.md) 各给一个可核对的失败点。

---

<details>
<summary>展开早期路线和历史常数</summary>

## 基础推导与历史复核入口

以下保留早期常数和公式编号，便于复核当时的估计。涉及固定覆盖半径时，另见 [T547](dual-clock.md)–[T548](dual-sweep.md) 和本页末的有限证据。

### 从式 (221) 直接读上界

**只看 1 的逆像。** 令 $H(x)$ 为首次到 1 的快捷步数，$h_k=\sum_{H(x)=k}1/x$，$d_0=\ln(4/3)/2$。任意 $K\ge0$ 令
$$
 V_n(K)=\sum_{k=2}^{K+1}(h_{k+n}-h_k)^2,\qquad
 B_n(K)=\sum_{k=K+2}^{K+n+1}(d_0-h_k)^2,\qquad
 D_n(K)=\sum_{k=K+2}^{K+n+1}(d_0-h_k).
$$
[式 (684)–(686)](deficit-shift.md) 给出
$$
 \boxed{\mathcal E_n\le C+V_n(K)+B_n(K)
       +((D_n(K))_++C)^2/102225496,\qquad
       \sup_K V_n(K)=o(n).}
$$
窗口可任意推迟。$B_n(K)/n$ 一致趋于 $d_0^2(1-p)^2$，$p$ 为主分量密度。只需沿一列证明其趋零，但尚未做到。若能做到，所有额外周期就被排除，最后一项可直接删去。[逐层缺额 (679)](deficit-layer.md) 和 [环均值 (681)–(683)](deficit-square.md) 给出这一步之前的无条件估计。不能把 $o(n)$ 的量先平方再当成 $o(n)$。

**只跑正向轨道。** 对 $m=\lceil\log_2 b\rceil$，令 $B_\mu^\times$ 收入所有 $3\nmid b$ 且在 $1\le j\le m+\lfloor m/5\rfloor$ 期间始终有 $T^j b>2^{-\mu j}b$ 的点。取 $\mu=1/65536$、$R=7+\lceil n^{8.8}\rceil$。用一张纯倒数表
$$
 X_n(R)^2=\sum_{y\ge3}
 \left(\sum_{\substack{b\in B_\mu^\times\\ b\le R}}
         \frac{\#\{1\le j\le n:T^j b=y\}}b\right)^2 .
$$
由 [式 (670)](rate-sum.md)，$X_n(R)^2/n\ll\mathcal E_n(2^n)/n\ll X_n(R)^2/n+n^{-0.00496}$。这条路无需识别环，但同一点的重复访问不能丢。原来的[按档截停](stopped.md) 有[对数放大反例](entrance-spikes.md)。换成[按速率截停](rate-gate.md) 后，[式 (665)](rate-weight.md) 才允许上下界使用相同的倒数。

**有限时限与偏移区分。** [式 (660)–(661)](clock48.md) 给 $x\le2^{48}$ 时 $H(x)\le\min(\lceil\log_2 x\rceil^2+45,2331)$。45 在 27 取到，2331 是统一上界。[式 (677)](rate-81.md) 在较短的截停预算下区分了 $+1$ 与 $+7237$ 的同一模 81 入口列。乘以偏移的三进制逆元后，整个局部系数表重新对齐。待证的是实际轨道能否把正的未达质量永久留在主环外。

### 早期上界的证明顺序

| 研究条目 | 所得估计及适用边界 |
|---|---|
| [T222](collision-data.md) · [T223](peak.md) · [T224](peak-tail.md) · [T225](peak-finite.md) | 有限前缀配对、三进制整数点值与高处峰值判据。 |
| [T226](relative-descent.md) · [T227](ternary-six.md) · [T228](six-blocks.md) · [T229–T230](relative-kernel.md) | 固定落点的模 3 消项、六重和证书与 $0.0571$ 的节省。未下降者保留相对核估计的主要障碍。 |
| [T231](relative-target.md) · [T232](relative-density.md) · [T233–T234](relative-columns.md) · [T235](power-tail.md) | 移动小目标、指定三进制列与短前缀的相对界，以及正向覆盖以外的平方和。 |
| [T236](gate-floor.md) · [T237](forward-only.md) · [T238](ring-floor.md) · [T239](cross-sample.md) · [T240](cross-control.md) · [T241](unscaled.md) | 每层逆像下界、多项式正源表、独立抽两张表及四个系统对照。原量的未归一化极限允许正无穷。 |
| [T242](stopped.md) · [T243](entrance-law.md) · [T244](square-tail.md) · [T245](entrance-floor.md) · [T246](entrance-weight.md) · [T247](reciprocal-tail.md) | 一份固定正权的分量质量、误差及首个未按时降档点的双侧估计。 |
| [T248](induced.md) · [T249](root-screen.md) · [T250](root-gap.md) · [T256](clock48.md) | 真实返回、带时限的公共尾合并、保留点必要条件和 48 位时限。 |
| [T251](monotone-hits.md) · [T252](downward.md) · [T253](ratio-variation.md) · [T254](cycle-delay.md) | 首达、原量和归一化量的下行变差及迟入环损失。 |
| [T255](entrance-spikes.md) · [T257](rate-gate.md) · [T258](rate-weight.md) · [T259](rate-sum.md) | 旧权重对数放大、改变截停条件、统一相对收敛、纯倒数原量界。 |
| [T260](rate-profile.md) · [T261](rate-offset.md) · [T262](rate-81.md) | 逆字局部权重的有限位逼近、余数重排及模 81 整数证书。 |
| [T263](deficit-layer.md) · [T264](deficit-square.md) · [T265](deficit-shift.md) | 由固定入口权回到 1 的首达层，得到上面的原平方和直接估计。 |

## 从原同前缀问题直接读出剩余主项

取 $N=i-1,\ n=\lfloor\beta i\rfloor,\ k=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。按完整 $k$ 位奇偶前缀分组，在类内有放回独立抽两个整数。令 $p$ 为主分量密度，$P_*,E_*$ 为非主周期分量与逃逸分量各自的密度平方和。

1. [分量乘积律 (530)–(532)](prefix-labels.md) 证明，类间方差趋零。原条件下若真有固定非主分量 $D$，则大多数类的有向共存比例趋于 $p\,d(D)>0$。[式 (533)](one-scale.md) 给 T28 在 $5i$ 的类内方差、T58 单尺度事件和 T77 第三档的共同极限 $p(1-p)$。[式 (535)–(536)](one-moment.md) 去掉 T43 的第二个小尺度。上述极限的存在不证明它们为零。
2. [同一时刻的判据 (570)–(571)](raw-prefix.md) 表明，只需在一列 $n$ 上证明 $\sqrt n\Pr(T^n x=T^n x'\ge3)\to0$。不加任何时差。[式 (567)](raw-transfer.md) 对回访修正后的整张分布给 $O(N^{-1/2-\gamma})$ 的均方误差。普通参考项的周期系数与逃逸系数非负，尚未排除。**T221 是条目号，式 (221) 是待证问题。**
3. [首次到达级数 (467)](first-pairs.md) 是另一条直接入口。令 $m(y)$ 为恰在第 $n$ 步首次到 $y$ 的所有原像倒数和的极限。要证 $2\sum_{j\ge1}m(2j+1)m(6j+4)\le m(4)^2$。该和绝对收敛，主分量本身恰好用完右端。对 $K\le 2^{47}-1$ 已有严格负的截点余量，未对任意 $K$ 排除额外正项。

### 原前缀推导的核对顺序

| 研究条目 | 可逐项复核的内容 |
|---|---|
| [T175](domination.md) · [T176–T177](mergers.md) · [T178–T179](first-pairs.md) · [T180](alignment.md) | 一步增量、任意慢发散及固定截点、首达支配和入口对齐。 |
| [T181](variation.md) · [T182](differences.md) · [T183–T184](forward-pairs.md) · [T185–T186](sparse-pairs.md) · [T187–T188](entry-pairs.md) · [T189](runs.md) | 绝对变差与首达乘积。只需筛出至多 $R$ 个双侧合并点，漏项有统一幂次界，合并点的数值可大于 $R$。 |
| [T190](binary-spectrum.md) · [T191](calendar.md) · [T192](shift-clock.md) · [T193](clock-average.md) · [T194](rare.md) | 同一串未读位的符号相关如何估计。共用位、零层等待及人工平移的作用各自分开。实平移比较与[公开第 355 稿](https://rstation.ai/problems/collatz/papers/355) 有共同思路，相关页给出独立论证及差别。 |
| [T195](edge-bound.md) · [T196](edge-test.md) · [T197](edge-control.md) · [T198](edge-data.md) | 相邻整数和仿射对在有限步里的分歧上界。负号、偏移 5 和 7237 在单位部分有严格正下界。 |
| [T199](mesh.md) · [T200](paired-grid.md) · [T201](grid-transfer.md) · [T202](grid-limit.md) · [T203](prefix-limit.md) | 变动步长、双商比较、真实前缀的余数重数和奇步数校正。 |
| [T204](density-rate.md) · [T205](prefix-labels.md) · [T206](one-scale.md) · [T207](one-moment.md) · [T208](prefix-control.md) · [T209](prefix-data.md) | 分量尾、类内共存、原问题的单尺度结论与四个系统的对照。稀疏指定的一条类仍只在 T150 的范围内有逐类保证。 |
| [T210](clock-law.md) · [T211](lag-average.md) · [T212](prefix-window.md) | 临界两只时钟相关。适当的时差平均给 $P_*+E_*$ 的等权系数。 |
| [T213](path-clock.md) · [T214](conditional-clock.md) · [T215](partition.md) · [T216](stopped-law.md) | 对平移比较控制例外率，继而同时处理多项式个标签和首次低落点的准确时刻。 |
| [T217](local-block.md) · [T218](local-box.md) · [T219](local-transfer.md) · [T220](raw-transfer.md) · [T221](raw-prefix.md) | 保留罕见历史的权重，再把计数格缩小。只配同一个格，把前缀误差降到确定时刻碰撞所需的精度。 |

## 正向访问与主环权重的三条上界

1. **只读主环。** 记 $D_n=nd_0-P_n(1)-P_n(2)$，$d_0=\ln(4/3)/2$。由 [式 (457)](principal-gap.md)，有绝对常数 $C$ 使
$$
 \mathcal E_n\le C(1+(D_n)_+)+(D_n)_+^2/102225496 .
$$
这里 $D_n$ 有统一下界。证明 $(D_n)_+=o(\sqrt n)$ 沿一列成立就足够。也可先求 $D_n/n$ 沿一列趋于零，再用 T110 排除额外分量。前者直接代入不等式，后者另用分量正下界。两条路线都缺主环到达权重的下界。[62 个区间](checks/gaps.csv) 中的负值只说明这些有限层的缺额在零下。
2. **原量的加性误差。** [式 (442)](additive.md) 把 $\mathcal E_n/n$ 写成一项有限正向轨道计算、所选环上各一个修正后的完整逆像和的加权平方，以及 $O(\exp[-c\ln^2(2+\ln n)])$ 的误差。这次误差直接作用在平方和上。非周期点及返期过长的点不需要求完整逆像和。
3. **二次项后的增长。** 令 $q_C$ 为分量密度，$A=d_0^2\sum q_C^2/\ell_C$，求和只取非主周期分量。由 [式 (451)](second.md) 有 $\mathcal E_n\le A n^2+O(n)$，且 $(\mathcal E_n-A n^2)/n$ 有极限，允许负无穷。尚未排除 $A>0$。即便 $A=0$，仍须控制逃逸。

### 只保留少量末点

对任意约分分数 $u/v$ 满足 $|u/v-\log_2 3|<1/v^2$，沿 $v\to\infty$ 取 $n=\lceil v^{1283/625}\rceil$。[式 (436)–(438)](short.md) 给出只由有限轨道选择的末点集 $A_n$ 与正整数权重 $w_y$，满足
$$
 \#A_n=O(n^{0.4614}),\qquad
 \left|\sqrt{\mathcal E_n(2^n)/n}-
 \sqrt{\frac1n\sum_{y\in A_n}w_yP_n(y)^2}\right|
 \le C e^{-c(\ln n)^{2/3}} .
$$
所有充分大的 $n$ 另有 $O(n^{0.822})$ 个测点的版本。以上给出**所需完整逆像和的个数**。候选路径搜索和每个 $P_n(y)$ 的逆字枚举另有成本。误差作用在平方根上，因未排除二次增长，不能自动用于平方之差。所有渐近式均未提供实用的起始门槛。

* 一个固定非主周期即使只留一个代表，也会独自产生二次主项。沿无回返轨道移动的末点可保留线性主项。两者在 [式 (220)](../22-Balance/limits.md) 中分开计算。
* 只问消失与否时，[式 (426)](sampling.md) 可将测点数压到任意慢地趋于无穷。这一条改用了回访归一化，不能当作上面的原量误差。
* [式 (400)](sharper.md) 和 [回返修正 (385)](integer.md) 也可将所测的每个 $P_n(y)$ 夹到一个整数递推值和它的 $121/81$ 倍之间。若继续攻 (438)，需要对这些有权重的点证明平方和沿一列为 $o(n)$。

## 最短证明路线

| 步骤 | 所得界与用途 |
|---|---|
| [T111](interval.md) · [T112–T113](vector.md) | 原像短区间、指数尾，及有符号核在前移后消项。以一段有限正源的访问次数近似全部逆像权重。 |
| [T114–T115](descent.md) · [T156–T157](cutoff.md) | 把没有经过低区的路径按首次下降失败分层。控制任意短区间、整层质量以及未除回访数的遗漏项。 |
| [T154](index-lemma.md) · [T155](two-primes.md) | 用有理点指数引理与整数辅助多项式补齐 [X](../23-Internal/separation.md)，供强指数使用。只证本库所需的特例。 |
| [T158–T159](markers.md) · [T160–T161](sampling.md) | 固定稀疏标记集与块首取样。对短周期整圈只读一次，不把绕圈次数丢掉。 |
| [T162](screen.md) | 按首次失败层向每个周期输送的权重再筛选。即使高源很晚才落到低环，也有单独的误差项。 |
| [T163](budget.md) · [T164](logarithms.md) · [T165](short.md) | 全部周期共用倒数幂和上界。按对数间距限制极短环的总数，将它们保留后再估余项。子列版本可跳过 T164。 |
| [T166–T167](projection.md) · [T168](additive.md) | 投影掉每条环的公共均值。用一次完整逆像和及小源修正恢复环均值，得到原量的加性误差。 |
| [T169](moving.md) · [T170–T171](second.md) | 让截点随时间移动，以非负延迟项控制有符号误差。周期入环权重的上偏差由对所有环可和的常数控制。 |
| [T172](positive.md) · [T173–T174](principal-gap.md) | 把完整向量分成总质量可算的正向部分与固定平方可和余项。只用主环缺额即得原量上界。缺额有界时原平方和有有限极限。 |

基础输入 [Q](../23-Internal/mixing.md)、[平衡合流](../23-Internal/sync.md)、[分量下界](../23-Internal/blocks.md) 采用上轮库内推导。使用 T155 后，清单中原先尚需 X 的 T16、T24、T45、T107、T109 已有库内推导。T18 仍缺侧支发散下界，另四个待证目标也保持原状态。[旧清单快照](../23-Internal/checks/dependencies.csv) 保留当轮口径。库内推导均为可审阅的数学论证，未作形式化证明器验证。

## 交叉检验和其他可能的入口

| 问题 | 结果与限制 |
|---|---|
| 窗口如何同时看见两类反例 | [T116](overlap.md) 得回访归一化后的精确极限。[T123–T124](increment.md) 给未归一化原量的最大正增量上界。负向增量趋零已证，正向未证。 |
| 原像能截到多高 | [T117](window.md) 以高斯时间权重逼近临界窗口。[T118](critical.md) 把消失改写成整数碰撞概率。[T119](source.md) 在 $\ln x>d_0 n+\omega(\sqrt n)$ 处给出高源尾界。[T125](maximum.md) 只比较两个窗口。 |
| 能否区分正负号及大偏移 | [T126](control.md) 对负号、偏移 5、7237 证明临界碰撞概率的严格正下极限。对大偏移剔除整倍数。实测中偏移 7237 在某些层反而低于正号，不能按有限大小判断极限。 |
| 能否只看同一完整前缀 | [T148](extra.md) 延长三进制模数。[T149–T150](progressions.md) 允许指定一条长度为充分小固定比例的完全交替前缀。逐个指定的结论不覆盖 0.52。[T220](raw-transfer.md) 对类平均已覆盖该比例。 |
| 如何估计有限层 | [T120](fibres.md) 利用最低正代表和余数配对。[T121](pressure.md) 给出配对增长底数。[T122](enclosure.md) 计算无穷逆像和区间。[T127–T128](cycles.md) 由有限下降限制可能的周期长度和二次项系数。 |
| 怎样分离逃逸 | [T129](reciprocal.md) · [T151](grid.md) 约束高处不重复段。[T130](phase.md) · [T131](harmonic.md) 以非零频率切出逃逸。[T132–T133](raw.md) · [T134–T135](gap.md) · [T136–T137](bands.md) 给出真实整数区间的相位系数、错时和跨带检验。 |
| 能否用正项量控制极限 | [T138](loss.md) 证明斜率和在每个正整数上收敛。[T139–T140](loss-limit.md) 给出极限权重的单调检验。[T141](loss-test.md) 显示有限层会反向波动。[T142](joint.md) · [T143](fibre-limit.md) 对照两种时钟及实偏移。 |
| 能否只算目标 1 | [T144](primary.md) · [T145–T146](moments.md) 用主环首次到达的极限矩夹住非主密度。[T147](integer.md) 逐层保留回返。[T152–T153](sharper.md) 收紧夹逼倍数，并在两条指定窄带上排除 $10^{15}$ 步以内的主环外同步碰撞。不能扩展为全体起点的结论。 |

公开工作的对应位置分别标在[三进制配对](pressure.md)、[整数极限](loss.md)、[实偏移](fibre-limit.md)、[倒数相位](phase.md)、[有理点指数](index-lemma.md)及[两对数积分](logarithms.md)。有重合的命题不主张首创。外部文献供对照，清单状态指本库内是否给了推导。

</details>

## 有限证据与复核

[第 0–76 层区间](checks/finite.csv) 计入高源无穷尾及交叉项。$\mathcal E_{47}/47\le0.0060183661<0.0060826497\le\mathcal E_{64}/64$。这两个不交区间否定全程单调下降。按 [T127](cycles.md) 从头筛查并验证 $1\le x\le2^{48}$，额外快捷周期若存在，长度至少为 102225496。[第 62 层首次到达权重](checks/first.csv) 的区间为 $[0.122432585330,0.122432585380]$，它与极限的误差尚未估到该精度。

[第 72–126 层区间](checks/precise.csv)用[加倍一次的衔接](column-tail.md)把已完成的 45 位低源表与 46 位尾表合用，无须继续直接推进低源。第 72–126 层逐层都有外包，最小的已证上界出现在第 111 层，$0.0027057226\le\mathcal E_{111}/111\le0.0030633654$。这是指定层的区间。与 [T495](endpoint.md) 在很长时段中保证有许多合格层的量词不同。

[首达截点](checks/branch_limits.csv) · [按入口 4 对齐](checks/aligned.csv) · [稀疏合并表](checks/sparse.csv) · [相邻配对](checks/edges.csv) · [原前缀](checks/prefix.csv) 另收录有限层的对照，含 29 位内四系统的类统计。

[30 位同前缀](checks/mass.csv) · [三进制六重和](checks/ternary.csv) · [四系统交叉样本](checks/cross.csv) · [入口放大](checks/spikes.csv) · [模 81 入口权](checks/rate81.csv) · [时间筛](checks/clock48.csv)。两套时间筛、基准区间和独立计数的复算命令见 [T256](clock48.md)。抽样的随机性只用于选取起点。

在项目根目录执行以下命令。第一条核对本轮清单、公式编号、分数计算、若干小规模直接枚举和已存整数摘要。第二条核对上一轮快照及本轮回填。第三条重跑轨一核心检查。

~~~powershell
python -B -X utf8 24-Occupation/checks/audit.py
python -B -X utf8 23-Internal/checks/audit.py --history
python -B -X utf8 11-Foundations/checks/core.py --full
~~~

快速检查只需要 Python 标准库，不可用优化模式关闭断言。**完整复算**另需支持无符号 128 位整数的 C++17 编译器、数 GiB 临时内存和较长运行时间。以下命令可在已载入 x64 C++ 开发环境且 clang-cl 在路径中的 PowerShell 使用。编译输出放在临时目录，完整复算逐项与入库数据比较。程序依次运行，正向平方和单项约需 8 GiB 内存，48 位下降段有 661,178,852,509 次直接检查。另有 T256 的 604,670,592,174 次及两个约 372 亿次的时间筛。

~~~powershell
New-Item -ItemType Directory -Path tmp -Force | Out-Null
Get-ChildItem -LiteralPath 24-Occupation/checks -Filter '*.cpp' | ForEach-Object {
    $base = 'tmp\' + $_.BaseName
    clang-cl.exe /nologo /O2 /std:c++17 /EHsc /W4 ("/Fo:" + $base + ".obj") ("/Fe:" + $base + ".exe") $_.FullName
    if ($LASTEXITCODE -ne 0) { throw $_.Name }
}
python -B -X utf8 24-Occupation/checks/audit.py --replay-dir tmp --threads 6
~~~

也可只重放单项。例如查第 76 层区间用下列第一条，查两个范围和独立筛选用第二条。

~~~powershell
python -B -X utf8 24-Occupation/checks/finite.py --replay tmp\finite.exe
python -B -X utf8 24-Occupation/checks/cycles.py --replay tmp\descent.exe tmp\extend.exe tmp\sieve.exe
~~~

摘要复核不会重走数千亿条轨道。完整复算也只覆盖所列范围，均不能判定式 (221) 的渐近主项。
