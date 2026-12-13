# 平衡点的两次截断之差与六列自由整数

## 1. 把问题写成一条倒数相位估计

保持 [401 式 (1)–(2)](401-the-balanced-point-with-two-free-right-factors.md) 的整格、左边四个标签、指定三槽之积 $v$、右侧的整数端点及单位中心。$A$ 是逐个充分大的偶数，$L=\log(2A)$，$J>0$ 任意。特别是
$$
 .22999\le x\le y\le z\le .23001,\quad w=1-x-y-z,\qquad
 .49999\le\pi\le.5,\quad .06249\le\eta\le.0625,\quad q=\pi+\eta .
$$
本篇直接处理这个窗口。写 $R(m)=\mathbf1_{P^-(m)>z_0}$，$z_0=\exp(L/\log^2(2L))$，并取
$$
 F_-=\lfloor A^{.16725}\rfloor,\qquad F_+=\lfloor A^{.1904}\rfloor,\qquad
 Z=\lfloor A^{.006}\rfloor,\qquad
 \Delta(b)=\sum_{\substack{D\mid b\\ F_-<D\le F_+}}\mu(D).
$$
$\beta_*(e)=\sum_{j\mid e,\ j\le Z}(\mu*\mu)(j)$ 仍如 401。首个结论为
$$
 \boxed{\displaystyle
  \mathcal T(\mathbf1_{\mathbb P},\mu)
         =-\mathcal T(R\Delta,\beta_*)+O_J(AL^{-J}).}               \tag{1}
$$
右边仅有一段 Möbius 权。此处的负号来自 $e$。与 401 的正号相容，例如两素数乘积 $b=D P$，$D$ 是落在上述开闭区间内的唯一除数时，$-\Delta(b)=1$。

令 $\mathcal T_z$ 在同样的独立物理格中将左侧四枚素数指标各换为 $R$。四个槽的整数记作 $X_1,X_2,X_3,W$，$n=X_1X_2X_3 W$，$v$ 仍由原定的三个槽组成。右侧仍要求 $(be,A)=1$，左边的 $(n,A)=1$ 此时可省略。下面还证明
$$
 \boxed{\displaystyle
  \mathcal T(\mathbf1_{\mathbb P},\mu)
     =-\mathcal T_z(R\Delta,\beta_*)+O_J(AL^{-J}).}                  \tag{2}
$$
两式均依赖下列书面输入。原格内已分开的排序、互异、端点等按 401 的次序处理。特别是先处理穿界格，不能对原指标的任意子集直接套用 (2)。

为指明余下的估计，令 $X_1=\delta_1 X,\ X_2=\delta_2 Y,\ X_3=\delta_3 Z',\ W=\delta_4 W'$，其中 $\delta_i\le A^{o(1)}$。将右侧写成 $b=B_0 k,\ e=ji$，$B_0=D\sigma$，$\sigma\le A^{o(1)}$。具体短权见第 5 节。设
$$
 C=B_0 j i k,\quad M=\delta_1\delta_2\delta_3\delta_4 X Y Z',
 \qquad W'\asymp T,\quad H=L^{C_1} C_{\max}/T ,
$$
$C_{\max}$ 是本块的模数上界。还需估计的和为
$$
 \boxed{\displaystyle
 \sum_{\substack{\boldsymbol\delta,D,\sigma,j,i,k,X,Y,Z'\\
                  (C,A M)=1}}
    \mathcal A\ \frac{T}{C}
    \sum_{0<|h|\le H}\widehat{\Psi}\!\left(\frac{h T}{C}\right)
        \mathrm e_C(A h\overline M)
                       \ll_J A L^{-J}.}                             \tag{3}
$$
$\mathrm e_C(t)=\exp(2\pi i t/C)$，$\Psi$ 为 $W'/T$ 上的光滑权，Fourier 变换取负号。六列 $X,Y,Z',W',k,i$ 均是原乘积区间给定的自由整数，单位条件明列于式中。$W'$ 已作 Poisson。在 (3) 中三枚较短左因子的指数为 $.23\pm.00001+o(1)$，且
$$
 \begin{gathered}
 .30997\le w\le.31003,\qquad .30959-o(1)\le\log_A k\le.33275+o(1),\\
 .05649-o(1)\le\log_A i\le.0625+o(1),\qquad
           .25245-o(1)\le\log_A H\le.25253+o(1).
 \end{gathered}                                                     \tag{4}
$$
**(3) 待证**。以下给出 (1)、(2) 和从 (2) 到 (3) 的推导。

## 2. 同一粗糙权用两个截断

先保留 $\mu(e)$ 和左真素数。记 $M_F(b)=\sum_{d\mid b,d\le F}\mu(d)$。在 $F_-$ 上，沿 [401 第 3 节](401-the-balanced-point-with-two-free-right-factors.md) 的第一个估计有
$$
                    \mathcal T(R M_{F_-},\mu)\ll_J AL^{-J}.          \tag{5}
$$
确实将 $t$ 的上限移到 $.16725+o(1)$ 后，$t+\eta-x\le-.00024+o(1)$，第一次补全长度指数 $x+q+\pi-t-1\ge.12521+o(1)$，减去 $\pi-t$ 后仍小于 $-.207$。$t\le.07$ 的 [279 式 (9)](279-removing-the-shift-primes-before-completion.md) 不变。$t\ge.07$ 的 [295 式 (6)](295-two-cusp-product.md) 两支为
$$
           -.5+x+t+\eta\le-.04024+o(1),\qquad
           -.5+2x-t+\eta\le-.04748+o(1).
$$
完整周期需要的 $N/P$ 仍大固定幂。其余截短、约去平移因子及补全零频只用这些正余量。

在 $F_+$ 上保留完整的和，先证
$$
       \mathcal T(R M_{F_+},\mu)=
                  \mathcal T(\mathbf1_{\mathbb P},\mu)+O_J(AL^{-J}).  \tag{6}
$$
真素数上权为 1。粗糙的非平方自由行在真项与中心上由 [389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的平方因子计数支付。若合数 $b$ 的最大素因子 $P$ 满足 $b/P\le F_+$，则 $P>F_+$，从而
$$
        M_{F_+}(b)=\sum_{D\mid b/P}\mu(D)=0 .
$$
其余合数上每一枚素因子 $p$ 都有 $b/p>F_+$，即 $b/p>A^{.1904}$。这恰在 401 第 3 节不存在大素因子 $P$ 的分支。按该节的小前缀、单槽、两个中间槽或逐次添槽的固定顺序，所得一侧的指数在 $[.1189,.16725]\cup[.1904,\pi/2]$，用 401 第 2 节。选择次序与除数权的截断无关，只把跨列比较中的上限换成 $F_+$。因此 (6) 成立。作 (6) 减 (5)，再在独立粗糙权 $R\Delta$ 上应用 401 第 5 节，即得 (1)。本证明不对 401 式 (4) 的子集另作删除。

## 3. 短素数估计中 $b$ 可以是粗糙合数

在本格取一枚 $z_0<p\le A^{.1336}$ 的区间素数，$p\nmid A$，$p\asymp N$，$m\asymp M_1$，$N M_1\asymp_{\log} A$。符号 $\asymp_{\log}$ 允许固定对数幂。取相互独立的 $m,b,e$ 权，固定阶除数及对数幂包络，$(be,A)=1$，$R(b)=1$。这里 $e$ 允许重因子。所需的中心化估计是
$$
             \sum_{p,m,b,e}\gamma_m\alpha_b\beta_e
                                  D_{be}(pm)\ll_J AL^{-J}.          \tag{7}
$$
不要求 $b$ 或 $e$ 在取和时再含素数权。在 [002 第 3–6 节](moments/002-reducing-the-left-cofactor-to-one-prime.md)、[003 第 3 节](moments/003-an-integer-expansion-through-six-factors.md)、[008](moments/008-a-longer-short-prime-range.md) 中作以下核对。用 $B,F$ 表示 $b,e$ 的二进尺度。先截 $|\alpha_b|,|\beta_e|,\tau(e)$ 于足够大的固定对数幂。超限项在真行按 $be\mid A-pm$，在中心按 $1/\varphi(be)$，插一份超限量除以截点，再用移位及调和除数矩。该步骤在首次 Cauchy 前完成。

写 $e=l j_0$，$P,J_0$ 为其两段的尺度（以下只有一段非平凡）。
$$
 \begin{array}{c|ccc}
                      &l&j_0&T_0=NJ_0\\ \hline
 p\le A^{.064}        &1&e& NF\\
 A^{.064}<p\le A^{.1336}&e&1& N
 \end{array}
$$
第一轮用 002 式 (5) 的方差。写 $k_i=b_i j_{0,i}$，$\delta=(k_1,k_2)$，$\Delta_0=L^{C_2}$。完整周期的混合与双中心误差只用 $BF/M_1\le A^{-.303+o(1)}$。固定 $l,\delta$，两内模数的总倒数权在忽略对数幂时由
$$
       \sum_{(k_1,k_2)=\delta}\frac{\tau(k_1)\tau(k_2)}{l[k_1,k_2]}
                     \ll\frac{\tau(\delta)^2 L^{O(1)}}{l\delta}
$$
支付。$[\, ,\,]$ 表示最小公倍数，左边的 $k_i$ 各在给定二进尺度。写 $k_i=\delta u_i$ 后用两次 $\sum_{u\asymp Y}\tau(u)/u\ll L$ 即得。小 $\delta$ 的周期主项仍是模 $l\delta$ 的两份单位类向量减均值后的内积。对各份，删去 $p_i\mid k_i$ 至多动 $O(L)$ 项。按 002 的小导子、大筛分段，第二行有 $P\Delta_0/N\le A^{-.0015+o(1)}$，第一行 $P=1$ 只需 003 用于 $\log N\gg L/\log^2(2L)$ 的 Siegel–Walfisz。大 $\delta$ 和相等的短素数在真项与相应周期上按 002 第 3 节计数，每个 $|A-pm|>0$ 只多固定阶除数重数。对大公因子的计数，先以两份除数包络的平方和控制乘积，再分别从第一或第二个差选标签，见 [292 第 2.1 节](292-inner-divisor.md)。损失为固定对数幂，节省为 $1/\Delta_0+P/N$。选择 $C_2$ 后再选小导子的精度。

余下 $\delta\le\Delta_0$。这是需要粗糙性的地方。$P^-(b_i)>z_0>\Delta_0$，所以 $\delta$ 的每个素因子连同所需的全部重数都来自两边的 $j_{0,i}$。于是 $\delta\mid j_{0,i}$，第二行 $\delta=1$。记
$$
 j_i=j_{0,i}/\delta,\quad
 R'=p_2 j_1,\quad S'=p_1 j_2,\quad
 f=(p_1-p_2)/(l\delta)\ne0 .
$$
已知 $p_1\ne p_2$，两份自身的单位条件及 $(k_1/\delta,k_2/\delta)=1$ 恰好合成
$$
                 (R'b_1,S'b_2)=1,\qquad (p_1p_2,l\delta)=1 .
$$
例如 $p_2\mid b_1$ 本身允许，故合并时不能擅自禁止。先在 $m$ 上 Poisson 得 002 式 (6)。此后保留上式的全部条件，对 $R',S'$ 染色，先在 $b_1,b_2$ 上 Cauchy，再用非负大权放宽。这时外权只用平方和 $\ll B^2 L^{O(1)}$，已无需对 $b_i$ 施加素性。特别是两份内列在第二次平方后仍有 002 式 (7) 的 $(r k,s t)=1$，实际 $b_i$ 的各素因子没有进入谱层。

余下各步中的长度和权与 002 完全一样。第一行有 $T_0\le A^{.1265+o(1)}$，第二行至 $.127$ 用 002 式 (13)，再至 $.1336$ 用 008 的平均。第一行极短素数的零差值不用 $A^\epsilon/N$，用 003 第 3 节在 $\tau(e)\le L^{O(1)}$ 下的 $L^{O(1)}N^{-3/4}$。第二行的谱矩用 008 式 (2)，其中层只由四枚短素数确定，$b$ 在上一步已放宽。$b,e$ 的原权从未放在需要跨层共用的光滑列上。由此得到 (7)，不合回完整 $e$ 窗，也无须给 $\beta_*$ 单独证明主项消去。

## 4. 最大左槽的修正只需同一组三枚

记 $R_1=\lfloor A^{.1336}\rfloor$，$R_t(d)=\mathbf1_{P^-(d)>t}$。其余三个左槽的指数小于 $2(.1336)$，所以素数指标恰为 $R_{R_1}$。在最大的 $W$ 槽上用 [386 式 (4)](386-expanding-the-largest-of-four-primes.md)
$$
     \mathbf1_{\mathbb P}(W)=R_{R_1}(W)
          -\sum_{\substack{W=P_1 P_2\\R_1<P_1\le P_2\\
                                P_1,P_2\ {\rm prime}}}1 .
$$
此时 $R\Delta$ 与 $\beta_*$ 仍在右边。对双素数项，先按 386 处理重数、穿过 $P_1P_2$ 端点的格及分部求和。仍用 $x,y,z$ 表示三个未动槽的指数，$r\le s$ 是 $P_1,P_2$ 的指数。取 $v_0=x+y+r$，以 $y$ 作标记，将另两槽 $z,s$ 放在外面。直接有
$$
   .59358\le v_0\le(1+y)/2,\quad
   2v_0\le1+y,\quad .22999\le y\le.23001 .
$$
第一式的上界来自 $2r\le1-x-y-z$ 及 $x\le z$。于是
$$
  y+.0005<2(v_0+q-1),\quad
  5v_0+167y/32-q<3.714,\quad
  3v_0+(167/32+22/17)y-3q<1.657 .
$$
这些数值都允许 $o(1)$。由 [384 第 2 节式 (4)](384-the-middle-of-five-primes.md) 和 [383 式 (2)](383-the-repeated-prime-and-short-dual-blocks.md)，即使 $r<.13938$ 也可直接用 [381 式 (4)](381-auxiliary-primes-inside-the-signed-transform.md)。所标记的是 $y$，其余两枚只需是超过 $R_1$ 的素数，且 $v_0-q<.053$。这里使用 384 给出的单组三枚判据，未调用其第 1 节对五枚都设下限的覆盖结论。整个 $be$ 作为单列，合并 $\alpha_b\beta_e$ 至多付除数幂，故此处也没有要求 $b$ 为素数。

四个 $R_{R_1}$ 现在逐个换成 $R$。每次作差时，先按 003 将左侧含 $p^2,\ p>z_0$ 的行删去，再在该槽中等分标记一枚 $z_0<p\le R_1$ 的素数。选出 $p$ 后分母为 1 加上该槽剩余因子中这种素数的个数，属于 $m$ 权。按 003 的分格还原独立区间，用 (7)，重复项的延拓仍由平方因子计数支付。$(n,A)>1$ 的影响限于 $p\mid A,\ p>z_0$，所涉及的母整数至多 $O(AL/z_0)$。均用真行和中心上的除数矩。由此得到 (2)。

## 5. 有限容斥、单位中心与整数列

在 (2) 中先精确地写
$$
  R(b)\Delta(b)=
    \sum_{\substack{D V=b\\ F_-<D\le F_+}}\mu(D)R(D)R(V).
$$
给五个整数 $X_1,X_2,X_3,W,V$ 中的每一个使用 003 式 (3) 的有限容斥。记其系数为
$$
       c_d=\mu(d)\mathbf1_{P^+(d)\le z_0,\ \omega(d)<K},
       \qquad K=\lceil C_3\log(2L)\rceil,\qquad c_1=1 .
$$
取 $C_3$ 充分大，每个 $d\le z_0^K=A^{o(1)}$。仅 $V$ 在右边，截断时它的重数已包含 $\tau(b)$。真项按 $\tau(A-n)$ 和 003 第 4 节的高阶矩计，中心可先逐 $b$ 用 $1/\varphi(b)$ 计，见 [290 第 2 节](290-centered-prime-windows.md)。每个截断误差均有任意对数精度。令 $V=\sigma k$，则 (3) 中的算术权为
$$
       -\mu(D)R(D)c_\sigma(\mu*\mu)(j)
                     \prod_{\nu=1}^4 c_{\delta_\nu},
       \qquad F_-<D\le F_+,\quad 1\le j\le Z .                     \tag{8}
$$
正整数 $k,i$ 分别满足 $D\sigma k$ 与 $ji$ 的原区间，并且 $(D\sigma j k i,A)=1$。左四列只受 $\delta_\nu$ 乘回以后的区间限制。这里没有要求 $k$ 与 $D$ 互素，$i$ 与 $j$ 也可有公因子。$\mathcal A$ 是 (8) 乘以余下的区间权、$\log b$ 和分项后的对数权，$\Psi$ 收取 $W'$ 的权。先把 $\log v$ 拆为三项，含 $W$ 时在对应项中把 $\log(\delta_4 W')$ 并入 $\Psi$。

对 $W$ 的原区间作相对宽度 $L^{-C_4}$ 的光滑逼近，可以在容斥前做。边界在真行和中心上都由含窄带因子的母整数计数及除数矩支付。可先略微收缩区间，使支撑仍在原格内。其余自由变量也允许作同样的光滑化。给定 $M,C$，若 $(M,C)>1$ 则真项和中心均为零。否则 $W'\equiv A\overline M\bmod C$，其 Poisson 零频为 $T\widehat\Psi(0)/C$。而
$$
   \frac1{\varphi(C)}\sum_{(W',C)=1}\Psi(W'/T)
      =\frac{T\widehat\Psi(0)}{C}
                  +O\!\left(\frac{L^{O(1)}\tau(C)}{\varphi(C)}\right)
$$
由逐除数求和直接得到。合计误差时左边除 $W'$ 外只有 $A^{1-w+o(1)}$ 个标签，含 $\delta_4$ 的小幂选择，右边调和矩只损对数幂。非零频率按快速衰减截到 $H$，取 $C_1$ 充分大，任意对数精度的尾项须留意频率数本身有幂尺度。可明确采用 [002 第 3 节](moments/002-reducing-the-left-cofactor-to-one-prime.md) 所用二阶 Gevrey 帽，即以归一化紧支二阶 Gevrey 核和略短的区间指示卷积。其 Fourier 衰减为 $O(L^{O(1)}\exp(-c\sqrt{|\xi|/L^{C_4}}))$，乘紧区间内的对数仍有此界（允许更改常数）。可取核为 $\exp(-1/(1-u^2))\mathbf1_{|u|<1}$ 的常数倍。在 $|u|<1$ 取半径 $(1-|u|)/8$ 的圆，利用 $2/(1-z^2)=1/(1-z)+1/(1+z)$，圆上指数的实部 $\le-c/(1-|u|)$。Cauchy 导数界和 $\sup_{t>0} t^d e^{-ct}\le c^{-d}d!$ 给第 $d$ 阶导数 $\ll C^d(d!)^2$，端点各阶导数趋于零。伸缩卷积后再用 Leibniz 法则乘对数，导数的 $L^1$ 界为 $L^{O(1)}(C L^{C_4})^d(d!)^2$。分部积分取 $d=\lfloor c'\sqrt{|\xi|/L^{C_4}}\rfloor$、$c'$ 足够小即得所述衰减。取 $C_1>C_4+4$ 即可在固定幂个标签上合计。由此得到 (3) 与 (4)，在 (2) 中连同符号保留全部短权。

作为尺度核对，若对 (3) 只按 [385 式 (1)](385-a-free-left-slot-and-two-squarefree-factors.md) 估计，令 $h_0=q-w$，则 $h_0\ge.25245$ 而对角必须 $\beta>h_0$。即使允许任意实数 $\beta$，也有 $3\beta+h_0>1.0098$。这个障碍与 $\beta$ 是否能由具体因子组合无关。另一方面，若只按 [326 式 (4)](326-the-complementary-right-factor.md) 在原格取 $P_xW$、$l=b$，则 $3(x+w-\pi)+2q-x-1\ge.0148$。两条估计均不能给出本篇 (3)。

## 6. 复验及复核状态

运行 `python -B -X utf8 collab/codex/check_402.py`。[程序](check_402.py) 检查了 18,007 组形式素因子尺度及开闭端点，对 3,247 组检查上截断为零，对另 14,759 组合数检查可分出的除数。以全为合数的 $b_1,b_2$ 另做 9,420 组单位条件比较和 2,500 组 CRT 相位比较，其中 1,704 组有交叉公因子，396 组有 $\delta>1$。对自由整数列的单位中心核对了 1,638 组完整周期。

锁定 Lean 4.36.0 和 Mathlib，六个模块的 50 条局部定理通过，新增 [BalancedIntegers.lean](BalancedIntegers.lean) 六条，包含 `balanced_correction_choice` 对 384 的直接调用和 `balanced_cut_difference` 的有限和恒等式。无警告，公理只含 `propext`、`Quot.sound`、`Classical.choice`。[400 的清单](400-analytic-inputs-for-the-four-prime-remainder.md) 将 399 以后的输入另列在附录。401 的三类右除数估计、本篇 (5)–(7) 及五素数修正在新权上的应用都尚待独立复核。有限复算和局部定理均不证明 (3)。
