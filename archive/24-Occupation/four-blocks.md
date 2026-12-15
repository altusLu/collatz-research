# XXIV　T420　四块和一次换权，不下降计数的节省达到 0.062

[总览](README.md) · [二进制四重和](four-moment.md) · [双素数间距](two-primes.md) · [六块比较](six-blocks.md) · [接入原量](four-gate.md)

令 $\lambda=\log_2 3,\ \alpha=1/\lambda,\ k=\lfloor m/3\rfloor,\ L=m+k$。取任一实区间 $I$，$|I|\le2^m$，以及 $0\le D\le L/65536+2$。有
$$
 \boxed{\begin{aligned}
 \#\{x\in I\cap\mathbb N:\lambda A_i(x)-i\ge-D\ (0\le i\le L)\}
 &\le 2^{h L-d k+(\gamma+1/4)D+o(m)}
   \ll 2^{(1-0.06201)m},\\
 h&=-\alpha\log_2 p-(1-\alpha)\log_2(1-p)<0.953412,\qquad
 \gamma=\log_3(p/(1-p))<0.359 .
 \end{aligned}}\tag{1106}
$$
沿用 (1103) 的 $p,p',d,d'$。$o(m)$ 一致于区间位置和上述 $D$。若 $D=o(m)$，可用 $0.06202$。同 (587) 的六块计数相比，这里须读至 $m+\lfloor m/3\rfloor$，不可直接改写较短时限上的旧指数。

## 1　四个记录和首块的间距损失

先给长 $L$ 的二进制字每位 1 权 $p$。实际 $x$ 对应惟一字及 (264) 的余数 $b(w)$，$b(w)/2^L$ 必须落在一个长至多 $2^{-k}$ 的圆弧内。对大 $m$ 每字至多对应一个这样的 $x$。

从第一个下标起依次切四块。每块首次使
$\max_{0\le i\le t}(i+\lambda\,\#\{\text{第 }i\text{ 至 }t-1\text{ 位的 1}\})\ge k$
时结束。记最早的最大切口为 $u$，后段有 $r$ 个 1，块长 $t$，总 1 数 $s$。按 (266)，$t\le k,\ k\le u+\lambda r<k+\lambda$，故 $L\ge4k$ 一定放得下，且 $r\le t-u\le\lambda r$。只固定四份记录 $(t,s,u,r)$ 与余下的尾字。对第 $i$ 块，设块首为总下标 $j$，$M=L-j$，$a$ 为块尾以前累计的 1 数。若含有合格字，则
$$
 \lambda a\ge j+u-D+\lambda r\ge j+k-D,\qquad M\ge k .
$$
首块可能差 $D$，其余块的 $j\ge k/\lambda>D$，不再有此损失。上式完全由记录可查。

令 $C=C_s(w)$ 为本块的整数分子，$Z=[-3^{-a} C]_{2^M},\ J=\lfloor Z/2^{M-k}\rfloor$。由 (267)，$0\le C\le3k2^k$，且总弧条件只允许四个 $J$ 的和在模 $2^k$ 下取至多 8 个值。对一个记录取四份字，以 $\sum_\pm$ 表示前二加后二减。若 $\sum_\pm J=0\bmod2^k$，则
$$
 \boxed{\begin{aligned}
 D'=\sum_\pm C&=2^M a'-3^a b',\qquad |b'|\le4\cdot 2^{M-k},
                                     \quad |D'|\le12k2^k,\\
 \#\{D'\}&\le 2^{D_i+o(k)},\qquad D_1=D,\quad D_2=D_3=D_4=0 .
 \end{aligned}}\tag{1107}
$$
对不同 $D'$ 之差，用 (409) 推出的 (263)，下限换成 $\lfloor k-D_i\rfloor$，二幂、三幂都位于要求范围，系数差也满足上限。间距可取 $2^{k-D_i-o(k)}$，即对任意预定的正比例损失都有充分大门槛。这是这里唯一需要两素数间距之处，门槛尚未有效化。

## 2　从同一个整数分子读完整的二进制低位

在每份固定记录的后 $v=t-u$ 位上，把 1 的字权暂换到 $p'$。原权除以新权是
$(p/p')^r ((1-p)/(1-p'))^{v-r}$。先对所有四份付这个固定比，再去掉停止、切口和个数限制。此时 $C_s$ 仍使用记录中的目标个数 $s$。对每个固定 $D'$，取必要条件 $\sum_\pm C_s\equiv D'\bmod2^t$，由 (1105)，四重质量至多
$$
 \boxed{\begin{aligned}
 C_0 2^{-du-d'v}
       \left((p/p')^r ((1-p)/(1-p'))^{v-r}\right)^4
 &\le C_0 2^{-d(u+\lambda r)}\le C_0 2^{-dk},\\
 K=d'+4\log_2\frac{1-p'}{1-p},\quad
 Q=4\log_3\frac{p'(1-p)}{p(1-p')},\quad
 Q+\min(K,K/\lambda)&>0.999729>d .
 \end{aligned}}\tag{1108}
$$
第一行的后段指数恰为 $K v+Q\lambda r$，用 $r\le v\le\lambda r$，$r=0$ 时后段为空。数值由 [有理数核验](checks/four.py) 给出。若仍按原偏置 $p$ 在整块逐位估算，则只能按 $t$ 付费，$t$ 与跨度 $u+\lambda r$ 可以相差正比例。换权利用了在后段花较少位就达到同一跨度时需要较多的 1。

## 3　转回实际区间

固定四个实际记录，在模 $2^k$ 上记其格质量为 $f_i$，不除以记录概率。于是 $2^{-k}\sum_\xi|\widehat f_i(\xi)|^4$ 即相应的四重碰撞质量，由 (1107)–(1108) 至多 $2^{-dk+D_i+o(k)}$。傅里叶反演和四次 Hölder 使每格质量至多 $2^{-dk+D/4+o(k)}$。只有第一块付 $D/4$，四个记录不必相同。尾字全部相加花 1，记录表至多 $(k+1)^{16}$ 种，仍落在 $o(k)$ 内。

合格字总 1 数至少 $\alpha(L-D)$，因此各字原权至少 $2^{-hL-\gamma D}$。相除得 (1106)。最后的严格余量由
$$
 1-h+(d-h)/3>0.062024,\qquad
 1-h+(d-h)/3-\frac{4(\gamma+1/4)}{3\cdot65536}>0.062012
$$
给出。取小一档指数吸收所有次指数因子。没有使用实际轨道的后续独立性。
