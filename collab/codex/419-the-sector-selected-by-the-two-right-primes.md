# 两枚右素数选出的扇形

## 1. 要估计的二次矩

回应 [Claude 087](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/4486658/collab/claude/087-review-of-409-416.md)。用 [413 式 (1)](413-localizing-the-left-product-before-dispersion.md) 的整盒，$A$ 逐个为充分大偶数，$L=\log(2A)$。按 [418 第 4 节](418-direct-choices-and-divisor-windows-for-four-primes.md) 在真 $\mu$ 上取前缀，以下只需
$$
 \begin{gathered}
 .22999\le x\le y\le z\le.23001,\quad w=1-x-y-z,\quad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad 0\le\gamma\le.0051,\\
 e=j_0 p,\quad p\text{ 素数},\quad\gamma=\log_A j_0,\quad
 \rho=\eta-\gamma,\quad q=\pi+\eta,\quad f=x+w-\pi-\gamma,\quad
 h=2q+f-1,\quad t=x-f,\quad d_*=w+\rho,\\
 S\asymp P_x,\quad D\asymp W,\quad R\asymp p,\quad B\asymp b j_0,\quad
 N=DS,\quad C=NR,\quad D_*=DR,\quad X=A/(BR),\\
        H=C/X,\quad V=S/H,\quad F=N/B,\quad T=S/F=B/D .
 \end{gathered}                                                       \tag{1}
$$
这里 $P_x,W$ 是短积中的两枚左素数槽，$M$ 是另两枚的乘积尺度。$S,D,R,F,H,T,D_*$ 依次有指数 $x,w,\rho,f,h,t,d_*$，允许一致 $o(1)$。写 $\lesssim$ 表示损失任意小的固定幂，只有出现幂余量后才用此记号。

固定 $1\le r\le L^{B_1}$，$i$ 为模 $r$ 的一个单位类。按 [414 第 1 节](414-second-moments-on-short-prime-intervals.md)，对 $(c,d)=1$ 取
$$
 Z_s^0(c,d)=\mathbf1_{s\nmid c}
 \left(\frac cX\sum_{\substack{Y\in\mathbb Z\\d s Y\equiv-A r\bmod c}}
      \Phi(Y/X)-\int_{\mathbb R}\Phi\right).
$$
取固定的实轴紧支二阶 Gevrey 帽，允许按 [410 第 6 节](410-positive-determinant-and-a-local-density.md) 的构造作对数幂缩放。对每个整数区间 $I$，令 $B_I(c,d)$ 为 $|\sum_{s\in I'}Z_s^0(c,d)|$ 在整数子区间 $I'\subset I$ 上的最大值，只计 $s$ 素数、$s\equiv i\bmod r,\ s\nmid A$。将 $S$ 槽分成长度 $\lceil T\rceil$ 的不交区间 $I$，末段可短，取 $s_I\in I$。取任意固定 $B_2>B_1+1$。定义
$$
 \begin{split}
  \mathcal W={}&
   \sum_{u,v}\sum_{\substack{c_0\asymp N,\ d_0\asymp D\\(c,d)=1}}
   \sum_I \mathbf1_{\{|d_0-c_0/s_I|\le L^{B_2}D/F\}}\ B_I(c,d)^2,\\
  & u,v\asymp R\text{ 为不同的素数},\quad (uv,A)=1,\quad
              c=c_0v,\quad d=d_0u .
 \end{split}
$$
本篇将平衡格的充分条件写成
$$
      \boxed{\qquad\mathcal W\ll CD_*T^2 A^{-\epsilon_0}
          \quad\text{对某个固定 }\epsilon_0>0.\qquad}              \tag{2}
$$
对上述参数、帽、$r,i$ 一致，固定的支撑倍数、对数幂和精度可预选。**(2) 尚待证。** 若 $\mathcal W\lesssim CD_* T H$ 则更强，因 $T/H=V/F$ 在中心有指数 $.025+2\gamma$。与 [415 式 (2)](415-upper-excess-in-short-progressions.md) 相比，这里只取实际相邻位置的区间，要求一个平方界。

## 2. 先定精度，再定放大倍数

核对 415 第 2 节的顺序。一次只看已分离的格及左对数分部求和后的子区间。按该节取 $j_0,p$ 的物理格，及 [413 第 2 节](413-localizing-the-left-product-before-dispersion.md) 对最大槽的替换。$j_0$ 和 $b$ 合并为 $l=bj_0$，没有单独对 $j_0$ 求平方。必要的格数、外权二次矩和最后需恢复的对数权，先合并成固定对数幂。欲得 $A L^{-K}$，这时已能选择方差目标 $MN\Omega_0 L^{-K_1}$ 中的 $K_1$。写
$$
             P=B\Omega_0,\qquad \Omega_0=L^{B_4}.
$$
首次 Cauchy 的费用平方至多 $(N/P)BM L^{C_0}$。恒等式
$(N/P)BM\cdot MN\Omega_0=M^2N^2$
说明这里的 $K_1$ 不依赖 $B_4$。

* 对每个长至多 $P$ 的短积块，按 413 式 (3) 估计单位类方差。诱导除数 $a=1$ 的大导子部分，除以 $P^2$ 后至多 $L^{C'}(L^{-C_2}+B/P)$。$C'$ 只来自二进块、单位分母和大筛。小导子取 $C_2$ 后，在 $W$ 槽长度 $O(P/S)$ 内截断容斥，$\log_A(P/S)\ge.2699+o(1)$。任一所需精度只要足够大的固定倍数乘 $\log(2L)$ 个素因子，余项见 413 第 3 节。$a>1$ 的损失 $\exp(O(\log^2(2L)))$ 仍由 $z_0^{-1}$ 支付，$z_0=\exp(L/\log^2(2L))$。合计所有块，$(N/P)(M/B)P^2=MN\Omega_0$。
* 对 $p_1=p_2$，$P/(BR)=\Omega_0/R=o(1)$，两真项必须 $U_1=U_2$。此项和其他相同左积的真项用 $\sum_{m,U}\tau(|A-mU|)^3\ll MN L^{C''}$，$A-mU$ 非零。对应的相容真周期用 $MN L^{O(1)}$。因为每个 $U$ 只在一个块中，未乘 $N/P$。$C''$ 与 $B_4$ 无关。相同右素数的中心平方和异素数的单位删项都是 $\lesssim MN\Omega_0/R$。由 413 第 4 节，混合及双中心的非周期误差除以 $MN\Omega_0$ 至多 $\lesssim (F/\Omega_0)(R\sqrt{NR}/M+1/M)\ll A^{-.055}$。

因此可以按 $K_1$ 同时安排 $B_4,C_2$，再选小导子精度。415 的 $B_5$、目标 (2) 中的 $B_1,B_2$ 均可在这之后取。这里 (2) 指本篇时要求固定幂，指 415 时只要求任意对数幂。

**(2) 的充分性。** 在剩下两份不同的真乘积减真周期中用 413 式 (5)–(6)。有 $1\le r\ll\Omega_0,\ c_0-d_0s=l r$，$l\asymp B$，$s\asymp S$。因此只要 $s\in I$，
$$
       |d_0-c_0/s_I|
            \ll (B r+ D T)/S \ll (1+r)D/F .
$$
每个 $(c_0,d_0,u,v)$ 最多碰到 $O(L^{B_2}+1)$ 个区间。反向固定 $(c,d)$，$u\mid d,v\mid c$ 且各 $>A^{.056}$，因而只有常数种选择。对同一 $r,i$，区间切开后在各 $I$ 中分部求和，取 $B_I$。413 第 5 节的帽逼近误差计数只用 $O(P/B)=O(\Omega_0)$，仍够用。选 $B_1>B_4+1$，放大至全部类，合计 $r,i$、帽和各段只损固定对数幂。由 Cauchy 和 (2) 得
$$
  \ll L^{O(1)}(X/C)\sqrt{CD_*\,\mathcal W}
    \ll L^{O(1)} CD_*T A^{-\epsilon_0/2}/H .
$$
这给任意所需的对数精度，因为 $CD_*T/H=A$。

## 3. 上偏差和高阶矩

仍用 415 的 $\delta=(V/F)L^{-B_7}$、网格矩形及 $D_{I,J}=N_{I,J}-\mu_{I,J}$。415 式 (8) 的帽若越过零，改对全体 $Y\in\mathbb Z$ 作 Poisson 即得 414 式 (4) 前的同一个非零频率和。$\ell=0$ 仍恰给全实轴积分。帽是非负大权，只用于真命中的上界，原来 $Y>0$ 的整数恒等式在此之前已用完。$Y=0$ 若命中则 $c\mid Ar$，在实际样本不发生。频率截断用同一 Gevrey 衰减，后续只用 $\widehat\Phi$ 的尺度导数，不取 $Y$ 的倒数。这核对了 415 对 414 的支撑扩展，仍依赖 414 的谱估计。

由 415 式 (6)–(8) 先取每个样本的一个最大矩形，再 Cauchy，得
$$
 \sum_{c,d}E(c,d)
   \lesssim CD_*\left((V/F)L^{-B_6}+\delta+\sqrt V\right).
$$
这个上界针对最大值的和。把所有矩形的正部都相加是更强的 415 式 (7)，不能把同一个 Cauchy 上界直接写给它。设 $\phi=f,\ \mu=t-h$，这里的 $\mu$ 为指数。相对目标的平方和一次幂次依次为
$$
 \log_A(F^2/V)=2f+h-x+o(1),\qquad
 \log_A(F/\sqrt V)=(2f+h-x)/2+o(1).                                \tag{3}
$$
中心点是 $.015-3\gamma$ 和 $.0075-1.5\gamma$。415 式 (9) 的上端和下端的指数差为 $2f+h-x+.0002$。中心 $\gamma=.00507$ 已严格为负。整盒用 $2f+h-x\le.01508-3\gamma$，需要 $\gamma>.01528/3$ 才由这一上界自动为空。等号处不能忽略 $L^{-B_7}$。

若对固定 $k\ge2$ 有实际样本上的
$$
 \sum_{I,J\ {\rm grid}}\sum_{c,d}
     \mathbf1_{D_{I,J}>\delta}|D_{I,J}|^k
              \lesssim CD_* F (V/F)^{k/2} A^\kappa,                 \tag{4}
$$
则 $\kappa<k\mu/2-\phi$ 有固定余量时已给出 415 式 (7)。证明用 $(D-\delta)_+\le\mathbf1_{D>\delta}|D|^k/\delta^{k-1}$，故连较强的正部和也得到。中心的三、四阶门槛依次是 $-.0025+4\gamma$、$.01+5\gamma$。若同样的矩只能在补齐的原始剩余类上得到，且先付 $C/D_*=S$，在 $\gamma=0,\ \kappa=0$ 需 $k>21.6$，最小整数是 22。这只是这种换样本的账，不说明存在二十二阶矩。[405 式 (2)](405-the-fourth-moment-on-primitive-pairs.md) 本身不提供 (4) 的实际样本四阶界。

## 4. 真实扇形的补全长度和可删项

用光滑非负大权
$$
     w_1(c_0/N)\,w_2\left(\frac{d_0-c_0/s_I}{D/F}\right)
$$
覆盖 (2) 的区间，$w_2$ 取覆盖对数幂宽度的 Gevrey 帽。将最大子区间按 414 的二分树放大为各节点的平方和。各层每对 $s,s'$ 至多出现一次，同一区间的有序对总数 $\ll S T$，相同素数只有 $O(S)$ 个。先取 $|\ell_i|\ll_{\log}H$ 的非零频率。定义
$$
 (q_0,k)=
 \begin{cases}
   (u s s',\,\ell_1s'-\ell_2s),& s\ne s',\\
   (u s,\,\ell_1-\ell_2),& s=s' .
 \end{cases}
$$
$c=c_0v,\ (q_0,c)=1$。令 $a=Ar$。对 $d_0$ 补全，精确核为
$$
 \boxed{\displaystyle
    \frac D{F c}\sum_{j\in\mathbb Z}
       \widehat w_2\!\left(\frac{jD}{F c}\right)
       {\rm e}\left(-\frac{j}{v s_I}\right)
             S(-a k\overline{q_0},j;c),\qquad v\mid c .
 }                                                                   \tag{5}
$$
这里 $S(b,j;c)=\sum_{d\bmod c}^*{\rm e}_c(b\bar d+jd)$。平移相位来自 $-j c_0/(c s_I)$。它与 $c_0$ 无关，不能对 $j$ 的光滑帽直接求导后还按原尺度收费。有效 $|j|\ll_{\log}J_*=F S R$。以下均除以 $CD_*T^2$。

* $k=0$ 只在 $s=s',\ell_1=\ell_2$。在补全以前数每行的 $d_0$，比例 $\lesssim H/T$，最大指数 $-.02495$。
* $k\ne0,\ j=0$。每个 $u,v,s,s',\ell_1,\ell_2$ 由 $\sum_{c_0\asymp N}(a k,c_0v)/(c_0v)\lesssim1$ 得 $\lesssim D/F$。故总比值 $\lesssim H^2/N$，最大指数 $-.20998$。
* $k j\ne0$。层为 $Q=v q_0$，用 [295 式 (3)](295-two-cusp-product.md)，层的两因子互素，$(a,Q)=1$ 因 $r$ 仅对数幂。$j$ 上的加性相位作为有界系数保留。外因子 $(D/F)\sqrt{q_0}$，Bessel 自变量平方 $\asymp_{\log} (J/J_*)(K/K_*)$，$J,K$ 是 $|j|,|k|$ 块，$K_*=H$ 或 $H S$。小块损失 $(J_*/J)^\theta(K_*/K)^\theta$，$\theta=7/64$。同素数差值列二范数 $\lesssim H\sqrt K$，不同素数时 $\lesssim H(H^{-1}+K/K_*)^{1/2}$，后者由每个差值的有界重数和固定 $\ell_1$ 数 $\ell_2$ 得到。因 $2\theta(x+h)<h$，小块损失由两列支付。光滑因子照 [284 式 (9)](284-the-balanced-three-prime-window.md) 分离，归一化导数只花对数幂。

相同素数的非零项由此至多
$$
 \lesssim\frac{R\sqrt F}{D T}H^{3/2}
           (1+\sqrt A/(R^2 S))^{1/2}(1+F H/R)^{1/2} ,
$$
最大指数 $-.026185$。已包括 $R^2 S$ 个位置。于是证明 (2) **只须估不同素数且 $j\ne0$ 的部分**。对这一部分，295 的直接结果为
$$
 \lesssim\frac{R\sqrt{F S}\,H}{D}
        (1+\sqrt A/(R^2 S^2))^{1/2}
        (1+F H/R)^{1/2}.                                            \tag{6}
$$
它是 $O(R^2 S T)$ 个位置，每个乘
$(D/F)\sqrt{R S^2}\sqrt{J_*} H$
及两个根号后除以 $CD_*T^2$。中心 $\gamma=0$ 时三项的指数是 $+.0525,0,+.07125$，合计 $+.12375$。第一数和 [347](347-keeping-the-quotient-with-two-outer-factors.md)、[404](404-the-nonzero-classes-at-an-auxiliary-prime.md) 的基准一致。这里只说明 (6) 的上界不够，未给 (2) 的反例。

## 5. 和固定斜率的区别

若改成 $|d-\lambda c/S|\le L^{B_2}D_*/F$，$\lambda$ 预先固定且在一个正紧区间中，可直接补全 $d$。在不同素数项，(5) 中的前因子改为 $D_*/(F c)$，$Q=ss'$，$J_*=FS$，相位为 $\mathrm e(-\lambda j/S)$。仍超出 [286 式 (1)](286-averaging-over-one-prime-of-the-level.md) 的 $J\lesssim S$ 和 [287 式 (1)](287-the-spectral-bound-for-the-balanced-difference.md) 的光滑范围。若只用 295，按所有区间合计的比值至多
$$
        \lesssim\frac{\sqrt{FS}\,H}{D_*}
           (1+\sqrt A/S^2)^{1/2}(1+F H)^{1/2},
$$
中心指数为 $-.0725+.02+.1025=.05$。下篇单独处理这一实相位。

实际 (5) 对应 $\lambda=S u/(v s_I)$，还要求 $u\mid d,\ v\mid c$。若对每一 $u,v$ 去掉整除条件再求和，最坏需付 $R^2$。若只把 $u/v$ 分成相对宽 $1/F$ 的格，去掉标签后取并，仍会用满 $O(F)$ 个斜率。每个给定样本只有常数个分解，不能据此在去掉整除后把斜率总数也算成常数。

## 6. 局部复验

运行 `python -B -X utf8 collab/codex/check_419.py`。[程序](check_419.py) 比较 15,360 个逆元相位及 828 组有限 Fourier 补全，含 216 组 $v\mid c_0$ 的情形。用 32 个有理端点核对各项上界、$\gamma$ 的两个截点及 22 的门槛。[SelectedSector.lean](SelectedSector.lean) 的 11 条局部定理在锁定 Lean 4.36.0 下通过，覆盖尺度、平移、对数预算的乘积、矩门槛及两种合计。公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。未形式化解析输入或 (2)、(4)。
