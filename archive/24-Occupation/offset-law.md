# XXIV　T542　入口以前的实修正有无原子极限，任意硬端点仍可逐格消项

[总览](README.md) · [逆头部](critical-ballot.md) · [中心行](center-row.md) · [一段起点](terminal-strip.md) · [原来的线性权](critical-strip.md)

用 $\mu=1/128$ 的速率入口 $B,\tau,\nu$，也可用 (1109) 的 $B'$ 及其速率。记 $h_{t,b}(s;I)$ 为 (899) 再限 $\Delta_t(x)\in I$ 的倒数和，$I$ 是实轴上任意区间，端点开闭均可。置 $h_{0,b}=\delta_0/b$，此时实修正为零。令 $P$ 作用于符号格，为前后两个格的算术平均。则
$$
 \boxed{\displaystyle
 \sum_s\sup_I\left|h_{t,b}(s;I)-(P h_{t-1,b})(s;I)\right|
    \ll \eta(t)/b,\qquad \eta(t)=\exp(-c\ln^2(2+t)).}\tag{1460}
$$
这里先固定每个 $s$ 的区间再求和，允许区间随 $s$ 改变。没有说按实修正的每一个取值分别取绝对值后误差也可和。

## 1　短头部代替完整实修正的损失

固定 $t$，取 $l=\lfloor t/3\rfloor$，在两层都只看逆读前 $l$ 位产生的 $\delta_l$。由 (667) 有 $0\le\Delta_i-\delta_l\ll 2^{-\mu l}/b$，$i=t,t-1$。每个长 $l$ 的头部确定 $\delta_l$。对这样截短的条件，(1460) 由 (877) 第 1 节对所有头部及末格的**联合**一次误差得出。入口 $B'$ 用 (1109) 的替换，短段仍在被指定的头部之外。

若换回完整条件时有出入，$\Delta_i$ 必在某个端点的 $C2^{-\mu l}/b$ 邻域中。给定格 $s$，$A=3^{(i+s)/2}2^{-i}$ 已固定，而
$$
 x=b e^{-\Delta_i(x)}/A,\qquad
 A\le2^{-\mu i},\qquad 1/x\ll A/b .
$$
每个这样的邻域最多容纳 $1+C2^{-\mu l}/A$ 个整数。所有 $i+1$ 个格合计的倒数损失至多 $C(1+i)2^{-\mu l}/b$。在上一层，单格只接受两个相邻格的条件，成本至多加倍。这证明 (1460)，也解释了为什么不需要事先知道端点附近有连续密度。

## 2　极限测度与小区间

存在支撑在 $[0,C/b]$ 的有限无原子测度 $\Lambda_b$，总质量为 $\nu(b)$，且
$$
 \boxed{\begin{aligned}
 \sup_I\left|\sum_s h_{t,b}(s;I)-\Lambda_b(I)\right|
     &\ll\eta(t)/b,\\
 \Lambda_b(I)&\ll_\epsilon b^{-1}\min(1,(b\,|I|)^{1-\epsilon})
                       \quad(0<\epsilon<1).
 \end{aligned}}\tag{1461}
$$
对半直线求和，(1460) 使分布函数一致收敛，速率尾可用减小常数的 $\eta$。支撑由 (667) 固定。对长 $|I|$ 的区间，上一节的整数计数给单层上界
$C(1+t)(|I|+2^{-\mu t}/b)$，即使区间退化到单点也成立。因而极限分布函数无跳跃，所有端点约定均有同一误差。对 $0<b|I|<1$，取 $t=\lceil(b|I|)^{-\epsilon}\rceil$，用 $\eta(t)$ 快于任意倒数幂即得第二行。未证明 $\Lambda_b$ 存在有界密度。

## 3　取回一个指定格

$$
 \boxed{\displaystyle
 \sup_I\left|h_{t,b}(s;I)-p_t(s)\Lambda_b(I)\right|
    \ll \frac{1+\min(|s|,\sqrt t)}{b\,t^{3/2}}\qquad(t\ge1).}\tag{1462}
$$
固定 $I$ 解 (1460) 的递推。每项的时间和高度支撑与 (899) 完全相同，故 (900) 的双格差及较晚误差尾给上式。相同卷积用 (929) 的高斯尾还得 $C b^{-1}(t^{-1} e^{-c s^2/t}+\eta(t))$。这些界对任意区间一致，因而可以在等式左右选定同一个由后段确定的硬端点。
