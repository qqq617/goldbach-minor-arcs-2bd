# 先在整个右模数上投影，再同时放大

## 1. 一般内列与所需平方和

取 [417 式 (1)](417-a-marked-prime-in-any-short-product.md)。本篇用 $B$ 表示外模数 $l$ 的尺度，$R$ 表示右内列 $t$ 的尺度。$U=d_0 s$ 是两枚或三枚左真素数的积，$\alpha_U$ 是独立区间内的标签数，$s$ 是任一指定的标记素数，$d_0$ 由其余槽给出。所有左素数至少为 $A^{\lambda+o(1)}$ 且不整除 $A$，$\lambda>0$ 固定。$l,t$ 为正整数，$(lt,A)=1$，$t$ 的尺度严格小于 $A^\lambda$，$t$ 可取 1，不要求 $(l,t)=1$，不要求 $t$ 平方自由。逐个取充分大的偶数 $A$，记
$$
 \begin{gathered}
      l\asymp B,\quad m\asymp M,\quad U\asymp N,\quad
      s\asymp S,\qquad MN\asymp_{\log} A,\qquad L=\log(2A),\\
      F=N/B,\qquad H=B R^2/M,\qquad C=N R,\qquad
      \mathcal D_0=M N^2/B=C^2/H,\\
      (\nu,\sigma,\rho,q,f,h)=\log_A(N,S,R,B R,F,H),\qquad
                  f=\nu+\rho-q,\quad h=2q+f-1+o(1).
 \end{gathered}
$$
各指数按代表点取至一致 $o(1)$。$\lesssim$ 容许任意预定的小幂。取放大尺度 $P=A^\alpha$，假设各严格不等式有固定余量，
$$
 \boxed{\quad .529\le q\le.5625,\quad 0<2\alpha<f<\lambda,\quad
       3\alpha<\lambda,\quad
        \rho<\lambda,\quad q+f+\alpha<2/3 .\quad}                   \tag{1}
$$
$Z=A^{\alpha+\varepsilon_0}$，$\varepsilon_0>0$ 取充分小，后文可进一步减小。设
$$
  B_1=P B,\quad M_1=P M,\qquad F_1=F/P,\qquad
       \mathcal A=\{a\text{ 素数}: P<a\le2P,\ a\nmid A\}.
$$

目标是对任意固定 $J>0$ 证明
$$
 \sum_{l,m,U,t}\lambda_{l,m}\alpha_U\beta_t
    \left(\mathbf1_{lt\mid A-mU}
      -\frac{\mathbf1_{(lt,mU)=1}}{\varphi(lt)}\right)
                                 \ll_J A L^{-J}.                     \tag{2}
$$
$\lambda_{l,m},\beta_t$ 有固定次的除数幂、对数幂包络。下文先给一个充分条件。对整数 $1\le\delta\le Z$，$1\ll G\ll F_1/\delta$，写
$$
  C'=C/\delta,\quad D'=C'/S,\quad H'=H/\delta,\qquad
       b_n=\!\!\sum_{\substack{a\in\mathcal A,\ j\ne0\\a j=n}}
                             \zeta_a\psi_0(j/H').
$$
$|\zeta_a|,|\lambda_s'|\le1$，$s$ 取上述标记素数的区间。帽和大权按 [434 式 (3)–(4)](434-dilating-the-target-and-the-outer-variable-together.md)，尤其 $\psi_0$ 是全实轴上的光滑帽。只需对某个固定 $\epsilon>0$ 证明
$$
 \boxed{\begin{aligned}
 \mathcal W_{\delta,G}={}&
  \sum_{g\asymp G}\sum_{(c,d)=1} w_1(c/C')w_2(d/D')
    \sum_{i\bmod\delta g}
     \left|\sum_{\substack{s\equiv i\bmod\delta g\\s\nmid c}}
         \lambda_s'\sum_{n\ne0} b_n
                        \mathrm e_c(A g n\overline{ds})\right|^2\\
   &\hspace{12mm}\ll A^{-\epsilon}\mathcal D_{\delta,G},\qquad
                   \mathcal D_{\delta,G}=C'D'S^2/G .
 \end{aligned}}                                                       \tag{3}
$$
这是 [434](434-dilating-the-target-and-the-outer-variable-together.md) 的推广。新问题是两个右标签的公因子 $\delta$ 可以随位置改变，完整周期中不能把非主短导子的误差重复支付 $P$ 次。

## 2. 改用模 $kt$ 的投影

沿用 434 式 (6) 的 $A_j(x),T_j(\chi),T(\chi),\Gamma_j(x)$，导子截止取 $Z$。置
$$
        B_j(x)=A_j(x)-\Gamma_j(x)
                \qquad(x\in(\mathbb Z/j\mathbb Z)^*).
$$
对于 $q_0\le Z$ 的本原特征，$T(\chi)$ 是各素数槽的和之积。两槽用乘性大筛及 Cauchy，第三槽可按绝对值，因 $Z^2<A^\lambda$，仍有
$$
 \sum_{q_0\le Z}\sum_{\chi\bmod q_0}^*|T(\chi)|\ll N L^{O(1)},\qquad
 \sum_{1<q_0\le Z}\frac{\tau(q_0)^{C_0}}{q_0}
      \sum_{\chi\bmod q_0}^*|T(\chi)|\ll_{C_0,J} N L^{-J}.
$$
小导子用 Siegel–Walfisz，同 434 第 2 节。$|T_j-T|\lesssim N A^{-\lambda}$ 一致成立。故对各相关模数
$$
        |\Gamma_j(x)|\ll (N/j)L^{O(1)},\qquad
      |\Gamma_j(x)-\Gamma_j^\circ(x)|\lesssim (N/j)Z^2 A^{-\lambda}, \tag{4}
$$
圆圈指用 $T$ 代替 $T_j$。原始和中 $m$ 与 $lt$ 不互素时差为零，否则将真项减中心对 $U$ 的和换成 $B_{lt}(A\bar m)$。模 1 项正好是原中心。非主项的总改动为任意对数精度，按 $lt$ 合并除数标签后对 $q_0\mid lt$ 用上面第二界即可。

对任意除数 $j'\mid j$，若所有标签 $U$ 皆与 $j/j'$ 互素，则
$$
             \sum_{x\mapsto x_0}B_j(x)=B_{j'}(x_0)                 \tag{5}
$$
在全部单位提升上成立。因为本原特征在核上平凡恰当其导子整除 $j'$，此时标签集合相同。这里不要求 $(j',j/j')=1$。

对 $a\in\mathcal A$ 取 $k=a l,\ m'=a m$，只取 $a\nmid t$。把 $\beta_t$ 换成 $\beta_t^*=\beta_t\#\mathcal A/\#\{a\in\mathcal A:a\nmid t\}$ 后再对 $a$ 平均，逐个 $t$ 恰好恢复原权。该比值一致有界，且与具体 $a$ 无关。对任一 $k,m'$ 取
$$
 \mathscr I_{a,k,m'}=\{i\bmod k:(i,k)=1,\ m'i\equiv aA\bmod k\},
 \quad
 \mathscr X_t(i)=\{x\bmod kt:(x,kt)=1,\
                x\equiv i\bmod k,\ m'x\equiv aA\bmod kt\}.
$$
在原位置，由 (5)，按 $i$ 再按 $x\in\mathscr X_t(i)$ 合计 $B_{kt}(x)$ 恰为原来的 $B_{lt}(A\bar m)$ 或零。$i$ 至多有 $a$ 个。故如 434 第 3 节，先对提升 Cauchy，再对 $a$ 平均，付 $O(P/\#\mathcal A)$，对 $l,m$ 的外权付平方和 $\ll M B L^{O(1)}$。以非负性扩大到所有 $k,m'$，则 (2) 只需对任意固定 $J$ 有
$$
 \mathcal V=\sum_{a,k,m'}w_0(k/B_1)\psi(m'/M_1)
  \sum_{i\in\mathscr I_{a,k,m'}}
   \left|\sum_{a\nmid t}\beta_t^*\sum_{x\in\mathscr X_t(i)}
                                  B_{kt}(x)\right|^2
                 \ll_J \mathcal D_0 L^{-J}.                         \tag{6}
$$
$\psi$ 取非负二阶 Gevrey 大权，$w_0$ 为另一固定光滑大权。此时 $k$ 不要求含 $a$。

## 3. 完整周期只看模 $k\delta$

固定 $a,k,t_1,t_2$，写
$$
      \delta=(t_1,t_2),\quad t_1=\delta u,\quad t_2=\delta v,\qquad
                   \mathcal L=k[t_1,t_2]=k\delta u v .
$$
两份 $x_j\in\mathscr X_{t_j}(i)$ 若存在，则 $(m',t_1 t_2)=1$，而 $x_1-x_2$ 是 $k$ 的倍数，$m'(x_1-x_2)$ 又被 $k\delta$ 整除。故两份恰拼成一个单位 $z\bmod\mathcal L$，满足 $m'z\equiv aA\bmod\mathcal L$，反向亦然。对每个 $z$ 只有一个 $m'$ 类。于是整个乘积的完整周期均值为
$$
      \frac1{\mathcal L}\sum_{x\bmod k\delta}^* |B_{k\delta}(x)|^2 . \tag{7}
$$
因为给定 $x$ 后到 $kt_1,kt_2$ 的提升可以独立选择，且 $(U,t_1t_2)=1$，由 (5) 即得。此处包括 $t_1=t_2$ 和 $(k,aA)>1$。

令 $\delta\asymp D$。固定 $\delta,k$，所有相应标签总共的 $1/\mathcal L$ 权至多 $\lesssim1/(k\delta)$。令 $j=k\delta$，$j\asymp B_1 D$，每个 $j$ 有除数级表示。**先合并 $k,\delta$ 再用大筛**。由 [434 式 (11)](434-dilating-the-target-and-the-outer-variable-together.md) 的同一证明
$$
 \sum_{j\asymp B_1D}\sum_x^* |B_j(x)|^2
    \lesssim N^2/Z+N B_1D+(N^2+N B_1D)A^{-2\lambda}.               \tag{8}
$$
确实在容斥中非平凡 $d\mid U$ 有 $d\gg A^{\lambda+o(1)}$，每个 $U$ 至多六种表示，非平凡项合计为 $\lesssim(N^2+N B_1D)\sum_{d\gg A^{\lambda+o(1)}} d^{-3}$。这里也允许 $B_1D>N$。将 (7) 乘回 $M_1\int\psi$ 及 $a$ 的选择数并除以 $\mathcal D_0$，每个 $D$ 至多
$$
             \lesssim P/(D Z)+P^2/F+P A^{-2\lambda}.
$$
(1) 给出所需的幂节省。没有付 $\delta$ 的可能值总数。

## 4. 两种中心与真行的乘积

以下对展开 (6) 的四项分别减去完整周期。对双中心，按 (7) 前的 $z$ 表示，展开两份 $\Gamma$。每对诱导特征的乘积在模 $\mathcal L$ 的单位群上由某个导子 $\le Z^2$ 的特征诱导。因 $(aA,t_1 t_2)=1$，有 $(aA,\mathcal L)=(aA,k)=h_k$。按 [434 第 5 节](434-dilating-the-target-and-the-outer-variable-together.md)，实际 $m'$ 和减去完整周期的误差至多 $\lesssim h_k Z^2$ 乘绝对系数和。该处提升和的倍率为 $\varphi(\mathcal L)/\varphi(\mathcal L/h_k)\le h_k$，且 $\sum_{k\asymp B_1}h_k\lesssim B_1$。第 2 节的系数界给总费用
$$
         \lesssim P B_1 R^2 Z^2(N/(B_1 R))^2
                       =\mathcal D_0\, Z^2/M .
$$

混合项固定第一份为真。在 $z$ 的描述中，真行等价于
$$
       k t_1\mid a A-m'U,\qquad (m',t_2)=1,\qquad (k,U)=1.
$$
的确 $z$ 在模 $k t_1$ 上只能是 $U$，再向 $\mathcal L$ 提升时，步长 $k t_1$ 后剩余模数为 $v$，$m'$ 与 $v$ 互素，解唯一。它自动为单位，因为 $v\mid t_2$ 且 $(aA,t_2)=1$。

先用 (4) 将第二份 $\Gamma$ 换成 $\Gamma^\circ$。对实际位置固定 $a,m',U$，$aA-m'U$ 非零，$k,t_1$ 只能取它的除数。对 $t_2$ 合计，改动至多
$$
       \lesssim P M_1 N\,(N/B_1) Z^2 A^{-\lambda}
                      =\mathcal D_0\, P Z^2 A^{-\lambda}.
$$
完整均值也有这一界，因模 $k t_1$ 上真行只占一类。这里在混合项的 **实际和** 上先作绝对值估计，不付 Poisson 频率长度。

展开 $\Gamma^\circ$，取一个导子 $q_*\le Z,\ q_*\mid k t_2$ 的特征 $\chi$（可含共轭），分解
$$
 q_*=q_0 q_1,\qquad (q_0,t_2)=1,\qquad
       p\mid q_1\Longrightarrow p\mid t_2,\qquad \chi=\chi_0\chi_1 .
$$
$q_0\mid k$，故 $\chi_0(z)=\chi_0(U)$，而 $\chi_1(z)=\chi_1(a A)\overline{\chi_1(m')}$。对 $(m',t_2)=1$ 容斥，令 $m'=t' m''$，$t'\mid t_2$，只取 $(t',k t_1 q_1)=1$（与 $q_1$ 有公因子时特征已为零）。约去单位因子后将 $\overline{\chi_1(m'')}$ 展成 $\mathrm e_{q_1}(r m'')$，归一 Fourier 系数的绝对和至多 $\sqrt{q_1}$。

对 $m''\equiv a A\overline{U t'}\bmod k t_1$ 作 Poisson。对每个 $r\bmod q_1$，除系数外得到
$$
 \frac{M_1}{t'k t_1}
   \sum_{j\in\mathbb Z}
     \widehat\psi\!\left(\frac{j' M_1}{q_1 t' k t_1}\right)
       \mathrm e_{k t_1}(j a A\overline{U t'}),\qquad
                    j'=q_1 j-k t_1 r .                             \tag{9}
$$
$j'=0$ 恰是完整均值项。可先在含 $q_1$ 的公周期上算，再作容斥和 Fourier 求和；原列以 $\mathcal L$ 为周期，取倍周期不改变均值。由 Gevrey 尾，可以截在
$0<|j'|\ll_{\log} q_1 t' B_1 R/M_1$。实分式的互反给
$$
  \mathrm e\!\left(\frac{a A j'}{q_1 U t' k t_1}
                       +\frac{a A r}{q_1 U t'}\right)
      \mathrm e_{U t'}\!\left(-a A j'\overline{q_1 k t_1}
                                  -a A r\overline{q_1}\right) .      \tag{10}
$$
$(q_1,U t')=1$，在截断内实因子关于 $k/B_1$ 的总变差至多固定对数幂。$r$ 项与 $k$ 无关。

固定 $j',r$ 后，$k t_1 r\equiv-j'\bmod q_1$ 与 $q_*\mid k t_2$ 均是对 $k$ 的线性条件。再用
$$
  \frac{k t_2}{\varphi(k t_2)}=\frac{t_2}{\varphi(t_2)}
      \sum_{d\mid k,\ (d,t_2)=1}\frac{\mu^2(d)}{\varphi(d)} .
$$
非空时所得等差列步长与 $U t'$ 互素，因 $q_*\le Z$，$q_0$ 与 $t'$ 互素，$(q_1,U t')=1$，且 $d\mid k,\ (k,U t')=1$。仍保留 $(k,U t')=1$。$B_1<N$ 小固定幂，$(a A t_1,U t')=1$。故如 [417 第 3 节](417-a-marked-prime-in-any-short-product.md)，补全 $k$ 后的 Weil 费用至多
$\lesssim\sqrt{N t'}(j',U t')^{1/2}$。按除数合计 $j'$ 中的公因子平方根，只付截断长度乘小幂。$d$ 权绝对和、$t'$ 的个数只有小幂。由第 2 节 $T(\chi)$ 的绝对和，(9) 的总费用除以 $\mathcal D_0$ 后为
$$
   \lesssim \frac{P N^2 R^2}{\mathcal D_0}
    \max_{q_1,t'}\frac{M_1\sqrt{q_1}}{t' B_1^2 R^2}
             \frac{q_1 t' B_1 R}{M_1}\sqrt{N t'}
      \lesssim Z^{3/2}\frac{R\sqrt{NR}}M .                          \tag{11}
$$
其指数为 $1.5(q+f+\alpha+\varepsilon_0)-1+o(1)$，由 (1) 可取负。另一混合积交换两份即可。

## 5. 真乘积与最后的合计

真项取两个标签 $U_1,U_2$。完整周期和实际命中均要求 $U_1\equiv U_2\bmod k\delta$。相同 $U$ 的全部实际费用 $\lesssim P M_1 N$，由 $k,t_1,t_2\mid a A-m'U$；均值也有此界，由每个 $\delta$ 的 $1/(k\delta)$ 上界。对 $\delta>Z$，固定 $a,m',U_1$ 后 $k,t_1$ 为非零整数 $a A-m'U_1$ 的除数，$\delta\mid t_1$，$U_2$ 有 $O(1+F_1/\delta)$ 种，$t_2$ 再按除数计。完整周期同样先按 $\delta$ 用 $1/(k\delta)$。合计相对费用
$$
       \lesssim P^2/F+P/Z .
$$
这些界只用真项对真项，中心项已经全部换成了完整均值。

以下只取 $\delta\le Z,\ U_1>U_2$，交换两份后另一半相同。写
$$
       U_1=c_0,\quad U_2=d_0 s,\quad c_0-d_0 s=k\delta g,\qquad
                  c=c_0 v,\quad d=d_0 u .
$$
$(U_1,U_2)=1$，因为公因子必须整除 $g\ll F_1/\delta$。$(c,d s)=1$，由 $(u,v)=1$ 及左槽大于右标签。反向 $(c,d s)=1$ 与差式保证所有需要的单位条件，尤其 $(k,U_1U_2)=1$。由 [417 第 4 节](417-a-marked-prime-in-any-short-product.md) 或直接代入，$m'$ 的一个代表为
$$
           a A(1+k\delta g u i_*)/c_0,\qquad
                           i_*=\overline{d s}\bmod c.
$$
对 $m'$ 作 Poisson，除去完整均值，得到
$$
     \frac{M_1}{\mathcal L}\sum_{j\ne0}
        \widehat\psi(j M_1/\mathcal L)
      \mathrm e\left(\frac{a A j}{c_0\mathcal L}\right)
                     \mathrm e_c(A g a j\overline{d s}) .            \tag{12}
$$
$\mathcal L\asymp B_1 R^2/\delta$，故非零频率可截于 $|j|\ll_{\log} H'$。归一化的实相位尺度仍为 $A/(M N)$。按 [434 第 6 节](434-dilating-the-target-and-the-outer-variable-together.md) 在 $a/P,j/H'$ 的矩形分离，$k/B_1$ 关于 $s$ 的变差按单调性处理。整数条件为 $s\equiv c_0\overline{d_0}\bmod\delta g$，因为 $\delta g\ll F_1$。

在删去外标签前，$a\nmid t_1 t_2$ 的限制随位置变化。其排除的素数仅 $O(1)$ 个。对 $\mathcal A$ 的有序下标作二分树，每个位置所需下标是 $O(\log A)$ 个节点的并。对 $s$ 的可变区间同理。节点上先作 Cauchy，再将每个固定层次的节点平方和放大为该层**所有**节点的平方和。可在 $s$ 和 $a$ 的每个节点分别置独立随机正负号，对两族符号的期望恰留下同一节点对的平方。故两组区间合计只需要对共同权的 (3)，至多多付对数幂。这里已将 $\beta_t^*$ 放在外权中；在这一步之后才将 $c,d$ 的分解按除数重数放宽。原 $U_2$ 的多种标签按 $d_0$ 及 $s$ 的独立槽计，不在内权中加入依赖 $d_0$ 的比较。

固定 $\delta,G$，对 $g,c_0,d_0,u,v$ 作 Cauchy，指定余类的平方放宽为全部类，再用上述节点处理和光滑大权。所得 (12) 的总费用至多
$$
   \lesssim\frac{\delta}{H}
            (G C'D'\mathcal W_{\delta,G})^{1/2},\qquad
   \frac{\delta}{H}(G C'D'\mathcal D_{\delta,G})^{1/2}
                  =\frac{\mathcal D_0}{\delta}.                     \tag{13}
$$
故 (3) 的幂节省在对 $\delta$ 及各二进块合计后仍有固定幂节省，得到 (6) 和 (2)。这一步中的 $\delta/H$ 和 $H/\delta$ 不能同时用原尺度替代。

## 6. 局部复验

[TotalProjection.lean](TotalProjection.lean) 处理七个局部命题，涉及公因子相容性、提升乘积、混合相位、完整周期尺度和 (13) 的平方。[check_440.py](check_440.py) 用有理数在 3024 个周期中复核 92128 个拼接位置，含 2016 个非平凡公因子周期、2112 个 $k$ 与 $t_1 t_2$ 有公因子的周期、672 个非单位目标周期。另核 1512 次提升及 72360 个混合相位。不含解析输入及 (3) 的证明。
