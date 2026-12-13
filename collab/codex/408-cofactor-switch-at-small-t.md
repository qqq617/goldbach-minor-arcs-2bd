# 小 $t$ 的余因子切换及两次平方的直接估计

## 1. M40 的五点复核与适用范围

复核 [Claude 084](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/510b7a4690e12cd3ff99519c6f77bf5b10c8ae86/collab/claude/084-switching-to-the-cofactor-at-small-t.md) 第 6 节，版本 `510b7a4`。采用 [390 第 1–2 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的独立整格、原整数端点与单位中心。逐个充分大的偶数 $A$，$L=\log(2A)$，$n$ 是四个真素数的积，$(A,n)=1$，$\min(n,A-n)\ge A/L^{C_0}$。左指数 $x\le y\le z\le w$ 用 $\log n$ 归一，$x\ge.13938$。右指数 $\pi,\eta$ 用 $\log A$ 归一，$.529\le q=\pi+\eta\le.5625,\ \pi\le.5,\ \eta\le.0625$。允许代表点与真实尺度相差一致的 $o(1)$。以下严格判据均留固定正余量。

考虑完整筛权展开中 $b=l_0 k$，$t=\log_A l_0$，$k$ 只有区间的光滑逼近及对数。记 $m=(A-n)/(l_0ke)$，$q'=1-\pi+t$，$\beta=x+y$。设 $e=e_1 e_2$ 是**实际、已分离**的分解，包括 $e_1=1$。可取
$$
\begin{array}{c|cc|c}
    &l&s_0&\sigma=\log_A s_0\\ \hline
 {\rm (i)}&l_0me_1&e_2&\eta-\eta_1\\
 {\rm (ii)}&me_1&l_0e_2&t+\eta-\eta_1
\end{array}\qquad \eta_1=\log_A e_1.
$$
每列只带对数和固定次除数幂包络的独立权，$(ls_0,A)=1$。记 $D_j(n)=\mathbf1_{j\mid A-n}-\mathbf1_{(j,n)=1}/\varphi(j)$。对每个固定 $J>0$，在下列范围内原整格的中心化和为 $O_J(AL^{-J})$：
$$
 \boxed{\qquad
       \tfrac12\le q'\le .525,\qquad
       f=\beta+\sigma-q'>0,\qquad \beta+q'<1,\qquad 2\beta+\sigma<1 .
       \qquad}                                                       \tag{1}
$$
上限也可以换成 $0\le t\le t_*+.001$，$t_*=2x+\eta+2\pi-1.5$，仍须满足后三条。这里用 [275](275-the-full-e-window-with-two-right-primes.md) 的两次平方、经典 Weil 界和完整周期的乘性大筛即可。另见第 6 节原方向的更大范围。

| 084 第 6 节 | 复核结论 |
|---|---|
| 1 | (1) 中切换后可用。307 的应用范围下端 $.525$ 不构成限制。第 4 节另证第二次平方，免用固定指标谱矩。 |
| 2 | $m$ 可以是任意整数。保留 $(m,e)>1$ 和 $(m,l_0)>1$。389 的删项只适用于**大**公素因子。 |
| 3 | (ii) 可用，$l_0e_2$ 无需平方自由。先合并为一列，第一次平方后除掉两副本的公因子。 |
| 4 | 对数幂频率用 Siegel–Walfisz 即可。若另假设 GRH，给定的小幂频率也可逐频率处理小导子。整体分离费用仍要控制，见第 3 节。 |
| 5 | 真项双射及两个中心主项相同。第 2 节给出三个局部因子和直接的求和误差。 |

**对原余式的影响。** $3x+y+\eta+\pi<1.5$ 描述两种指定分列在连续指数模型内与 390 式 (4) 首行的拼接。它不保证 $e$ 有合适除数，也不是所有完整权估计的必要条件。在 [279 式 (9)](279-removing-the-shift-primes-before-completion.md) 的书面输入下，原方向已能覆盖 $0\le t\le .07$，包括 $t_*\le.0625$ 和四枚指数全为 $.25$ 的情形。平衡点 $(.23,.23,.23,.31;.50,.0625)$ 在 [401](401-the-balanced-point-with-two-free-right-factors.md)–[403](403-short-weights-and-two-middle-factors.md) 留下的 $D$ 段是 $(.16725,.1904)$，不能据此消去。

## 2. 换除数时的真项和中心

置 $a=l_0e$，$(a,A)=1$。取 $b\asymp B$ 上的光滑区间权 $W(b)$，允许并入 $\log b$，归一化各阶导数为固定对数幂。固定 $n,l_0,e$。若 $a\mid A-n$，则 $k m=(A-n)/a$ 给出全部正除数的双射，且 $(A-n,A)=(n,A)=1$ 使 $k,m$ 都与 $A$ 互素。若 $a\nmid A-n$，两边真项都为零。中心处仍要显式限制 $(k,A)=1$ 或 $(m,A)=1$。两个中心提出同一因子 $\mathbf1_{(n,a)=1}/\varphi(a)$ 后，分别为
$$
  \sum_{j\ge1}\frac{h(j)}j W(l_0j),\qquad
  \sum_{j\ge1}\frac{h(j)}j W\left(\frac{A-n}{ej}\right),\quad
  h(j)=\mathbf1_{(j,An)=1}
       \prod_{\substack{p\mid j\\p\nmid a}}(1-1/p)^{-1}.
$$
写 $h=\mathbf1*\gamma$，$\mathbf1$ 为常数函数。$\gamma$ 为积性函数，在 $p^v,\ v\ge2$ 上为零。084 中 $H(s)$ 的每个因子是
$$
  1+\gamma(p)p^{-1-s}=
  \begin{cases}
        1-p^{-1-s},&p\mid An,\\
        1,&p\nmid An,\ p\mid a,\\
        1+p^{-1-s}/(p-1),&p\nmid Ana .
  \end{cases}                                                       \tag{2}
$$
第一行优先。于是 $\sum h(j)j^{-1-s}=\zeta(1+s)H(s)$ 在 $\Re s>0$ 成立。对任意固定 $\rho>0$，
$$
 \sum_d |\gamma(d)|d^{-\rho}
 \le 2^{\omega(An)}\prod_p(1+p^{-\rho}/(p-1))\ll_\rho A^{o(1)} .
$$
这也给出 $H$ 在 $\Re s\ge-1+\rho$ 上的绝对收敛与一致界。

不必移动积分线。对这两种函数 $W_*(u)=W(l_0u),W((A-n)/(eu))$，分别令 $T=B/l_0,(A-n)/(eB)$。两者均支在 $u\asymp T$，且 $\int W_*(u)du/u=\int W(v)dv/v$。将 $j=dv$ 代入，对 $W_*(dv)/v$ 用总变差估计求和与积分之差，$d\ll T$ 时为 $O(L^{O(1)}d/T)$，$d\gg T$ 时用 $O(L^{O(1)})$。故每个中心在提出公共因子后为
$$
 H(0)\int_0^\infty W(v)\frac{dv}v+
 O\left(L^{O(1)}\sum_d \frac{|\gamma(d)|}d\min(1,d/T)\right)
     = H(0)\int_0^\infty W(v)\frac{dv}v+O_\rho(A^{o(1)}T^{-1+\rho}).
$$
当 $q'\le.525$ 时 $\pi-t\ge.475$。在另一范围有 $\pi-t\ge1.499-2x-q\ge.4365$。又 $1-q\ge.4375$。两种 $T$ 至少为 $A^{.4365-o(1)}$。取 $\rho=.01$，对 $n$ 按除数计标签，对 $a$ 按调和除数矩求和，得到
$$
 \sum_{n,l_0,e}\lambda(n)\xi(l_0,e)
     \sum_{k:\,(k,A)=1}W(l_0 k)D_{ak}(n)
  =\sum_{n,l_0,e}\lambda(n)\xi(l_0,e)
     \sum_{m:\,(m,A)=1}W\left(\frac{A-n}{em}\right)D_{am}(n)
     +O(A^{.57}).                                                   \tag{3}
$$
这里 $\xi$ 含原右列的约束与权，误差估计只要求固定次除数幂和对数幂包络。主项相等是逐个 $n,l_0,e$ 的事实。若 $(n,a)>1$ 两中心本身皆为零。

公因子例子为 $n=5\cdot7\cdot11\cdot13,\ l_0=1,\ e=m=3,\ k=17,\ A=n+153$。这检验了单位条件并不排除 $3\mid(m,e)$。[389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的 $\sum_{p>z_0}p^{-2}$ 不能替换成对固定小素数的和来获得所需精度。下文直接保留全部公因子。

## 3. 分离、完整周期与公因子

**分离的费用。** 在 $m\asymp_{\log} A^{1-q}$ 上先分二进段，只在支撑所在的这些段作分离。取 $\widetilde W(s)=\int W(v)v^s\,dv/v$。084 的第一个 Mellin 展开在 $\Re s=0$ 上给 $\widetilde W(s)(em)^s A^{-s}(1-n/A)^{-s}$。第二个展开对 $u=n/A$ 上的 $\chi(u)(1-u)^{-s}$ 作，$\chi=1$ 在原格上，支在 $\min(u,1-u)\ge L^{-C_0}/2$。这时左素数各自只多 $p^{-i\tau}$。

令所需绝对精度为 $L^{-D}$。原格的光滑帽只用相对宽度为负对数幂的过渡带。第一次在 $\log v$ 上分部积分，截在 $|\Im s|\le L^{D_1}$；在此范围，第二个被变换函数在 $\log u$ 上的任意固定阶导数仍是固定对数幂，故第二次截在 $|\tau|\le L^{D_2}$。先定 $D$，再定 $D_1$，最后选 $D_2$ 使第二个尾乘第一个变换的总质量后也达精度。两重积分绝对权总量至多 $L^{O_D(1)}$。点态误差在切换后只乘 $O(AL^{O(1)})$，因真项按 $A-n$ 的除数计，中心按 $l_0em$ 的调和除数矩计。选 $D$ 足够大，再相应提高分离后所求的对数精度。原 $e$ 的区间、前缀和端点若需分列，可先在 $e$ 的素因子上确定唯一前缀，按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 或 [012 式 (2)](moments/012-splitting-the-centered-mobius-weight.md) 的有限 Fourier 分离。它们不扭曲左素数。

**第一次平方。** 将左边记作 $n=u v$，$u$ 为 $x,y$ 两个素数槽的乘积。以 $N,M,P,S$ 记 $u,v,l,s_0$ 各自的尺度，$NM\asymp_{\log}A$。下面 $M$ 指左补积，不是第 2 节的右余因子尺度。对 $l,v$ 用 Cauchy，按 [272 式 (2)](272-short-primes-and-pairs-in-the-odd-remainder.md) 只需
$$
 \sum_{l\asymp P,\ (l,A)=1}\sum_v\psi(v/M)
   \left|\sum_{u,s_0}\alpha_u\kappa_{s_0}D_{ls_0}(uv)\right|^2
       \ll_G (MN^2/P)L^{-G}.                                        \tag{4}
$$
$\psi$ 是固定光滑大权，$\kappa$ 含 $(s_0,A)=1$。$m$ 已在外权内消去，$l$ 的合并权有固定阶除数幂包络，故平方和只损对数幂。可先截 $s_0$ 的权至 $L^{C_1}$，由移位矩与调和矩在原线性和支付尾部。

令 $\delta=(s_{0,1},s_{0,2})$，$s_{0,i}=\delta s_i$，$j=l\delta$。周期为 $j s_1s_2$，两份真同余相容要求 $u_1\equiv u_2\bmod j$。在 $(u_i,j s_i)=1$ 时混合项与双中心的无符号均值都为 $1/(\varphi(j)j s_1s_2)$，因为
$\varphi(js_1)\varphi(js_2)=\varphi(j)\varphi(js_1s_2)$。此式只用 $(s_1,s_2)=1$，逐素数比较赋值即可，允许 $j$ 与任意一列共享素数。三项的合计近似误差 $\lesssim N^2 S$ 由 $PS/M=A^{\beta+q'-1+o(1)}$ 支付。这里 $\lesssim$ 允许任意小正幂。

对 $\delta>L^{C_2}$ 用 [272](272-short-primes-and-pairs-in-the-odd-remainder.md) 的真乘积及周期计数，合计
$\ll L^{O(1)}(MN^2/(PL^{C_2})+MN)$。确实固定 $u_1,v$ 时 $0<|A-u_1v|\ll A$，$l,\delta,s_1$ 按除数选，$u_2$ 在同一 $j$ 类中。两份除数函数的乘积用各自的平方控制，保留相应那份的整除条件，最后用移位矩。若两份 $u_i$ 共用一枚素数 $p$，则 $p\nmid j$，固定第一份后第二份只有 $O(1+N/(jp))$ 个值，$p>A^{.134}$。这同样给足够的节省，含 $u_1=u_2$。对周期相应地用同余对计数和 $\sum_{(s_{0,1},s_{0,2})=\delta}1/(j s_1s_2)\ll1/(l\delta)$。

**小 $\delta$ 的完整周期。** $Q\asymp PL^{C_2}\ll N A^{-c}$，$c>0$。这里 $\sigma\le.0875$（见第 4 节），所以 $(u_i,s_{0,i})=1$ 自动成立。$j$ 可能被一枚左素数整除。单位类方差按导子拆开，[276 式 (3)](276-using-composite-divisors-of-the-right-variable.md) 对诱导时 $d\mid j,\ d>1$ 的删项给
$$
 \lesssim\sum_{A^{.134}<d\le Q}\frac1d
             \left((N/d)^2+(N/d)(Q/d)\right)
       \lesssim N^2 A^{-.268}.
$$
这里 $|\alpha_{d r}|$ 只用有界性，已拆出对数。$d=1$ 的本原部分按 [270 式 (5)](270-the-common-modulus-and-the-right-prime.md)，导子在 $R<h\le 2R$ 时由[乘性大筛](https://users.renyi.hu/~gharcos/large_sieve.pdf#page=2)给 $\ll L^{O(1)}(N^2/R+NR)$，可从任意充分大的对数幂起算。小导子非主特征对一个素数槽用 [Siegel–Walfisz](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.zawa/lehre/13anazt/Skript.pdf#page=58)，另一个槽平凡估计。第一槽上分部求和只损 $O(1+|\tau|)$，上述截断使损失为对数幂，删去整除 $A$ 的素数也无碍。于是 $\sum_{j\le Q} V_j\ll_G N^2 L^{-G}$，再按 $1/(l\delta)$ 合计。

若另假设 GRH，按 [Montgomery–Vaughan 定理 13.7](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7)，长度尺度 $X$ 的素数槽有 $O((1+|\tau|)X^{1/2} L^{O(1)})$ 的小导子界，故 $|\tau|\le A^{2\epsilon}$、$2\epsilon<.067$ 也够用。原 276 并不假设 GRH。仅凭不带扭曲的 Siegel–Walfisz 加分部求和，不能把 $A^{2\epsilon}$ 当对数幂，也不能让两次分离的 $A^{O(\epsilon)}$ 乘到只有对数节省的误差上。

## 4. 第二次平方在这里可直接用 Weil 界

置 $F\asymp N/P,\ H=L^{C_4}P S^2/M$，$C_4$ 固定充分大。相应指数为 $f,h=\beta+\sigma+q'-1$。因为 $q'\ge.5$，
$$
  0<f\le h,\qquad f+h=2\beta+2\sigma-1<\sigma,\qquad
  \beta>q'-\sigma\ge1-q\ge.4375 .
$$
若 $q'\le.525$ 则 $\sigma\le t+\eta=q'+q-1\le.0875$。若 $t\le t_*+.001$，则 $\sigma\le2x+2q-1.499\le\beta-.374$，与 $2\beta+\sigma<1$ 合用给 $\sigma<.084$。由此也可直接验 307 式 (3) 的末两式
$$
   2\beta+q'+2\sigma<1+q'+\sigma,\qquad
   \beta+q'+4\sigma+\Delta<1+3\sigma+7/64+1/4 .
$$
第一式右边至多 $1+.6335+.0875$，因为 $\pi\ge.4665,\ t\le.0635$（$q'\le.525$ 的情况更小）。

对 $\delta\le L^{C_2}$，两副本分别用 $s_i=s_{0,i}/\delta$，$(s_1,s_2)=1$。权即 $\kappa_{\delta s_i}$。写 $u_1-u_2=j b'\ne0$。因 $(u_1,u_2)=1$，在各自单位条件下 CRT 给 [275 式 (3)](275-the-full-e-window-with-two-right-primes.md) 的逆元相位
$$
        {\rm e}\!\left(\frac{A b'\nu\,\overline{u_2 s_1}}{u_1s_2}\right).
$$
确实真周期的代表元除以 $j s_1s_2$ 后，模 1 为
$A/(u_1 j s_1s_2)+A b'\overline{u_2s_1}/(u_1s_2)$。在 $v$ 上 Poisson，去掉已计的零频，保留 $0<|\nu|\le H$。提出 $M/(P S^2)$。实相位、余下的归一化因子与 Fourier 权在 $s_1/(S/\delta),\nu/H$ 上固定阶导数皆为对数幂，因 $u_1 M\asymp_{\log}A$。用固定大区间上的光滑 Fourier 展开，绝对权总和只损对数幂。

对 $b',u_1,u_2,s_2$ 用 Cauchy。外标签至多 $\lesssim N^2 S$，因 $b'\mid u_1-u_2$ 且 $l$ 由商恢复。非负平方中放宽外列，合并 $d=u_2,\ c=u_1s_2$，要求 $(d,c)=1$。与内列有关的条件只余 $(s_1,c)=1$ 及列内单位条件。特别是 $(s_1,s_2)=1$ 已含在内。按 [275 式 (4)](275-the-full-e-window-with-two-right-primes.md)，上界为
$$
 \lesssim\frac{M}{P S^2}(N^2 S)^{1/2}\mathcal W^{1/2},\qquad
 \mathcal W=\sum_{0<|b'|\ll F}\sum_{(d,c)=1}w_1(d/N)w_2(c/C)
    \left|\sum_{(s,c)=1}\lambda_s
      \sum_{0<|\nu|\le H}\rho_\nu\,{\rm e}_c(A b'\nu\overline{d s})\right|^2 .
$$
$C\asymp_{\log}NS$，$s\asymp_{\log}S$，独立内权至多对数幂，$w_i$ 是固定光滑大权。只需 $\mathcal W$ 除以 $\mathcal D=N^2S^3$ 有幂节省。这里两次复制的阶段不同，展开最后这个平方时所得 $s,s'$ 不再要求彼此互素。

记 $y'=b'(\nu s'-\nu' s)$。若 $y'=0$，对固定 $s,s'$ 有 $O(H(s,s')/(S/\delta))$ 个非零频率对。用 $\sum_{s,s'\ll S}(s,s')\ll S^2\log(2S)$，比值 $\lesssim FH/S$ 即有节省。

对 $y'\ne0$，按 [275 式 (7)](275-the-full-e-window-with-two-right-primes.md) 补全 $d$。固定 $b',s,s',\nu,\nu'$ 的费用至多
$$
 \sum_{\substack{c\asymp C\\(c,ss')=1}}\frac{N}{c}
   \sum_{\ell\in\mathbb Z}|\widehat w_1(\ell N/c)|
       |S(Ay'\overline{ss'},\ell;c)|
      \lesssim C^{3/2}.
$$
用[经典 Weil–Salié 界](https://link.springer.com/content/pdf/10.1007/s00208-023-02777-6.pdf#page=1)控制包括 $\ell=0$ 的全部项。归一化 Fourier 绝对和为 $O(1)$，因为 $C/N\gg1$。最大公因子用
$\sum_{c\asymp C}(Ay',c)^{1/2}\le\sum_{a\mid Ay',\ a\ll C}\sqrt a\, O(C/a)\lesssim C$。这里 $Ay'\ne0$ 必不可少。故
$$
  \frac{|\mathcal W_{\ne0}|}{\mathcal D}
     \lesssim \frac{F S^2 H^2 C^{3/2}}{N^2 S^3}
      \lesssim A^{f+2h+(\sigma-\beta)/2},\qquad
 f+2h+\frac{\sigma-\beta}2
     <\frac52\sigma-\frac12\beta-f\le -f .                         \tag{5}
$$
最后一步用 $5(.0875)=.4375$。这就证明 (4)，再由 (3) 回到原完整权。全程无平方自由的 $s_0$ 假设，也不用 $\delta$ 来自哪一列的分解。

## 5. 两个窗口与“当且仅当”的限定

置 $u_0=\beta+q-1$，$t_*=2x+\eta+2\pi-1.5$。只讨论 $t_*\ge0,\ 0\le t\le t_*$。在 390 式 (4) 首行，$t+\eta\le.125<x$，$x+2\pi-2t-1\ge 2-3x-2q\ge.125$，故该行给出的指数正是 $t_*-t$。在首行仍合法且 $t+\eta<x$ 时，$t>t_*$ 给出负指数。这里首行的另一个正部允许在 $x=.25$ 取零。

第 1 节 (1) 化为 $\beta+t<\pi$ 和下列开区间条件，均须再与 $0\le\eta_1<\eta$ 相交：
$$
 \begin{array}{c|cc}
       &\text{严格下界}&\text{严格上界}\\ \hline
    {\rm (i)}&2\beta+\eta-1&u_0-t\\
    {\rm (ii)}&2\beta+\eta+t-1&u_0
 \end{array}                                                        \tag{6}
$$
两区间宽均为 $\pi-\beta-t$。由 $\beta+t<\pi\le.5$，两行下界都小于 $\eta$。上界小于 $\eta$ 也成立，因为 $\beta+\pi<1$。但上界还须为正。

* $u_0=t_*+(y-x)+(.5-\pi)$。若 $u_0>0$，方案 (ii) 的实数窗口非空等价于 $\beta+t<\pi$。方案 (i) 另需 $t<u_0$。即使 $t_*>0$，在 $y=x,\ \pi=.5,\ t=t_*$ 时 (i) 仍然为空。
* 若 $u_0=0$，则 $t_*=t=0,\ y=x,\ \pi=.5$。此时两窗均空。例如 $x=y=z=.21875,\ w=.34375,\ \eta=.0625$。即使 $\beta+t<\pi$，两行的 $f>0$ 也都不能满足。这里仅检验窗口的代数，不另声称此例通过 399 的所有筛选。
* 因此在 $t_*>0$、$\eta_1$ 连续可选的模型内，**对每个** $0\le t\le t_*$ 可用 (i) 或 (ii)，当且仅当 $\beta+t_*<\pi$，即 $3x+y+\eta+\pi<1.5$。反向只需代入 $t=t_*$。若要统一的幂余量，还须给 $u_0$ 与区间宽度统一下界，或另用第 6 节。闭式失效只推出 $x\ge(3.5-3q)/8\ge.2265625$，四舍五入的 $.2266$ 不能作精确下界。

在原平衡点，$u_0=t_*=.0225$，闭式左边为 $1.4825$。取 $t=.0225$，(i) 上端为 0，(ii) 恰需
$$
                          .005<\eta_1<.0225 .
$$
若 $e$ 是素数则没有此除数。在该端点不能据 084 的拆分脚本得到全部整数 $e$ 的估计。实际 $e$ 是整数，前缀命中时才能使用该分列。无需把这里的缺口带回完整权。

## 6. 原方向的整个小 $t$ 区间

沿 [401 第 3 节](401-the-balanced-point-with-two-free-right-factors.md)，对任意 $.13938\le x\le.25$ 取左单素数 $N=A^{x+o(1)}$，$M\asymp_{\log}A/N$，公共模数 $l=l_0 e\asymp P$，$k\asymp K$ 为光滑列。只需 $0\le t\le.07$。[279](279-removing-the-shift-primes-before-completion.md) 原命题列出了较窄的应用范围，这里使用其**证明**，核查放宽后的条件。令 $H_0=PK^2/M$，则忽略一致 $o(1)$ 有
$$
 \begin{gathered}
  x-\log_A P=x-t-\eta\ge.00688,\qquad
  \log_A K=\pi-t\in[.3965,.5],\\
  \log_A H_0=x+q+\pi-t-1\ge.06488,\qquad
  \log_A(H_0/K)=\log_A(PK/M)=x+q-1\le-.1875 .
 \end{gathered}
$$
因而 [270 式 (4)–(6)](270-the-common-modulus-and-the-right-prime.md) 的小导子、大公因子、混合项与重复素数处理仍成立。取 $0<\xi\ll.00688$，小公因子下 $l\delta<N$。279 第 3 节先在真同余上约去平移素因子，$Z>A^\xi$ 可由该文 (6) 在分离前支付。$Z,\delta\le A^\xi$ 时，保留其第 4–5 节记号，$H_0$ 的下界保证截断可用，补全零频由 $H_0/K$ 支付。其 (7) 仍按 $NPY$ 计，谱层 $q_*=rs$ 与新平移互素，且
$$
 J_0^2/q_*\lesssim1,\qquad Y_0/q_*\lesssim K^2/A\lesssim1 .
$$
这里 $\lesssim$ 暂容许 $A^{O(\xi)+\epsilon}$。即使 $\pi=.5,t=0$，[274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 中 $1+Y_0/q_*$ 也只产生同类损失，无需 $K^2/A$ 有幂节省。小 $Y,J_0$ 仍由 (7) 和 $2\vartheta<1$ 吸收。由 279 式 (9) 得非零项的平方比值指数
$$
     -1+\frac7{64}+\frac14+2x+t+\eta
        \le -1+\frac7{64}+\frac14+.5+.07+.0625
        =-.008125 .                                                 \tag{7}
$$
先取 $\xi,\epsilon$ 充分小，故原整权在该段达到任意对数精度。$t_*\le .0625$，故 (7) 与 390 首行有固定重叠。此结论不用 $e$ 有窗口内因子，也未涉及截断之后的粗糙合数分拆。

第 4 节给出的切换证明有独立用途，在 (1) 的范围内可避开 (7) 所用的谱矩。两个估计的输入及结论应分开记录。

## 7. 复算

在临时目录逐字取出 `510b7a4` 的 [c084_dual_small_t.py](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/510b7a4690e12cd3ff99519c6f77bf5b10c8ae86/collab/claude/scripts/c084_dual_small_t.py) 及它导入的 c079、c081、c083。工作分支不需要合并 Claude 分支。执行 `python3 collab/claude/scripts/c084_dual_small_t.py 600 11 fw` 及种子 23 的同一命令，另跑两种子各自的 `combo`、`combo l4`，及 `20000 11 corner`、`20000 31 corner`。

| 种子 | `fw` 中原判据失败的点 | 未拆 $e$ 换列可盖的点 | 命中 307 的 $t$ 标签数 | 原读法两者合用 | `l4` 两者合用 |
|---|---|---|---|---|---|
| 11 | 13 | 12 | 146 | 592/600 | 594/600 |
| 23 | 9 | 6 | 98 | 588/600 | 589/600 |

两种子合计 $q'\in[.5003,.5232]$（按程序显示），成功标签 $f\in[.0005,.0224]$、$h\in[.0073,.0463]$。在 `corner` 的 366 和 339 个点上，脚本用 $1.5-.0015$ 比较，分别有 3 个和 1 个不一致，打印的左边为 $1.4987,1.4988,1.4988,1.4993$。计数与 084 一致。`fw`、`corner` 和 `combo` 里的完整权判断调用 c081 的 `fw_ok`，其中未用 (7)。程序试取的 $e_1$ 是实数指数网格。故这些数字仅复现所指定判据与采样，不能当作全部整数标签的覆盖结论。

独立检查用 `python -B collab/codex/check_408.py`。[程序](check_408.py) 验了 5,415 组局部卷积与单位中心，480 个正除数双射，含 413 个权非零且 $(m,e)>1$ 的标签。693 个周期中有 350 个 $j$ 与 $s_1s_2$ 不互素，另验 7,056 组 CRT 相位、96 组正向尺度、4,186 次窗口判断和 1,435 个 Weil 指数。[Lean](SmallCofactor.lean) 在锁定的 4.36.0 下编译通过 10 条局部引理，涵盖双射中的整除与相除、局部级数的有限截断、尺度与实数窗口。完整周期、大筛、Weil 界、279 所用谱估计及渐近求和均为书面论证。
