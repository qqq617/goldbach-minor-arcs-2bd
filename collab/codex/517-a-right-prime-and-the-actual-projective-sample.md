# 右内列为素数时把实际样本放到射影四次矩中

## 1. 新的判据

用 [476 第 1 节](476-a-short-right-factor-beyond-the-old-diagonal.md) 的 $A,L,U,m,l,N,M,P$ 和联合外权 $\lambda_{m,l}$。特别地，$U$ 由一至三枚独立区间内的真素数组成，各枚指数至少 $.1336$，均不整除逐个取定的充分大偶数 $A$。只输入原标签及可用分部求和去掉的对数权。右内列 $t\asymp S$ 现在取不整除 $A$ 的**素数**，权 $\beta_t$ 可任取固定次对数幂包络。$l$ 与 $A$ 互素，允许 $t\mid l$。记
$$
   MN\asymp_{\log} A,\quad F=N/P,\quad H=L^{C_1}P S^2/M,\quad
   (\nu,\sigma,q)=\log_A(N,S,PS),\quad
    f=\nu+\sigma-q,\quad h=\nu+\sigma+q-1 .
$$
只计幂指数时 $H=A^{h+o(1)}$。取
$$
 \boxed{\begin{gathered}
    .529\le q\le.5625,\qquad 0<f<.1336,\quad
    \nu+\sigma<2/3,\quad \nu<2\sigma,\qquad
                      2h<\min(\nu,\sigma).
 \end{gathered}}                                                     \tag{1}
$$
严格条件均有固定余量。则在 [417 第 2–4 节](417-a-marked-prime-in-any-short-product.md) 的第一次方差输入以及 [515](515-a-fourth-moment-for-projective-prime-sums.md)–[516](516-simultaneous-multiples-in-the-fourth-moment.md) 的书面估计下，对每个固定 $J>0$ 有
$$
 \boxed{\displaystyle
 \sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t
     \left(\mathbf1_{lt\mid A-mU}-
              \frac{\mathbf1_{(mU,lt)=1}}{\varphi(lt)}\right)
                       \ll_J A L^{-J}.}                             \tag{2}
$$
此处不使用 476 的第二次平方估计。右内素数可以和左短积长度很接近。下文 $\lesssim$ 允许损任意小幂。

## 2. 保留外位置

对 $l,m$ 作第一次 Cauchy，目标方差是 $MN^2/P$ 乘任意负对数幂。简记可沿用的输入和尺度。

* 按 417 第 2 节先截除高重数外权，再在单位解标签上作非负放大。$\delta=(t_1,t_2)$ 小时，完整周期由 $l\delta\mid U_1-U_2$ 的单位类方差给出。这里 $P L^{C_2}/N=A^{-f+o(1)}$，每个非平凡短积因子至少 $A^{.1336+o(1)}$，原来的诱导误差、乘性大筛及一枚素数的 Siegel–Walfisz 均适用。恢复 $(U_i,t_i)=1$ 的费用沿用 417。$\delta$ 大时实际就是 $t_1=t_2$，按 417 第 3 节的除数矩有 $1/F+1/\delta$ 型节省。删相同 $U$ 也用 $1/F$。各对数精度在外权截断之后选定。
* 两份混合项的补全费用相对 $\lesssim S\sqrt{NS}/M$，指数 $1.5(\nu+\sigma)-1<0$，$P<N$。双中心及端点取整按同节。此时只剩 $\delta=1$、两枚不同的右素数。对 $U_1>U_2$ 写
$$
    t_1=s,\quad t_2=r,\quad U_1=u,\quad U_2=d,\qquad
                 u-d=l g,\quad 1\le g\ll F .
$$
另一方向交换副本。$u,d$ 的共同素因子若存在则与 $l$ 互素，须整除 $g$，与 $f<.1336$ 矛盾。因而 $(u,d)=1$，两份自身单位条件与 $(r,s)=1$ 给 $(ur,ds)=1$。由 $u-d=lg$ 和 $(u,d)=1$ 可恢复 $(ud,l)=1$。其中 $s$ 不受额外的 $s\nmid l$ 限制。
* 在 $m$ 上作 Poisson。若 $i$ 为 $ds$ 模 $ur$ 的逆，解可取 $m_0=A(1+l g s i)/u$，因为 $1+(u-d)s i\equiv0\bmod u$ 且 $m_0d-A=A l g(dsi-1)/u$。对频率 $k\ne0$，相位恰为
$$
       \mathrm e\!\left(\frac{A k}{u l s r}\right)
                    \mathrm e_{ur}(A g k\overline{ds}).              \tag{3}
$$
取 $|k|\ll H$，尾按 417 任意精度删去。按 [476 第 2 节](476-a-short-right-factor-beyond-the-old-diagonal.md) 在 $s/S,k/H$ 分离实相位和帽，导数只损固定对数幂，因为 $AH/(NPS^2)\asymp_{\log}1$。这是在 $k$ 的整条实轴上进行，$k=0$ 从原和中已移走。非零频率内的各模式在 $s$ 上可含 $\beta_s$，在 $k$ 上有光滑帽。分离后位置相关的有界标量放在外权。

固定一个模式，令 $C=NS$。所需非零频差除去 $\lesssim M/(PS^2)$ 的因子后，模长至多
$$
      \mathcal R=\sum_{u,d,r,g}^{\dagger}
       \left|\sum_{\substack{s\asymp S\\s\nmid ur}}
                  \sum_{k\ne0}\psi_s(k/H)
                       \mathrm e_{ur}(A g k\overline{ds})\right|.    \tag{4}
$$
$\dagger$ 保留上述非零差和原外位置，含 $u,d$ 的槽标签。$l=(u-d)/g$ 唯一，任一 $u,d$ 的标签重数有界。各 $\psi_s$ 满足 516 的共同条件，模式损失可先外提。目标为 $\mathcal R\lesssim N^2 S^2 A^{-\epsilon_1}$，某个 $\epsilon_1>0$ 即够。

## 3. 每个点至多有除数级多个原像

给每个外位置取
$$
            c=u r,\qquad x\equiv A g\bar d\bmod c,\quad 0\le x<c.
$$
还没有放宽原来的 $u,d$，故 $(A,c)=1,\ (c,d)=1$。因为 $f=h-(2q-1)<h<\sigma$，有 $g\ll F<S$，$x\ne0$。关键是此时**不固定 $g$ 后再对 $g$ 的总数付费**。

固定 $c,x$。$r$ 是 $c$ 的除数，给定 $r$ 即定 $u$。任何两组原像给
$$
       c\mid g_1 d_2-g_2 d_1 .
$$
左边用到了 $(c,A)=1$，而右边整数绝对值 $\ll F N<c$，故 $g_1/d_1=g_2/d_2$。又 $(g_i,d_i)=1$，因为 $g_i\mid u_i-d_i$ 且 $(u_i,d_i)=1$。所以 $g_i,d_i$ 唯一。特别地，分子分母没有额外的缩放重数。另一面，整个 $\dagger$ 至多 $\lesssim N^2 S$ 个位置，因为固定 $u,d$ 后 $g$ 整除非零整数 $u-d$。

## 4. 第四矩的费用

由 $2h<\nu,\ \nu<2\sigma$ 有 $SH<C<S^3$ 的固定余量。在 [516 式 (1)](516-simultaneous-multiples-in-the-fourth-moment.md) 取满表参数（该文的 $M$）为 $S$，将 $c\asymp C$ 拆成固定多个倍区间。取四次 Hölder 并用第 3 节的原像数，(4) 满足
$$
        \mathcal R^4\lesssim (N^2 S)^3\, C^2 (S H)^2(1+S^2/C).
$$
即
$$
      \boxed{\displaystyle
       \left(\frac{\mathcal R}{N^2 S^2}\right)^4
             \lesssim \frac{H^2}S+\frac{H^2}N .}                    \tag{5}
$$
两项指数分别为 $2\nu+\sigma+2q-2$ 及 $\nu+2\sigma+2q-2$，由 (1) 均有固定幂节省。故 (2) 成立。若原位置在改变 $U_i$ 的单位条件以前已放大到任意整数，或者把 $u=d$ 放进 $\dagger$，第 3 节的原像证明不能照用。

## 5. 第二盒的三项

用 [446 式 (2)](446-six-remaining-right-factorizations-in-two-boxes.md) 的第二盒。三个字串 $45,135,1115$ 中都恰有一枚编号 5 的素数，写为 $t$。令 $U=Z$，$m=XYT$，$l=e b/t$。在原区间内 $t$ 大于其余各枚右素数，且 $U$ 是一枚真素数。保留整数比较、$\mu(e)$、左端点，先按 446 第 3 节和 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 的方法作乘积比较的有限分离及分部求和。$b$ 的乘积窗和 $\log b$ 可在 $t$ 与其余槽之间分开，各模式中其余右素数及 $e$ 只给 $l$ 除数幂包络。$\log v$ 按原指定槽拆开。真项和中心使用相同的分离，不增加主项。

取 $\sigma=\log_A t$ 的格代表。对
$$
 .28965\le \sigma\le.29390,\quad
 .28695\le\nu\le.28705,\quad .5624\le q\le.5625
$$
有 $.014<f<.019,\ \nu+\sigma<.581,\ \nu<2\sigma$，且
$$
        2h-\sigma\le-.007,\qquad 2h-\nu\le-.00015 .
$$
故这整个范围的三项均可在 (2) 中去掉。精确地，$\mathcal T_{\boldsymbol i}^{>}$ 表示只留编号 5 指数代表 $>.29390$ 的格，格内不改变任何端点。沿用 446 的上游书面输入，
$$
 \boxed{\displaystyle
   {\rm II}:\qquad
    \mathcal T=-\mathcal T_{45}^{>}+\mathcal T_{135}^{>}
                              -\mathcal T_{1115}^{>}+O_J(A L^{-J}).} \tag{6}
$$
第二盒中心若 $q=.5625,\ \nu=.287$，(5) 的第二项在 $\sigma=.294$ 达到等号。$t$ 在原分解中可到 $.29580$，(6) 尚未覆盖这一段。第一盒编号 6 的下界已经是 $.29965$，本节的选择也没有处理它。

## 6. 复验

[程序](check_517.py) 核 10,216 个差商位置和像、216,010 组 (3) 及双同余、12,852 组尺度和第二盒 16 个端点。[RightPrimeAsAProjectiveSample.lean](RightPrimeAsAProjectiveSample.lean) 的 8 条局部定理含固定分数的唯一性、原像、(5) 和第二盒余量。运行 `python -B -X utf8 collab/codex/check_517.py`。第四矩、第一次方差、(2) 及 (6) 尚未形式化。
