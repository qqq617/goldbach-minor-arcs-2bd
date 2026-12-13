# 五枚接近等尺度的左素数和两个右端点

## 1. 任意固定窄带以外的估计

沿用 [360 式 (6)](360-a-single-scale-for-the-six-prime-remainder.md) 中 $\mathcal V_6^{(360)}$ 的排序、整数窗、物理格及权。仍为逐个充分大的偶数 $A$，$L=\log(2A)$。左侧 $n=P_xP_yP_zP_tP_uP_w$，前五枚的升序指数 $x\le y\le z\le t\le u$ 以及 $w$ 均以 $n$ 为底。右侧 $b$ 为素数，$e=j_0 r$，$r$ 是唯一的大素因子，$\pi,\eta,\rho,\xi$ 分别是 $b,e,r,j_0$ 对 $A$ 的指数，$\rho=\eta-\xi$。所有格代表沿用此前的约定，原始整数端点不移动。
$$
 \begin{gathered}
 q=\pi+\eta,\quad\nu=x+y+w,\quad
 \sigma=x+2\rho,\quad f=\nu-q+\rho,\quad h=2q+f-1,\quad r_0=\sigma-h,\\
 E_0=q+f/2+3\sigma/2-1,\qquad
 \Delta=(z-x)+(t-x)+(u-x)+(.5-\pi)+8(.0625-\eta)+7\xi .
 \end{gathered}
$$
给定任意固定的 $0<\delta\le.00034$，若一个剩余格满足
$$
                          \boxed{\Delta\ge\delta,}                   \tag{1}
$$
则在此前各篇的书面估计下，对每个固定 $J>0$ 有
$$
       \sum H_<(n,P_w)(\log b)\mu(e)
           \left(\mathbf1_{be\mid A-n}
                   -\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                       \ll_{J,\delta} A L^{-J}.                     \tag{2}
$$
此处 $H_<$ 见 [318 第 1 节](318-removing-the-upper-six-prime-range.md)。所有已经分离、按完整范围估计的项仍按原先的次序处理。只在出现 [341 第 1 节](341-two-right-factors-and-the-smallest-left-prime.md) 的唯一大素因子分解以后才检查 $\Delta$。

## 2. 代入两个层因子的平均

由 360 已有 $\rho>.05997,\ \sigma>.269228$。采用 [353 第 2–5 节](353-the-six-prime-range-after-the-signed-transform.md)。相同位置、添回的两条轴、非单位模式、大 Hecke 除数以及短段的估计不变。在 $a=d_1=1$ 的长列单位模式，第一列仍由 [359 式 (5)](359-the-periodic-fourth-moment-at-one-level.md) 逐层处理，故 353 式 (5) 的 $P_1$ 取零。第二列的尺度为
$$
        S=A^{\sigma+o(1)},\quad H=A^{h+o(1)},\quad R_0=S/H,\quad
        v_0\mid A,\quad \mu(v_0)\ne0,\quad v_0\le H,\quad X=v_0 R_0 .
$$
特别有 $R_0\lesssim\sqrt S$，$X\lesssim S$。若 $R_0\le S^{2/7}$，用 352 第 1 节即够。若 $R_0\ge S^{2/7}$，改用 [368 式 (1)](368-averaging-the-inverse-column-over-both-level-factors.md)，取该文 $R=R_0,\ v=v_0$。核对两点。

* 位置 $s=p u_1 v,\ t'=p'u_1' v'$ 在本模式下平方自由且互素，并与 $A$ 互素。固定两者即可按素因子选择标签，$p\ne p'$，$g\mid p-p'$ 只多除数幂。这里 $v$ 是原位置的一枚右素数。$v_0$ 在各个 $s,t'$ 外固定，选择数也至多除数幂。位置的归一化是 $S^{-2}$。
* [351 式 (12)–(13)](351-keeping-both-signs-through-the-cusp-transform.md) 中 $G_{\ell/R_0}$ 的原帽取在整个实轴，$\ell/R_0$ 与 $m/T$ 同作 Fourier 分离。各固定阶导数的界在 $s/S,t'/S$ 上一致。因而分离可以对所有位置在同一归一化矩形用相同的模式，外部系数可随位置及表示而变，逐个模式在 Cauchy 前按模提出。截断到 $|\ell|\lesssim R_0$ 的任意小幂可先按所需导数阶数选取。剩下的整数限制为 $(\ell,s)=1$，相位为 $\mathrm e_s(\pm m\overline{v_0\ell})$，系数正是 368 所要求的共用形式。

于是 $\gamma=T/(S R_0 v_0)\lesssim1$ 时，代替 353 式 (15) 得到
$$
       \mathbb E_1\mathscr A_\pi(c;T R_0)^4
       \lesssim \max(v_0^2,S^{-12/17}X^2)+\frac1{\gamma v_0}.
$$
由 $1/2-\theta>1/4$，在 353 式 (12) 中
$$
 \frac{\gamma^{1/2-\theta}}{\sqrt{v_0}}
       \left(\max(v_0^2,S^{-12/17}X^2)+1/(\gamma v_0)\right)^{1/4}
                    \lesssim \max(1,R_0/S^{6/17})^{1/2}.
$$
故本模式相对指数以及连续谱、全纯谱的相对指数均至多
$$
 \boxed{\displaystyle
 \mathcal C_{**}=E_0+\tfrac12(r_0-6\sigma/17)_+
        =\max\left(-\frac{\Delta}{2},\frac{31\sigma}{17}-\frac12\right).} \tag{3}
$$
第二个等号用 $x+y+z+t+u+w=1$ 及 $\xi=\eta-\rho$。由 360 式 (5)，$13\sigma\le3.5632$，故右端第二项至多 $-.00017$。在 (1) 内两分支均不超过 $-\delta/2$。先把各层小幂损失相对这一固定余量选小，再恢复完整周期、两个平方与物理分格，得 (2)。

## 3. 剩下的整格

记 $\mathcal V_6(\delta)$ 为此前的 $\mathcal V_6^{(360)}$ 加上 $\Delta<\delta$ 的整格限制，计入原 $5!$ 重数。由 (2)，
$$
      \boxed{\displaystyle I(A)=2\mathcal H_4^{(344)}(A)
                  +\frac1{60}\mathcal V_6(\delta)(A)
                       +O_\delta(A L^{-1/2}).}                      \tag{4}
$$
$\mathcal H_4^{(344)}$ 未改动。取 $\delta=.00002$ 时，尚余格必须有
$$
 \begin{gathered}
      u-x<.00002,\qquad .145758<x<.149093,\qquad .254537<w\le.27118,\\
      \pi>.49998,\quad\eta>.0624975,\quad
                   \xi<.000002858,\quad \rho>.06249714,\qquad
      2\sigma/7<r_0<6\sigma/17 .
 \end{gathered}                                                       \tag{5}
$$
前两行用 $\Delta$ 各项非负、$3(y-x)\le(z-x)+(t-x)+(u-x)$、$2.6w\ge.5993+\rho$ 和 $1=x+y+z+t+u+w$。$r_0$ 的下界用 $h\le.18771$，上界用 (3) 两分支之差。

在连续参数上，$\Delta=0$ 迫使
$$
     x=y=z=t=u,\qquad w=1-5x,\qquad
            \pi=.5,\qquad \eta=\rho=.0625 .
$$
这一族非空，例如 $x=.146,\ w=.27$。$x=7/48,\ w=13/48$ 还同时满足 $\nu=q$ 和 $\sigma=w$。这些是尺度等式，不断言存在带精确等号的整数行。(4) 对每个固定 $\delta$ 成立，尚无权令 $\delta$ 任意依赖 $A$。尤其不能从 (5) 的宽度直接推出 $o(A)$。

## 4. 复验

在仓库根目录运行 `python -B -X utf8 collab/codex/check_369.py`。[脚本](check_369.py) 以有理数核对 22,275 组尺度，11,976 组在 (5) 所用窄带之外。18,496 组在 360 式 (3) 的费用非负而本篇式 (3) 为负，3,779 组特意取在等号上。计数反映抽样方式。

[ThinSix.lean](ThinSix.lean) 与依赖在锁定 Lean 4.36.0 及 Mathlib 下通过 39 条局部定理，其中 5 条为新增。无警告，公理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括 (3) 的最大值、固定余量、(5) 和等号的必要条件。未将 (2) 或 (4) 形式化。
