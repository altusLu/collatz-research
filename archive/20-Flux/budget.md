# XX　T73–T75　两尺度共存的一个标量上界

[总览](README.md) · [计数定义](frontier.md) · [原 T58](../18-Front/pairs.md) · [外部材料与采用范围](sources.md) · [有理数核对](checks/budget.py)

本页把各个完整前缀类的乘积同时上界为一个有限的算术和与其上限之差。启发来自 [Weaver 第 176 稿第 2 节式 (5)](https://rstation.ai/problems/collatz/papers/176)。这里加入三个限制，分别为**在 1 停止、保留总时钟、只认可短时间内已核实到 1 的小目标**。T73–T74 的不等式在下面独立证明。最后的反例推论另列条件。未采用该稿的普通深度极限定理。

## 1　只用正整数模计数定义的和

令 $\lambda=\log_2 3,\ g=2-\lambda,\ \beta=2/g,\ d_0=\ln(4/3)/2$。$K$ 是奇步预算，和前文的首次入环时刻不同。取
$$
 w=\lceil K^{3/5}\rceil,\quad Y=K^3,\quad M=\lfloor gK\rfloor,\quad
 \mathcal J=\{(j,E):0\le j\le K,\ E\ge j,\ |E-2j|\le w\}.
$$
$E$ 为快捷步总数。$S(v)=(3v+1)/2^{\nu_2(3v+1)}$ 为奇数映射。$H(v)$ 为快捷映射首次到 **1** 的步数。对正奇目标 $z$，用 [式 (143)](frontier.md) 定义
$$
 \begin{aligned}
 C_{j,E}(z)&=\mathcal N^0_{E,j}(2^Ez)-
                  \mathcal N^0_{E-1,j}(2^{E-1}z) &&(E\ge1),\\
 C_{0,0}(z)&=1,\qquad W_{j,E}(z)=3^j2^{-E}C_{j,E}(z).
 \end{aligned}
 \tag{156}
$$
下标越界时计零。第二项恰好删去首位为偶的字。因目标为奇数，剩下的字从奇数开始，恰好走完 $j$ 个完整奇步。原像正性仍由 (144) 的逆读保证，这次无区间上限。

设 $\mathcal G_K=\{3\le z\le Y:z\ {\rm 奇},\ H(z)\le w\}$。可直接迭代 $w$ 步建立，超时者不归类。取
$$
 \boxed{\displaystyle
 \mathcal B_K=\sum_{(j,E)\in\mathcal J}
 \left[
 W_{j,E}(1)-\tfrac34 W_{j-1,E-2}(1)
 +\sum_{z\in\mathcal G_K}\frac{W_{j,E}(z)}{z(3z+1)}
 \right].}\tag{157}
$$
减项只在 $j\ge1,E\ge2$ 时使用。被减的下标无需再通过窗口。第一部分是非负的，因主环的完整奇步只有 $1\mapsto1$，恰占两个快捷步，斜率为 $3/4$。删掉最后一次自返，恰好留下首次到 1 的字。第二部分是到 1 之前的补偿。与 [XIX 的交替检验](../19-Alternation/gates.md) 相同，使用了逐步交替的真实主环。

## 2　T73　逐条轨道的权重不超过 1

对奇源 $v$ 写 $z_j=S^jv$，$E_j$ 是对应总时钟，$f_0=1$，
$$
 f_j=\prod_{a<j}\frac{3z_a}{3z_a+1},\qquad
 \frac{f_j}v=\frac{3^j2^{-E_j}}{z_j}.
$$
一直到首次到 1 为止，在每个 $z_j>1$ 处分出 $f_j/(3z_j+1)=f_j-f_{j+1}$，首次到 1 分出全部剩余 $f_j$，以后不再分。未到者仍按前一条规则。只保留 $(j,E_j)\in\mathcal J$ 且 $z_j\in\{1\}\cup\mathcal G_K$ 的分出量，记合计为 $q_K(v)$。逐项按 (156) 汇总得
$$
 \mathcal B_K=\sum_{v\ {\rm 奇}}\frac{q_K(v)}v,\qquad 0\le q_K(v)\le1 .
 \tag{158}
$$
这个恒等式没有引入随机停时。到 1 以前不重复，故任一保留项的
$$
 L_j=-\log_2 f_j\le(3\ln2)^{-1}\sum_{a<j}1/z_a=O(\ln(K+2)).
$$
由于 $\log_2 v=E_j-\lambda j+\log_2 z_j-L_j$，有
$$
 \log_2 v\le gK+w+3\log_2 K,\qquad
 E_j-\beta\log_2 v=-\frac{\lambda}{g}(E_j-2j)-\beta\log_2 z_j+\beta L_j .
$$
从 $z_j$ 到 1 至多再用 $w$ 步，故充分大 $K$ 时
$$
 q_K(v)>0\quad\Longrightarrow\quad H(v)\le\beta\log_2 v+6w.
 \tag{159}
$$
由奇数倒数和 $\sum_{v\le X,\ v\ {\rm 奇}}1/v=(\ln X)/2+O(1)$，超出 $2^M$ 的部分至多 $O(w)$。因此
$$
 \boxed{\displaystyle
 0\le \mathcal B_K\le d_0K+O(w),\qquad
 \mathcal R_K:=\sum_{\substack{v\le2^M\\v\ {\rm 奇}}}\frac{1-q_K(v)}v
 =d_0K-\mathcal B_K+O(w).}\tag{160}
$$
有限 $K$ 不能把 $d_0 K$ 当作绝对上限。

### 为什么这项上界可以从另一面检验

记 $\mathcal F_K(s)$ 为 $v\le2^M$ 奇数中满足 $H(v)\le\beta\log_2 v+s$ 的倒数和。还有无外部输入的夹逼
$$
 \boxed{\mathcal F_K(w/4)-O(w)\le\mathcal B_K\le\mathcal F_K(6w)+O(w).}\tag{161}
$$
右侧已证。证明左侧，删去 $\log_2 v\le w$ 和 $\log_2 v\ge gK-4w$，代价 $O(w)$。按 $2^{n-1}<v\le2^n$ 分组。用 [式 (83)](../18-Front/height.md) 取更大的门槛 $2^{\lceil C\log_2 K\rceil}\ge Y$，对 $w\le n\le M$ 可统一放大 $C$。除每组比例 $O(n^{-3})$ 外，首次到达 $[1,Y]$ 不早于 $\beta\log_2 v-O(\sqrt{K\ln K})$。这是下界，所以可从更大的门槛转回 $Y$。各组坏点的倒数和合计 $O(1)$。

对保留的快点，所有首次到 1 以前及当次的 $z_j\le Y$ 都满足
$-O(\sqrt{K\ln K})\le E_j-\beta\log_2 v\le w/4$。这里 $j\le E_j=O(K)$，不重复给同样的 $L_j=O(\ln K)$。代入 (159) 前的等式，得 $|E_j-2j|\le w$。又 $g j=\log_2 v-(E_j-2j)-\log_2 z_j+L_j\le gK-3w+O(\ln K)$，所以 $j\le K$。剩余时间至多 $w/4+O(\sqrt{K\ln K})<w$。被删掉的仅是 $z_j>Y$ 的各项，每条轨道总损失 $O(K/Y)$，乘整个倒数和仍为 $O(K^2/Y)$。相加即得左侧。

## 3　T74　将实际共存乘积、原联合事件同时压到缺额上

每个尺度 $i$ 按原规则取 $N=i-1,\ b_i=\lfloor\beta i\rfloor$，选定短窗 $h_i=\lceil200i^{3/5}\rceil$。记 $p_{c,0}=p_c(b_i+\lfloor h_i/3\rfloor)$，$P_i(D)=\langle p_{c,0}\pi_c(D)\rangle$，$U_i=U_i(1/10)$。对任意固定非主分量或其并集，令 $s(r)=\lfloor0.89r\rfloor$，则
$$
 \boxed{\displaystyle
 \min_{\lceil M/2\rceil\le r\le M}
  \sum_{i\in\{r,s(r)\}}\left(P_i(D)+U_i\right)
 \ll \left(1-\frac{\mathcal B_K}{d_0K}\right)_++K^{-2/5}.}\tag{162}
$$
同一结论对这段 $r$ 的**算术平均**成立。右端完全不依赖 $D$。这一条用全源超时率放宽类内乘积，牺牲了类间抵消，换取原上端 $2^N$ 和类标记同时消失。保留类标记的式子是 [式 (151)–(152)](local.md)。

**证明。** 该段所有尺度满足 $M/3\le i\le M$，对充分大 $K$ 有 $\lfloor h_i/3\rfloor>6w+1$。若 $x=2^a v$，$v$ 为奇且 $q_K(v)>0$，则由 (159)
$$
 H(x)=a+H(v)\le\beta\log_2 x+6w\le b_i+\lfloor h_i/3\rfloor .
$$
所以 $P_i(D)\le\Pr(Y_{b_i+\lfloor h_i/3\rfloor}>2)$。由 [T65 式 (124)](../19-Alternation/flux.md) 的两项均要求本端在第一时刻尚未入环，$U_i$ 至多为同一概率加 $O_A(i^{-A})$。两者都可用 $1-q_K(v)$ 作上界。

对固定 $x$，$\sum_{N:2^N\ge x}2^{-N}\le2/x$。对 $a\ge0$ 再求和至多 $4/v$。$r\mapsto s(r)$ 每个值至多出现两次。故所有 $r$ 的和至多 $24\mathcal R_K+o(1)$。除以项数并用 (160) 得 (162)。没有把不同尺度的最小值分开取。

## 4　T75　剩余问题和两个反向检查

1. **条件充分性。** 沿一列证明 $\mathcal B_K/(d_0K)\to1$ 即够。若采用 [P 固定目标正下密度](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，任一反例轨道上都有固定的正奇单位目标，其前驱有正下密度，且 $q_K$ 全为零。故按上面的同一求和证明，$\limsup_K\mathcal B_K/(d_0K)<1$。直接走这条路只用 P。若采用原 [T58 的 S、J](../18-Front/pairs.md)，则 (162) 与 (108) 也给出同样矛盾。
2. **逆向校验。** 若所有正整数都进主环，再采用 [B 式 (2) 的有限迟到推论](../18-Front/pairs.md)，(161) 给出 $\mathcal B_K/(d_0K)\to1$。具体地，对每档 $n$ 的 $[1,2^n]$ 取增加量 $\lceil n^{11/20}\rceil$，有限迟到者比例 $o(1)$，环内到 1 只差至多一步。在上半档 $n-1<\log_2 v\le n$，该增加量连同取整与档宽误差最终小于 $w/4$。坏点各档倒数和 $o(1)$，求和为 $o(K)$。这里没有给 B 添加速率。
3. **只盯住目标 1 会有严格缺口。** 删除 (157) 中全部 $z>1$ 的补偿项，即使所有数最终到 1，在 P 下剩余和的上极限除以 $d_0K$ 也严格小于 1。事实上凡奇源经过 5，首次到 1 的剩余权重至多 $15/16$，窗口未收录时更小。P 作用于 5，得到正比例的前驱。其奇部也经过 5，按第 3 节的 $4/v$ 计数，这些奇部在 $2^M$ 以下的倒数和 $\gg K$。故仅此一项就损失 $\gg K$。这与 1 环自身逐步零分相容。

[精确有理数核对](checks/budget.csv) 给 $K=2,\ldots,10$。程序分别从 (143)、逆向整数边和每条奇源的实际乘积复算 (157)–(158)。在 $K=10$ 时，窗口删去 147 条绕圈字，保留 173 次分配，所涉奇源 134 个。有限比值大于 1，与 (160) 的边界项相容。小预算没有给出渐近饱和的证据。

**开放项。** 需要 (157) 的下界 $d_0K-o(K)$，或直接压低 (151) 的主项。普通模分布的绝对误差无法给出指数稀有的单个原子所需的相对精度。[下一页](tail.md)给出任意缓慢增长的小目标截断和固定截断的严格损失。尚未证明饱和，也未排除第二个周期或逃逸。
