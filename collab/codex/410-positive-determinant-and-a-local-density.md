# 平衡点的正整数行列式和局部密度

## 1. 充分的单侧估计

沿用 [409 式 (1)–(3)](409-lifting-the-common-residue-before-the-square.md) 的 $A,L,S,D,N,M,B,R,C,D_*,F,X,H,V$ 和 $x,y,z,w,\pi,\eta,q,\gamma,\rho,f,h$。逐个充分大的偶数 $A$，不平均平移。为方便直接复核，列出代表尺度
$$
 \begin{gathered}
  .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\quad
  .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta,\\
  0\le\gamma\le.006,\qquad \rho=\eta-\gamma,\quad
  f=x+w-\pi-\gamma,\quad h=2q+f-1,\\
  (\log_A S,\log_A D,\log_A R,\log_A F,\log_A H)
      =(x,w,\rho,f,h)+o(1),\\
  C=D_* S,\quad D_*=D R,\quad N=D S,\quad
  X=A F/C=C/H,\quad V=S/H,\qquad
  1\le G\ll F,\quad \mathcal D_G=C D_* S^2/G .
 \end{gathered}
$$
取 $r\asymp G$ 的正整数，$u,v\asymp R$ 为不同素数，$(uv,A)=1$。区间组 $\mathscr I$、光滑非负权 $w_1,w_2,\Phi$ 和 $\kappa=\int\Phi$ 同 409。只需 $\Phi$ 取该文 (7) 的一族分割，详见第 6 节。取 $I\in\mathscr I$，有序的不同素数 $s,t\in I$，$(st,A)=1,\ r\mid s-t$。以下 $\sum_{\mathcal L}$ 表示对这些 $r,u,v,I,s,t$ 求和。

对每份标签取**正整数** $Y_1,Y_2,L_1,L_2$。记
$$
  B_1=sY_1-tY_2,\qquad B_2=L_1-L_2,\qquad
  k=(B_1,B_2),\quad c=B_1/k,\quad d=B_2/k .
$$
只取 $B_1,B_2>0$，要求
$$
 \begin{gathered}
    sY_1L_2-tY_2L_1=A r k,\qquad
    c=v c_0,\quad d=u d_0,\qquad c_0,d_0\in\mathbb N_{>0},\\
    (c,st)=1,\qquad c_0\equiv d_0s\bmod r,\qquad
    k>V/(G A^{.0005}),\qquad (k,A r u v)<G A^{.0005}.
 \end{gathered}                                                      \tag{1}
$$
最大公因子条件特别给出 $(k,uv)=1$，因为 $\rho>f+.0005$。权的支撑使 $c\asymp C,\ d\asymp D_*$，且 $Y_1,Y_2,L_1,L_2\asymp_{\log}X=A^{1-q+o(1)}$，$k\ll V$。在中心点 $\gamma=0,\ G\asymp F$ 时，四个数的指数均为 $.4375$，差商 $k$ 介于 $A^{.0245+o(1)}$ 与 $A^{.065+o(1)}$ 之间。

令 $\mathfrak w=\int_0^\infty w_1(x)\,dx \int_0^\infty w_2(y)\,dy$，$\sigma_0(r)=\prod_{p\mid r}p/(p+1)$，并置
$$
 \begin{split}
   \mathcal P_G&=2\sum_{\mathcal L}
         \sum_{Y_1,Y_2,L_1,L_2\ \text{满足 (1)}}
      w_1(c_0/N)w_2(d_0/D)\left(\frac cX\right)^2
                               \Phi(Y_1/X)\Phi(Y_2/X),\\
   \mathcal B_G&=\frac{\kappa^2 N D\,\mathfrak w}{\zeta(2)}
                       \sum_{\mathcal L}\frac{\sigma_0(r)}r .
 \end{split}
$$
**还须证明**某个固定 $\epsilon_1>0$ 给出
$$
   \boxed{\qquad \mathcal P_G\le\mathcal B_G+
                 O(\mathcal D_G A^{-\epsilon_1})\qquad}             \tag{2}
$$
在 $G^2 H>S A^{-.0005}$ 的一致估计。较小的 $G$ 可用 [301](301-the-difference-with-variable-hecke-divisor.md) 整体处理。下文按所引书面估计证明，在所有 $G$ 上有
$$
     \mathcal W_G=\mathcal P_G-\mathcal B_G
                       +O(\mathcal D_G A^{-.0004}).                 \tag{3}
$$
所以反向已得，(2) 足以处理 409 的整格。主项只含标记素数的同余对数，未用这些素数在模 $r$ 的类中均匀分布。

## 2. 层多出一个可能整除平移的因子

使用 [295 式 (3)](295-two-cusp-product.md) 的记号，本节暂把两个互素层因子记成 $b_1,b_2$。设 $(b_1,b_2 m)=(b_2,m)=(A,b_1b_2)=1$，不要求 $(A,m)=1$。若将几何模数的条件改为 $b_2 m\mid c,\ (c,b_1)=1$，则原估计仍可以用基础层 $Q_0=b_1 b_2$ 写成
$$
 \begin{split}
 &\left|\sum_{j,k}\alpha_j\beta_k
  \sum_{b_2m\mid c,\ (c,b_1)=1}
      \frac{S(A k\overline{b_1},\pm j;c)}{\sqrt{b_1}c}
         \Psi\left(\frac{4\pi\sqrt{A k j}}{\sqrt{b_1}c}\right)\right|\\
 &\quad\lesssim (1+Z+Z^{-2\theta})
     \sqrt{J}\|\beta\|_2
          (1+\sqrt A/Q_0)^{1/2}(1+J K/Q_0)^{1/2}.                \tag{4}
 \end{split}
$$
$0<j\asymp J,\ 0<k\asymp K$，$|\alpha_j|\le1$，$\Psi$ 为尺度 $Z$ 上的光滑测试，$\theta=7/64$。允许固定阶导数损失固定对数幂，各尺度及倒数至多是 $A$ 的固定幂。$S(a,b;c)=\sum_z^*{\rm e}_c(a\bar z+b z)$。本节 $m$ 为额外因子，下节应用时 $m\mid r$。

具体沿 295 第 1 节作两次 Selberg 展开，用 $d_1\mid(Ak,j,c)$，$d_A=(d_1,A),\ d'=d_1/d_A$，再取 $v'\mid(A/d_A,(j/d_1)(k/d'),c/d_1)$。有 $d'\mid k$，$(d_1v',b_1)=1$。降模后的固定指标、底层损失和新层为
$$
   b'=\frac{A}{d_A v'},\qquad
   \kappa_0=(b_2,d_1v')=(b_2,d'),\quad
   \kappa_1=(m,d_1v'),\qquad Q'=\frac{Q_0}{\kappa_0}\frac m{\kappa_1}.
$$
因 $b'\mid A$，$(b',Q')\le m/\kappa_1$。按 [Pascadi 引理 G、H](https://arxiv.org/html/2404.04239#S3.SS4) 在无穷远尖点用带最大公因子的固定指标平方和，另一尖点用普通谱大筛。除去谱高及任意小幂费用，分别只需
$$
  1+\frac{\sqrt{b'}(b',Q')^{1/2}}{Q'}
                 \le 1+\frac{\kappa_0\sqrt A}{Q_0},\qquad
  1+\frac{J K}{d_1 d' v' Q'}\le 1+\frac{J K}{Q_0}.
$$
在第二列，合并 $(j/d_1)(k/d')/v'$ 后的二范数至多
$\lesssim\sqrt{J/d_1}(\sum_{d'\mid k}|\beta_k|^2)^{1/2}$。按 $\kappa_0\mid d'$ 合计并用 Cauchy，$\sum_{\kappa_0\mid d',\,d'\ll J}1/d'\lesssim1/\kappa_0$，另一因子按 $k$ 的除数计，抵消 $\sqrt{\kappa_0}$。其余 $d_A,v',\kappa_0,\kappa_1$ 都按除数计。Bessel 自变量在两次降模后不变，变换与谱尾同 295。这证明 (4)。特别地没有把公共因子的总数或大小直接付在要求对数精度的完整周期上。

## 3. 一个标记的两种估计

简记 $\sum^w$ 为 409 的 $\sum_{\omega,I} w_\omega$，组内 $\sum_s$ 只取 $\mathcal S_{\omega,I}$。允许 $|\lambda_s|\le1$ 随 $r,u,v,I$ 改变，但在 $c_0,d_0$ 上共用。我们证明
$$
 \begin{split}
   \frac S{G\mathcal D_G}
      \left|\sum\nolimits^w\sum_s\lambda_s Z_s\right|&\lesssim A^{-.0011},\\
   \frac1{\mathcal D_G}
      \sum\nolimits^w\sum_s|Z_s|^2 &\lesssim A^{-.0249}.
 \end{split}                                                       \tag{5}
$$
沿 [407 第 3 节](407-two-divisibilities-in-the-selected-class.md)，但现在不分解 $r$。对 $Y$ 作 Poisson，得
$$
     Z_s=\sum_{\ell\ne0}\widehat\Phi(\ell X/c)
                    {\rm e}_c(-A r\ell\,\overline{d s}).
$$
Fourier 取负号。以下 $\ell$ 可限于 $|\ell|\ll_{\log} H$，见第 6 节。单列中 $s$ 的指定类要求 $d_0=c\lambda+r z$，$\lambda\equiv\overline{s v}\bmod r$。有 $(c,r)=1$，当 $r=1$ 时取 $\lambda=0$。从而相位变为 $\mathrm e_c(-A\ell\overline{z u s})$。在 $z$ 上补全得到
$$
     \frac D{r c}\widehat w_2(jD/(r c))\,{\rm e}_r(j\lambda)
                              S(-A b\overline{u s},j;c).
$$
这里 $b=\ell$ 或 $b=\ell_1-\ell_2$。第二行中 $b=0$ 直接计算：每个 $s$ 固定一个 $d_0\bmod r$ 的类，频率平方和 $\lesssim H$。故相对 $\mathcal D_G$ 至多为
$$
        \lesssim G H/S,\qquad f+h-x\le-.02493 .
$$
对 $b\ne0$，$j=0$ 用 $\sum_{c\asymp C}(A b,c)/c\lesssim1$。以 $O(G S R^2)$ 个位置计，第一行按所写比例至多 $\lesssim H/(D S)$，第二行 $\lesssim G H^2/(D S^2)$。

现在 $j b\ne0$。先要求 $v\mid c,\ (c,u s)=1$，对 $(c,r)=1$ 用 $\sum_{m\mid(r,c)}\mu(m)$，此时 $(m,u s v)=1$。对 $c$ 的每一条 $vm\mid c$ 用 (4)，$b_1=u s,\ b_2=v$，故 $Q_0\asymp S R^2$。$b$ 与 $j$ 的符号可先固定，取
$$
    |j|\asymp J,\quad J_*=G S R,\qquad |b|\asymp K\ll_{\log} H,\qquad
    Z^2\asymp\frac{A K J}{R S C^2}
              =\frac G F\frac K H\frac J{J_*}.
$$
$w_1(c_0/N)=w_1(c/C)$。$\widehat w_2$ 在 $J/J_*$ 上快速衰减。可先按 $J/J_*$ 的二进段给任意阶衰减，留出的有限阶导数仍可求和。$\widehat\Phi$ 的因子在 $c/C$ 上光滑，$|\ell|/H$ 至多为对数幂。按 [284 第 5 节](284-the-balanced-three-prime-window.md) 用 $c/C$ 的光滑 Fourier 展开先分离频率，再用 $|b|/K,|j|/J$ 与 Bessel 自变量的归一化比值作分离，所需导数只有固定对数幂费用。对第一行，$b$ 列二范数为 $\lesssim\sqrt K$；第二行每个 $b$ 有 $\lesssim H$ 个表示，故为 $\lesssim H\sqrt K$。小 $J,K$ 的损失由 $\theta<1/2$ 吸收。

令 $i=0,1$ 分别表示线性项和同一 $s$ 的非零差值项。未归一的界为
$$
 \lesssim (G S R^2)\frac{D\sqrt{R S}}G\sqrt{J_*}\ H^{1/2+i}
          (F/G)^\theta
     \left(1+\frac{\sqrt A}{S R^2}\right)^{1/2}
     \left(1+\frac{G H}R\right)^{1/2}.
$$
第一行乘 $S/(G\mathcal D_G)$ 后为
$$
      \lesssim \frac{\sqrt G\, R\sqrt H}{D}(F/G)^\theta
      \left(1+\frac{\sqrt A}{S R^2}\right)^{1/2}
      \left(1+\frac{G H}R\right)^{1/2}.                              \tag{6}
$$
右边随 $G$ 增大，第二行的相对费用再乘 $G H/S$。以 $F$ 代 $G$，(6) 的指数为
$$
       f+h-w+\tfrac14-x/2-\rho/2
              =\tfrac32 x+w+\tfrac32\eta-1.5\gamma-\tfrac34
              \le -.001225 .
$$
这里直接用 $w=1-x-y-z$ 和各端点，中心点 $\gamma=0$ 时为 $-.00125$。这证明 (5)。

## 4. 去掉单次项、零差值和大公因子

写 $n=\#\mathcal S_{\omega,I}$，$n_s'$ 为同一 $I$ 内与 $s$ 模 $r$ 同余且不整除 $A$ 的素数个数，暂不排除 $t\mid c$。有 $n_s'\ll S/G$，$0\le n_s'-n\ll1$。对每个 $s$，$d_0$ 在指定类内，因而
$$
 \sum\nolimits^w n\lesssim C D_* S=(G/S)\mathcal D_G .
$$
由 (5) 第一行取 $\lambda_s=1$ 及 $X_s\ge0$ 得
$$
  \sum\nolimits^w\sum_s X_s+\sum\nolimits^w\sum_s |Z_s|
            \lesssim (G/S)\mathcal D_G .
$$
再取 $(n_s'-1)/(C' S/G)$ 为同式中的权，$C'$ 是充分大的绝对常数。以刚才的绝对值和支付 $n_s'-n$，有
$$
  \left|\sum\nolimits^w(n-1)\sum_s Z_s\right|
                         \lesssim\mathcal D_G A^{-.0011}.
$$
由 $Z_s=X_s-\kappa$ 实，逐组展开
$$
 \left|\sum_s Z_s\right|^2
      =\sum_s |Z_s|^2+\sum_{s\ne t} X_s X_t
       -\kappa^2 n(n-1)-2\kappa(n-1)\sum_s Z_s .                    \tag{7}
$$

两次命中时，因为 $(d,c)=1$，有 $sY_1-tY_2=k c$，$L_1-L_2=k d$，$k$ 暂为任意整数且 $|k|\ll V$。固定第一次命中，给定 $k$ 后
$$
                    tY_2=sY_1-k c
$$
右边必须为正。故第二枚素数只有除数个选择，每个 $t$ 决定 $Y_2$。其权为 $O(H L^{O(1)})$。即使依第一次命中选出 $\lesssim V/(G A^{.0005})$ 个 $k$，这些有序对的费用相对 $\mathcal D_G$ 也只有
$$
                \lesssim\frac GS H\frac{V}{G A^{.0005}}=A^{-.0005}.
$$
这可以删除 $|k|\le V/(G A^{.0005})$，因为 $V/G\ge A^{.02493+o(1)}$。对非零 $k$，若 $(k,A r u v)\ge G A^{.0005}$，先选 $A r u v$ 的一个这样大的除数，再数它的倍数，个数仍在预算内。

交换两次命中即将 $k$ 变号。取 $k>0$ 并乘 2，此时 $k=(B_1,B_2)$。消去 $c,d$ 得 (1) 的行列式。反向用
$$
       sY_1L_2-tY_2L_1
          = k(c L_1-d sY_1)=k(c L_2-d tY_2)
$$
并约去 $k$，恰好恢复 409 式 (3) 的两次命中。四个变量都是正整数，不必额外删除 $c\mid A r$。至此 (7) 中双重计数总和等于 $\mathcal P_G$ 加允许的误差。

## 5. 比较量逐个 $r$ 计算

固定 $\mathcal L$ 中的一组标签，$s,t,u,v$ 彼此不同且全与 $r$ 互素。要数的是
$$
 c_0\equiv s d_0\bmod r,\quad (d_0,r)=1,\quad (c_0,d_0)=1,\quad
                 (c_0,u s t)=1,\quad (d_0,v)=1 .
$$
条件 $(d_0,r)=1$ 已由另外两项推出，可以显式加上。设 $U_0=u s t$。对 $(c_0,d_0)=1$ 作 Möbius 展开，公共除数 $b$ 必与 $r U_0 v$ 互素。写 $c_0=b m_1,\ d_0=b m_2$，固定 $m_2$，对 $m_1$ 计数。先按 $U_0$ 的除数容斥，模 $r$ 的一个类中光滑和与积分之差为 $O(1)$。故这一列为
$$
       \frac{N}{b r}\frac{\varphi(U_0)}{U_0}\int w_1+O(\tau(U_0)).
$$
$m_2$ 列为 $D\varphi(rv)\int w_2/(b r v)+O(\tau(rv))$。第一列误差按 $O(D/b)$ 个 $m_2$ 合计，第二列误差只乘第一列主项。$b\ll D$，将主项延长至无穷，所费 $\lesssim N/r$。于是带权总数为
$$
   \frac{N D\,\mathfrak w}{r\zeta(2)}
        \prod_{p\mid r u v s t}\frac p{p+1}
                  +O_\epsilon\!\left(A^\epsilon(D+N/r)\right).
$$
这里使用 $(1-1/p)/(1-1/p^2)=p/(p+1)$。删去四个大素数的局部因子相对费用 $\lesssim R^{-1}+S^{-1}$。标签数至多 $O(G R^2 S^2/G)$，故 $\sum^w\kappa^2 n(n-1)$ 与 $\mathcal B_G$ 的差相对 $\mathcal D_G$ 至多
$\lesssim R^{-1}+S^{-1}+G/N+1/D$。连同 (5)、(7) 及 $k$ 的删项得到 (3)。

## 6. 小 $G$ 的比较和光滑尾

本节只用 409 式 (7) 的分割。可令 $\phi$ 为区间 $[-1/2,1/2]$ 的指标与支在 $[-1/4,1/4]$、积分为 1 的非负 Gevrey 二阶帽的卷积。平移和恒为 1，支撑在 $[-3/4,3/4]$。例如取帽正比于 $\exp(-1/(1-16x^2))$ 在 $|x|<1/4$ 上的零延拓。距端点 $\delta$ 处在半径 $c\delta$ 的复圆盘上其模长 $\ll\exp(-c'/\delta)$，$c,c'>0$ 取绝对常数。Cauchy 导数界及最大化 $\delta^{-j}\exp(-c'/\delta)$ 给 $C^{j+1}(j!)^2$。故 $\widehat\phi(z)\ll\exp(-c''\sqrt{|z|})$，以 $j\asymp\sqrt{|z|}$ 分部积分即可。任意固定阶导数同样成立。于是 $\Phi(y)=\phi(T_0 y-\nu)$、$T_0=L^{B_0}$ 时第 3 节的 $\ell$ 截断只费固定对数幂。以下的固定光滑大权也取这种正帽的卷积。

当 $G^2H\le S A^{-.0005}$ 时，直接在 409 式 (2) 的非负平方上，把所选类放宽成模 $r$ 的全部类平方和。合并 $c=c_0v,\ d=d_0u$，每个位置只有除数个分解，$c,d$ 只留 $(c,d)=1$ 及各自的光滑大权。$\widehat\Phi(\ell X/c)$ 只依赖 $c/C,\ell/H$，在截断范围可先在 $c/C$ 上 Fourier 分离，再以 Cauchy 和任意高阶衰减逐模式估计。得到 [284 式 (7)](284-the-balanced-three-prime-window.md) 的模型，$C'=C,\ D'=D_*,\ \mathcal D_G=D_*^2 S^3/G$，差商为 $r\asymp G$。不交区间组只使 $s,t$ 限于同一节点，每对至多一次。此时不需要 $(c,r)=1$。

* 相同 $s$ 和相同频率的费用除以 $\mathcal D_G$ 为 $\lesssim G^2 H/S$。补全 $d$ 后的 $j=0$ 对所有非零差值用 Ramanujan 和，总比值 $\lesssim G H^2/(D_* S)$。这里 $r\mid s-t$，不同素数时位置数 $\lesssim S^2$，相同素数时 $G S\ll S^2$。
* 相同 $s$ 的非零差值只用一份 $s$ 作层。[295 式 (3)](295-two-cusp-product.md) 的固定指标取 $A r$，与 $s$ 互素。$J_*\asymp S$，$b=\ell_1-\ell_2$ 的列在 $|b|\asymp K$ 时二范数 $\lesssim H\sqrt K$。按 $G S$ 个位置合计，比值
$$
       \lesssim
       \frac{G^2 H^{3/2}}{D_* S}(F/G)^\theta
       \left(1+\frac{\sqrt{A F}}S\right)^{1/2}(1+H)^{1/2}.
$$
在 $G=F$ 处指数 $2f+2h-w-\rho-x+1/4+f/4-x/2<-.047$。
* 不同素数的合计用 [301 式 (1)、(8)](301-the-difference-with-variable-hecke-divisor.md)。这里 $H<S$，$F<S$，$H\gg S^{1/4}$，$10x<27h$，两枚标记素数均不整除 $A$。$\ell_1t-\ell_2s$ 非零，绝对值至多 $H S$ 乘对数幂，Bessel 自变量平方的尺度为 $(G/F)(J/S)(K/(HS))$。为套用有固定支撑倍数的形式，可将频率尺度统一写成 $H'=H L^{C'}$，对数幂增加只改变导数和尺度的对数幂费用。合计相对指数至多
$$
          q+f+1.5x-1+(.25+f/4-x)_+<-.022 .
$$
在按 $G$ 归一时，$(F/G)^\theta$ 可由 $G/F$ 吸收。这一项调用 301 较深的谱输入；(3) 的证明不调用它。

以上给 $\mathcal W_G\ll\mathcal D_G A^{-.0004}$。因而 (2) 只在第 1 节写出的 $G$ 范围待证。特别是当 $\gamma=0$ 且各指数取中心值时，余下 $G$ 的指数介于 $.03225$ 和 $.04$，允许端点的 $o(1)$ 扰动。这里始终保留原平衡格，没有把对算术标签的筛选解释成对左指数区域的删除。

## 7. 复验

运行 `python -B collab/codex/check_410.py`。[程序](check_410.py) 对 708 组标签从命中表和行列式方程两端独立枚举。正差商和负差商各 17,686 对，零差商 236 对。正差商解的完整元组集合相等，其中 3,396 对有 $(k,r)>1$，6,336 对有 $(A,r)>1$。程序还比较 36 个素数幂上的局部密度、19,872 个有理权矩和各仿射指数的顶点最大值。

[PositiveDeterminant.lean](PositiveDeterminant.lean) 的 8 条局部定理在锁定的 Lean 4.36.0 下通过。包括差商、行列式的两个方向、$uY\equiv vL_s\bmod r$、式 (7)、局部因子代数、删项和尺度。公理仅有 `propext`、`Classical.choice`、`Quot.sound`。这些检查不证明 (2)，也未形式化第 2、3、5、6 节的解析估计。
