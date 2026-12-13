# 短素数至 $A^{.13835}$ 与四素数上段

## 1. 得到的范围

沿用 [335 第 1 节](335-the-short-prime-through-13392.md) 的 $A,N,M,B,P$、真素数 $p,b$、右除数 $e$、中心 $D_{be}(pm)$ 和分列权。保留 $\lfloor A^{111/256}\rfloor<b\le\lfloor A^{1/2}\rfloor$，$1\le e\le\lfloor A^{1/16}\rfloor$，$(be,A)=1$，$p\nmid A$。在原区间切分以后的独立物理格，记 $x,\pi,\eta$ 为 $p,b,e$ 的代表指数，$q=\pi+\eta$。左边按 $\log(pm)$ 归一化导致的 $o(1)$ 按 335 处理。用 $L=\log(2A)$。

使用前文及 [338](338-small-denominators-in-the-inverse-twist.md)、[339](339-a-fourth-moment-after-raising-the-level.md) 的书面估计，在
$$
 \boxed{\, .13392\le x,\qquad .547\le q\le .5625,\qquad
                      7x+\eta/2\le .9997\,}                          \tag{1}
$$
对每个充分大的偶数、任意固定 $J>0$ 有
$$
       \sum_{p,m,b,e}\alpha_m\beta_b\lambda_e D_{be}(pm)
                       \ll_J A L^{-J}.                              \tag{2}
$$
与 335 及 [303 式 (2)](303-the-short-prime-and-the-middle-pair.md) 合用，整个原右窗只要 $.1336\le x\le .13835$ 即可。因为 $7(.13835)+.0625/2=.9997$，而 $2(.547)+6(.13835)+7/96<1.9997$。因此 [337 式 (6)](337-lifting-the-unit-before-enlargement.md) 中 $\mathcal C_4^\natural$ 的整格现在可全部消去。文末说明对其他两项的处理次序。这里的解析步骤尚未接入冻结命题。

## 2. 两次平方中只需加强一处

记 $\theta=7/64$。按 335 第 2–3 节安排两次平方及辅助素数，仍写
$$
  S=N^2,\quad F=N/P,\quad H=L^4 P B^2/M,\quad R=S/H,\qquad
       f=x-\eta,\quad h=x+\pi+q-1,\quad r=2x-h.
$$
$T_0=L^{C_0}$ 表示 335 的辅助素数尺度，在下文中与对偶列的长度 $T$ 区分。有
$$
 \begin{gathered}
      .047\le\eta\le.0625,\quad .4845\le\pi\le.5,\quad
      .13392\le x<.13946,\quad .07142\le f<.09246,\\
      .1654\le h\le.201,\quad
      x/2\le r\le x-.0315,\quad r-f=1-2\pi\ge0 .
 \end{gathered}                                                        \tag{3}
$$
$h$ 上端用 $7x+\eta/2\le .9997$ 与 $h=x+2\pi+\eta-1$。$PT_0/N$ 及 $BP/M$ 有幂节省，$R/N$ 有幂节省，$H>N$，$K_0^{2\theta}/H\lesssim1$，其中 $K_0\asymp_{\log} HS$。小素数 $a,a'\asymp T_0$ 的选择数、完整周期大筛、共同素因子的删除、二色分组、Poisson 及实相位分离保持 335 的论证。

固定 $g\asymp G,\ 1\le G\ll F/T_0$，由 $p_1-p_2=\pm e a g,\ p_3-p_4=\pm e'a'g$ 得
$$
  s=p_1p_2,\quad t=p_3p_4,\qquad u=p_1p_3,\quad r_0=p_2p_4,\qquad
     k=a t h_1-a' s h_2,\quad r_0 u=st .
$$
两色给 $(u,r_0)=1$。335 式 (7) 对 $s=t,k=0$ 给 $L^{O(1)} B^2/(A T_0)$，其对数幂与 $C_0$ 无关。其他零差值如该文，费用 $\lesssim H/S$。$k\ne0$ 的补全零频为 $\lesssim H^2/B$，指数 $\le-.098$。

若两份共有一枚或两枚素数而 $k\ne0$，仍用 335 第 4 节，先把指标列 $k$ 置于 $g k$。这里修正 335 最初稿的一处不当上界。$|\lambda_\omega(Ag/v)|$ 单用逐形式界一般要付 $(Ag/v)^\theta$，不能无条件写 $A^\theta$。改为在稀疏列上只对 $A$ 反演，因
$$
             gK\lesssim FHS\lesssim S^2,\qquad f+h-2x=2\pi-1 ,
$$
大筛长度足够，稀疏列的二范数不变。写 $\gamma=\log_A G$，在 $0\le\gamma\le f$ 两种相对指数为
$$
 \begin{aligned}
  3x+q-1+\theta-x+(h-x)/2+\theta(f-\gamma)&\le-.0118,\\
  3x+q-1+\theta+\gamma-2x+h/2+\theta(f-\gamma)&\le-.0135 .
 \end{aligned}
$$
本篇只需改进四枚互异且补全频率也非零的情况。

## 3. 保留投影大小的平方和

对四枚互异沿用 [334 式 (1)–(4)](334-two-auxiliary-primes-in-the-difference.md)，$Q=st$，$g,a,a'$ 在谱估计前已固定。每个 $s$ 最多 $\lesssim S/G$ 种 $t$，因 $p_3\equiv p_4\bmod g$，$G\ll N$。总位置数 $\lesssim S^2/G^2$。每个位置只需固定的除数个附加标签。记 $J_0$ 为 $|j|$ 的二进尺度，$K$ 为 $|k|$ 的尺度，$D'=K_0/K\gtrsim1$，$d=\log_A D'$。若 $a=a'$，先把 $a$ 并入 $Ag$，把两频率的差都除以 $a$，不改变 $D'$ 的尺度。后文的 $A^{o(1)}$ 费用容纳此操作。

**固定指标。** 连续、全纯谱由 334 的两次一般谱大筛及 $K_0^{2\theta}\lesssim H$ 直接估计，所需相对指数至多 $3x+q-1+\theta f<-.008$。对 Maaß 谱取层外 Hecke 除数 $v\mid Ag$（等辅助素数时 $v\mid Aga$）。补全指标写 $j=b' j_1,\ b'\mid Q^\infty,\ (j_1,Q)=1$，取 $J_1=J_0/b'$。以 $Y_*=S^4/(AF)$，$D_0=\min(D',\max(1,Y_*))$。在 Cauchy 分出的第一列按 [336 式 (5)](336-a-variable-quotient-on-the-second-index.md) 和 [Pascadi 引理 G 式 (3.28)](https://arxiv.org/html/2404.04239#S3.SS4)，有
$$
 \frac1{b'}\sum_\omega D_0^{2\theta_\omega}
    |R_{\omega|W_{r_0}}(b' n_*)|^2
    \lesssim 1+Y_*^{-1/2},\qquad n_*=(Ag)/v\ \text{或}\ (Aga)/v.
                                                                    \tag{4}
$$
这里 $\theta_\omega$ 在例外谱为虚参数绝对值，在其余谱为 0。加权参数取 $\max(1,D_0/b'^2)$。当 $Y_*\ge1$ 时右边在使用 $4\theta<1$ 以前为
$\min(D_0,b'^2)^{2\theta}(1/b'+Y_*^{-1/2})$，当 $Y_*<1$ 时直接用无权界。在容许小幂内，Bessel 权所余为
$(F/G)^\theta(S/J_0)^\theta(D'/D_0)^\theta$。这一步仍在原层 $Q$ 做。

**另一列。** 记 334 式 (4) 的归一化平方和为 $E_{s,t}$。取
$$
          \beta=D'v,\qquad z=\log_A\beta\ge d,\qquad Y=K/v .
$$
对固定 $s,v$ 及共同的短列尺度，定义 $\mathcal E=(G/S)\sum_t E_{s,t}$，这里仅在实际的 $t$ 集上求和。每位置的 $b'$ 只有除数个选择，按 $J_1$ 的二进尺度合并，同 334 在共同归一化变量作 Fourier 分离。$b'J_1=J_0$，故 (4) 的 $b'$ 与短列缩短相消。$v$ 对固定的 $g$ 总共只有除数个，$b'$ 不进入变换后的逆元分母。$J_1$ 再除掉 $a'$ 幂的步骤与 334 第 3 节相同。

* $Y\le S$ 时有 $\mathcal E\lesssim1/H$。$Y>S$ 时有逐层及放宽 $t$ 的两个界
$$
       \mathcal E\lesssim 1/\beta+H/\beta^2,\qquad
       \mathcal E\lesssim G(1/\beta+R/N).                             \tag{5}
$$
具体用 334 式 (6)–(9) 和式 (9) 后的最后一个层平均界，**不**代入该文 (1) 的数值，亦不预先支付 $D'^{2\theta}$。所用条件是 $H<S$ 有幂余量、$R\ll N$ 有幂余量、$R^2/S\le R/N$、$S=N^2$、$a,a'$ 只为对数幂。$Y>S$ 保证 $\beta\lesssim H$。
* 另设
$$
    z_0=2\pi+\eta/2-1,\qquad \beta\le A^{z_0},\qquad X=R\beta .
$$
此处 $z_0$ 是一个实指数，与其他篇的粗糙数截点无关。由 (3)
$$
  0<.0002\le z_0\le .03125\le x/2,\qquad
                  r+z_0=x-\eta/2 .
$$
故满足 339 式 (1)，特别有 $X\ll N$ 的固定幂余量。此时有新的界
$$
              \mathcal E\lesssim
                 \frac1\beta+\sqrt{\frac G N}\,R+\frac{R^2}N .       \tag{6}
$$

为证明 (6)，按 334 第 3 节把第二列提升到 $Q'=a' st$（$a'=1$ 时无需提升），对差值补轴、在一类上 Poisson 后作 283 的尖点变换。补轴、零模式及短于 $S$ 的块总费用 $\lesssim1/\beta$。其余的块按 334 式 (9) 在 $m\asymp T,\ S\lesssim T\lesssim S R\beta$ 上使用，每块的前因子是 $(T/M_*)^{1-2\theta}/\beta\lesssim1/\beta$，$M_*\asymp_{\log} S R\beta$。此处的相位在 334 式 (8)，以 $d'=(\ell v,a's)$ 记其约分因子，为
$$
              \mathrm e_{a's/d'}\!\left(\pm m\,a\overline{\ell v}\right).
$$
由 $|\ell|\lesssim R$、$(v,st)=1$，$d'$ 只可能是 $1,a'$。若须写 $\ell=a'\ell_1$，可把 $a'$ 移入 $v$，新 $v$ 仍与 $st$ 及约分后的分母互素。其余取 $r$ 标签为 $\ell$。实数比例、核和二进帽的共同 Fourier 分离按 334，固定 $s,v$ 后逆元列对 $t$ 共用。这正是 339 的 $p=a's/d',\ q_0=a's$，内列的 $W_{Q'/p}$ 用酉性去掉。按真实投影使用 339 式 (2)，每块费用至多
$$
         \frac1\beta\left(\sqrt{G X^2/N}+\frac RN(1+T/S)\right).
$$
合计即为 (6)。特别是 $G$ 较小时还保留 (5)，不以 $\sqrt G$ 代替 $G$ 去控制任意加性误差。

## 4. 合计全部尺度

写
$$
 \Delta=2-2q-6x,\quad y_*=8x-1-f=7x+\eta-1,\qquad
       \mathfrak c=(-y_*)_+/2,\quad
       \mathfrak d(z)=2\theta(z-(y_*)_+)_+ .
$$
沿 335 式 (9)，乘回几何因子、按 $g$ 取 $O(G)$ 个值，用投影计数及 (4) 作 Cauchy，非零补全模式相对 335 式 (5) 的费用至多
$$
       \lesssim \frac{S H}B (F/G)^\theta
         \left(1+Y_*^{-1/2}\right)^{1/2}
                (D'/D_0)^\theta \sqrt{\mathcal E} .                \tag{7}
$$
确切地说，谱和的两份平方根恢复后有
$(S^2/G^2)\sqrt S H$ 乘 (7) 中从 $(F/G)^\theta$ 开始的诸项。再乘 $B\sqrt S\,G$ 除以 $B^2 S^2/G$ 即为 (7)。这里 $\mathcal E$ 取各分离块、$s$ 及 $v$ 的一致上界，$\sqrt{J_0}(S/J_0)^\theta\lesssim\sqrt S$ 已使用。第一因子平方的指数为 $-\Delta$。

$Y\le S$ 时只需 $d\le h+2x$，平方指数至多
$$
                f+2\theta(h+2x)-h+\mathfrak c-\Delta\le-.061 .
$$
若 $Y>S$，剩余指数只须用 $z$ 估计。首先有
$$
 (F/G)^{2\theta}\mathcal E\lesssim
 \begin{cases}
       A^{f-z_0},&z\le z_0,\\
       F/\beta+\min(F R/N,F H/\beta^2),&z\ge z_0 .
 \end{cases}                                                        \tag{8}
$$
第二行由 (5) 即得。第一行用恒等式
$$
 f-z_0=f/2+r-x/2,\qquad 2r-x=f-2z_0 .
$$
若 $G\le R^2/N$，直接用 (5) 的第二式，则
$(F/G)^{2\theta} G\lesssim F^{1/2}(R^2/N)^{1/2}$，因为 $2\theta<1/2$ 且 $R^2/N\lesssim F$。若 $G\ge R^2/N$，(6) 中 $R^2/N$ 并入中间项，$1/\beta$ 亦可并入，因为 $R^2\gtrsim N$。此时用 $2\theta<1/2$ 又得 $\lesssim F^{1/2}R/\sqrt N$。

最后两条实数界对 (1) 的所有参数成立
$$
 \begin{aligned}
    \mathfrak c+\mathfrak d(z)+f-\max(z,z_0)-\Delta &\le-.00023,\\
    \mathfrak c+\mathfrak d(z)+f+\min(r-x,h-2z)-\Delta &\le-.0033 .
 \end{aligned}                                                       \tag{9}
$$
第一行最大值取 $z=z_0$。设 $E_0=1-7x-\eta/2\ge.0003$，则 $\Delta-f+z_0=E_0,\ y_*=\eta/2-E_0$。若 $y_*\ge0$，因 $z_0\le\eta/2$ 得 $\mathfrak d(z_0)\le 2\theta E_0$。若 $y_*<0$，则 $\mathfrak c+\mathfrak d(z_0)\le E_0/2$，此时 $E_0>\eta/2\ge.0235$。第二行取 $z=h-x/2$，用 $\Delta-f-r+x=1-7x$。当 $y_*\ge0$，有 $h-x/2-y_*\le1-6.5x$，所以用 $7x\le .9997-.047/2$ 即可。$y_*<0$ 时用 $h-x/2\le x/2+\eta$ 及 $7x\le1-\eta$。有关实数判定均在本篇的局部 Lean 文件中另列。

(7)–(9) 留有统一的幂节省，所有小幂损失先定到其下。对零差值使用 $T_0=L^{C_0}$，其指数 $C_0$ 选到足够支付给定对数精度，完整周期精度再依它选取。按两次 Cauchy 还原即得 (2)。

## 5. 回到原余项

按 [337 式 (6)](337-lifting-the-unit-before-enlargement.md) 的次序，先恢复真素数、原 $\mu(e)$、整数端点及单位中心。此前的薄段已经在各自规定的整体上处理过。对 $\mathcal C_4^\natural$ 有 $q>.5505,\ .13392<x<.13763$，故 $7x+\eta/2<.9947$，由 (1) 完成。对另两项只保留未通过 (1) 及 303 式 (2) 的整格。记所得为 $\mathcal H_4^{(340)}$ 与 $\mathcal V_6^{(340)}$。任一左素数均可被标记为 (2) 的 $p$，其余位置作带除数幂包络的 $m$，排序及特定对数权先如 310 分离。原 337 的 $\mathcal H_4^*$ 是按 335 第 5 节恢复真素数和原权后的版本。本篇没有先在半权或粗糙数表示上作删选。

合计固定对数幂个格，得到书面规约
$$
 \boxed{\displaystyle
       I(A)=2\mathcal H_4^{(340)}(A)
               +\mathcal V_6^{(340)}(A)/60+O(A L^{-1/2}).}           \tag{10}
$$
两项可要求 $x>.13835$。高侧还要求 $7x+\eta/2>.9997$。例如 $x=.134,\ y=.288,\ z=.2885,\ w=.2895,\ \pi=.5,\ \eta=.0625$ 的极限尺度已能处理。仍须证明 (10) 右侧是 $o(A)$。冻结的 2bd154 及二元哥德巴赫猜想均未由此完成。

## 6. 复核

运行 `python -B -X utf8 collab/codex/check_340.py`。[脚本](check_340.py) 核对 39,648 组互反、约分与矩阵参数，含 2,007 组同时有部分和正合因子的分母。对 9,150 个周期均值核对极点的支撑和模长，对 45 个有坏素数或无坏素数的例子核对 339 式 (12) 的整列平方。另有 105 组尺度、591 个折点及内部点，包括第 5 节的例子。实数不等式 (9) 用 [ShortFourth.lean](ShortFourth.lean) 证明，网格不承担从有限点到连续参数的推理。

独立的浮点检查用 $\Delta(z)$ 与 [LMFDB 11.2.a.a 的 $\eta$ 乘积及 Fricke 符号](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/11/2/a/a/) 直接计算两条竖线在加入实位移后的值。840 组测试中归一化差的最大值小于 $4\cdot 10^{-15}$。这不检查 Gamma 核的无穷估计。锁定工具链复编 [RaisedFourth.lean](RaisedFourth.lean) 与 [ShortFourth.lean](ShortFourth.lean) 的 21 条局部定理，公理依赖限于 `propext`、`Classical.choice`、`Quot.sound`。式 (2) 及 (10) 仍属书面推导。
