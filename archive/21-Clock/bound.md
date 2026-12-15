# XXI　T86　用一个有限算术和控制指定尺度，不取平均

[摘要](README.md) · [上侧常数误差](constant.md) · [时钟传递](renewal.md) · [无外部输入的平均界](third.md) · [反向界](coupling.md)

这一页只用 Q。保留 [T77](../20-Flux/pairs.md) 的全部参数，记
$$
 \Delta_K=\left(1-\frac{\mathcal B_K}{d_0K}\right)_+,\qquad
 s=\lfloor0.89r\rfloor .
$$
对一切充分大的整数 $K$ 和所有 $r\ge64K$，有
$$
 \boxed{\displaystyle
 J_3(r)+J_3(s)
 \ \le\ \sum_{i\in\{r,s\}}\mathbb E_i(1-Q_i(x))
 \ \ll\ \Delta_K+K^{-1}.}\tag{190}
$$
特别地，可对每个指定的 $r$ 取 $K=\lfloor r/64\rfloor$。这个上界只含一个可由有限整数计数给出的量。与 (179) 相比，付出的代价是引入 Q，换来从平均到逐尺度，以及边界损失从 $K^{-2/5}$ 降到 $K^{-1}$。常数 64 只为留出窗口余量。

## 1　把低端缺额留在预算内

固定 $0<c<g$。定义
$$
 R_c(K)=\sum_{\substack{v\le2^{cK}\\v\ {\rm 奇}}}
             \frac{1-q_{K,w}(v)}v,\qquad w=\lceil K^{3/5}\rceil .
$$
[式 (175)](constant.md) 中的 $G_k$ 暂时删掉因子 $1_C$，只保留尚未在前 $k$ 个奇状态遇 1 的指示和生存乘积。记所得量为 $\widehat G_k$，以 $\widehat\phi_k$ 记相应均值。这时 $\widehat G_0=1$。同一递推成立，因为证明只需要超出预算后的标签沿轨道不变，此处用常值 1。

在 (176) 的证明中取斜率 $c$，令 $k=K+1$。所有实际保留的起始高度都满足 $u\ge L_0+ck>cK$，由 $t=0$ 的截断条件即可看出。因此对 $D\ge cK$，
$$
 \int_{cK}^D\widehat\phi_{K+1}(u)\,du\ge D-g(K+1)-O_c(1).
$$
取 $D$ 盖住全部正权重源。对所有奇源，包括永不到 1 的源，$q_{K,w}\le1-\widehat G_{K+1}$。只对 $v>2^{cK}$ 用这一上界，由 [式 (171) 下的积分换算](renewal.md) 得
$$
 \sum_{\substack{v>2^{cK}\\v\ {\rm 奇}}}\frac{q_{K,w}(v)}v
 \le\frac{\ln 2}{2}(gK-cK)+O_c(1).
$$
低端全部奇源的倒数和为 $cK\ln 2/2+O(1)$。两式合并恰好给出
$$
 \boxed{0\le R_c(K)\le d_0K-\mathcal B_K+O_c(1).}\tag{191}
$$
关键在于只把固定比例的低端留下。直接把 $c$ 取成 $g$，(176) 中反读块长的负漂移会消失，常数界不能这样延伸。

## 2　从低端选一次高度，再传给所有更大尺度

固定 $c=g/2$。对 $n\in[cK/2,cK]\cap\mathbb Z$，令
$$
 t_n=\Pr(H(X_n)>\beta n+6w)
$$
包含永久不达者。由 [式 (159)](../20-Flux/budget.md)，若 $x=2^a v$ 的奇部有 $q_{K,w}(v)>0$，则
$H(x)\le a+\beta\log_2v+6w\le\beta n+6w$。
按每个奇部在各尺度的总权重至多 $4/v$ 求和，得
$$
 \sum_n t_n\le4R_c(K),\qquad
 \text{存在一个整数 }n_0\in[cK/2,cK]\text{ 使 }t_{n_0}\ll\Delta_K+K^{-1}.\tag{192}
$$
选的是传递所用的辅助高度。最终的 $r$ 与 $s$ 已经给定，不参与挑选。

对任意 $i\in\{r,s\}$，令 $u=i-1$。把 [式 (173)](renewal.md) 的停止高度取成 $n_0$。终端尺度 $U_\tau\in[n_0-1,n_0]$，所以终端时钟超过 $\beta n_0+6w$ 的概率至多 $2t_{n_0}$。另一方面，
$$
 \Pr\{\tau>\lfloor\beta(u-n_0)+w_i/8\rfloor\}
 \ll \exp(-c' i^{1/5}),
$$
因为该时刻若仍高于 $n_0$，对应的辅助二项和必须正向偏离 $\gg w_i$。这里 $w_i=\lfloor5\lceil b_i^{3/5}\rceil/2\rfloor$。当 $r\ge64K$ 时，大、小两端都满足 $6w\le w_i/8$，可由 $b_i\ge4i$ 及 $s\ge0.88r$ 直接核验。因此除去上述事件，两段总时钟至多
$\beta u+w_i/8+6w\le b_i+w_i/4$。用 (173) 取 $A=2$ 得
$$
 \Pr_i\{H(x)>b_i+w_i/4\}\le2t_{n_0}+O(K^{-2}+e^{-c' i^{1/5}}).\tag{193}
$$
[式 (181)](third.md) 的快点估计再给 $\mathbb E_i(1-Q_i)\le\Pr_i\{H>b_i+w_i/4\}+O(i^{-2})$。这就证明了 (190)。使用的是一个**有限时钟**的尾概率，全程都没有把无限时钟识别成某个有限的迟到值。

## 3　可证的消失项和剩下的一项

由 (190) 还有
$$
 \sup_{r\ge64K}\{J_3(r)+J_3(\lfloor0.89r\rfloor)\}
 \ll \Delta_K+K^{-1}.
$$
沿任何一列 $\Delta_K\to0$ 就会给出整条尾部的消失。反方向在 S、Q、P 下见 [式 (188)–(189)](coupling.md)。目前已控制的是右端的边界损失以及窗口传递损失。$\Delta_K\to0$ 仍需证明，不能把有界上侧余项解释为同样大小的下侧余项。
