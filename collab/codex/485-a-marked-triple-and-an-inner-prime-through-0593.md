# 三枚左素数与一枚右素数的估计至 .0593

## 1. 不要求补积由三枚素数组成

取 $A$ 逐个为充分大偶数，$L=\log(2A)$。左短积 $U$ 为三个独立区间素数的积，标记其中一枚 $p$，每枚不整除 $A$、指数至少 $.1336$。令 $r$ 为区间素数，$m,l$ 为正整数。写
$$
 \begin{gathered}
     U\asymp N,\quad p\asymp B_1,\quad U/p\asymp D,\quad
     m\asymp M,\quad l\asymp P,\quad r\asymp R,\quad
      MN\asymp_{\log}A,\quad (lr,A)=1,\\
     (x,\nu,q,\rho)=\log_A(B_1,N,PR,R),\qquad
     f=\nu+\rho-q,\quad h=f+2q-1,\quad
     \sigma=x+2\rho,\qquad r_0=\sigma-h .
 \end{gathered}
$$
按格内代表定指数，允许一致 $o(1)$ 变化。以下条件均用于选独立物理格，
$$
 \begin{gathered}
   .1439\le x\le.1561,\qquad
     2x+.2529\le\nu,\qquad \nu+x\le.7141,\quad \nu\le q+.00015,\\
   .5515\le q\le.5625,\qquad 0<\rho\le.0625,\qquad f\ge.0289 ,\\
   \boxed{\quad q+\nu+3x+7\rho\le1.9998,\qquad
                          x+2\rho\le.2758 .\quad}                    \tag{1}
 \end{gathered}
$$
在前两行下，$\rho\le.0593$ 时最后两式自动成立。确实 $3x\le.7141-.2529=.4612$，$\nu+3x\le.7141+2x$，故两左端至多 $1.999167$ 与 $.272334$。实际条件还给 $\rho\ge.02875$。

设 $\lambda_{m,l}$ 有固定次除数幂和对数幂包络，$\beta_r$ 有固定对数幂包络，短积权 $\alpha_U$ 只计标签，可逐列分部求和。在下文所列书面输入下，对任意固定 $J>0$ 有
$$
 \boxed{\displaystyle
        \sum_{m,l,U,r}\lambda_{m,l}\alpha_U\beta_r
            \left(\mathbf1_{lr\mid A-mU}
                   -\frac{\mathbf1_{(mU,lr)=1}}{\varphi(lr)}\right)
                          \ll_J AL^{-J}.}                            \tag{2}
$$
不要求 $l$ 含素数大因子，允许 $r\mid l$。关键是重算 [353](353-the-six-prime-range-after-the-signed-transform.md) 的费用，避免用到当时其余三枚左素数都至少为 $p$ 的条件。本篇的 $1-\nu-3x$ 可以为负。

## 2. 第一轮与放宽次序

令 $S=B_1 R^2,\ F=N/P,\ H=L^{C_0}PR^2/M,\ R_0=S/H$。$\lesssim$ 表示可损任意预定的小幂。以下尺度界由 (1) 得到，完整的实数检查见第 5 节，
$$
 \begin{gathered}
 .0289\le f\le\rho+.00015,\qquad h\ge.1319,\qquad
                  3(\nu+\rho)\le1.87545,\qquad 4f\le\sigma-.0183,\\
 2r_0\le\sigma-.0405,\quad 7r_0\ge\sigma+.1311,\quad
      f\le r_0-.0186,\quad \rho\le r_0-.01875,\\
 2h-\nu+x\le-.0408,\qquad 2\theta(h+\sigma)\le h-.054,
 \qquad f+2\rho-\sigma\le-.081,\qquad \theta=7/64 .
 \end{gathered}                                                       \tag{3}
$$

依 [341 第 2 节](341-two-right-factors-and-the-smallest-left-prime.md)，在 $l,m$ 上作 Cauchy，权的平方只花固定对数幂。此后 $l$ 脱离原系数，在 $(l,A)=1$ 下取整数区间，$m$ 用光滑大权。目标方差为 $MN^2/P$ 乘任意负对数幂。为说明 $l$ 的一般性，核对第一次平方的各处。

* 两个右素数不同，完整周期为 $l r_1 r_2$，单位类中心后的主项是模 $l$ 的方差。由 [moments/009 第 2 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的本原分拆，$P/N$ 省固定幂。导子小的非主特征在短积任一枚真素数上用 Siegel–Walfisz，诱导时各短素数至少 $A^{.1336+o(1)}$。短积的其他列只需有界重数。这里用了 $[lr_1,lr_2]=l[r_1,r_2]$，没有要求 $r_i\nmid l$。
* 完整周期的混合项补全在放宽后的 $l$ 上进行。相对费用 $\lesssim R\sqrt{NR}/M$，由 (3) 第一行足够，双中心用 $1/M$。相同右素数以及两份短积有公共素数的真乘积和真周期界同 341，合计相对费用 $\lesssim R^{-1}+F^{-1}+A^{-.1336}$。例如同一 $r$ 时，固定 $m$ 和第一份短积 $c$，从 $A-mc\ne0$ 选 $lr$，再数第二份 $d p\equiv c\bmod lr$。有公共短素数时它与 $l$ 互素，第二份再多一个独立整除条件。
* 其余写 $c-d p=\pm l g,\ g>0$，两内素数记 $u,v$，分染两色。采用 [350 第 2 节](350-two-fourth-moments-for-the-six-prime-range.md)，让 $g$ 与 $A$ 可以有公因子。删去 $(g,uv)>1$ 只付 $\lesssim R^{-1}+F^{-1}$，因为此时仍有模 $l u$ 或 $l v$ 的同余。对 $(l,A)=1$ 展开 $t'\mid(l,A)$。依 341 在 $m$ 上 Poisson 后的分离，内相位为 $\mathrm e_{cv}(Agh_1\overline{dpu})$。以 $G\ll F$ 表示 $g$ 的倍区间尺度。对 $g,c,d$ 平方，保留指定的 $p$ 类 $i\bmod gt'$ 和 $dp\equiv c\bmod g$。

用 350 式 (3) 的换元 $d=c\lambda+g z,\ \lambda\equiv\bar i\bmod g$，$g a_v\equiv\lambda\bmod v$。在原位置 $(c,g)=1$ 时先把相位写成 $\mathrm e_{cv}(Ah_1\overline{(z+c a_v)p u})$。然后才在非负平方和中放宽 $c,z$。由 350 式 (4) 得补全和。以 $\mathcal D_G=D^2B_1 S^2/G$ 作相对尺度。零差用 $GH/S$，指数 $f+h-\sigma\le-.0186$，补全零频用 $H^2/D$，指数 $2h-\nu+x\le-.0408$。上述两次平方之后没有 $m$ 的标签，补积中因子的个数从未进入 (3)。

## 3. 重合、两轴及短对偶列

沿 350 第 3 节和 353 第 2 节，位置写成 $p u v,\ p'u'v'$，两侧分别比较 $pu,p'u'$ 及 $v,v'$。记
$$
  E_0=q+f/2+3\sigma/2-1=(q+\nu+3x+7\rho-2)/2,\quad
  B_\alpha=E_0-3\alpha/2+(.25-\sigma+\alpha/2)_+,\quad B=B_0 .
$$
当 $p=p'$ 或两枚右素数均共有，应用 [341 式 (13)](341-two-right-factors-and-the-smallest-left-prime.md) 的第一个谱界，在 350 固定补全方向的情形照该文第 3 节加上长度损失。小差值由 $(HS)^{2\theta}\lesssim H$ 支付。前者的共有积指数至少 $x$，该上界随指数非增，后者取 $p\ne p'$。依次得到
$$
 \begin{aligned}
 E_0+f-3x/2+(h-\sigma+x)_+/2+\theta+(f-\rho)_+/2&\le-.015,\\
 E_0-3\rho+(h-\sigma+2\rho)_+/2+\theta&\le-.053 .
 \end{aligned}                                                       \tag{4}
$$

下设 $p\ne p'$，$a$ 为共有积，$\alpha$ 是 $0$ 或 $\rho$，$s=puv/a,\ t=p'u'v'/a$。记 $S_a=S/a,\ R_a=R_0/a,\ Q=a s t$，$J_*,K_*$ 为 353 第 2 节的两个自然长度。$s,t,a$ 两两互素且平方自由，$g\mid p-p'$，$(g,Q)=1$。$H\ll S_a$ 由 $r_0>\rho$，故每个差值 $k=h_1t-h_2s$ 至多一种表示。低谱高 Maaß 尖点谱用 353 式 (4)，即 $A^{B_\alpha}$ 乘该文的两个归一化列乘积的均方根。连续谱及全纯谱费用至多 $A^{E_0}$ 乘任意小幂。

第一列的四阶平均开四次根后的指数可取
$$
               P_0=0,\qquad P_\rho=(2f+\rho)/4 .
$$
确实 $a=1$ 时 $Q\asymp S^2$，$J_1\lesssim g S$，$4f<\sigma$。用 [359 式 (5)](359-the-periodic-fourth-moment-at-one-level.md) 逐层，保留旧空间，总位置数 $\lesssim S^2$。$a>1$ 时照 353 式 (5) 用 $J_1^2/Q\lesssim G^2 a$。此处和该文的记号相差一个下标，本文的下标为共有积的**指数**。

对大 Hecke 除数、两条坐标轴以及短对偶列，分别按 353 式 (6)、(8)、(10)–(11)。轴的 $a>1$ 情形用 $B_\rho\le B-\rho$ 及 $f\le2\rho$。各项上界依次是
$$
 \begin{aligned}
 B+(f-h)/2+\theta(h+\sigma)&\le-.0058,\\
 B+(\sigma-2h)/4&\le-.017,\\
 B+\theta\sigma-(1/2-\theta)r_0&\le-.0028,\\
 B+f/2-(1/2-\theta)r_0&\le-.0011 .
 \end{aligned}                                                       \tag{5}
$$
这里仍在补轴以后按 [351 第 4 节](351-keeping-both-signs-through-the-cusp-transform.md) 合并正负差值。$v_0\mid A$ 是平方自由 Hecke 除数，$v_0\le H$，$\ell$ 是 Poisson 指标，$d_1=(\ell,s)$。零模式的均方根内部按 353 第 4 节用 $1/(R_a v_0)+G a/S_a$，由 $r_0>\rho$ 及 $f+2\rho-\sigma<0$。$\ell\ne0$ 的非空组有 $R'=R_a/d_1\gtrsim1,\ (R')^2\lesssim S'=S_a/d_1$，故 (5) 的后两行正是对偶长 $T\le S'$ 的界。

## 4. 长对偶列的两次平均

当 $T\ge S'$，先用 353 式 (14)。若 $a>1$ 取 $\delta_1=\log_A d_1\ge0$。若 $a=1,\ d_1>1$ 则 $\delta_1\ge\rho+o(1)$，因为 $x>\rho$。两案分别得
$$
 \begin{aligned}
 B_\rho+P_\rho+\max(0,r_0/2-\rho/4)&\le-.0052,\\
 B+\max(-\rho/2,r_0/2-\rho)&\le-.0106 .
 \end{aligned}                                                       \tag{6}
$$
第一行须用 $B_\rho$ 中正部的原值，在这里无条件放成 $B-\rho$ 会浪费余量。

只剩 $a=d_1=1$。在 353 式 (12) 中第一列用前述 $P_0=0$。第二列取 $X=v_0 R_0,\ \gamma=T/(S X)$。由 (3)，$S^{1/7}\lesssim R_0\lesssim\sqrt S$，$X\lesssim S$，$S\lesssim T\lesssim S X$。若 $R_0\le S^{2/7}$，固定 $s$ 用 [352 式 (1)](352-the-common-factor-in-inverse-frequencies.md)，再对 $s$ 求和。若 $R_0\ge S^{2/7}$，用 [394 式 (1)](394-the-inverse-column-through-three-eighths.md)，单极点处采用 [442](442-the-spectral-height-in-the-single-residue-bound.md) 的更正。这两种情形都给出
$$
      \mathbb E_1\mathscr A_\pi(c;T R_0)^4
         \lesssim\max\{v_0^2,S^{-3/4}X^2\}+1/(\gamma v_0).            \tag{7}
$$
确实第二种界除以 $S^2$ 后恰为 (7)，第一种界的 $\max(v_0^2,S^{-4/7}X^2)$ 正好等于 $v_0^2$。位置重数由 $g\mid p-p'$ 和层分解控制。权的共用条件按 [369 第 2 节](369-five-nearly-equal-primes-and-two-upper-endpoints.md)，先在同一个归一化矩形把 $m/T,\ell/R_0$ 的帽分开，各位置专有的标量在取范数前按模提出。对偶相位为 $\mathrm e_s(\pm m\overline{v_0\ell})$，$(v_0,st)=1$。一个位置共用的光滑模式只花任意小幂，权不带 $m$ 所表示的原左补积。此处 $m$ 是对偶求和指标。

将 (7) 的四次根乘 $\gamma^{1/2-\theta}/\sqrt{v_0}$。由 $1/2-\theta>1/4$，相对费用的指数至多
$$
   \boxed{\displaystyle B+\tfrac12(r_0-3\sigma/8)_+
    =(.25-\sigma)_++\max\{E_0,29\sigma/16-1/2\}\le-.0001.}           \tag{8}
$$
等式直接用 $r_0=\sigma-h$ 和 $h=2q+f-1$。$\sigma\ge.25$ 时末界就是 (1)，$\sigma\le.25$ 时用 $E_0+.25-\sigma=q+f/2+\sigma/2-.75$。至此所有谱项有固定正余量。依 353 第 5 节的次序取截断和小幂精度，恢复两次平方及独立区间即得 (2)。

## 5. 复核

运行 `python -B -X utf8 collab/codex/check_485.py`。[程序](check_485.py) 消去 $f,h,r_0,\sigma$ 后用 22 个有理顶点作 770 次仿射检查，另在 16 个顶点核对 $\rho\le.0593$ 的统一条件，直接检验 (8) 等式 13,248 次。[ThreeLeftOneRight.lean](ThreeLeftOneRight.lean) 在实数上核对 (1)、(3)–(6)、(8) 的局部代数，长度单位为 $10^{-6}$，费用另乘 128。7 条定理通过锁定的 Lean 4.36.0 及 Mathlib，公理仅涉及 `propext`、`Quot.sound`、`Classical.choice`。上述解析估计和 (2) 尚未形式化。
