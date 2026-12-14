# 留数为逐个给定的平移量，模数可到 $A^{2/3-\delta}$

## 1. 原来两枚左素数的平均

用 [496 第 1 节](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 的 $A,r,v$、端点、单位条件及 $y=A-rv$。以下 $q$ 为整数。记 $\mathcal I$ 为分别加在 $r,v,rv$ 上的三个整数区间的组合，允许取原窗。定义
$$
     \mathcal E(q)=\max_{\mathcal I}
       \left|\sum_{r,v\ ;\ \mathcal I}(\log v)
          \left(\mathbf1_{q\mid y}
                    -\frac{\mathbf1_{(q,rv)=1}}{\varphi(q)}\right)\right| .
$$
取 $0<\delta<1/3$，固定 $C,\eta,J>0$。取任意权
$$
      0\le w_q\le L^C\tau(q)^C,\qquad
      q\le A^{2/3-\delta},\qquad (q,A)=1 .
$$
在 [496 式 (1)](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 所用书面输入下有
$$
 \boxed{\displaystyle
       \sum_q w_q\,\mathcal E(q)
           \ll_{\delta,C,\eta,J}
              A L^{-1/2+\eta}\sum_q\frac{w_q}q
                 + A L^{-J}.}                                      \tag{1}
$$
例如任意一个 $Q<q\le2Q$ 的子集可按其实际调和质量估计。任意附加固定次除数权都应计入右边的质量。留数对各 $q$ 皆取同一个整数 $A$，不能在 $A\bmod q$ 以外逐模选留数。证明涉及 [488](488-primitive-roots-in-the-lattice-of-the-shift.md) 的行列式、[489](489-minor-arcs-with-width-depending-on-both-labels.md) 的路径及 [490](490-positive-major-arcs-at-the-full-shift.md)–[492](492-centered-right-divisors-after-one-sided-marking.md) 的特征投影，未独立复核。

## 2. 分解模数与短模中心

取 [496](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 的记录尺度 $Z=\exp(L^\zeta)$，$\epsilon<\min(1/4,\eta/4)$。令 $j$ 为 $q$ 所有 $\le Z$ 素因子的完整幂次之积，$k=q/j$。于是 $(j,k)=1,\ P^-(k)>Z$。先去掉 $j>A^{1/10}$。逐模由整数计数 $\mathcal E(q)\ll L^{O(1)} A/q$，因为固定 $rv$ 至多有 $\tau(rv)$ 个分解，实际 $v>A^{2/3}$，而 $r<v$，至多一个素数对。单位中心用 $q/\varphi(q)\ll1+\log L$。令 $u=1/\log Z$，有
$$
 \begin{split}
 \sum_{j>A^{1/10}}\frac{w_q}{q}
 &\ll A^{-u/10}L^C
       \left(\sum_{k\le A}\frac{\tau(k)^C}{k}\right)
       \prod_{p\le Z}\sum_{i\ge0}(i+1)^C p^{-i(1-u)}
       \ll \exp(-L^{1-\zeta}/11).
 \end{split}                                                        \tag{2}
$$
左边按条件所指的 $q$ 求和。因 $p^u\le\exp(1)$ 且 $u\le1/4$，Euler 积的首项以外一次幂用 Mertens，二次及以上绝对收敛。因此 (2) 只需 $L^{O_C(1)}$ 的损失。

对余下的 $q$，将中心换成 $\mathbf1_{j\mid y}/k$。具体说，对任给 $D_1>0$，
$$
 \sum_q w_q\max_{\mathcal I}
   \left|\sum_{r,v\ ;\ \mathcal I}(\log v)
         \left(\frac{\mathbf1_{j\mid y}}k
                    -\frac{\mathbf1_{(q,rv)=1}}{\varphi(q)}\right)\right|
                        \ll A L^{-D_1}.                             \tag{3}
$$
这里及以下已经去掉 (2) 的模数。先用 $1/(k\varphi(j))$ 代替第二项。由于 $(k,j)=1$，$k/\varphi(k)=1+O(L/Z)$。又 $q<v$，若 $r\mid q$ 则 $r\mid k$，此时 $\sum_{r\mid q}1/r\ll L A^{-.127}$。因此按 $\sum_q w_q/q\ll L^{O_C(1)}$ 可略去这两类误差。

固定 $r$。因 $j<r$ 且 $(j,A)=1$，要对 $v$ 比较模 $j$ 的一个单位类和全部素数的 $1/\varphi(j)$。令 $V=A/r$。对模数 $j\le A^{1/10}$ 和任意子区间 $I\subset[1,V]$，将 $\log v$ 素数和与 $|I|/\varphi(j)$ 之差的最大值记作 $E_r(j)$，对单位类也取最大，仍剔除 $v\mid A$。有
$$
       \sum_{j\le A^{1/10}}\tau(j)^C E_r(j)\ll_{C,D_2} V L^{-D_2}
                                                               \tag{4}
$$
对任给 $D_2$ 成立。为只用 [Kedlaya 定理 17.1](https://kskedlaya.org/ant/chap-bombieri.html) 的固定端点版本，将 $[0,V]$ 分成 $\lceil L^{D_3}\rceil$ 等段。非零端点 $\gg V/L^{D_3}$，$V\ge A^{3/4}$，所以模数上限远小于定理允许值。对 $O(L^{D_3})$ 个端点分别用定理，去素数幂和去 $v\mid A$ 的逐模误差 $O(V^{1/2} L^2)$ 足够。端点之间由单调性增加 $O((1+V L^{-D_3})/\varphi(j))$。先得任意对数精度的无权和。对 $E_r(j)\ll V L^{O(1)}/j$ 用 Cauchy 及调和除数矩，得到 (4)。这里对 (4) 所需的无权精度先定 $D_3$，再加大定理精度。

将 $j=1$ 的误差按 $1/\varphi(j)$ 加到 (4)，所有 $k$ 的 $\tau(k)^C/k$ 只付对数幂。$\sum_r1/r\ll1$ 由固定指数区间和 Mertens 给出。这证明 (3)，区间可以依赖 $q$。

## 3. 缺段时逐模数作上界筛

在 (3) 后，对 $\mathcal G_j(y)=1$ 的差已由 [496 式 (1) 及第 4 节](496-marking-the-cofactor-outside-an-arbitrary-modulus.md) 处理，取 $w_{j,k}=w_q$ 于第 2 节确定的分解上。剩下的两项各自非负，去掉附加的区间。命中少于 $K$ 段时，存在至少 $m-K+1$ 个未命中段，取这 $m-K+1$ 个的并，从中去掉 $p\mid j$，记所得素数集为 $\mathscr P$。只需对有限个选择求和。按 [494 式 (7)](494-wider-bands-by-charging-only-first-appearances.md)，
$$
    \sum_{p\in\mathscr P}\frac1p
          =\gamma\log L+O(1),\qquad \gamma>1/2-\epsilon .
$$
这里 $\sum_{p\mid j,\ p>\exp(L^\alpha)}1/p\ll L\exp(-L^\alpha)$ 一致。$\mathscr P$ 所有素数都与 $q$ 互素，且不整除 $A$。

对 $n=q$ 或 $n=j$，固定 $r$。若 $r\mid n$，因 $r\nmid A$ 无真项。否则写 $y=n z$，则 $1\le z\le A/n$，$z$ 在模 $r$ 的一个固定类，且 $A-nz=r v$。令
$$
             z_0=\exp\big(L/(1+\log L)^2\big).
$$
充分大时 $z_0<r<v$。对所有 $p\le z_0,\ p\nmid An$，禁止 $z\equiv A\bar n\bmod p$，若 $p\in\mathscr P$ 再禁止 $z\equiv0\bmod p$。这是两个不同的类。$2\mid A$，故没有要在模 2 下禁止两个类的情形。放大的筛集包含所有要计数的 $z$。如 [495 第 3 节](495-second-moment-of-the-sifted-full-prefix.md)，令 $\ell=1+\log L$，局部密度满足
$$
 \begin{aligned}
 V_n&=\prod_{\substack{p\le z_0\\p\nmid An}}
           \left(1-\frac{1+\mathbf1_{p\in\mathscr P}}p\right)\\
    &=\prod_{\substack{p\le z_0\\p\nmid An}}(1-1/p)
                         \prod_{p\in\mathscr P}(1-1/(p-1))
           \ll L^{-1-\gamma}\ell^{O(1)}.
 \end{aligned}
$$
用了 $An/\varphi(An)\ll \ell^{O(1)}$。取 $O(\ell)$ 阶的偶数上截断，选足够大的固定常数后，主项尾部相对 $A/(rn)$ 至多 $L^{-4}$，因为 $\sum_{p\le z_0}2/p\ll\ell$，截断次阶的误差由指数级数除以阶乘控制。计数取整合计 $\le z_0^{O(\ell)}2^{O(\ell)}=A^{o(1)}$。这里使用了统一下界
$$
                    A/(rn)\ \ge\ A^{1/12+\delta}.
$$
乘回 $\log v\le L$，合计 $r$，得到
$$
   \sum_{\substack{r,v\\ n\mid y,\ \mathcal G_j(y)=0}}\log v
                       \ll (A/n)L^{-\gamma}\ell^{O(1)}.              \tag{5}
$$
在 $n=j$ 上再除以 $k$ 后与 $n=q$ 同阶。由 $\epsilon<\eta/4$，合计 (5)、496 及 (3) 即得 (1)。

## 4. 可立即用于原行的范围

取 $q=be$，$b$ 为 [493](493-the-full-prime-row-with-prescribed-right-divisors.md) 的右素数，$e\le U=\lfloor A^{1/16}\rfloor$，$(be,A)=1$。同一个 $q$ 至多一个这样的分解，且 $q\le A^{9/16}$。因而对任意一组这样的对 $\mathscr D$ 有
$$
 \sum_{(b,e)\in\mathscr D}(\log b)\,\mathcal E(be)
    \ll A L^{-1/2+\eta}
                 \sum_{(b,e)\in\mathscr D}\frac{\log b}{be}
                  + A L^{-J}.                                       \tag{6}
$$
例如固定 $b$ 在一个普通倍区间，$e$ 可取至多 $L^{1/2-\sigma}$ 个任意普通倍区间，$\sigma>0$ 固定。由 Chebyshev 界，(6) 在此时 $\ll A L^{-\sigma/2}$，且允许每对 $b,e$ 的附加符号完全独立。若保留整个 $e$ 前缀的 Möbius 符号，[495 式 (1)](495-second-moment-of-the-sifted-full-prefix.md) 可以更强。全窗 (6) 中的调和质量可达 $L^2$ 的量级，故此处不能直接对所有中心差取绝对值后结束。

## 5. 有限复算

运行 `python -B -X utf8 collab/codex/check_497.py`。[程序](check_497.py) 核对 5,000 个模数的短中心、1,245 个筛周期中 44,031 个候选余类、654 组区间真项与中心的重建和 549,081 组尺度。[AbsoluteMovingResidues.lean](AbsoluteMovingResidues.lean) 的 9 条局部定理与 496 合计 18 条，在锁定 Lean 4.36.0 与 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。定理 (1) 所需的无穷平均、筛和各解析输入未形式化。
