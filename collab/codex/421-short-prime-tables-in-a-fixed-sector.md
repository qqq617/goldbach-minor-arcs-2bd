# 固定斜率扇形内的短素数表

## 1. 界中保留扇形的宽度

采用 [419 式 (1)](419-the-sector-selected-by-the-two-right-primes.md) 的整盒、$Z_s^0(c,d),r,i$ 及 $\lesssim$，$0\le\gamma\le .0051$。取预先指定的 $\lambda$，在固定的正紧区间内。令 $\mathcal P$ 为 $s\asymp S,\ s\nmid A$ 的任意互异素数表，$m=\#\mathcal P\ll T$，可含模 $r$ 的类限制。对与 $c,d$ 无关的权 $|b_s|\le1$ 和任意固定 $B_2>0$，以下用 [420](420-an-archimedean-phase-in-the-level-fourth-moment.md)、[351](351-keeping-both-signs-through-the-cusp-transform.md)、[352](352-the-common-factor-in-inverse-frequencies.md)、[388](388-the-fourth-moment-with-a-shared-inner-divisor.md) 的书面解析输入证明
$$
 \boxed{\displaystyle
 \sum_{\substack{c\asymp C,\ d\asymp D_*,\ (c,d)=1\\
                  |d-\lambda c/S|\le L^{B_2}D_*/F}}
      \max_{J'\ \text{整数区间}}
       \left|\sum_{s\in\mathcal P\cap J'} b_s Z_s^0(c,d)\right|^2
           \lesssim \frac{C D_* m H}{F}.}                           \tag{1}
$$
可以在左边再加 $(cd,Ar)=1$。与 [414 式 (1)](414-second-moments-on-short-prime-intervals.md) 相比，这里确实节省扇形的相对宽度 $1/F$。若用固定表，其素数不必连续。每个表可以选自己的 $\lambda$，但一个表内不能让 $\lambda$ 随 $(c,d)$ 变动。空表可略。

## 2. 补全和短块

先去掉最大值，只取一份有界权。以非负光滑大权
$$
      w_1(c/C)\, w_2((d-\lambda c/S)/(D_*/F))
$$
覆盖样本，$w_2$ 按对数幂伸缩。放宽 $d$ 的倍区间限制后仍有 $d\asymp D_*$。以 [419 第 3–4 节](419-the-sector-selected-by-the-two-right-primes.md) 的约定，对 $Y\in\mathbb Z$ 作 Poisson，取非零 $|\ell|,|\ell'|\le H'=H L^{C_2}$。用整条实轴上的光滑截断，$C_2$ 可按帽选得充分大。记 $a=Ar$，
$$
 (Q,k)=
 \begin{cases}
    (ss',\ell s'-\ell's),&s\ne s',\\
    (s,\ell-\ell'),&s=s'.
 \end{cases}
$$
有 $(Q,c)=(Q,a)=1$。对 $d$ 补全后，除 $w_1$ 和两份帽以外为
$$
       \frac{D_*}{F c}\sum_{j\in\mathbb Z}
       \widehat w_2\!\left(\frac{jD_*}{F c}\right)
         {\rm e}(-\lambda j/S)\,S(-a k\overline Q,j;c).              \tag{2}
$$
$|j|\ll_{\log}J_*=F S$。$w_1,w_2$ 均可取二阶 Gevrey，截断精度可高于所需的任意固定幂。下文除以 $C D_*mH/F$。

* $k=0$ 只在相同素数且 $\ell=\ell'$。补全前每个 $c$ 只有 $\ll L^{B_2}D_*/F$ 个 $d$，故比值 $\lesssim1$。
* $k\ne0,\ j=0$ 时 $\sum_{c\asymp C}(ak,c)/c\lesssim1$，比值 $\lesssim mH/C$，指数至多 $-.24237$。
* $kj\ne0,\ s=s'$，照 [295 式 (3)](295-two-cusp-product.md)。在 $|j|\asymp J,\ |k|\asymp K$ 块，令 $K_*=H'$，几何自变量的平方为 $(J/J_*)(K/K_*)$ 乘对数幂尺度的正参数，因 $XC=AF$。由 $\theta=7/64<1/2$，$\sqrt{JK}$ 支付小块损失。每个 $s$ 至多
$$
       \lesssim\frac{D_*}{F}\sqrt S\sqrt{FS}\,H^{3/2}
              (1+\sqrt a/S)^{1/2}(1+F H)^{1/2}.
$$
合计比值 $\lesssim (FH/D_*)(1+\sqrt a/S)^{1/2}$，指数 $f+h-d_*+1/4-x/2\le-.032485$。

以下只看 $s\ne s',\ kj\ne0$。取 $K_*=C_3H'S$，$C_3$ 充分大，按 $j$ 的符号和 $|j|\asymp J$ 分开。将 (2) 的前因子写成 $(D_*/F)\sqrt Q$ 乘两尖点公式的 $1/(\sqrt Q\,c)$。

## 3. 保留 $k$ 的两个符号

用 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 的两尖点公式和层外反演。由 $(a,Q)=1$，只需对 $v\mid a,\ \mu(v)\ne0$，处理 $k=v n$，本原表示 $\pi$ 的固定指标为 $\lambda_\pi(a/v)$。本篇 $v$ 是 Hecke 除数，无关 419 中的右素数。高谱尾可按 $|k|\asymp K$ 和符号先行截去，所有块取同一高度。尺度导数只对光滑权取，$\mathrm e(-\lambda j/S)$ 始终留在 $j$ 列内。按 [351 第 4 节](351-keeping-both-signs-through-the-cusp-transform.md)，可将谱高及共用 Fourier 频率的截点取为任意足够小的幂，固定所需精度后依次选择求导次数及截点。

连续谱和全纯谱仍分 $K$，令 $\Delta=K_*/K$。由 $H'\ll S$，差值的表示重数有界，且给定 $\ell$ 时 $\ell'$ 只有 $O(1+K/S)$ 个选择。故差值列的二范数 $\lesssim H(1/H+1/\Delta)^{1/2}$，限制 $v\mid k$ 也一样。$J_*,K_*\lesssim S^2$，这些谱的层外本征值只付除数级。光滑权如 [414 第 3 节](414-second-moments-on-short-prime-intervals.md) 分离，按 [Pascadi 引理 D、H](https://arxiv.org/html/2404.04239#S3) 用两次普通谱大筛。外部 $(J_*/J)^\theta\Delta^\theta$ 由 $\sqrt J$ 和差值列支付，因 $2\theta(x+h)-h\le-.074568125$。除去 $(D_*/F)\sqrt Q$ 后每对 $\lesssim \sqrt{J_*}\,H$。

对 Maaß 尖点谱，先把 $K$ 块合回。对每个 $k\ne0$ 将变换的积分变量从 $4\pi\sqrt{a|kj|}/(\sqrt Q\,c)$ 换回 $y=c/C$，微分绝对值为 $dy/y$。冻结 $y$，两份 $\widehat\Phi$ 是 $\ell/H',\ell'/H'$ 上跨零的光滑帽，分别去掉零项。几何侧没有额外的 $k$ 截断。按 [Drappeau 引理 4.5](https://arxiv.org/html/1504.05549v3#S4.SS1.SSS3) 及 [351 式 (1)、(11)](351-keeping-both-signs-through-the-cusp-transform.md)，恰可使用
$$
        \mathcal J_\tau(\pm\Lambda k/(H'S)),\qquad
        \Lambda=\frac{a H'S |j|}{Q C^2 y^2}
                      \asymp_{\log} J/J_* .
$$
频率的两个符号共用同一核的正、负两支，整体符号由 $j$ 和 (2) 决定。先按反射奇偶性固定基。在需要尖点变换的列完成变换后，才将 $|j|/J$ 分离，用 [351 式 (3)](351-keeping-both-signs-through-the-cusp-transform.md) 对 $\Lambda\partial_\Lambda$ 的界。对于不作尖点变换的块，用该文式 (1) 的归一化导数界。提出 $(J_*/J)^\theta$ 后，每个 Fourier 模式的 $j$ 列均为
$$
            W(|j|/J)\,\mathrm e(-\lambda j/S).
$$
帽可对 $s'$ 共用。谱和位置依赖的有界标量放在外面，不把含实相位的整个列当作尺度光滑列。

## 4. 固定 $s$ 的差值列

采用 [420 第 1 节](420-an-archimedean-phase-in-the-level-fourth-moment.md) 的旧空间范数及求和 $\langle\ \rangle_Q$。令 $V'=S/H'$，按上节提出 $(J_*/J)^\theta$，用 $\mathscr Q_\pi$ 记按 $H'$ 归一化的差值列范数。对每个固定 $s,v$，有
$$
 \boxed{\displaystyle
    \sum_{s'\in\mathcal P,\ s'\ne s}
             \langle\mathscr Q_\pi^4\rangle_{ss'}
         \lesssim S \max(1,(V')^2/S^{4/7}).}                       \tag{3}
$$
这里需要只放宽 $s'$ 的条件，不能直接使用 [388 式 (1)](388-the-fourth-moment-with-a-shared-inner-divisor.md) 中对两个素数都放宽的结论。

在 388 第 2–3 节取该文的公共因子 $m=1$，频率上界 $H'$。有 $\sqrt S\lesssim H'\lesssim S$。对 $v\ge\sqrt{H'}$，该文式 (2) 后的计数已逐层给出 $\lesssim1$ 的第四矩。$v<\sqrt{H'}$ 时添回两条轴，不添 $k=0$，轴也由同节逐层界处理。对添轴后的列用 [351 式 (12)、(13)](351-keeping-both-signs-through-the-cusp-transform.md)。Poisson 指标记为 $b$，$|b|\lesssim V'$。$b=0$ 时是长度 $\lesssim V'v$ 的光滑列，388 第 3 节的逐层界已够。

$b\ne0$ 时 $(b,s)=1$，因 $s$ 素且 $V'=o(S)$。变换前的相位为 $\mathrm e_s(bv\overline{s'}n)$。正合因子为 $s$，另一因子 $s'$，导子 $s^2s'$。变换后相位为 $\mathrm e_s(\pm n'\overline{v b})$，旧空间取 $W_{s'}$ 不改变范数。令
$$
        M_*=S V' v,\qquad |n'|\asymp U\lesssim M_*,
                       \qquad \beta=U/M_* .
$$
共用帽的分离同 388 第 3 节。由该节式 (4)，余下列除以 $\sqrt{UV'}$ 后须乘的总系数至多 $\lesssim\beta^{1/2-\theta}/\sqrt v$。归一化前的列为
$$
        G(n'/U)\sum_{0<|b|\lesssim V'} z_b
                          \mathrm e_s(\pm n'\overline{v b}),\qquad |z_b|\le1 ,
$$
其中 $G,z_b$ 对 $s'$ 共用，$n'$ 已按符号分开。$U\le S$ 时用 [383 式 (3)](383-the-repeated-prime-and-short-dual-blocks.md) 的逐层证明，归一化第四矩 $\lesssim SV'/U=1/(\beta v)$，乘回系数的四次方后 $\lesssim1$。

$U\ge S$ 时用 [352 式 (1)](352-the-common-factor-in-inverse-frequencies.md)。确有 $S^{1/7}\lesssim V'\lesssim\sqrt S$，$v V'\le S/\sqrt{H'}\lesssim S$，且 $v$ 平方自由并与层互素。固定 $s$ 后，非负的第四矩可放大至全体允许的 $s'$。其和在乘回系数后至多
$$
   \lesssim\frac{\beta^{2-4\theta}}{v^2}
       \left(\max(Sv^2,S^{3/7}(vV')^2)+\frac{S^2 V'}U\right)
      \lesssim S \max(1,(V')^2/S^{4/7}) .
$$
最后一项为 $S\beta^{1-4\theta}/v^3$，$4\theta<1$。合计各块即得 (3)。

## 5. 合计和余量

固定 $v,J,s$，对 $s'\in\mathcal P\setminus\{s\}$ 及谱同时用 $2,4,4$ 次 Hölder。先在每个本原来源的旧空间内 Cauchy，提出 $\sqrt J\,H'$。余下三份依次为

1. 固定指标 $\lambda_\pi(a/v)$ 的二范数。按 [350 第 4 节](350-two-fourth-moments-for-the-six-prime-range.md) 的未缩放提升及 [Pascadi 引理 G](https://arxiv.org/html/2404.04239#S3.SS4)，逐层平方和 $\lesssim 1+\sqrt a/S^2$。此处不放宽 $s'$，合计开方为 $\lesssim \sqrt m\,(1+\sqrt a/S^2)^{1/2}$。
2. $j$ 列除以 $\sqrt J$ 后的四范数。由 [420 式 (1)](420-an-archimedean-phase-in-the-level-fourth-moment.md) 至多 $\lesssim S^{1/4}$，因为 $1+J/S\lesssim F$ 且 $5f-x\le-.02984$。
3. 差值列由 (3) 得四范数 $\lesssim S^{1/4}\max(1,\sqrt{V'/S^{2/7}})$。

用 $\sqrt J(J_*/J)^\theta\lesssim\sqrt{J_*}$，合计 $s$ 只需 $m$。连续谱、全纯谱也够，因为 $m^2\ll m\sqrt{mS}$。连同前因子 $D_*S/F$，不同素数项与目标的比值至多
$$
 \begin{split}
     &\lesssim\frac{\sqrt{mS}\,\sqrt{FS}}{D_*}
        (1+\sqrt a/S^2)^{1/2}\max(1,\sqrt{V'/S^{2/7}})\\
     &\le A^{E+o(1)},\qquad
        E=\tfrac14+\tfrac x2-d_*+\tfrac12(5x/7-h)_+
            \le -187/1400000<-.00013 .                              \tag{4}
 \end{split}
$$
用 $m\ll T=S/F$。中心 $\gamma=0$ 有 $E=-.0075$。两条仿射式的最大值分别为 $-.002355$ 和 $-187/1400000$。因此余量在整个 (1) 的范围内够用。每次取表的一棵二分树，任一子区间分为对数个节点，同层节点的素数总数不超过 $m$。将节点平方的上界相加只损对数幂，得 (1)。此法在不同节点重复使用 (3)，不假定它与表的密度成正比。

## 6. 连续改变扇形宽度，回到 414

令 $1\le G\le F$，$g=\log_A G$，将 (1) 的宽度和右端的 $F$ 改为 $G$。**保留** $XC=AF,\ T=S/F,\ m\ll T$，第三节的外部实积分仍取 $y=c/C$。则 $J_*=GS$，$\Lambda\asymp_{\log}(G/F)(J/J_*)$，所以外部多付 $(F/G)^\theta$。对 $G$ 很小时的光滑大权允许将 $d$ 扩到整个整数轴再补全，$(c,d)=1$ 自动排除 $d=0$，仍只有 $O(L^{B_2}D_*/G)$ 个位置。两种非零谱项的新指数分别为
$$
 \begin{aligned}
   E_{\rm same}(g)&=h-d_*+1/4-x/2+g+\theta(f-g),\\
   E_{\rm diff}(g)&=E-(1/2-\theta)(f-g).
 \end{aligned}                                                       \tag{5}
$$
确实同素数层的根式变为 $(1+G H)^{1/2}$，不同素数项只把 (4) 的 $\sqrt{F S}$ 换成 $\sqrt{G S}$。$j$ 列需要 $(1+J/S)^5\lesssim S$，用 $G\le F$ 即可。对角和 $j=0$ 的相对费用不变。因此在 419 整盒上 (1) 对所有这些宽度同时成立。

再取 $G=1$，用一个固定正斜率并将宽度乘一个常数，即覆盖整个 $d$ 槽。允许 $r\ll\exp(\sqrt L)$，上面出现的 $r$ 或倒数只损任意小幂。此时 Bessel 自变量可带 $A^{o(1)}$，按 351 的约定依次选截断幂即可，$(r,ss')=1$ 仍然成立。把 $\gamma$ 放宽至 $[0,.006]$，仍有 $S^{1/7}\lesssim V'\lesssim\sqrt S$、$2\theta(x+h)-h\le-.073865$、$t+h-x-d_*\le-.24147$。在这一整盒上
$$
  E_{\rm same}(0)<-.0681,\qquad E_{\rm diff}(0)<-.01206,\qquad
  E_{\rm diff}(0)+f+h-t\le-.00809171875.
$$
这给 [414 式 (1)](414-second-moments-on-short-prime-intervals.md) 和该文第 4 节非对角合计的另一条书面证明，允许实轴帽。此时 $J\ll_{\log} S$，420 只需乘积大筛的短段，无需第 3–4 节的换层后函数方程。差值列仍需要 351、352 的输入。此处给出的是另一条推导，未对 414 原有证明的每一项作独立复核。

## 7. 用回实际样本时需要什么

取 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 的不交区间 $I$。如果每个 $I$ 预先给至多 $K$ 个斜率，按 (1) 相加，因 $\sum_I m_I\ll S$，总费用为
$$
              \lesssim K\,CD_*TH .
$$
若只看 $u/v$ 落在 $K$ 个指定相对宽度 $1/F$ 的格内的样本，对每个 $I$ 可取 $\lambda=S u/(v s_I)$ 所在格的代表，扇形放宽一个常数倍。给定 $(c,d)$，因 $u\mid d,\ v\mid c$，仍只有常数种分解。于是这些样本可用该界，除以 $CD_*T^2$ 后为 $\lesssim K H/T$。$K\le A^{.0248}$ 时有一致固定幂节省。

**余下的选择问题。** 整个 $u/v$ 槽按此法需 $O(F)$ 个格。付 $F$ 后的比值为 $F H/T=F^2/V$，中心 $\gamma=0$ 时指数仍为 $+.015$。要省下这一步，不能在求和前去掉 $u\mid d,\ v\mid c$ 而仍将斜率算作固定。保留两个整除条件后，补全核变为 [419 式 (5)](419-the-sector-selected-by-the-two-right-primes.md)，层从 $ss'$ 变为 $uvss'$，$j$ 长度从 $FS$ 变为 $FSR$。因此 (1) 给出了固定实相位的费用，尚未给出 419 式 (2)。

## 8. 局部复验

运行 `python -B -X utf8 collab/codex/check_421.py`。[程序](check_421.py) 检查 2,972 个原相位、824 组移心后的有限 Fourier 补全和 720 组变换后的逆元，其中补全有 416 组 $(a,c)>1$。两套范围各用 32 个有理顶点核对 (4) 的两个分支、(5) 在全宽时的上界及其他费用。将 $\gamma$ 上端改成 $.006$ 后，(4) 的这套上界已有正指数。

锁定 Lean 4.36.0 下 [FixedSector.lean](FixedSector.lean) 的 12 条局部定理通过，所用公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。内容为移心、核参数、对偶列归一化、第四矩的短块项、合计、宽度变化和实参数余量。上述复验未形式化两尖点公式、(3) 的解析估计或 (1)。
