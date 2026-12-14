# 短素数估计中的右长列可以取任意整数

## 1. 结论

$A$ 逐个取充分大偶数，$L=\log(2A),\ z_0=\exp(L/\log^2(2L))$。在独立物理区间上取
$$
  p\asymp N,\quad m\asymp M,\quad b\asymp B,\quad e\asymp E,\qquad
     MN\asymp_{\log} A,\qquad (pbe,A)=1,
$$
$p>z_0$ 为素数，$b,e$ 为正整数，$b\le\sqrt A,\ e\le A^{1/16}$。各字母的大小指原区间尺度，可进一步限子区间。以 $x,\pi,\eta,q$ 表示 $p,b,e,be$ 的代表指数，$.529\le q=\pi+\eta\le.5625$。沿用 [480 第 5 节](480-the-entire-remainder-with-free-integer-factors.md) 对尺度及端带的约定。$\alpha_m,\beta_b,\gamma_e$ 分列，各自有固定次除数幂和对数幂包络。

在下文所引的书面输入下，对任意固定 $J>0$ 有
$$
 \boxed{\displaystyle
  \sum_{p,m,b,e}\alpha_m\beta_b\gamma_e
   \left(\mathbf1_{be\mid A-pm}-\frac{\mathbf1_{(pm,be)=1}}{\varphi(be)}\right)
                     \ll_J A L^{-J}}                               \tag{1}
$$
只要满足下列任一行，
$$
 \begin{array}{ll}
   x\le.13938,\\
   .13938\le x\le.14284,\quad
                   q\le.53475\ \text{或}\ 7x+.0001\le2\pi+\eta/2,\\
   .14284\le x\le.14582,\quad 21x+.0001\le1+4\pi+\eta .
 \end{array}                                                        \tag{2}
$$
第二行的 $x$ 范围适用于其中两个分支。$p$ 可有分部求和去掉的对数权。没有 $P^-(b)>z_0$、平方自由或 $(b,e)=1$ 的限制。特别是可以在 [479 式 (2)](479-one-truncation-for-the-prime-and-the-mobius-weight.md) 取 $R(b)\equiv1$ 后对左槽用 (1)。本篇不把 $b,e$ 上的权推广成任意联合权。

## 2. 先分两种位置

按 [402 第 3 节](402-the-balanced-point-as-an-integer-sum.md) 先把 $|\beta_b|,|\gamma_e|,\tau(e)$ 截在 $L^{C_1}$。在真行，$X=|A-pm|>0$ 因 $p\nmid A$，$be\mid X$，多插一份超限量除以截点，用 $pm$ 与 $X$ 的移位除数矩。在中心用 $\varphi(be)\ge\varphi(b)\varphi(e)$ 及调和除数矩。故按目标精度先固定 $C_1$ 即可。对 $p$ 先作分部求和。

写 $e=\ell j$，尺度为 $P,J_0$，安排如下。
$$
 \begin{array}{c|cc|cc}
         &\ell&j&P&J_0\\ \hline
    p\le A^{.064} &1&e&1&E\\
    p>A^{.064}    &e&1&E&1
 \end{array}                                                        \tag{3}
$$
把 $\gamma_e$ 给非常数的那一列。外列为 $m,\ell$。在第 5 节指定的情形还要对每个 $\ell$ 平均辅助素数 $a\in(T,2T]$，$a\nmid A\ell,\ T=L^C$，按 $p$ 模 $a$ 的单位类 $i$ 分开。其余情形约定 $a=1$，只有一个类，$T=1$。采用 [335 式 (3)](335-the-short-prime-through-13392.md) 的第一次 Cauchy，外列平方代价 $\ll MP L^{O(1)}$，对数幂独立于 $C$。事实上若可用集合为 $\mathcal A_\ell$，则 $\sum_a (a-1)/|\mathcal A_\ell|^2\ll\log T$。只需对任意固定 $K$ 证明
$$
  \sum_{\ell,a,i}\ \sum_m\psi(m/M)
     \left|\sum_{\substack{p\equiv i\bmod a\\ b,j}}
       \beta_b\gamma'_j D_{\ell b j}(pm)\right|^2
                   \ll_K (MN^2/P)L^{-K}.                            \tag{4}
$$
$\gamma'_j$ 是 (3) 中分给 $j$ 的权。$\psi$ 为原有光滑大权。取辅助素数时不排除 $a\mid b$。所有进入平方的列均保留原单位条件。自身 $p\mid\ell bj$ 时差为零。

## 3. 确定公因子截点后再定辅助尺度

令 $k_i=b_i j_i,\ \delta=(k_1,k_2),\ d=\ell\delta,\ u_i=k_i/\delta,\ \mathcal L=d u_1u_2$。在 $(p_i,\ell k_i)=1$ 下一个周期的平均为
$$
               \mathcal L^{-1}
       \left(\mathbf1_{p_1\equiv p_2\bmod d}-\frac1{\varphi(d)}\right).
                                                                    \tag{5}
$$
确实两份真同余相容只需 $p_1\equiv p_2\bmod d$，用 $(A,d)=1$。每个混合项的周期平均及双中心平均都是 $1/(\mathcal L\varphi(d))$，因为 $\varphi(\ell k_1)\varphi(\ell k_2)=\varphi(\mathcal L)\varphi(d)$。用单位指示容斥，后面三项以均值代替的相对误差 $\lesssim BE/M$，这里允许任意小幂。由 $x+q\le.70832$ 足够。以下分别处理 (5) 和真乘积减去真周期。

令 $\Delta=L^D$。仿 [292 第 2.1 节](292-inner-divisor.md)，每个 $k_i$ 的表示权只多 $\tau(k_i)L^{O(1)}$，对固定 $\ell,\delta$ 有
$$
       \sum_{(k_1,k_2)=\delta}\frac{\tau(k_1)\tau(k_2)}{\mathcal L}
                   \ll \frac{\tau(\delta)^2 L^{O(1)}}{\ell\delta}.   \tag{6}
$$
**大公因子段不能对所有 $a$ 直接乘 $T$。** 当 $p_1\ne p_2$，两枚同余迫使 $a\mid p_1-p_2$，可选的辅助素数至多 $O(L)$。求和 $i$ 不再有费用。这也适用于 $a\mid\delta$。相等时允许 $O(T)$。于是 $\delta>\Delta$ 的 (5) 及真周期分别用 $O(N^2/d+N)$ 个相容对及 $O(N^2/\varphi(d))$ 的中心，另将相等对单列。由 (6) 和 $\sum_{\delta>\Delta}\tau(\delta)^2/\delta^2\ll L^{O(1)}/\Delta$，总计
$$
        \ll L^{O(1)}\left(\frac{MN^2}{P\Delta}+TMN\right).           \tag{7}
$$

真乘积也有 (7)。固定 $p_1,m$，从 $X_1=|A-p_1m|$ 的除数选择 $\ell,\delta$。第二枚在模 $\ell\delta$ 的一类中，至多 $O(1+N/(P\Delta))$ 种。其余标签由两份差值的除数选出。准确地，对固定 $p_1,p_2,m$，若存在相容的 $\ell,\delta$，标签总权至多 $L^{O(1)}\tau(X_1)^h\tau(X_2)^h$，$h$ 固定。用两个平方和控制乘积。第一项只从 $X_1$ 选所需的 $\ell,\delta$，再计 $p_2$，第二项交换两份。$p_1\ne p_2$ 时仍只付 $O(L)$ 个辅助素数。相等时仅选一个差值，费用 $O(TMN L^{O(1)})$。移位矩合并 $p_i m$ 支付。因此 (7) 内的对数幂与 $C,D$ 均无关，常数可依赖于 $C$。先定 $D$，若用辅助素数，再取 $C>D+1$。有 $T P/N\le A^{-.0015+o(1)}$，或第一行 (3) 中 $T P/N=1/N$。两者都给任意对数精度。

现在 $\delta\le\Delta$ 且 $(a,d)=1$。设 $V_Q$ 为短素数列在模 $Q$ 的单位类中的减均值平方和。$p$ 大于 $d a$，删去 $p\mid k_i$ 在每份至多动 $O(L)$ 个短素数。将 (5) 视为每个 $i$ 中模 $d$ 的减均值内积。对 $i$ 求和，由平方和不等式及在各行分别减去行均值比减去总均值的误差小，费用在 (6) 的权以外至多 $O(V_{da}+L^2)$。这里每份删改的总平方范数至多 $O(L^2)$，无需乘 $a$。给定 $da$ 的表示重数为固定对数幂。用 [moments/002 第 3 节](moments/002-reducing-the-left-cofactor-to-one-prime.md) 的本原大筛与小导子估计，$P\Delta T/N$ 在 (3) 第二行省固定幂，第一行只需求模数至固定对数幂，$\log N\gg L/\log^2(2L)$ 足够。精度在 $D,C$ 后选。至此可在剩余的真乘积减真周期中删去 $p_1=p_2$，按 (7) 第二项即可。

## 4. 约去两份的公因子

如 292 式 (3)，固定 $\delta$ 并取
$$
     g_i=(j_i,\delta),\quad c_i=\delta/g_i,\quad r_i=j_i/g_i,\qquad
     b_i=c_i v_i,\quad u_i=r_i v_i .
$$
因 $(r_i,c_i)=1$，$\delta\mid b_i j_i$ 正好给出 $c_i\mid b_i$。固定 $g_i$ 后，$(r_i,c_i)=1$ 留在 $j_i$ 上，$\beta_{c_i v_i}$ 留在 $v_i$ 上，$v_i$ 的尺度为 $B/c_i$。不要求 $v_i$ 与 $r_i$ 互素。令
$$
          f_0=(p_1-p_2)/d,\quad R=p_2r_1,\quad S'=p_1r_2 .
$$
两份不同的素数有 $(p_1,p_2)=1$。因此自身的单位条件和 $(u_1,u_2)=1$ 恰好合成
$$
                         (R v_1,S'v_2)=1 .                           \tag{8}
$$
例如 $p_2\mid b_1$ 仍然可能。若 $p_i m-A=d u_i z_i$，则
$$
        p_2u_1 z_1-p_1u_2 z_2=A f_0 .
$$
由此在 $m$ 上 Poisson 的非零频率为
$$
     \frac M{\mathcal L}\widehat\psi(hM/\mathcal L)
      \,\mathrm e\left(\frac{Ah}{p_1\mathcal L}\right)
        \mathrm e_{S'v_2}\left(A f_0 h\,\overline{R v_1}\right).     \tag{9}
$$
没有把 $\delta$ 又算进逆元。零频恰为已减去的真周期。

**先看 (3) 第一行。** 这时 $P=1,\ J_0=E$。令 $Z_1=NJ_0\le A^{.1265+o(1)}$。沿 002 第 4–6 节，对两个 $v_i/(B/c_i)$ 作分离，再把 $R,S'$ 分染两色，在 $v_1,v_2$ 上平方。与 402 的区别是 $c_1,c_2$ 可能不等于 1，$r_i$ 的尺度为 $J_0/g_i$。它们与 002 中的相应尺度相差至多 $\Delta$ 倍。非零频率上限及乘积尺度可取
$$
       H\asymp_{\log} B^2 J_0^2/M,\qquad
            X=R S'\asymp_{\log} Z_1^2,\quad |f_0|\ll N .
$$
分离系数的导数损失为固定对数幂，$v_i$ 的权只用在第二次平方外。平方后保留 (8) 对应的全部单位条件，两份标签的几何和仍是 002 式 (7)，两个光滑长度改为 $B/c_1,B/c_2$。光滑尺度之比只影响固定对数幂，包括该文式 (11) 的补全长度和分离导数。相对目标仍为 $B^2 Z_1^4$ 乘对数幂的倒数。对 (10) 的重数计算，固定 $X$ 后按除数拆标签，且
$$
    \sum 1/|f_0|\ll L^{O(1)}J_0^2
                       \sum_{p_1\ne p_2}\frac{\delta}{|p_1-p_2|}
                      \ll L^{O(1)} Z_1^2/N .
$$
和式取非频率标签，固定 $\delta,g_i$。该处的差值上界 $N H\ll L^{O(1)} Z_1^2$ 用 $B^2\le A$。所以 002 式 (10)–(14) 的固定幂余量可用。若频率上限小于 1，按光滑帽截断后该部分已空。

零差值另用 [moments/003 第 3 节](moments/003-an-integer-expansion-through-six-factors.md)。染色代价至多 $4\tau(j_1)\tau(j_2)$，$X/(X,|f_0|)$ 仍被两枚不同短素数整除，约分分母的除数数目至多 $4\tau(j_1)\tau(j_2)$。已截权，故按该文先选两枚短素数，再选 $(X,|f_0|)\mid |f_0|$。固定 $g_i$ 后由 $r_i$ 唯一还原 $j_i$。用 $\epsilon=1/16$，该项相对费用至多
$$
              L^{O(1)}N^{4\epsilon}\frac{B^2}{A N}
                   \le L^{O(1)}N^{-3/4} .
$$
这一步对接近 $z_0$ 的 $N$ 也有任意对数精度。

## 5. 保持原短素数估计的幂余量

在 (3) 第二行 $j_i=r_i=1,\ c_i=\delta$。对每个 $\delta$，(9) 完全是原来的两份互素右长列形式，取
$$
             \ell'=\ell\delta,\qquad P'=P\delta,\qquad B'=B/\delta.
                                                                    \tag{10}
$$
给定 $\delta$ 后 $\ell'$ 是 $\delta$ 的倍数，不改变 $v_i$ 上的权。保留这个条件到原来 $\ell$ 所在的列，不在第二次平方后另施加约束。每份的 $\ell'$ 仍由 $p_1-p_2$ 的除数选出。目标取 $MN^2/P'$ 乘任意负对数幂，合计 $\delta$ 只用对数幂。

* $x\le.1336$ 时不加辅助素数。在 (9) 后照 402 第 3 节第二行，先用 002 至 $.127$，再用 [moments/008](moments/008-a-longer-short-prime-range.md) 至 $.1336$。短积、层及补全对偶列不含 $v_i$ 的原权。$(B')^2/A\le1,\ P'B'=PB$。因此小公因子段的 (10) 不改变各处的幂节省。
* $x\ge.1336$ 并且 $6x+2q+7/96\le1.9997$ 时也不加辅助素数，用 [303 第 2 节](303-the-short-prime-and-the-middle-pair.md)。其“小 $\delta$ 必为 1”的步骤由上文替代。式 (3) 只要原 $x,q$ 界。零补全用 $H^2/B'$，其中 $H\asymp_{\log}P'(B')^2/M$。仍有固定幂节省。
* 其余情形在 (4) 开始处就取辅助素数。由 $(a,\ell\delta)=1$，$p_1-p_2=\ell' a g\ne0$。对 $g,v_1,v_2$ 作第二次 Cauchy，如 335 第 3 节。$\beta_{\delta v_i}$ 不依赖 $g,a,\ell'$，平方外是 $O(G(B')^2 L^{O(1)})$，其中 $|g|\asymp G$。此后放宽 $v_i$ 到两个独立的光滑正整数列，内侧只保留 (8)。给定 $p_1,p_2$，$\ell',a,g$ 可一起按非零差的除数计。零差中两个素数都相同的一支仍用 335 式 (7)，具体为
$$
       \frac{G H}{N^2}\ll L^{O(1)}
         \frac{N}{P'T}\frac{P'(B')^2}{M N^2}
        \ll L^{O(1)}\frac{B^2}{A T\delta^2} .                        \tag{11}
$$
$H$ 取原来 $L^4$ 倍的截断。光滑分离中 $AH/(N P'(B')^2)=L^4A/(MN)$，故 (11) 所损的对数幂可依赖 $D$ 而与 $C$ 无关。第 3 节先选 $D$ 后可令 $C$ 足够大。恰有一枚相同的零差及非零差按原固定幂估计。

为明确最后一项的范围，应用顺序如下。表内均使用相应证明在 335 第二次平方以后的部分。

|$x$ 范围|在不由 303 支付时使用|所需条件|
|---|---|---|
|$.1336$ 至 $.13392$|[335](335-the-short-prime-through-13392.md)|$q\ge.555,\quad7x+2\pi+\eta\le1.99995$|
|$.13392$ 至 $.13835$|[340](340-the-short-prime-and-the-upper-four-prime-range.md)|$q\ge.547,\quad7x+\eta/2\le.9997$|
|$.13835$ 至 $.13938$|[344](344-the-short-prime-through-13938.md)|$q\ge.545,\quad6.5x+2\pi+1.5\eta,\ (97/14)x+\eta/2\le1.99972$|
|$.13938$ 至 $.14284$|[456](456-the-short-prime-through-14284-at-the-upper-moduli.md)|$q\ge.53475,\quad 7x+.0001\le2\pi+\eta/2$|
|$.14284$ 至 $.14582$|[461](461-common-primes-and-the-short-prime-through-14582.md)|$q\ge.529,\quad21x+.0001\le1+4\pi+\eta$|

(10) 只改变固定对数幂，原代表点指数用于表中检查，前面三行可直接代入端点。写 $v=\log_A\delta$，实际的 $f=x-\eta,\ h=x+2\pi+\eta-1$ 各减 $v$，$2x-h$ 增 $v$。因而 $f\le2x-h,\ f+h\le2x$ 仍成立，允许固定对数幂的层及长度条件均不变。余下各行有固定幂余量，不在 (11) 内使用任意小幂。尤其 456、461 在互异位置上的谱输入作用于放宽后的整数列。该处从未保留 $v_i$ 的素性。由此得到 (4)，再取一次平方根即为 (1)。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_484.py`。[脚本](check_484.py) 用合数 $b_i$ 独立核对 44,489 个相位，含 1,586 个交叉整除、23,238 个 $\delta$ 未同时整除 $j_1,j_2$ 的情形。另直接求和核对 1,400 个完整周期，其中 663 个不相容。对辅助素数的枚举中有 26,271 次 $a\mid\delta$，这些选择没有进入小公因子段。

[UnrestrictedRightWeight.lean](UnrestrictedRightWeight.lean) 的 10 条局部定理已通过锁定的 Lean 4.36.0 及 Mathlib，公理仅涉及 `propext`、`Quot.sound`、`Classical.choice`。检查内容为 (8)–(11) 的局部代数、周期减均值的平方恒等式和若干尺度界。无穷谱估计、公因子尾部及 (1) 为书面推导。
