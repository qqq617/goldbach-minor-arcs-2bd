# 右侧素数分拆的三个判据

## 1. 目的与记号

取 [390 第 1 节](390-returning-to-the-right-prime-on-a-product-interval.md) 的四或五枚左素数、右端素数 $b$ 和 $e\le\lfloor A^{1/16}\rfloor$，左积为 $n$。逐个充分大的偶数 $A$，$L=\log(2A)$，$n,A-n\ge A/L^{C_0}$，代表点按 $\log n$ 归一左指数，按 $\log A$ 归一右指数。保留
$$
  .529\le q=\pi+\eta\le.5625,\qquad
      \pi=\log_A b\le.5,\quad \eta=\log_A e\le.0625 .
$$
仍用原整数区间、单位条件及 $D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$。下面要将 [379 式 (2)](379-keeping-the-split-pair-in-the-five-prime-correction.md) 中右侧的粗糙合数分组，特别是处理
$$
       (x,y,z,w;\pi,\eta)=(.15,.16,.29,.40;.50,.0625)
$$
附近。目标为物理整格带原有分列区间、对数权和 $\mu(e)$ 的中心化和 $\ll_J A L^{-J}$，$J>0$ 任意。以下先给出三个可独立使用的书面判据。所有实数不等式只用于选择整格估计，允许尺度及代表点间有一致 $o(1)$。

## 2. 先处理完整权

设左边有一枚指数为 $y$ 的素数，$.13938\le y\le.1884$。取
$$
   T=\min(y,\pi/3),\qquad
   F_0=\lfloor A^{T-.0003}\rfloor,\qquad z_0=\exp(L/\log^2(2L)).
$$
则可在目标精度内将真素数 $b$ 的指标换为
$$
 \boxed{\displaystyle
  -\mathbf1_{\substack{b\ {\rm squarefree,\ composite}\\
             P^-(b)>z_0,\ P^+(b)<b/F_0}}
                \sum_{l_0\mid b,\ l_0\le F_0}\mu(l_0) .}             \tag{1}
$$
每个合数上能选 $b=D V$，$d=\log_A D$ 满足
$$
              T-.0005\le d\le\pi/2                                \tag{2}
$$
至一致的 $o(1)$。当 $y$ 接近 $.16$ 时，这里需要比 390 更大的完整权上限。

确实 $F_0^3<b$。按 390 第 2 节展开粗糙条件和完整除数和，有限容斥后 $b=l_* k$，$t=\log_A l_*\le T-.00025$，$k$ 为光滑列。用该文式 (3) 前两行取短素数 $y$ 及
$$
              r=\begin{cases}0,&t+\eta+.0002\le y,\\
                              \eta,&t+\eta+.0002>y.\end{cases}
$$
有 $y+r-t-\eta\ge.0002$，$H_0/K$ 指数 $q+y+r-1\le-.1866$，$y+q\le.7509$。完整周期、混合项、删公因子和真平移上的约分均照 390。$r=0$ 时 [295](295-two-cusp-product.md) 的指数仍由 390 式 (4) 首行支付；$r=\eta$ 时只须
$$
 \max(3y+4\eta+t,\ .5+y+2\eta+t,\ 4y+5\eta-t,\
                               .5+2y+3\eta-t)\le .9957 .
$$
前两项用 $t\le 1/6$，后两项用 $t>y-\eta-.0002$ 即得。因此完整权估计合格。删平方因子和选 $D$ 的最小前缀或其补因子按 390 第 3 节。保留 (1) 的负号、除数和及粗糙条件，在第一次 Cauchy 前分离，跨列比较、前缀末位及除数标签按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 处理。

## 3. 一枚右内除数

已在 (1) 中分出二或三列 $be=l r_0 s_0$，$s_0$ 平方自由。记
$\beta=\log_A(N R),\ \sigma=\log_A S$，$N$ 是一枚或两枚左素数的乘积尺度，$R,S$ 是 $r_0,s_0$ 的尺度。沿用 [389 第 1 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的分列条件。以下足以给目标精度
$$
 \boxed{\displaystyle
    0\le\sigma\le.25,\quad
    \beta+\sigma\ge q+.00015,\quad
    2\beta+\sigma\le.9998,\quad \beta+q\le.995 .}                    \tag{3}
$$
尤其允许 $r_0=e$。当 $s_0=D e$ 时按 389 第 1 节处理 $(D,e)>1$ 的真项及中心后再用。

若 $\beta+q+4\sigma+7/96+4(.25-\sigma)/3\le1.9998$，用 [307 式 (3)](307-triples-through-17-over-32.md)。否则令 $f=\beta+\sigma-q,\ h=\beta+\sigma+q-1$。使用旧谱项失效直接得到
$$
     2h-\sigma>2(1.9998-7/96)-2-7\sigma-8(.25-\sigma)/3>.10 .
$$
并且
$$
   3f-\sigma < 6\beta+14\sigma+4(.25-\sigma)-3(1.9998-7/96)
          \le3(.9998)+11(.25)-3(1.9998-7/96)<0 .
$$
故可用 389 式 (1)。未加最后一个正部时其谱项最多 $.995+1$，加上所取的线性项后变成 $1+62\sigma/17+2(.25-\sigma)\le 1+62/68$。又 $2\beta+q+2\sigma\le.9998+.5625+.25$，$\log_A N+q\le.995$。这就证得 (3)。

## 4. 只标记一枚左素数

现写 $be=l r$ 为已经分离的两列，权有固定次除数幂及对数幂包络。左短积只有一枚指数 $s$ 的素数，令 $f=s-\log_A l$。下列条件足以给目标精度
$$
 \boxed{\begin{gathered}
    .1873\le s\le.279,\quad f\ge.00015,\qquad
         3f+2q-s\le.9998,\\
        q+f+1.5s\le.9998,\qquad q+1.25f+s/2\le.7498 .
 \end{gathered}}                                                    \tag{4}
$$
这里允许 $r$ 比所标素数长。证明沿 [326 第 2 节](326-the-complementary-right-factor.md)，核对扩大区间后的数字。取 $h=2q+f-1$，则
$$
  .058\le h,\quad f\le.074,\quad
    q+f\le.614,\quad 2f+h-s\le-.0002,\quad 2h-q\le-.15 .
$$
故首次平方的完整周期、非单位的删项平方和、大公因子、混合项与重复标签均有该节所需的界。其中 $l$ 在与左素数同尺度比较时小固定幂，混合指数 $1.5(q+f)-1<0$。第二次平方前先在所有指定类取平方和，再按该节的 $d_0=1$ 合并右侧的两份因子。用 [284 式 (7)](284-the-balanced-three-prime-window.md)，上界中的 $2f+h-s$ 和 $2h-q$ 支付对角与补全零频。同素数的非零项及 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md) 所给不同素数项分别满足
$$
 \begin{aligned}
 q+f+1.5s+7/64+f+h/2-s&\le.979,\\
 q+f+1.5s+(.25+f/4-s)_+
       +\max(0,(10s-27h)/134,(20s-67h)/134)&\le.9998 .
 \end{aligned}                                                      \tag{5}
$$
同素数的非零差为所标素数乘 $h_1-h_2$。在尺度比 $D'=HS/K$ 处，非零差只有 $O(H/D')$ 个，故其二范数至多 $\lesssim H^{3/2}/\sqrt{D'}$，可以支付 $(D')^{7/64}$。这一步不必额外要求 $(HS)^{7/32}\lesssim H$；在不同素数一项中 301 也已去掉该限制。

第二行将 301 的最小值放宽，上式允许 $10s>27h$。各线性分量由 (4) 推出，连续不等式的核查见后文。频率权及比较条件按 326 在两次放宽以前分离。三项判据各自保留整个单位中心。

[SplitCriteria.lean](SplitCriteria.lean) 给出以上连续不等式的局部证明，与 [399 第 5 节](399-retaining-the-larger-factor-in-the-correction.md) 一起复验。
