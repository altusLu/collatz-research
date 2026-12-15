# XXIV　T511　整张首访表与真正的首次到达列相差有界

[总览](README.md) · [最小点](one-column.md) · [截停前](stopped.md) · [先后顺序](monotone-hits.md) · [新入口](primitive-energy.md) · [周期总量](ring-column.md)

取 (1364) 的 $\sigma_y(x)$。用小写 $f_n(y)$ 表示首达时间**恰为** $n$ 的源倒数和，区别于从 $x$ 到 $y$ 的时间 $\sigma_y(x)$。令
$$
 \boxed{\begin{aligned}
 S_n(y)&=\sum_{x:\ \sigma_y(x)\le n}\nu'(x),\qquad
 f_n(y)=\sum_{z:\ \sigma_y(z)=n}1/z,\\
 Q_i'(y)&=\sum_{z:\ \tau'(z)\ge i,\ T^iz=y}1/z,\qquad
 Q^*(y)=\sup_{i\ge0}Q_i'(y),\\
 Q^*&\in\ell^2,\qquad
 \sum_{i\ge0}\|h'_i-\nu'\|_1<\infty .
 \end{aligned}}\tag{1367}
$$
下文都限 $y\ge3$。末行用 (623)、(664)、(1109)。具体说，$Q'_i$ 在二范数以可和速度趋于固定的 $Q'$，故上确界受 $Q'+\sum_i|Q'_i-Q'|$ 支配。入口上的一次范数还可用 (665) 的相对收敛和 $\sum_{x\in B'}1/x<\infty$。

## 1　首次到达的准确分解

对 $y\in B'$，(1365) 中项就是 $f_n(y)$。任取 $y\ge3$，有
$$
 \boxed{\begin{aligned}
 f_n(y)
 &=\sum_{\substack{x\in B'\\ \sigma_y(x)\le n}}
        h'_{n-\sigma_y(x)}(x)\\
 &\quad+1_{\{y\notin B'\}}\left[
             Q'_n(y)-1_{\{\ell(y)\le n\}}Q'_{n-\ell(y)}(y)\right].
 \end{aligned}}\tag{1368}
$$
从 $z$ 到 $y$ 的 $n$ 步路径若不晚于末时已截停，且从截停点开始首次到 $y$ 恰在末时，就进入第一项。未截停的路径由 $Q'_n$ 补上。这两项还会包括此前已到过 $y$ 的路径。若有这种情形，则 $y$ 在环上，最近一次先前访问必在 $n-\ell(y)$。要被计入，这次访问必须在截停点**之前**。每个环必经过入口，至少环的最小点是入口。故相应路径一一对应于 $y\notin B'$ 且到 $n-\ell(y)$ 尚未截停的原像。恰好扣掉上式最后一项。若 $y\in B'$，先前访问在截停之前不可能发生。

## 2　一次范数误差和二次范数误差分别结算

记 $\eta_n(y)=\sum_{i=0}^n\sum_{\sigma_y(x)=n-i}|h'_i(x)-\nu'(x)|$。每个 $x$ 在一次固定的正向时刻至多遇到一个目标，故 $\|\eta_n\|_1\le\sum_i\|h'_i-\nu'\|_1$。由 (399)、(1368)，
$$
 \boxed{\begin{aligned}
 |f_n-S_n|&\le 2Q^*+\eta_n,\qquad \sup_n\|f_n-S_n\|_2<\infty,\\
 e^{-0.379} f_n(y)&\le D_n(y)\le f_n(y),\\
 S_n(y)&\ll D_n(y)+1_{\{y\notin B',\ \ell(y)\le n\}}Q'_{n-\ell(y)}(y).
 \end{aligned}}\tag{1369}
$$
末行直接用 $h'_i\gg\nu'$，不用 $\eta_n$。首行的误差允许非单位入口在有限层有正权，不把它们按极限权逐项删掉。

这还给出 $\sup_{n,y}D_n(y)<\infty$ 以及 $\sum_y D_n(y)^2\ll n+1$。事实上 $0\le S_n\le d_0$ 且 $\sum_y S_n(y)\le(n+1)d_0$。这里从第 0 步开始数。若改计全部回访，一条额外环就可能令平方和长到二次量级。
