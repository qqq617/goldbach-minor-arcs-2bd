# 同时变换两种符号并保留一条同余

## 1. 目标

继续用 [333](333-the-middle-pair-with-one-congruence.md) 的两素数短积 $U=ds$。$d,s$ 在独立区间，均不整除充分大的偶数 $A$，$s$ 可以是较大的一枚。用 [417 式 (1)](417-a-marked-prime-in-any-short-product.md) 的权和中心，取 $t=1$，即 $m,l$ 可带联合权，$(l,A)=1$。记
$$
 \begin{gathered}
  s\asymp S,\quad d\asymp D,\quad N=DS,\quad l\asymp Q,\quad
              m\asymp M,\quad MN\asymp_{\log} A,\qquad L=\log(2A),\\
  F=N/Q,\quad H=L^{C_1} Q/M,\qquad R=S/H,\qquad \theta=7/64,\\
  (\nu,\sigma,q)=\log_A(N,S,Q),\qquad
       f=\nu-q,\qquad h=\nu+q-1,\qquad r=\sigma-h.
 \end{gathered}
$$
$C_1$ 充分大，$\lesssim$ 容许任意预定小幂。取实数 $\alpha$ 使
$$
 \boxed{\begin{gathered}
  .27\le\sigma\le.31,\qquad .54\le q\le.5625,\qquad
       0<\alpha<f\le .045,\qquad .4\sigma\le h\le .6\sigma,\\
  7\alpha<.4\sigma,\qquad
       (13/4+\theta)\alpha+\sigma/4<2q-1,\qquad
                       2\nu+3\sigma-2<\alpha .
 \end{gathered}}                                                      \tag{1}
$$
严格处有固定余量。指数按代表取，格内允许一致 $o(1)$ 扰动。本篇在 [332 式 (1)](332-the-translation-sum-at-the-second-cusp.md)、[351 式 (2)–(3)](351-keeping-both-signs-through-the-cusp-transform.md) 及下列书面输入下证明，逐个充分大的偶数 $A$、每个固定 $J_0>0$ 有
$$
 \boxed{\displaystyle
   \sum_{m,l,d,s}\lambda_{m,l}
    \left(\mathbf1_{l\mid A-mds}
          -\frac{\mathbf1_{(l,mds)=1}}{\varphi(l)}\right)
                    \ll_{J_0} A L^{-J_0}.}                          \tag{2}
$$
可对两个素数区间分别用分部求和。不要求 $\lambda_{m,l}$ 在 $l$ 的不同因子间分离。这里不引入 GRH。

与 333 的差别在于把跨过零点的谱核留到变换后再分块。对大 Hecke 除数仍可在原尺度直接按位置估计。对小除数做长列平均，不再需要 333 式 (8) 的插值。

## 2. 一条同余及换元的顺序

用 [318 第 3–4 节](318-removing-the-upper-six-prime-range.md) 和 333 第 5 节。先对 $a\asymp A^\alpha$、$a\nmid Al$ 的辅助素数平均，按 $ds\bmod a$ 分组，再对外权用 Cauchy。此处 $d$ 的指数至少 $.54-.31=.23$，两槽均大于 $F$。模 $la$ 的完整周期有 $Qa/N<1$ 的固定幂余量，因 $f>\alpha$。每个 $la$ 只有常数个辅助素数拆法。小导子用任一素数区间上的 Siegel–Walfisz，其余导子与诱导误差用 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)。混合项有 $\sqrt N/M$，因 $1.5\nu\le 1.5(.5625+.045)<1$。去相同左积，去 $a^2\mid(c-ds)/l$，再撤 $a\nmid l$，照 318 分别对真项和周期计数，三者合计相对费用 $\lesssim A^\alpha/F+A^{-\alpha}+1/F$。

留 $c-ds=\pm lag,\ (a,g)=1,\ g\asymp G\ll F/a$。$c$ 是另一份短积，$(c,ds)=1$，因为原来 $l$ 与两份都互素，且 $ag$ 小于各素因子。保留 $\delta\mid(l,A)$ 的容斥。第一次 Poisson 后，在 $h_i/H$ 的整个实区间上分离光滑帽，和中才去掉 $h_i=0$，如 [284 第 4 节](284-the-balanced-three-prime-window.md)。对 $g,c,d$ 用 Cauchy，按 318 式 (5) 只放宽模 $g\delta$ 的类，仍留 $ds\equiv c\bmod a$。目标是相对
$$
               \mathcal D=\frac{D^2 S^3}{G a^2}
$$
有固定幂节省。

还在非负平方内时，按 $s\bmod a$ 的单位类 $b$ 分组。此时 $(a,c)=1$，每个原位置仅有一个可能的 $b$。取 $u_b\equiv\bar b\bmod a$，写 $d=c u_b+a y$，于是 $(d,c)=1$ 等价于 $(y,c)=1$，且
$$
           \mathrm e_c(Aag h_1\overline{ds})
                    =\mathrm e_c(Ag h_1\overline{ys}).
$$
在新相位上补入 $a\mid c$ 的位置。这是 [381 第 3 节](381-auxiliary-primes-inside-the-signed-transform.md) 的相同辅助素数换元。具体的平方为
$$
 \begin{aligned}
  \sum_{g,c} w_1(c/N)
     \sum_{i\bmod g\delta}\sum_{b\bmod a}^*
     \sum_{(y,c)=1} w_2((c u_b+a y)/D)
   \left|\sum_{\substack{s\equiv i\bmod g\delta,\ s\equiv b\bmod a\\s\nmid c}}
      \lambda_s'\sum_{h_1\ne0}\psi(h_1/H)
             \mathrm e_c(Ag h_1\overline{ys})\right|^2 .
 \end{aligned}
$$
$w_i$ 是非负光滑大权，$|\lambda_s'|\le1$。展开成 $s,t$，有 $ag\mid s-t$。零差 $k=h_1t-h_2s=0$ 只在 $s=t,h_1=h_2$ 发生，每个 $c,b$ 有 $O(D/a)$ 个 $y$，故相对费用 $\lesssim F^2H/(a S)$。

对 $k\ne0$ 在 $y$ 上补全，得到
$$
 \frac D{a c}\sum_{j\in\mathbb Z}\widehat w_2(jD/(ac))\,
       \mathrm e_a(j\bar s)\,S(Ag k\overline{st},j;c),\qquad (c,st)=1 .
                                                                    \tag{3}
$$
$c$ 上不再有 $(a,c)=1$，故只出现层 $st$。$j=0$ 如 318 第 5 节相对费用 $\lesssim G H^2/(DS)$。$j\ne0$、$s=t$ 时用 277 式 (11)，层 $s^2$，把 $g$ 放到差值列上，$g|k|\ll F H S\ll S^2$。$|k|\asymp K$ 处列范数 $\lesssim H\sqrt{K/S}$，即使逐个符号分块也能支付小 $K$。相对第 3 节的右端多出 $\lesssim aG A^\theta\sqrt H/S$，因为位置只有 $O(GS)$ 个。这里及以下用
$$
 \begin{gathered}
   2f+h-\sigma\le-.018,\quad 2h<.38,\quad f+h<\sigma,\quad
                   f+\theta+h/2-\sigma\le-.034,\\
   \alpha+(1+f)/2-2\sigma\le-.002,\qquad
   \alpha+2\theta(\sigma+h)-h<-.009,\qquad \alpha<.06\sigma .
 \end{gathered}                                                       \tag{4}
$$
这些都是 (1) 的线性推论。

## 3. 保留符号的谱和

取 $s\ne t$，固定 $j$ 的符号，$|j|\asymp J\ll_{\log}a S$。用 $\mathcal K_{g,s,t}$ 表示 (3) 经 $c\asymp N$ 求和，带 $w_1$、$h_i$ 的两份光滑帽和 $j$ 的光滑截断，先除掉 $D\sqrt{st}/a$。这里 $k$ **不截块也不分符号**。对实际位置的任一子集，我们证明
$$
 \boxed{\displaystyle
    \sum_{g,s,t}|\mathcal K_{g,s,t}|
       \lesssim (S^2/a)\sqrt{a S}\, H\,(F/(aG))^\theta .}           \tag{5}
$$
每对素数的 $g$ 有除数级多种，故位置数 $\lesssim S^2/a$。高谱截断在分块 $|k|\asymp K$ 后作，在保留的谱高上恢复原和。如 [462](462-the-order-of-cutoffs-in-the-balanced-box.md)，先取所有尺度余量共同允许的任意小幂截断，再按需取分部积分阶数。变换的平方参数是
$$
    \frac{A g |kj|}{st c^2}\asymp_{\log}
                (aG/F)(J/(a S)) |k|/(HS).
$$

依 [317 第 2 节](317-the-paired-column.md) 用两尖点公式，层外反演 $v\mid Ag$，$k=v n$，再取 $|j|=b'j_1,\ b'\mid(st)^\infty,\ (j_1,st)=1,\ J_1=J/b'$。两符号的 Hecke 反演完全相同。固定指标 $b'Ag/v$ 所在列的平方界除以 $b'$ 后至多
$$
   \lesssim 1/b'+\sqrt{AF}/S^2 .
$$
当 $b'>1$ 或本原层漏掉 $s,t$ 中的一枚时，这个界可以取
$\Delta=S^{-1}+\sqrt{AF}/S^2$。后一情形用 317 的旧空间正交投影，$a\Delta\lesssim1$ 由 (4)。第二列用 317 式 (4) 的平方费 $E$，除以 $J_1 H^2$，即谱平方内先合计 $\lambda_\pi(j_1)$ 及 $R_\pi(n)$ 的两份列。对共同的变换损失只外提 $(F/(aG))^\theta (aS/J)^\theta$。后一个因子乘 $\sqrt J$ 至多 $\sqrt{aS}$。以下各 $E$ 除了所指的 $\Delta$ 及局部权外，需证明在全部位置、$v,b'$ 上合计 $\lesssim S^2/a$。

先在原和上分 $K$ 并记 $D_1=C_0 HS/K\ge1$，$C_0$ 足够大。$K$ 截断只用于下列直接估计，另付 $(D_1)^{2\theta}$。
* $k$ 的每个表示唯一，因 $H\ll S$，固定 $h_1$ 数 $h_2$ 的平方范数为 $\lesssim H^2(1/H+1/D_1)$。连续及全纯谱的固定 Hecke 系数只用除数界。按 317 的一般大筛，$J,K\ll st$，(4) 使这些谱已够。
* 对 Maaß 尖点谱中 $v\ge\sqrt{aH}$ 的项，若 $K/v\le S$，按 317 式 (5) 得 $E\lesssim a/H$，(4) 支付 $(D_1)^{2\theta}$。否则由 333 式 (6)
$$
       E\lesssim 1/(D_1 v)+aH/(b'D_1^2 v^2).
$$
乘 $(D_1)^{2\theta}$ 仍有界。这里每个位置只合计 $Ag$ 的除数。
* 小 $v$ 的低 Maaß 尖点谱上添回 $h_1h_2=0,\ k\ne0$。轴上 $v$ 整除非零频率，有项时 $D_1 v\ll H$，按 317 第 3 节得到 $E\lesssim 1/(H D_1 v)+a/(b'D_1^2 v^2)$。前两种需用 $\Delta$ 的情形有 $a\Delta\lesssim1$。其余情形在 $s$ 或 $t$ 上用本原坏素数关系，平方付 $O(1/S)$，然后用短长度的一般大筛。这一界也允许 $(D_1)^{2\theta}$。两条轴单独估，均不含原点。

## 4. 双变换后的长度

在 $v<\sqrt{aH}<H$ 的补轴和上，先冻结 $c/N$，保留两符号共同的实轴帽。照 [351 第 4 节](351-keeping-both-signs-through-the-cusp-transform.md)，用
$$
     Y=SH/v,\qquad \Lambda=\frac{A g SH |j|}{st c^2},\qquad
        \epsilon=\operatorname{sgn}j .
$$
$Ag$ 虽随位置改变，此处 $g/G$ 在固定紧区间。$c/N$ 来自谱变换积分的实参数，(3) 中的 $\mathrm e_a(j\bar s)$ 与 $k$ 无关。若需交换两个尖点上的符号，先选反射本征基。两尖点的奇偶性相同。$k=0$ 从始至终不进入谱和。此处只在 $n\ne0$ 上用 351 式 (12)，对 $h_1$ 作 Poisson。非零模式 $0<|\ell|\lesssim R$ 均与 $s$ 互素，相位 $\mathrm e_s(\ell v\bar t n)$。用 351 式 (2)–(3) 后新的逆元相位为 $\mathrm e_s(-m\overline{v\ell})$。它与 $t$ 无关。令
$$
                        M_*=S R v .
$$
按 351 式 (13)，非零模式的外因子除以 $H$ 后为 $\lesssim (\sqrt S/M_*)(M_*/T)^\theta$，$|m|\asymp T\lesssim M_*$。这里已扣除第 3 节所列共同损失。依 (3) 的谱核和 351 式 (3) 的导数界在 $m/T,\ell/R,j/J$ 上作共同 Fourier 分离，将形式、位置相关的有界标量取出。正合因子算子在每个本原来源的提升空间酉，故可对换过的基用平方界。零模式取长度 $M_*/S$、系数 $S/M_*$ 以及相应的小指标权，按 317 式 (5) 总费用至多
$$
                      \lesssim (1+a v/H)/(R v).
$$
因 $2\theta<1$，此处上端给出界。

非零模式设 $C_s(m)=\sum_\ell u_\ell\mathrm e_s(-m\overline{v\ell})$，$|u_\ell|\le1$，符号可统一翻转。模 $s$ 的正交给
$\sum_{|m|\asymp T}|C_s(m)|^2\lesssim (S+T)R$。若 $1\ll T\le aS$，逐位置按 317 式 (5) 的费用是
$$
        \lesssim\frac{(1+T/S)(1+aT/S)}{R v^2}
                       (S R v/T)^{2\theta}.
$$
在 $1\le T\le S$ 上，$(1+aT/S)T^{-2\theta}$ 至多常数倍的 $1+a S^{-2\theta}$，而 $a<S^{2\theta}$。另一段用 $1+T/S\ll a$ 和 $1+aT/S\ll a^2$。两段因而分别有界于
$$
          S^{2\theta}R^{-1+2\theta},\qquad
                       a^3 R^{-1+2\theta}.
$$
指数分别小于 $-.025,-.038$，用 $r\ge .4\sigma$ 和 $7\alpha<.4\sigma$。至此仍可逐位置计 $v$。

## 5. 长列上的余类平均

设 $aS<T\lesssim M_*$，$u=T/M_*$。用 317 式 (7)，以 $J_1TR$ 归一化谱平方后，在 $E$ 中另乘 $u^{1-2\theta}/v$。逐位置的一般大筛给
$$
             E\lesssim 1/v+aR/b' .
$$
这已处理 $b'>1$，因为 $b'\gg S$，$a<H$。余下 $b'=1$。按 317 第 5 节，将 $j_1$ 与 $m$ 作层外 Hecke 合并。令 $d'\mid(j_1,m)$。$d'\ge\sqrt{JT}/S$ 时合并指标 $\ll S^2$，用一般大筛及合并前的除数界，逐位置即可。其余 $d'$ 上有
$$
     X=J/d'\lesssim aS,\qquad
     Y'=T/d'>S\sqrt{T/J}\gtrsim S,\qquad Y'\lesssim S^2
$$
（最后用 $v<H$）。每个 $d'$ 的线性式在平方前有因子 $1/d'$。只在合并之后延长到全部第一列指标，去掉它与 $st$ 的互素条件，误差费用至多 $\lesssim S^{-1}(1/v+aR)$。确实每个坏素数 $p\mid st$ 只添 $O(X/p)$ 个指标，第二列用 $Y'\gtrsim S$ 及模 $s$ 的正交，再按一般大筛求和。仍留 $(d',s)=1$。$d'$ 与 $t$ 的条件可在正性放大时去掉。

现在固定 $v,s,d'$ 及分离模式，按 $s-t$ 的除数计 $g$，在非负平方上扩到全部 $t\equiv s\bmod a$。两列权对 $t$ 共用，第一列的模 $a$ 权是 $\mathrm e_a(\pm d'j'\bar s)$，第二列 $m=d'm'$ 的相位是 $\mathrm e_s(\pm d'm'\overline{v\ell})$。因 (1)、(4) 满足 [331 第 1 节](331-the-cost-of-one-residue-prime.md)，可用 332 式 (1)，取 $a_0=1$。除以 $S/a$，前两项给 $1+a^7S^{-.4}\lesssim1$，第三项给
$$
 \begin{aligned}
  a^{9/4+\theta}\frac{a S^{1/4}}{S^3}(X+S)(Y'+SR)
   &\lesssim a^{17/4+\theta} S^{1/4}v/H .
 \end{aligned}
$$
计入 $u^{1-2\theta}/v$，用 $d'$ 的调和和，合计 $s$。于是每个固定 $v$ 的长列费用除以 $S^2/a$ 后至多
$$
                  \lesssim 1/v+a^{17/4+\theta} S^{1/4}/H .         \tag{6}
$$
第一项直接按调和和。第二项所需的**不同** $v$ 来自 $\bigcup_{g\asymp G}\{v:v\mid Ag\}$，基数 $\lesssim G\lesssim F/a$。故第二项的总指数为
$$
       (17/4+\theta)\alpha+\sigma/4-h+f-\alpha
         =(13/4+\theta)\alpha+\sigma/4-(2q-1)<0 .
$$
分离前按位置对 $v\mid Ag$ 用 Cauchy 只付除数级重数。大除数的直接界与 (6) 各作用在原展开的不同 $v$ 上。上述次序没有把逐位置的原和估计用于变换后的单个块。

至此第二列的总平方费用足够。按 317 第 2 节把第一列除以 $\sqrt{b'}$，第二列乘回，连同 $J(a S/J)^{2\theta}\lesssim a S$ 和 Cauchy 得 (5)。回到 (3)，相对 $\mathcal D$ 的费用为
$$
       \lesssim
    \frac{(D S/a)(S^2/a)\sqrt{a S} H}{D^2 S^3/(G a^2)}
                    (F/(aG))^\theta
           \lesssim \frac{F H\sqrt S}{D\sqrt a}.
$$
指数 $\nu+3\sigma/2-1-\alpha/2<0$，故在前面各固定余量内可支付所有任意小幂。首次平方的完整周期精度按目标对数幂预先选定。这证明 (2)。

## 6. 局部复验

[SignedResidueTransfer.lean](SignedResidueTransfer.lean) 的七条定理覆盖整数换元、(4)、短列、大除数、(6) 的合计和最后一比。[check_473.py](check_473.py) 用 19,809 个余类位置和其中 12,704 个可逆位置核对消去 $a$，另查补全的相位重数，含 238 个 $a\mid c$ 的位置，核对 968 组短列费用。脚本命令为 `python -B -X utf8 collab/codex/check_473.py`。两尖点公式、平均谱界、整理截断及 (2) 尚未形式化。
