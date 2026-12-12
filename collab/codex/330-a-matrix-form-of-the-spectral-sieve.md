# 两列相关时的大筛与矩阵秩

## 1. 问题

[285 式 (5)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 估计两列独立系数。若把第一个指标上的周期权与第二个指标上的逆元扭转都保留下来，两列依赖同一变量 $u$。逐余类拆出 $u\bmod a$ 会在最贵的长度项上付出 $a$。下面给出一个可以避免这项损失的写法。记号、固定幂尺度和 $\lesssim$ 按 285。以下为书面证明。

取本原层 $C$，固定中心特征，Dirichlet 导子记为 $k$，用平凡特征时 $k=1$。只需偶特征。用 285 归一化的本原测度 $w_\pi=|R_\pi(1)|^2$，包括连续谱本原对。$B$ 是任意复矩阵，指标为 $1\le j\ll I,\ 1\le m\ll T$。定义
$$
 H(B)^2=\sum_{j,m}|B_{jm}|^2,\qquad
 H_h(B)^2=\sum_{h\mid j,\,h\mid m}|B_{jm}|^2,\qquad
 L(B)=\sum_h H_h(B).
$$
只取 $h\le\min(\max j,\max m)$。有
$$
 \boxed{\displaystyle
 \sum_{\pi\ {\rm prim.}\ C}^V w_\pi
   \left|\sum_{j,m}B_{jm}\lambda_\pi(j)\lambda_\pi(m)\right|^2
   \lesssim V^2 L(B)^2+\frac{\sqrt{k}IT}{C}\,H(B)^2
   \lesssim\left(V^2\,{\rm rank}(B)+\frac{\sqrt{k}IT}{C}\right)H(B)^2.}       \tag{1}
$$
两列全共轭时也成立。谱上任意子集可删去，整个和式外可乘依赖表示的有界标量。矩阵本身须与表示无关。

## 2. 证明

用 Hecke 乘法。对每个 $(h,C)=1$，去掉模为 1 的中心特征，需估系数为
$$
               b_h(n)=\sum_{de=n} B_{hd,he}
$$
的单列，支于 $n\ll IT/h^2$。按每个 $n$ 的因子对作 Cauchy 得 $\|b_h\|_2\lesssim H_h(B)$。[Drappeau 命题 4.7](https://arxiv.org/pdf/1504.05549#page=15) 在无穷远处给出长度 $M$ 的平方费用 $\lesssim V^2+\sqrt k M/C$，在本原子空间只会减小。在取谱二范数后求和，所得为
$$
        \lesssim V L(B)+\sqrt{\frac{\sqrt{k}IT}{C}}\sum_h H_h(B)/h.
$$
对第二项，$H_h(B)\le H(B)$ 以及调和和界已足够，甚至可用
$\sum_h H_h(B)^2=\sum_{j,m}|B_{jm}|^2\tau((j,m))\lesssim H(B)^2$。
至此长度项完全没有秩。

对第一项，按列空间的标准正交基把矩阵写为
$B_{jm}=\sum_{i=1}^{d}x_i(j)y_i(m)$，其中 $d={\rm rank}(B)$，
$\|x_i\|_2=1$，$\sum_i\|y_i\|_2^2=H(B)^2$。对每项先在 $h$ 上作 Cauchy，
$$
 \sum_h\|x_i(h\,\cdot)\|_2\|y_i(h\,\cdot)\|_2
 \le \left(\sum_j\tau(j)|x_i(j)|^2\sum_m\tau(m)|y_i(m)|^2\right)^{1/2}
 \lesssim\|y_i\|_2.
$$
最后 $\sum_i\|y_i\|_2\le\sqrt d\, H(B)$，得到 (1)。若还知道各公因子层的范数，可以直接用 $L(B)$。

## 3. 同时保留两个相位

设 $s\asymp S$，$w$ 为模 $s$ 单位，$u\asymp U,\ 0<|r|\lesssim R$ 取模 $s$ 单位，符号任取。$J_j,M_m,x_{ju},z_{ur}$ 均模长至多 1。取
$$
 B_{jm}=J_jM_m\sum_u x_{ju}\sum_r z_{ur}\,{\rm e}_s(wm\,\rho(u,r)),
 \qquad \rho(u,r)=u\bar r\quad\text{或}\quad r\bar u .
$$
有
$$
 \begin{split}
 H(B)^2&\lesssim I(T+S)UR(1+UR/S),\\
 {\rm rank}(B)&\le {\rm rank}(x_{ju})\ll U .
 \end{split}                                                           \tag{2}
$$
若 $x_{ju}$ 只依赖 $j,u\bmod a$，则秩还至多为 $a$。事实上只需 $u$ 一侧有这个周期，可以另乘依赖 $u$ 的标量。对每个固定 $j$，用 285 式 (4)，再对 $j$ 求和即得 (2)。碰撞计数只需 $s$ 为整数，固定 $u,r'$ 后 $u'r$ 在长 $O(UR)$ 的区间被指定了一个余类，对每个非零乘积使用除数界。任何分离前的光滑权在归一化矩形上的 Fourier 展开若绝对系数和 $\lesssim1$，都可逐项用此式。

另一条有用的上界直接来自 $|B_{jm}|\le M$。此时 $H_h(B)\ll M\sqrt{IT}/h$，故 (1) 的谱高部分可用 $V^2 M^2 IT$。这在 $B$ 支持很稀时会损失，不能据此一律去掉秩。
