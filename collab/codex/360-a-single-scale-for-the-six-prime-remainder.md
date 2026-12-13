# 六素数余项只留 $x+2\rho>.269228$

## 1. 用逐层估计去掉第一列的损失

保留 [353 式 (16)](353-the-six-prime-range-after-the-signed-transform.md) 中的原整数窗、中心、素性、权、排序及物理格选择。特别地 $A$ 逐个取充分大的偶数，$L=\log(2A)$，
$$
 \begin{gathered}
  n=P_xP_yP_zP_tP_uP_w,\quad
           \lfloor A^{63/64}\rfloor<n<A-\lfloor A^{63/64}\rfloor,\\
  \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\quad
        1\le e\le\lfloor A^{1/16}\rfloor,\qquad(nbe,A)=1 .
 \end{gathered}
$$
$b$ 是素数，$e=j_0 r$ 有唯一的大素因子 $r$，保留 $\mu(e)$。左指数 $x\le y\le z\le t\le u\le w$ 按 $\log n$ 归一化，右列 $\pi,\eta,\rho$ 分别是 $b,e,r$ 的 $\log_A$。记
$$
 q=\pi+\eta,\quad\nu=x+y+w,\quad
 \sigma=x+2\rho,\quad f=\nu-q+\rho,\quad h=2q+f-1,\quad
 r_0=\sigma-h,\quad E_0=q+f/2+3\sigma/2-1.
$$
本篇的书面结论为：在 353 余下的六素数格中，若
$$
                        \boxed{\sigma\le .269228,}                    \tag{1}
$$
则每一整格对任意固定 $J>0$ 有
$$
   \sum H_<(n,P_w)(\log b)\mu(e)
      \left(\mathbf1_{be\mid A-n}
             -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                      \ll_J A L^{-J}.                               \tag{2}
$$
沿用 353 的 $\lesssim$，指定小幂损失在使用余量后取到充分小。

确实，沿 353 第 2–5 节，所有已省固定幂的模式不变。在 $a=d_1=1$ 的长列单位模式，第一列的固定位置有
$$
    Q=s t'\asymp S^2,\qquad g\asymp G,\quad G\ll F,\quad
    (g,Q)=1,\quad J_1\lesssim g S,\qquad 4f\le\sigma-.0135 .
$$
$(g,Q)=1$ 由 [350 第 2 节](350-two-fourth-moments-for-the-six-prime-range.md) 保证。由 [359 式 (5)](359-the-periodic-fourth-moment-at-one-level.md)，在**每一个**位置有
$\langle\mathscr P_\pi^4\rangle_Q\lesssim1$，包含旧空间中全部 $D\mid Q/C$。用 353 的实际位置数 $\lesssim S^2$，得 $\mathbb E_1\mathscr P_\pi^4\lesssim1$。这样在 353 式 (12) 可取 $P_1=0$。第二列仍固定 $s$ 扩大 $t'$ 族，用 353 式 (15)；没有在扩大的族上再对第一列计数。

由于前一步已有 $x\ge.13938,\ \rho>.05625$，故 $\sigma>.25$。于是 353 式 (4) 费用的相对指数至多
$$
 \begin{aligned}
   \mathcal C_* &=
       E_0+\tfrac12(r_0-2\sigma/7)_+\\
     &=\boxed{\displaystyle
       \max\left(\frac{q+\nu+3x+7\rho-2}{2},
                       \frac{13\sigma}{7}-\frac12\right)} .         \tag{3}
 \end{aligned}
$$
第二分支里 $q,f$ 全部消去。连续谱、全纯谱原费用的指数至多 $E_0$，因而也受 (3) 控制。

## 2. 只检查一个组合即可

记
$$
       D=1-\nu-3x=(z-x)+(t-x)+(u-x)\ge0 .
$$
则 $y-x\le D/3$，且
$$
       1=5x+w+(y-x)+D\le5x+.27118+4D/3,\qquad
       -2E_0=D+(.5625-q)+7(.0625-\rho) .                           \tag{4}
$$
在 (1) 下若 $E_0>-.000005$，则 $D<.00001$ 且 $\rho>.0624985$，由第一式得 $x>.14576$，与 (1) 矛盾。第二分支在 (1) 下也至多 $-.000005$。故由 353 所列的截断、两次平方及完整周期估计的恢复次序即得 (2)。

另一方面，由 [329 式 (3)](329-the-entire-low-end-of-the-six-prime-range.md) 和 $\pi\le.5,\ \eta\ge\rho$ 有 $2.6w\ge .5993+\rho$。这里 $w>.265$ 的情形也显然成立。用 $w\le1-5x$ 得
$$
        13\sigma\le 2.0007+25\rho .
$$
故只要 $\rho\le.05997$ 就必在 (1) 中。剩余格满足
$$
 \boxed{\displaystyle
   \rho>.05997,\quad \log_A j_0<.00253,\quad
    .144228<x<.14929,\quad w>.25356,\quad
          .269228<\sigma\le 3.5632/13 .}                            \tag{5}
$$
这里 $13(.269228)=3.499964$，$2.0007+25(.05997)=3.49995$。保持此前的格代表约定，不将 $o(1)$ 的偏差作为固定节省使用。

将 (1) 中的整格估去，记仍保留 353 原有选择再要求 $\sigma>.269228$ 的部分为 $\mathcal V_6^{(360)}$，包括原 $5!$ 重数。于是有书面余式
$$
 \boxed{\displaystyle
 I(A)=2\mathcal H_4^{(344)}(A)
               +\mathcal V_6^{(360)}(A)/60+O(A L^{-1/2}).}          \tag{6}
$$
在 $x=y=z=t=u=.146,\ w=.27,\ \pi=.5,\ \eta=\rho=.0625$ 时，$E_0=0,\ \sigma=.271$，(3) 仍有正费用 $.0032857\ldots$。四素数项未动。

## 3. 下一步需要的逆元列估计

用这里的 $\rho$ 表示右素因子的指数，另用 $R$ 表示下式**逆元标签**的长度，应用时 $R=S/H=A^{r_0+o(1)}$。设 $s,t'\asymp S$ 平方自由且互素，$v$ 平方自由且 $(v,s t')=1$。取
$$
   S^{2/7}\lesssim R\lesssim\sqrt S,\quad X=vR\lesssim S,\qquad
   S\lesssim T\lesssim S X,\quad Q=s t',\\
   c_m=H_1(m/T)\sum_{\substack{0<|j|\lesssim R\\(j,s)=1}}
                             z_j\,\mathrm e_s(\pm m\overline{v j}) .
$$
其中 $|z_j|\le1$，谱高、光滑帽如 [352](352-the-common-factor-in-inverse-frequencies.md)。优先尝试的目标是
$$
 \boxed{\displaystyle
    \sum_{s,t'}\left\langle\mathscr A_\pi(c;T R)^4\right\rangle_Q
       \lesssim S\left(\max(S v^2,S^{5/17}X^2)+\frac{S^2 R}{T}\right).} \tag{7}
$$
这里允许要求 $z_j$ 对两层共用，并在使用时先按 351 第 4 节的归一化变量分离光滑模式。与 352 不同，可以同时用 $s,t'$ 的求和。初步的依据是 338 式 (4) 中分子含 $\bar s$，在换层后若本原层为 $s l$ 且 $v j$ 与它互素，则经该文式 (8) 取逆，分母中的 $s$ 正好抵消。高次合数、旧形式、连续谱、谱高和各层共用条件还须证明。

若能在所需族上使用 (7)，则 (3) 中的 $2/7$ 换成 $6/17$，第二分支为
$$
       (2-3/17)\sigma-\tfrac12\le-.00017
$$
由 (5) 得到。第一分支 $E_0$ 仍可能取零。届时还要处理 (4) 中三项均接近零的窄带。(7) 仅为目标，(1)–(6) 未使用它。

## 4. 复验

运行 `python -B -X utf8 collab/codex/check_360.py`。[脚本](check_360.py) 以有理数检查 3,888 组参数，3,586 组在 (1) 中，其中 2,600 组未被 353 式 (1) 第一行覆盖。302 组仍在 (1) 外。比例仅说明抽样构造。

[SingleLevelRange.lean](SingleLevelRange.lean) 与依赖一起在锁定 Lean 4.36.0 及 Mathlib 下通过 34 条局部定理，本次新增 6 条。无警告，公理仅用 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括 (3)–(5) 的连续不等式及假定新阈值后第二分支的计算。未形式化 359 的谱界、(2)、(6) 或 (7)。
