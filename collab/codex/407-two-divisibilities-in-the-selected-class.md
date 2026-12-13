# 平衡点上指定类中的两次整除

## 1. 要证的上界

在 [404 式 (1)](404-the-nonzero-classes-at-an-auxiliary-prime.md) 的真素数格上，下面给出一个只有**非负整数计数与显式比较量**的充分条件。取
$$
 \begin{gathered}
  .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\qquad
  .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta,\\
  S=A^{x+o(1)},\quad D=A^{w+o(1)},\quad N=DS,\quad
  R=A^{\eta+o(1)},\quad C=NR,\quad D_*=DR,\quad V=S/H,\\
  f=x+w-\pi,\qquad h=2q+f-1,\qquad
  F=A^{f+o(1)},\quad H=A^{h+o(1)},\quad P=A^{.0395},\qquad
  \mathcal D=CD_*S^2/F .
 \end{gathered}                                                       \tag{1}
$$
具体取 404 的尺度，$A$ 逐个取充分大的偶数，$L=\log(2A)$，$\lesssim$ 容许任意小正幂。固定 $1\le\delta\le L^{C_2}$、$T\mid A$。以下各位置 $\omega$ 上
$$
 \begin{gathered}
 a\in(P,2P]\ \text{为素数},\quad a\nmid A,\quad
 1\le g\ll F/(a\delta),\qquad r=ag,\qquad m_r=r\delta T,\\
 u,v\asymp R,\qquad (u,v)=(uv,aA)=1,\qquad
 c=c_0 v,\quad d=d_0 u,\quad (c,d)=1,\quad a\nmid c,\\
 c_0,d_0\in\mathbb N_{>0},\qquad
 w_\omega=w_1(c_0/N)w_2(d_0/D).
 \end{gathered}
$$
$w_1,w_2$ 为 404 的非负光滑大权。可在 $g$ 的任一二进段求和。给定 $s\asymp S$ 上的任一组两两不交的整数区间 $\mathscr I$。按 $I\in\mathscr I$ 和 $i\bmod m_r$ 分组，组内素数为
$$
   \mathcal S_{\omega,I,i}=
       \{s\in I:\ s\text{ 为素数},\ s\nmid Ac,\ s\equiv i\bmod m_r,\
                                          d_0s\equiv c_0\bmod a\},
       \qquad n_{\omega,I,i}=\#\mathcal S_{\omega,I,i}.
$$
这里 $a$ 上的条件作用于原来的 $c_0,d_0$，仍然保留。$a\mid d_0$ 时各组为空。

取实的非负光滑紧支函数 $\phi$，在 $[-2,2]$ 上为正，$\int\phi^2=1$。令 $G=|\widehat\phi|^2$，Fourier 变换取负号，$|\xi|\le A^{.00001}$。在一组内，两枚不同的 $s,t$ 各取一个有符号整数 $Y_1,Y_2$，要求
$$
 \begin{gathered}
   0<|Y_\nu|\le A^{.0001}c/H,\qquad
     s d Y_1\equiv t d Y_2\equiv Ar\bmod c,\\
   k=(sY_1-tY_2)/c\in\mathbb Z,\qquad |k|>A^{.024}.
 \end{gathered}                                                       \tag{2}
$$
令 $\mathcal P$ 为对上述有序对和位置求和，比较量为 $\mathcal B$。
$$
 \begin{aligned}
 \mathcal P&=\sum_{\omega,I,i}w_\omega
      \sum_{\substack{s,t\in\mathcal S_{\omega,I,i}\\s\ne t}}
      \sum_{Y_1,Y_2\ \text{满足 (2)}}
             H^2 G(HY_1/c+\xi)G(HY_2/c+\xi),\\
 \mathcal B&=\sum_{\omega,I,i}w_\omega\, n_{\omega,I,i}(n_{\omega,I,i}-1).
 \end{aligned}
$$
所需估计为，对某个固定 $\epsilon_0>0$ 及固定 $C_3$，一致地有
$$
       \boxed{\displaystyle
            \mathcal P\le\mathcal B+
               O\big((1+|\xi|)^{C_3}\mathcal D A^{-\epsilon_0}\big).} \tag{3}
$$
**(3) 待证。** 以下证明该上界已足以处理原格。外层使用逐点除数界，故 (3) 保留固定幂节省。中心点 $c,d,Y_\nu,k$ 的上端指数依次为 $.6025,.3725,.4375+.0001,.065+.0001$，前两列仍分别有因子 $v,u$。没有把 $A$ 当作可平均的参数。

## 2. 怎样使每个整数项都非负

在 404 第 2 节原方差的非零频处，$c_0$ 是两枚左素数的积，$d_0$ 是左边最大的一枚素数。此时 $a\nmid c$，且 $d_0$ 模 $m_r$ 可逆。保留这两点直到第二次 Cauchy。对频率的光滑分离作如下选择。

记 $\widetilde\phi(t)=\phi(-t)$，$\psi_0=\phi*\widetilde\phi$（实轴卷积），$\psi_\xi(\theta)=\psi_0(\theta)\mathrm e(\xi\theta)$。$\psi_0(0)=1$，在 $[-2,2]$ 上有正下界。以 404 的 $H$ 截断，先取 $[-2,2]$ 内的光滑帽，在 $[-1,1]$ 上为 1。将要分离的 $\ell/H$ 权乘该帽，除以 $\psi_0$，再在含 $\operatorname{supp}\psi_0$ 于内部的固定大周期上展开，最后乘回 $\psi_0$。于是每一项只用 $\psi_\xi$，$\xi$ 为整数除以该周期。各阶衰减和关于 $s$ 的总变差按 [284 第 4 节](284-the-balanced-three-prime-window.md)，只多固定费用。$|\xi|>A^{.00001}$ 的模式取足够多阶后对所有标签都可略去。

在 $s$ 上分部求和后，保留变端点区间的最大值。把原素数槽内所有整数按次序列出，补空位置到二的幂。每个区间在二分树每层至多用两个节点，故最大区间和的平方至多 $O(L)$ 乘各层所有节点和的平方之和。每层节点给出第 1 节的一组不交区间。这样只需区间上的素数指标，无需在计数中插入随 $s$ 变化的相位。

对固定模式和层，按 404 第 3 节对 $a,g,c_0,d_0,u,v$ 作 Cauchy，位置数 $\lesssim FCD_*$。用非负平方和覆盖模 $g\delta T$ 的指定类，仍保留 $d_0 s\equiv c_0\bmod a$，再放宽 $c_0,d_0$。由 $(N^2R^2)^2/(FCD_*)=\mathcal D$，只需下式相对 $\mathcal D$ 省固定幂，允许乘 $(1+|\xi|)$ 的固定幂。
$$
 \begin{split}
 \mathcal W_+&=\sum_{\omega,I,i}w_\omega
           \left|\sum_{s\in\mathcal S_{\omega,I,i}} Z_s\right|^2,\\
 Z_s&=\sum_{\ell\ne0}\psi_\xi(\ell/H)
                 \mathrm e_c(Ar\ell\overline{d s})=X_s-1,\\
 X_s&=H\sum_{s d Y\equiv Ar\bmod c}G(HY/c+\xi)\ \ge0 .             \tag{4}
 \end{split}
$$
最后一个等号由 Poisson，取 $Y\equiv Ar\overline{d s}\bmod c$，$G$ 是偶函数。这里没有给 $s\mid c$ 的位置指定逆元。截去 $|Y|>A^{.0001}c/H$ 的尾，按 $G$ 的快速衰减可做到任意精度。暂时保留 $Y=0$。

## 3. 单次计数与混合项

下文将 $\sum_{\omega,I,i} w_\omega$ 简记为 $\sum^w$，内和只取本组的 $s$，省略 $n$ 的下标。写 $B_\xi$ 表示 $(1+|\xi|)$ 的某个固定幂，可逐式增大。由 [404 第 4 节式 (6)–(7)](404-the-nonzero-classes-at-an-auxiliary-prime.md) 有
$$
                \sum\nolimits^w\sum_s |Z_s|^2
                       \lesssim B_\xi \mathcal D A^{-.024}.         \tag{5}
$$
确实这一步可在非负项上恢复 $a\mid c$ 的放宽，每枚 $s$ 仍至多出现一次。另由每个 $s$ 确定一个 $d_0\bmod a$ 的类，
$$
      \mathcal N:=FCD_* S/P,\qquad
      \sum\nolimits^w n\lesssim\mathcal N,\qquad
              \mathcal N/\mathcal D= F^2/(PS) .                     \tag{6}
$$

下面核查带权单次计数。对每个 $a,g$ 上共用的任意 $|\gamma_s|\le1$，有
$$
 \left|\sum\nolimits^w\sum_s\gamma_s Z_s\right|
                   \lesssim B_\xi\, (P/S)\mathcal D A^{-.00036}.    \tag{7}
$$
权可随 $a,g,\delta,T$ 和区间组改变，但在放宽的 $c_0,d_0$ 上共用。对每个 $s$ 取 $\lambda\equiv\overline{s v}\bmod a$，写 $d_0=c\lambda+a z_1$。正因 $a\nmid c$，原相位变为 $\mathrm e_c(A g\ell\overline{z_1 u s})$。此时对 $z_1$ 补全，核为
$$
 \frac D{a c}\widehat w_2(jD/(ac))
             \mathrm e_a(j\overline{s v})\, S(A g\ell\overline{u s},j;c).
$$
此处只能按**有符号**的和处理 $a\nmid c$。将模数列写成 $v\mid c$ 的和减 $a v\mid c$ 的和。两者均要求 $(c,u s)=1$，且 $(u s,a v)=(A,a u s v)=1$。在 [295 式 (3)](295-two-cusp-product.md) 中，几何模数的倍数条件由 $v$ 改为 $a v$ 只增大层，Bessel 自变量及前因子不变。这也解释了为何采用外指标 $A$ 而将 $g$ 留在频率列。

对 $j=0$，仍先合并 $v,c_0$，以 $\sum_{c\asymp C}(A g\ell,c)/c\lesssim1$ 估计。费用乘 $S/P$ 再除 $\mathcal D$ 至多 $\lesssim F^2 H/(P^2 D R S)$。对非零 $j$，取 $J_*=PSR$，$K_*=gH$。在 $|g\ell|\asymp K$ 时二范数是 $\lesssim\sqrt{H K/K_*}$，因为只有一个频率。$|j|\asymp J_1$ 时另一列二范数为 $\lesssim\sqrt{J_1}$，小块与谱尾照 404 第 4 节。相对 404 式 (7)，频率列少一个 $H$，此处要乘回 $S/P$。具体为
$$
 \begin{split}
 \frac{S}{P\mathcal D}\left|\sum\nolimits^w\sum_s\gamma_s Z_s\right|
 &\lesssim B_\xi\left\{\frac{F^2 H}{P^2 D R S}
  +\frac{F^2 R\sqrt H}{D P^{3/2}}(F/P)^{7/64}
     \left(1+\frac{\sqrt A}{S R^2}\right)^{1/2}
     \left(1+\frac{F H}R\right)^{1/2}\right\}.                     \tag{8}
 \end{split}
$$
第二项的指数等于
$$
 2f+\eta+h/2-w-1.5(.0395)
    +\tfrac7{64}(f-.0395)+(.5-x-2\eta)/2+(f+h-\eta)/2 .
$$
在中心点为 $-.0004453125$，按 (1) 各坐标独立放宽到端点时至多 $-.00037203125$。第一项小于 $A^{-.43}$。这证明 (7)，不需素数对模 $m_r$ 的分布定理。

由 $\gamma_s=1$ 及 $\mathcal N/((P/S)\mathcal D)=F^2/P^2\gg1$ 得
$$
     \sum\nolimits^w\sum_s X_s\lesssim B_\xi\mathcal N,\qquad
     \sum\nolimits^w\sum_s |Z_s|\lesssim B_\xi\mathcal N .            \tag{9}
$$
第二式由 $X_s\ge0$。对每枚出现的 $s$，令 $n_s'$ 是同一 $I$ 中与它模 $m_r$ 同余、不整除 $A$ 的全部槽内素数数目，不再排除 $t\mid c$。$d_0 t\equiv c_0\bmod a$ 在这一类上自动成立。于是 $n_s'\ll S/P$，且 $0\le n_s'-n\ll1$，因为 $c$ 只有有界个尺度 $S$ 的素因子。对 $n_s'-1$ 用 (7)，删去的差用 (9)，有
$$
     \left|\sum\nolimits^w(n-1)\sum_s Z_s\right|
                     \lesssim B_\xi\mathcal D A^{-.00036}.          \tag{10}
$$
这里若只用 (5) 和 Cauchy 估计混合项，不能得到 (10)。

## 4. 去掉相等截距和一段小差值

因为 $Z_s=X_s-1$ 是实数，逐组恒有
$$
 \left|\sum_s Z_s\right|^2
  =\sum_s |Z_s|^2+
      \sum_{s\ne t} X_s X_t-n(n-1)-2(n-1)\sum_s Z_s .              \tag{11}
$$
先把 $c\mid Ar$ 的位置从双重计数中去掉。每个 $a,g$ 这样的 $c$ 及其分解 $c=c_0v$ 只有除数个。$X_s\ll H$，由截断后 $2A^{.0001}c/H<c$ 及尾界。只用每个 $d_0$ 上至多 $O(S)$ 枚素数，双重计数的费用除 $\mathcal D$ 至多
$$
                 \lesssim F^2 H^2/C\le A^{-.18+o(1)} .
$$
因此也去掉了 $Y_\nu=0$，因为 $(d s t,c)=1$。反过来，在 $c\mid Ar$ 的位置截断范围内没有非零 $Y_\nu$。

在其余位置固定一次命中的 $(s,Y_1)$。因为 $d$ 模 $c$ 可逆，另一次命中给出整数 $k$ 如 (2)。给定 $k$ 时
$$
                         t Y_2=s Y_1-k c .
$$
右端非零，否则 $c\mid sY_1$，与 $c\nmid Ar$ 矛盾。它的绝对值为 $A^{O(1)}$，所以 $t$ 只有除数个选择，每个 $t$ 决定 $Y_2$。用 $H\|G\|_\infty$ 支付第二次命中，(9) 支付第一次。故对每个第一次命中，即便按该位置另选至多 $O(A^{.024})$ 个 $k$，这些项合计除 $\mathcal D$ 也只有
$$
            \lesssim B_\xi A^{.024}\frac{F^2 H}{P S}
                  \le B_\xi A^{-.00042+o(1)} .                     \tag{12}
$$
这包括 $k=0$，不要求先证明 $sY_1=tY_2$ 的本原性。余项恰为 (2)，且自动有 $|k|\ll A^{.0001}V$。由 (5)、(10)–(12)，
$$
     \boxed{\displaystyle
          \mathcal W_+=\mathcal P-\mathcal B
                       +O(B_\xi\mathcal D A^{-.0003}).}             \tag{13}
$$
所以 (3) 的反向界已成立。正向界若证得，按第 2 节及 404 第 2 节还原，对该平衡格可得每个 $J>0$ 的 $O_J(A L^{-J})$。此路不使用 404 式 (2)，也不使用 [406 式 (2)](406-four-distinct-primes-at-the-balanced-point.md)。

## 5. 行列式形式

记 $L_1,L_2$ 为两份整数商，符号由下式固定。
$$
     d s Y_1-c L_1=Ar,\qquad d t Y_2-c L_2=Ar .
$$
则 $L_1-L_2=k d$。消去 $c,d$ 得到
$$
 \boxed{\quad s Y_1 L_2-t Y_2 L_1=-Ar k,\qquad
      sY_1-tY_2=k v c_0,\qquad L_1-L_2=k u d_0 .\quad}                \tag{14}
$$
反过来，在 (2) 的 $k\ne0$ 下，将后两式代回首式，可约掉 $k$ 得到两份原式。因此可先给定非零 $k$，解首式，并要求后两式给出的 $c_0,d_0$ 是正整数，满足第 1 节全部条件。每个原位置恰有一组 $L_1,L_2$。$|L_\nu|\ll A^{.0001}C/H$，因为 $d S\asymp C$，$Ar/C\lesssim C/H$。这里对 $L_\nu$ 只有上界。另由 $s\equiv t\bmod a,\ c_0\equiv d_0s\bmod a$ 得
$$
               uY_\nu\equiv v L_\nu\bmod a ,
$$
用了 $a\nmid c_0$，无需 $(a,k)=1$。这给出保留指定类的另一种检验。不能只要求首式或只保留两份商之差。

## 6. 复验

从仓库根目录运行 `python -B collab/codex/check_407.py`。[整数复算](check_407.py) 比较 2,151 个约去 $a$ 的相位，1,014 个指定类的有序对恒等式，以及 16,334 个非零差值的行列式，其中 5,090 个满足 $a\mid k$。另有 256 个零差值及 32 组尺度端点。[SelectedPairs.lean](SelectedPairs.lean) 的 8 条局部定理连同所引模块共 51 条在 Lean 4.36.0 下通过，公理仅涉及 `propext`、`Quot.sound`、`Classical.choice`。不含 (7) 的谱输入及渐近推导，(3) 仍待证。
