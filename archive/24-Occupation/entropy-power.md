# XXIV　T314　放大小分量的严格凹幂与一次消项

[总览](README.md) · [入口宽度](gate-width.md) · [合并熵](entropy-flow.md) · [原量](entropy-clock.md)

相对对数可以向小权重一侧移动。固定 $0<s\le1/100$，令
$$
 l_s(t)=(1-t^{-s})/s,\quad
 \mathcal H_s(Y)=\sum_{Tx\le Y}m(x)\big(l_s(m(Tx))-l_s(m(x))\big) .
$$
$\mathcal H_{Q,s}(Y)$ 同样定义，只读 $x\notin B$，权为 $Q$。零权项直接取零。不能在这两个式子里分别舍去增长的部分。令
$$
 D_s(Y)=\sum_b\nu(b)^{1-s}-d_0^{1-s}
                 -s\big(\mathcal H_s(Y)-\mathcal H_{Q,s}(Y)\big) .
$$
则
$$
 \boxed{\begin{aligned}
 D_s(Y)
  &=\sum_C w_C^{1-s}-d_0^{1-s}+\mathcal T_s(Y)+O_s(Y^{-0.003}),\\
 \mathcal T_s(Y)
  &=\sum_{\nu(b)>0}\nu(b)
       \sum_{\substack{j\ge0\\T^{j+1}b>Y}}
        \big(m(T^j b)^{-s}-m(T^{j+1}b)^{-s}\big)\downarrow0 .
 \end{aligned}}\tag{808}
$$
与 (803) 相比，保留了 $Q$ 的同高度值，因 (786) 的平均误差在乘 $Y^s$ 后不够用。

**证明。** 重做 (801) 第一行，改用
$W_s(x)=Q(x)(l_s(m(x))-l_s(Q(x)))$。在 (799) 例外集上，
$$
 \sum_{S_Y} W_s\le s^{-1}(\# S_Y)^s
                     \left(\sum_{S_Y} Q\right)^{1-s}
 \ll_s Y^{-0.015+0.983s}.
$$
在外部 $0\le W_s\le s^{-1}(m-Q)^{1-s}$，可按 $Q\le m-Q$ 或相反用平凡界或导数界。故这一段至多 $O_s(Y^{-0.014+1.014s})$。两个指数均小于 $-0.003$。这给出 $W_s$ 在高处的全部尾。沿轨道对 $l_s$ 相加时，$\sum_b\nu(b)^{1-s}<\infty$ 由 (663)、(665) 及 $1-s>0.954$ 保证。完全同 (802) 先补足 $B$ 上的边界，再作非负换序，得到 (808)。

用主分量 $p>0$ 和 $z=d_0(1-p)$ 有
$$
 \boxed{\displaystyle
 s p\, z^{1-s}\le \sum_C w_C^{1-s}-d_0^{1-s}
          \le D_s(Y)+C_sY^{-0.003}.}\tag{809}
$$
事实上差等于 $\sum_C w_C^{1-s}(1-q_C^s)$，每个非主 $q_C\le1-p$，且 $1-q_C^s\ge s(1-q_C)$。用 $\sum_{C\ne C_1}w_C^{1-s}\ge z^{1-s}$ 即得。故把 $s=1/100$ 固定，获得对 $z$ 的 $100/99$ 次幂上界。若要用于 (806) 的回访项，可直接在 (683) 里代入此处的 $z$ 上界。

(808) 是关于首达极限的结论。$\mathcal H_s$ 与 $\mathcal H_{Q,s}$ 在合并点上的单项都非负，二者之差的逐点符号在周期上未经保证。没有假设某个有限的 $D_s(Y)$ 就能给出不含余项的严格上界。
