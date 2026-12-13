# 从积分余式中消去六素数项

## 1. 结论与范围

采用 [369 式 (4)](369-five-nearly-equal-primes-and-two-upper-endpoints.md)，固定 $\delta=.00002$。逐个充分大的偶数 $A$，$L=\log(2A)$。在此前各处所引的书面估计下，本篇给出
$$
 \boxed{\displaystyle
       \mathcal V_6(.00002)(A)\ll A L^{-7/10},\qquad
       I(A)=2\mathcal H_4^{(344)}(A)+O(A L^{-1/2}).}                 \tag{1}
$$
$\mathcal V_6(.00002)$ 取此前薄段与穿界处理后的整格。$\mathcal H_4^{(344)}$ 是 [344 式 (8)](344-the-short-prime-through-13938.md) 中原来的四素数余项，含真素数、整数端点和单位中心，不改动其中任何条件。$I$ 是冻结任务的实部，不对 $A$ 取平均。第一式比第二式的误差稍小，先前已在别处支付的 $O(A L^{-1/2})$ 不计入 $\mathcal V_6(.00002)$。

由 [370 式 (2)](370-an-absolute-estimate-in-a-shrinking-strip.md)，只需在
$$
                        L^{-9/20}<\Delta<.00002                       \tag{2}
$$
内证明对任意固定 $J>0$ 的整格界
$$
  \sum_{\rm 格} H_<(n,P_w)(\log b)\mu(e)
        \left(\mathbf1_{be\mid A-n}
               -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                                  \ll_J A L^{-J}.                   \tag{3}
$$
这里的格仍按 [341 第 1 节](341-two-right-factors-and-the-smallest-left-prime.md)、[350 第 1 节](350-two-fourth-moments-for-the-six-prime-range.md) 取，采用同一实际标签的代表。只按**整格代表**选取 (2)，未把新的斜边放进算术求和。其余步骤按 369 的先后次序进行。

## 2. 只需量化无共同标签的长列

采用 350 及 [376](376-two-divisor-sums-on-opposite-sides-of-cauchy.md) 的字母。$N=B_1 D,\ F=N/P,\ S=B_1 R^2,\ H=L^{C_0}P R^2/M,\ R_0=S/H$。以下 $\lesssim$ 只在有固定幂余量的项上使用，表示允许任意预定小幂。由 [374 第 5 节](374-a-logarithmic-fourth-moment-of-the-inverse-column.md) 及真实尺度换算，有
$$
 \begin{gathered}
     S^{.304}\le R_0\le S^{.3519},\qquad S>A^{.2707},\\
     \frac{R H\sqrt{F S}}D\ll L^C A^{E_0},\qquad
               E_0=q+f/2+3\sigma/2-1=-\Delta/2 .
 \end{gathered}                                                       \tag{4}
$$
格误差只造成固定对数幂，因为 $MN\asymp_{\log} A$ 且坐标在倍区间内。指数中 $\sigma=x+2\rho,\ f=\nu-q+\rho,\ \nu=x+y+w$，$H$ 的指数为 $h=f+2q-1$。

第一次平方及完整周期照 341 第 2 节。右列 $e=j_0 r$ 只有一枚大素因子 $r$，$l=bj_0$，原外权的分离如 341。完整周期的对数精度先按 (3) 所需指定。真乘积减真周期照 350 第 2 节，不拆 $g$ 与 $A$ 的公因子。对 $\mathfrak t\mid(l,A)$ 先用 376 第 2 节，代价可取任意负对数幂。余下 $\mathfrak t\le\exp((\log L)^3)$ 分别估计。第一次 Poisson 的频率 $h_i$ 可用整个实轴上的光滑帽，去掉 $h_i=0$。第二次 Cauchy 后的目标为相对
$$
                      \mathcal D_G=D^2 B_1 S^2/G
$$
省出任意对数幂，$g\asymp G\ll F$。$j$ 为 350 式 (4) 的 Poisson 指标。两次整数 Poisson 的外侧大权均可从 [277 第 2–3 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 取有 $\exp(-c\sqrt{|x|})$ Fourier 衰减的固定大权，故可用 $H$ 和 $L^{C_1}J_*$ 截断，尾部省任意幂。$p,u_1,v$ 上的总变差及有限 Fourier 展开只付固定对数幂。必要时先固定 $C_0,C_1$，再选其余估计所需的有限导数阶数。

下列项均有固定幂余量。

* $k=0$、$j=0$、$p=p'$、共用两枚右素数及只共用一枚右素数，按 350 第 2–3 节。这些估计使用 (2) 所在的整个原窗口。
* 其余位置中，连续谱按 376 第 4 节。有 $Q=s t'\asymp S^2,\ J_*=GS,\ K_*=HS$，$(s,t')=(Q,A)=1$。两类尖点谱都作 350 第 3 节的层外 Hecke 展开 $v_0\mid A$，$\mu(v_0)\ne0$。当 $v_0\ge H S^{-.01}$ 时按 [353 式 (6)](353-the-six-prime-range-after-the-signed-transform.md)。这里稍微放宽分界。固定 $h_1$ 后 $h_2$ 至多 $O(1+H/v_0)\ll S^{.01}$ 种，且 $J_1(K/v_0)/Q\lesssim G S^{.01}$。两项一起使原来的平方根费用至多多出 $S^{.01}$，其 $A$ 指数仍小于 $-.007$。
* 对 $v_0<H S^{-.01}$，先合并原 $k$ 的倍区间。按 353 第 3 节只在尖点谱上添回 $h_1 h_2=0,\ k\ne0$，两条轴按该文式 (7)–(8) 另估。全纯情形式 (7) 取 283 的全纯 Fricke 变换，实部 $\theta+\varepsilon$ 的竖线及大参数移线给同一上界，轴上的幂次计算完全相同。对 Maaß 同时使用两种符号，全纯只用同号。
* 按 [377](377-finite-derivative-bounds-for-both-cuspidal-spectra.md) 变换后，有 $d_1=(\ell,s)$。$\ell=0$、$T<S/d_1$、非零 $\ell$ 且 $d_1>1$ 的项用 353 第 4 节的式 (9)–(14)，其余量允许所有辅助截断为充分小的幂。这里 348 式 (6) 的两列大筛及旧空间计算对全纯权同样成立，第一列第四矩还可直接用 [375](375-a-logarithmic-fourth-moment-of-the-periodic-column.md)。

以上各步骤可在各自的固定幂余量内付 $\tau(A)^{O(1)}$。下面不再这样计费。

## 3. 不带任意小幂的主模式

现在 $\ell\ne0,\ d_1=1,\ T\ge S,\ v_0<H S^{-.01}$。取
$$
          M_*=S R_0 v_0,\quad \gamma=T/M_*,\qquad
        R_1=C_3 R_0\max(1,U,\gamma),\qquad X=v_0 R_1 .
$$
$U$ 是 377 第 1 节的频率块，$C_3$ 为充分大的绝对常数。$V,U,\gamma$ 上端可截在 $S^\kappa$，其中固定 $0<\kappa<.0001$，也小到足以使用第 2 节所有固定幂余量。更远的尾部按 377 第 4 节。由 (4)，
$$
           S^{.30}\le R_1\le S^{.3522},\qquad X\le S,\qquad
                            S\le T\le SX .                         \tag{5}
$$
第二列的原始归一化是除以 $H$。先取 377 式 (1)，$\beta=1/8$。变换及共用模式分离后，第一列在 $|j|\asymp J_1$ 带
$\mathrm e_g(\pm j\overline{p v v'})$，第二列在 $|m|\asymp T$ 带
$$
         \sum_{\substack{\ell\ne0,\ |\ell|\ll R_1\\(\ell,s)=1}}
                   z_\ell\,\mathrm e_s(\pm m\overline{v_0\ell}).
$$
两个符号分别固定。$\ell$ 权、$m/T$ 的光滑帽均对位置共用。精确地，先固定对偶尺度和归一化矩形，再把依赖表示、$s/S,t'/S$ 和实积分变量的光滑函数在矩形上展开。离散算术相位不参与求导。若要保留 $\ell/(U R_0)$ 的 Fourier 因子，只需令其成为 $z_\ell$，无需对 $z_\ell$ 取导数。不同层的正合因子算子均在各来源的整个旧空间内酉。按模提出外标量后可用 376 式 (3)。

记第二列为 $c$，定义
$$
                  \mathcal M=\frac1{S^2}\sum_{s,t'}
                       \langle\mathscr A_\pi(c;T R_1)^4\rangle_Q .
$$
除以 $\mathcal D_G$，同 350 式 (5) 的外因子先给
$$
 \frac{S^2}{\mathcal D_G}
    \frac{D\sqrt{Z_1}}g H\sqrt{J_1}
       \ll \frac{R H\sqrt{F S}}D
                        (G/F)^{1/2}(J_1/J_*)^{1/2}.
$$
后两个因子乘 $1+\Lambda^{-\theta}$ 至多固定对数幂。再看 377 式 (1) 的其余部分，新的归一化给
$$
              \frac{\sqrt{S T R_1}}{M_*}
                     =\sqrt{\frac{\gamma R_1}{v_0 R_0}}.
$$
因此第一列及固定指标由 376 式 (3) 估计之后，相对费用可用
$$
 \boxed{\displaystyle
       L^{C} A^{-\Delta/2}\,
        \frac{(V U\max(1,\gamma))^{-D_1}}{\sqrt{v_0}}\,
              \min(1,\gamma)^{3/8}\,\mathcal M^{1/4}.}               \tag{6}
$$
$D_1$ 任意固定且足够大。这里省略了对共用模式的可和权。$R_1/R_0$ 的平方根及 $\gamma>1$ 时的平方根被额外衰减吸收，第一列中的 $B$ 可取 $O(V L^{C_4})$。模式的固定阶范数均可按 377 第 4 节支付。若下段使用任意小幂的估计，谱高的多项式及分离模式的高阶需求可以先对该段单独选择。

## 4. 大小除数与小 $T$

在 (5) 上用 [373 式 (1)](373-a-smaller-lift-for-the-inverse-column.md)，得
$$
  \mathcal M\lesssim v_*^2+\frac{R_1/R_0}{\gamma v_0},
              \qquad v_*=\max(1,v_0 R_1/S^{.3525}).
$$
先用于 $v_0\ge S^{.0001}$ 或 $T<S^{1.29}$ 的部分。若 $\gamma\le1$，(6) 中相关因子至多
$$
     \lesssim \gamma^{3/8}\sqrt{v_*/v_0}
          + \gamma^{1/8} v_0^{-3/4}(R_1/R_0)^{1/4}.                 \tag{7}
$$
$\gamma>1$ 时两项的 $\gamma$ 正幂换成 1 亦可。第一种情形有 $v_*/v_0\le S^{-.0001}$；第二种情形由 (4) 得 $\gamma\le S^{-.014}$。两者都省固定幂。$R_1/R_0$ 的幂由 (6) 支付，或者先把 $\kappa$ 选到所需小幂以内。对该部分再计入 $\tau(A)$ 亦能吸收。

剩下 $v_0<S^{.0001},\ T\ge S^{1.29}$。此处采用 374 式 (1)，第二列的 $\mathcal M^{1/4}$ 只费 $(V L\tau(v_0))^{O(1)}$ 乘固定阶光滑范数。由 (6)，先合计各频率、谱高及对偶尺度，再按 376 式 (4) 合计 $v_0$，得到相对费用
$$
       \ll A^{-\Delta/2}\exp(O(\sqrt L))
                     \ll \exp(-L^{11/20}/3).                        \tag{8}
$$
这里每个有序对在 $\mathcal M$ 中只计一次是必要的。373 式 (1) 的 $\lesssim$ 不能直接推出 (8)。

## 5. 回到原和

对各个 $\mathfrak t$ 使用 (8)，开一次平方根后仍可吸收 $\exp((\log L)^3)$ 份和各 Fourier 分离、$\log b$ 与 $H_<$ 的对数幂。其余各段的完整周期、大 $\mathfrak t$ 尾部和穿界误差分别在其原来的位置处理。完整周期和大 $\mathfrak t$ 尾部均可按所需精度选取；特别是完整周期不再按小 $\mathfrak t$ 重复相加。恢复第一次 Cauchy 即得 (3)。全部格数至多固定对数幂，结合 370 式 (2) 和原 $5!$ 重数，得到 (1)。

到这里，四素数项仍须处理。前面诸篇的解析谱估计与 (1) 是可逐项核查的书面推导。局部 Lean 检查只覆盖所列有限恒等式及指数引理，冻结端点仍须另行证明。

## 6. 复核

装有 `mpmath==1.3.0` 时，在根目录运行 `python -B -X utf8 collab/codex/check_378.py`。[脚本](check_378.py) 在 6,122 个相容类中核对 10,788 项容斥，含 4,300 个 $(l,A)>1$ 的类、3,100 个 $l$ 与右素数不互素的类。另验 36,000 组有理指数，33,589 组落在 (7)，2,411 组使用对数版本。

全纯数值检查取层 30、权十二的 $D^6\Delta(Dz)$，$D\mid30$，使用 [283 的系数递推](check_283.py)。取 $Y=\sqrt{pQ}$，输入帽乘 Bessel 核为 $e^{-2\pi y} J_{11}(4\pi\sqrt{\Lambda y})$。对偶函数为 $e^{-2\pi(\Lambda+z)}I_{11}(4\pi\sqrt{\Lambda z})$。这个例子可直接将两份 $J_{11}$ 的级数与指数相乘后积分，用二项式卷积合并系数。它在无穷远快速衰减，零点带半整数幂。比较 576 组原始与对偶 Fourier 和，其中 384 组改变旧形式的缩放；以 1 和两侧模长的最大值归一化，截断计算最大差小于 $10^{-47}$。这是检查符号和尺度的试验，不用作一致估计或 (1) 的证据。
