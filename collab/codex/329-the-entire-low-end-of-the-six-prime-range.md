# 六素数余项只留最大素数接近四次根的高侧

## 1. 结论与端点

取 [319 第 1 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的**真素数**下段，先按 [310 第 3、5、6 节](310-seven-primes-and-the-two-six-prime-ranges.md) 做薄段、单位中心及分格处理。$A$ 遍历充分大的偶数，$L=\log(2A)$。仍取原窗
$$
 \begin{gathered}
 n\in(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor),\quad
 n=P_xP_yP_zP_tP_u P_w,\quad (n,A)=1,\quad
 \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\\
 b\ \text{为素数},\quad e\le\lfloor A^{1/16}\rfloor,\quad e\ge1,\quad
 (be,A)=1,\quad be>A^{.5495},\quad
 D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be).
 \end{gathered}
$$
以下只在保留格上取代表点，左指数按 $\log n$ 归一，$\pi,\eta,q$ 分别为 $b,e,be$ 对 $\log A$ 的指数。先已去掉 $\min(n,A-n)<A/L^{C_1}$。沿用 [326 式 (1)](326-the-complementary-right-factor.md) 的增量，要求
$$
 \begin{gathered}
 .1336\le x\le y\le z\le t\le u\le w,\quad x+y+z+t+u+w=1,\quad
 u\le.189,\quad t+u+w\le q+.00021,\\
 \nu=x+y+w\ge .52,\quad 3\nu\ge q+1.0079,\quad
 w\ge q/2-.0626,\qquad .5495\le q=\pi+\eta\le .5625 .
 \end{gathered}                                                       \tag{1}
$$
实际尺度换回 $\log A$ 及标签变化只给一致 $o(1)$ 误差。本文证明在所列书面输入下，**$w\le .2365$ 的各格可全部消去**。准确地说，每个整格有
$$
 \boxed{\displaystyle
 \sum H_<(n,P_w)(\log b)\mu(e) D_{be}(n)
                          \ll_J A L^{-J}\qquad(J>0).}                \tag{2}
$$
$H_<$ 如 [318 第 1 节](318-removing-the-upper-six-prime-range.md)。格内要求六枚左素数互异及有序的边界沿 310 处理，各格估计对独立整数区间进行。本文不在新的实指数分界上改变整数窗。

合并 326，在 (1) 中只须保留
$$
       w>.2495,\qquad
       w>.265\quad\text{或}\quad 2.6w+2\pi-\eta>1.5993 .             \tag{3}
$$
这里两行条件要同时满足。$w\le .27118+o(1)$ 仍来自 310。由于 (2) 使用 $\mu(e)$ 的分解，(3) 是对真素数下段的规约，不能在 [325](325-two-rectangles-and-one-half-weight.md) 的整数矩形上直接照搬这个删选。

## 2. 右侧合数选择的延伸

先设 $1.8w+.2\ge q+\eta+.0004$。由 $\eta\ge .0495$ 有 $w\ge .2218$。继续用 326 第 2–4 节，取同一个 $F_0=\lfloor A^{.1615}\rfloor$。该文条件 (4) 即 $\mathcal L(f)$ 现在只要求 $.2218\le w\le .2365$。相同内素数的非零差费用中的额外指数满足
$$
   7/64+f+(2q+f-1)/2-w\le-.0014.
$$
其余常数仍可按 326 第 2 节。完整权的右因子指数 $d_*\le .14$ 用 $P_z$ 以及 $e$ 内置，因 $.1457\le z\le .16$。若 $.14\le d_*\le .162$，用 $P_w$ 和公共模数 $l_0 e$，此时
$$
 d_*+\eta-w\le-.004,\quad
 3w+d_*+\eta+(.5-2w)_++(w+2\pi-2d_*-1)_+\le .9999 .
$$
所以全部可用 [295 式 (6)](295-two-cusp-product.md)，无需 326 的最后一条完整权分支。$w+q+\pi-d_*-1\ge .096$，与 $K$ 之比指数 $w+q-1<-.20$。

合数选择仍是 326 的主段、四槽小段与单素数段。主段第二行的 $B'+d\ge q+.0001$ 直接来自
$B'\ge w+(1-w)/5$ 及 $d\ge w-\eta-.0001$。各行的其余不等式见 [SixLowerSwitch.lean](SixLowerSwitch.lean) 的 `low_six_main_choices`、`low_six_quarter` 与 `low_six_prime_band`。其中 $x+y$ 上界放至 $.3113$，单素数段仍取 305 的 $m=5$，没有把 $x+y$ 与等长格的上界分开使用。前置条件及所用核均同 326，故本节情形有 (2)。

## 3. 从无可用右除数到两份短列

下文设 $1.8w+.2\le q+\eta+.0004$。先在原 $e$ 列上用 319 的第一种分解。记
$$
  T=\min\{(1+w-2q)/3,\ 1-q-1.5w,\ .8(.75-q-w/2)\}-.0001,\quad
  B_0=\nu-\pi-T,\quad C_0=\nu-\pi-.0001.
$$
在此范围 $T=(1+w-2q)/3-.0001$。$B_0\le0$ 或 $e$ 有除数满足 $A^{B_0}\le j\le A^{C_0}$ 的部分已按 319 估计。所用门槛可取 319 中对原代表的值；这里归一化只影响以下带余量的估计。其余 $\mu(e)\ne0$ 时写 $e=j r_0$，其中 $r_0$ 为全部超过 $A^{.0305}$ 的素因子之积，$j<A^{B_0}$。按 319 第 4 节有以下两种。

* $r_0$ 为单素数。
* $r_0$ 是两枚互异素数的乘积，$\nu-\pi\le .03135+o(1)$。另一种 $B_0>.0305$ 必须有 $w>.2704$，已排除。

在 $j,r_0$ 的倍区间及一种分解中，$\mu(e)=\mu(j)\mu(r_0)$。各列的标签比较用 319 第 3 节和 306 第 4 节的有限 Fourier 分离。因此在作 Cauchy 后保留独立的 $r_0$ 权，且 $r_0$ 的素因子数和下界逐标签成立。以下记
$$
 \begin{gathered}
 \xi=\log_A j,\quad\rho=\eta-\xi,\quad f=\nu-\pi-\xi,\quad
 h=2q+f-1,\quad \sigma=y+\rho,\quad r=\sigma-h,\\
 \alpha=\max\{.012,\ 2f+h-\sigma+.0005\},\quad \gamma=f-\alpha,\qquad
 \lambda=\rho\ \text{或}\ .0305
 \end{gathered}                                                       \tag{4}
$$
（按上述两种顺序）。特别地 $f\ge T+o(1)$，且两枚情形 $f\le .03135+o(1)$。真正使用的是独立格和倍区间的共同尺度。

先列出使用的数值结论。将左指数约束减为
$$
 \begin{gathered}
  .5495\le q\le.5625,\quad\rho\le.0625,\quad
 1.8w+.2\le q+.0629,\quad q/2-.0626\le w,\quad
 1+w-2q-.0003\le3f,\\
             f+q-\rho+3y\le1,\qquad f+q-\rho\le w+2y .
 \end{gathered}                                                       \tag{5}
$$
最后两式分别用 $x+4y+w\le1$ 和 $x\le y$。由 (4)–(5) 有 [328 式 (1)](328-the-crossed-right-factor.md) 的全部范围、$2f+h-\sigma-\alpha\le-.0005$、$1.5(q+f)-1+\alpha\le-.05$ 和 $2h+f-\alpha-q\le-.18$。并且
$$
 \begin{split}
 \mathcal C &= 2(x+w)-2\rho-2h-(2f-\alpha+\sigma)
                       -(.5+\gamma/2-2\sigma-\rho)_+\\
        &=2q-\rho-2h+\alpha-\sigma-.5-\gamma/2 .
 \end{split}                                                         \tag{6}
$$
第二行用 $x+w=q+f-\sigma,\ 2\sigma+\rho\le .5+\gamma/2$。下表列出 [328 式 (2)](328-the-crossed-right-factor.md) 中各项减 $\mathcal C$ 的上界。该文的 $T_0,\mathcal I,Z_1$ 仍用原定义。

| 项 | 上界 |
|---|---:|
| $\alpha$ | $-.010$ |
| $3\alpha-\rho$ | $-.0017$ |
| $\mathcal I(2\alpha+r-h)$ | $-.034$ |
| $\mathcal I(3\alpha+r-y)$ | $-.0088$ |
| $Z_1+\theta(T_0-Z_1)_+$，一枚 | $-.050$ |
| 同项，两枚，用 $f\le.03135$ | $-.0098$ |
| $T_0-2\rho+(h-y)_+$ | $-.017$ |
| $T_0+h-\rho+2(f-y)$ | $-.023$ |

每条均为分段线性不等式，证明见 [SixCrossedRange.lean](SixCrossedRange.lean)。两枚时还用该文件最后一条引理保证 $\alpha,\gamma\le .0295$。因此可取辅助素数而不与 $r_0$ 的素因子相碰。

## 4. 第一次平方保留辅助素数

置 $d=P_x P_w,\ p=P_y,\ U_1=d p,\ m=n/U_1,\ l=b j$。暂用 $D,B,N,M,P,R$ 表示 $d,p,U_1,m,l,r_0$ 的尺度，$S=B R,\ C=N R=D S,\ F=N/P,\ H=L^{C_2} P R^2/M$，$C_2$ 可取足够大。$B,S,R,F,H$ 对应 (4) 及 328。$l$ 的合并重数有界，外列是 $l,m$。按 [318 第 3 节](318-removing-the-upper-six-prime-range.md) 以 $a\asymp A^\alpha,\ a\nmid lA$ 的素数平均，再按 $U_1\bmod a$ 分组。对每个 $l$ 可用的 $a$ 数 $\gg A^\alpha/L$，因为 $lA$ 只排除有界枚。用 $P^\natural=A^\alpha$ 表示其尺度。外列及每个 $a$ 的类数在 Cauchy 中由平均分母的平方支付，只费对数幂。所需为任意 $J$ 的界
$$
 \sum_{\substack{l\ge1\\ (l,A)=1}}\omega(l/P)
  \sum_a\sum_i^*\sum_m\psi(m/M)
 \left|\sum_{\substack{U_1,r_0\\U_1\equiv i\bmod a}}
          c_{U_1}\lambda_{r_0} D_{l r_0}(m U_1)\right|^2
                          \ll_J \frac{M N^2}{P} L^{-J}.              \tag{7}
$$
$a\nmid lA$ 始终在 (7) 中。$\omega,\psi$ 为固定光滑大权，$c_{U_1}$ 为三枚左素数标签计数，按需先分部求和。$r_0$ 的权按格有界，$(r_0,A)=1$。左标签均不整除 $A$，且与所有右短因子和 $a$ 互素。

两份 $r_0$ 记为 $e_1,e_2$。核对 [009 第 2 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 在 (7) 的使用。

* 完整周期中 $\delta=(e_1,e_2)=1$ 时，相容条件是 $U_1\equiv U_2\bmod l$。每个 $a$ 类内的单位类方差求和，改为减模 $la$ 的全体单位类均值只会增大。对 $e_1,e_2$ 的倒数和 $\ll1$，$la$ 的分解数有界。由 $P P^\natural/N=A^{-\gamma+o(1)}$，用 [277 第 2 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 的乘性大筛与小导子在单素数 $P_w$ 上的 Siegel–Walfisz。这里对全体 $a$ 合计才用大筛。若 $\delta>1$，中心化的完整周期绝对值用相容计数和中心积控制。每个 $a,l,e_1,e_2$ 的相容对至多 $\ll N(1+N/(a l\delta))$，均值乘 $M\delta/(l e_1 e_2)$，另有每类的中心积，合计后后者用 $1/\varphi(l\delta)$ 和同一倒数和。$\sum_{\delta>1}\sum_{(e_1,e_2)=\delta}1/(e_1 e_2)\lesssim A^{-\lambda}$，$\sum_{e_1,e_2}\delta/(e_1 e_2)\lesssim1$，故相对费用 $\lesssim A^{-\lambda}+P^\natural/F$。
* 两混合及双中心用均值替换的误差照 009。即便不利用 $U_2$ 的指定类，再付 $P^\natural$，混合误差相对界 $P^\natural R\sqrt{NR}/M$ 仍由 (5) 节省固定幂。$a\nmid l$ 可以由 $l$ 全和减 $l=a l'$，在后一项以 $l'$ 作补全，$a$ 是涉及的左积和 $e_i$ 因子的单位。双中心相对费用至多 $\lesssim P^\natural/M$。
* 在真乘积减真周期这一对中去掉 $\delta>1$、相同左积或两份共有左素数。对真乘积，固定 $m$ 和第一左积 $c_0$，从非零 $A-m c_0$ 的除数选 $l,e_1,\delta$，数 $U_2\equiv c_0\bmod a l\delta$，再从第二份差的除数选 $e_2$。若共用左素数 $p_0$，两份与 $l\delta$ 互素，另有 $p_0\mid U_2$。故相对费用 $\lesssim P^\natural/F+A^{-\lambda}+A^{-.1336}$。真周期同上一步的相容计数。此处差不为零是因为各左积大于 1 且与 $A$ 互素。

剩下 $c_0-dp=l f_0\ne0$，$(c_0,dp)=1$，$a\mid f_0$。先在真项和周期内同时去掉 $a^2\mid f_0$，然后在保留 $a\mid f_0$ 时撤掉 $a\nmid l$。前一步数 $dp\equiv c_0\bmod la^2$，后一步 $a$ 可从 $l$ 的素因子选出，再数 $dp\equiv c_0\bmod la$。合计相对费用 $\lesssim P^\natural/F+1/P^\natural$。$e_i$ 在真项中均为对应差的除数，在周期中都按倒数求和。故可写 $f_0=\pm a g,\ (a,g)=1,\ g\asymp G\lesssim F/a$。$(l,A)$ 按 $\sum_{\delta'\mid(l,A)}\mu(\delta')$ 全部展开。此时允许 $l$ 含 $A$ 的因子，因为真格点和其均值仍由两同余的唯一 CRT 类给出。

## 5. 交叉分配与第二次平方

写 $c=c_0 e_2,\ s=p e_1$。由 $(c_0,dp)=1$ 和 $(e_1,e_2)=1$ 以及左右各素因子的大小，单位条件可并成 $(c,ds)=1$。固定 $a,\delta',G$ 和符号，在 $m$ 上 Poisson，提出 $M/(P R^2)$。非零频 $0<|h_1|\le H$ 的有理相位是
$$
      {\rm e}_{c}(A a g h_1\overline{d s}).
$$
负号取共轭。实相位及光滑权按 [284 第 4 节](284-the-balanced-three-prime-window.md) 和 009 第 3 节分离。先对 $h_1/H$ 作光滑分离，给出共同的光滑帽，尾部可用更宽的交叠光滑截断。再对 $p,e_1$ 作混合分部求和与子区间分离，因 $l=(c_0-dp)/(\pm a g)$ 关于 $p$ 单调，在 $l/P$ 的紧支撑上无 $F/(aG)$ 损失。这时只剩与外列无关的 $\lambda_{p,e_1}$，模长有固定对数幂界。指定同余为 $dp\equiv c_0\bmod a g\delta'$。$d$ 在此模数为单位，因为各素因子不整除 $A$ 且比 $a,g$ 大。又 $(a,g\delta')=1$。

每个 $a$ 的目标尺度为 $C^2/a$，因为 (7) 还要合计 $a$。对 $g,c_0,e_2,d$ 作 Cauchy，外位置至多 $O(G C D)$。只将 $p$ 的模 $g\delta'$ 指定类放宽为全体类的平方和，保留 $dp\equiv c_0\bmod a$。这也是保留 $e_2$ 标签的原因。固定 $e_2$，把 $c$ 放宽成 $e_2$ 的所有倍数，保留 $(c,a)=1$，再用非负光滑大权放宽 $c,d$。需要
$$
\begin{split}
 \mathcal W={}&\sum_{\substack{g\asymp G\\(g,a)=1}}\sum_{e_2}
   \sum_{\substack{e_2\mid c\\(c,a d)=1}} w_1(c/C)w_2(d/D)
    \sum_{i\bmod g\delta'}
    \left|\sum_{\substack{p,e_1,\ (p e_1,c)=1\\p\equiv i\bmod g\delta'\\
                              d p e_2\equiv c\bmod a}}
       \lambda_{p,e_1}
       \sum_{h_1\ne0}\psi_1(h_1/H)
            {\rm e}_c(A a g h_1\overline{d p e_1})\right|^2 ,\\
 \mathcal D={}&\frac{(C^2/a)^2}{G C D}
                        =\frac{D^2 S^3}{G a^2},\qquad
       \mathcal W/\mathcal D\lesssim A^{-.0004}.
\end{split}                                                          \tag{8}
$$
$\sum_{e_2}$ 仍是相应一枚或两枚素数的标签，并保留 $(e_2,A)=1$。$c_0$ 放宽前的标签重数有界，合并后没有任意选择 $e_2$ 的逆元类。

展开内列为 $s=p e_1,\ t=p'e'_1,\ k=h_1t-h_2s$。有 $ag\mid p-p'$。$k=0$ 时每对 $s,t$ 至多 $O(H(s,t)/S)$ 组频率，合计 $\lesssim S H$，因为 $\sum_{s,t\ll S}(s,t)\lesssim S^2$。每个 $c$ 有 $O(D/a)$ 个相应 $d$，而 $\sum_{e_2}\#\{c:e_2\mid c\}\ll C$。故相对费用
$$
          \lesssim \frac{a G^2 H}S\lesssim\frac{F^2 H}{a S}
                     \le A^{-.0005+o(1)}.
$$

## 6. 补全与最终指数

$k\ne0$ 时在 $d\equiv c\overline{p e_2}\bmod a$ 上补全，取 $d\equiv a z\bmod c$，得到
$$
 \frac{D}{a c}\sum_{j'\in\mathbb Z}
       \widehat w_2(j'D/(a c))\,{\rm e}_a(j'\overline{p e_2})\,
                              S(A g k\overline{st},j';c).           \tag{9}
$$
取 $p'$ 替换 $p$ 也相同。注意 $e_2$ 在加性相位的分母里且 $e_2\mid c$。固定 $e_2$ 时位置数 $\lesssim S^2/a$，包括 $p=p'$，因为 $aG\lesssim F\ll B$。$j'=0$ 用 $\sum_{c\asymp C}(Ag k,c)/c\lesssim1$，即使放掉 $e_2\mid c$，相对费用 $\lesssim G R H^2/(D S)$，指数
$$
          \gamma+\rho+2h-q-f\le-.18+.0625 .
$$
对 $j'\ne0$ 按 $|j'|\asymp J\lesssim a S,\ |k|\asymp K\lesssim H S$ 分块，较大的 $J$ 用光滑衰减。由 $(a,e_2)=1$，以 $a_0\mid a$ 容斥 $(c,a)=1$，得到 $a_0 e_2\mid c,\ (st,c)=1$。由 (1)、(4)，$g$ 小于 $p,p'$ 及 $e_i$ 的每个素因子，$a$ 也如此。故符合 328 第 1 节中的全部单位条件。以频率的归一化变量分离光滑权，外部因子为 $D\sqrt{st}/a\asymp DS/a$，Bessel 尺度为
$$
     \frac{\sqrt{A G K J}}{S C}
          \asymp_{\log}
     \left(\frac{aG}{F}\frac{K}{HS}\frac J{aS}\right)^{1/2}.
$$
这是由 $A F H\asymp_{\log} C^2$ 得到。$g\delta'\mid p-p'$ 的进一步限制可在 328 取位置子集时保留。用 328 式 (3) 再合计 $e_2$，相对 (8) 的费用为
$$
 \begin{split}
 &\lesssim\frac{(D S/a)\,R\,(S^2/a)\sqrt{a S}\,H}{D^2 S^3/(G a^2)}
       (F/(aG))^\theta
       \left(1+\frac{\sqrt{A F/a}}{R S^2}\right)^{1/2} A^{E_*/2}\\
 &\lesssim\frac{R F H\sqrt S}{D\sqrt a}
       \left(1+\frac{\sqrt{A F/a}}{R S^2}\right)^{1/2} A^{E_*/2}
       \le A^{(E_*-\mathcal C)/2+o(1)}
       \le A^{-.00085+o(1)}.
 \end{split}                                                         \tag{10}
$$
因 $\theta<1$，取 $G$ 的上端即可。由 (8) 开平方合计所有 $a,\delta'$、分解模式和倍区间，可在 (7) 保留任意对数精度。由第一次 Cauchy 得 (2)，进而得到 (3)。本次没有对偶数 $A$ 取平均。

## 7. 复验和合计时的次序

令 $\mathcal V_6$ 是 319 第 1 节真素数和 $\mathcal U^{\rm pr}_{6,<}$ 先经 310 的删选，再按本文 (1)、(3) 保留的整格之和。以原 $d_1,\ldots,d_5$ 标签计数，或等价地将升序格乘 $5!$，$W$ 不参与这五枚的排列。权仍取 318 中 $H_<$ 乘原 $(\log b)\mu(e)$。依 318、325 及本文的书面推导，
$$
 I(A)=2\mathcal H_4(A)+\mathcal G_4(A)/3+\mathcal V_6(A)/60
                                        +O(A L^{-1/2}).
$$
这里先用 318 的真素数形式，在四枚部分单独使用 325。不能在一组真素数格中同时假定 320 的半权及本篇对 $\mu$ 的素因子限制。

在仓库根执行 `python -B -X utf8 collab/codex/check_329.py`。两轮复编共通过 35 条局部 Lean 声明，分别是 326 与本文第 2 节的 16 条和 328 与本文第 3–6 节的 19 条。另有 327 的 10 条单独复编。式 (9) 的 CRT 相位核对通过 20501 个样本，其中 $a\mid j'$ 有 3752 个，$(c_0,e_2)>1$ 有 6333 个，$j'<0$ 有 10012 个。整数网格抽查通过 106555 组，其中 29935 组也检查了两素数分支。抽查不用于填补连续参数，连续的实数不等式见 [SixCrossedRange.lean](SixCrossedRange.lean)。解析变换、谱界和对充分大整数的结论均未形式化。
