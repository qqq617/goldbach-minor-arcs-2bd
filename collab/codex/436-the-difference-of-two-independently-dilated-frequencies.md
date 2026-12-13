# 两个放大素数不同时的非零差值

## 1. 交叉项估计

保持 [434 式 (1)](434-dilating-the-target-and-the-outer-variable-together.md) 的整盒和 $A,L,P,F_1,H,H_1,C,S$。置
$$
 \begin{gathered}
   R_0=P S/H,\qquad K_*=H_1 S,\qquad
   \theta=7/64,\quad \delta=1-2\theta=25/32,\qquad
   \mathfrak L^2=1+\sqrt{A F_1}/S^2 .
 \end{gathered}
$$
本篇的 $R_0$ 是对偶频率数，与模数中右素数的尺度 $R$ 无关。$a,b\in\mathcal A$ 为**固定的不同素数**，不表示原来算术和的槽。$1\le G\ll F_1$，位置集由
$$
       g\asymp G,\quad (g,ab)=1,\qquad
    s,t\asymp S\ \text{为不整除 } A\text{ 的不同素数},\qquad
                      g\mid s-t
$$
的任意子集给出，每对 $s,t$ 至多有除数个 $g$。在每个位置写 $Q=st,\ B=A g$，所以 $(B,ab Q)=1$。$|j|\asymp J\ll_{\log}S$，先固定 $j$ 的符号。实轴帽 $\psi_1,\psi_2$ 按 434 式 (3) 的约定，令
$$
 k=a h t-b h' s,\qquad
 d_k=\sum_{\substack{h h'\ne0\\a h t-b h' s=k}}
                     \psi_1(h/H)\overline{\psi_2(h'/H)}.
$$
$w_1$ 为正紧区间光滑帽，$w_2$ 同样光滑，考虑
$$
 \mathcal K_{g,s,t}=
   \sum_{j}\sum_{k\ne0} d_k
    \sum_{(c,Q)=1}\frac{S(B k\overline Q,j;c)}{\sqrt Q\,c}
                    w_1(c/C) W(j/J,c/C).                           \tag{1}
$$
此处 $S(m,n;c)$ 为 Kloosterman 和，$W$ 在两归一化坐标上光滑，第一坐标支于固定符号的倍区间，所需有限阶导数至多固定对数幂。允许 $W$ 含 $\widehat w_2(jD_*/c)$。下文的 $\lesssim$ 容许预定任意小的固定幂，固定紧支撑换为对数幂伸缩也可。断言在所列书面谱输入下
$$
 \boxed{\displaystyle
    \sum_{g,s,t}|\mathcal K_{g,s,t}|
       \lesssim S^2\mathfrak L\sqrt S\, H (F_1/G)^\theta\sqrt P .}   \tag{2}
$$
同一 $k$ 的正负号合在 (1) 的一个和内。下文不主张去掉任一符号后仍有 (2)。

## 2. 两尖点展开与固定指标

所有 $h,h'$ 的绝对值比 $s,t$ 小固定幂。模 $s$ 确定 $h$，再确定 $h'$，故 $k\ne0,\ (k,Q)=1$，且每个 $k$ 至多一份。为方便计费，在 $|k|\asymp K_*/D_1,\ D_1\gtrsim1$ 的块上记 $d^{(D_1)}$ 为乘光滑截断后的列。对 $e\mid B$ 有
$$
 \sum_n |d_{e n}^{(D_1)}|^2
             \lesssim H^2\left(\frac1H+\frac1{D_1 e}\right).         \tag{3}
$$
事实上给定 $h$ 后，$h'$ 在长 $O(H/D_1)$ 的至多两个区间，且由 $(b s,e)=1$ 限在模 $e$ 的一类。取 $e=1$ 即一般平方和界。

用 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md) 的两尖点公式与谱归一化。由 $A F_1 H_1=C^2 A/(MN)\asymp_{\log} C^2$，几何变量平方的尺度为
$$
                (G/F_1)(J/S)D_1^{-1}
$$
乘对数幂。高谱尾可以先在每个 $|k|$ 块及符号上截掉，取统一的足够小幂高度。对连续谱和全纯谱，按该文以两次普通谱大筛、(3) 的 $e=1$ 及层外 Hecke 展开处理。$K_*\lesssim S^2$，$(K_*)^{2\theta}\lesssim H$，故 $D_1^{2\theta}$ 由 (3) 支付。对 Maaß 中 $(j,Q)>1$ 的列，多出的 $(A G)^\theta$ 由非单位 $j$ 的比例 $O(1/S)$ 开方支付，此处 $\theta(1+\log_A F_1)<x/2$。$\sqrt J(S/J)^\theta\lesssim\sqrt S$。这些部分均已有 (2)。

其余按 287 式 (4) 写
$$
 R_f(B k)=\sum_{e\mid (B,k)}\mu(e)\lambda_f(B/e) R_f(k/e).
$$
把 $\lambda_f(B/e)$ 合到另一尖点的第一系数上。用 Cauchy 按位置、$e$ 和谱分开两份。对 $e\asymp E$，第一份的平方由 [287 式 (5)](287-the-spectral-bound-for-the-balanced-difference.md) 的固定指标界给
$$
 \lesssim S^2\left(1+\frac{\sqrt{A F_1}}{\sqrt E S^2}\right)
     \le S^2\mathfrak L^2\,\mathcal R(E),\qquad
     \mathcal R(E)=E^{-1/2}+S^2/\sqrt{A F_1}.                        \tag{4}
$$
这里保留了指标除以 $e$ 的节省。第二份是平滑 $j$ 列的层外本征值和乘差值列的谱系数和，两者乘积的平方合计，按 $S^2 J H^2$ 归一，记为 $\mathcal E_E$。两份间的公共核损失 $(F_1/G)^\theta(S/J)^\theta$ 在外，$|k|$ 短块的损失计入 $\mathcal E_E$。下面证明
$$
                    \mathcal R(E)\,\mathcal E_E\lesssim P .         \tag{5}
$$
具体的核分离与合计次序见第 3–5 节。每位置允许 $\tau(B)$ 个 Hecke 除数，但**不可**在把 $g$ 抹去后仍用该计数。

## 3. 大除数、零轴与有符号的核

先取 $e>A^{.070}$。分 $D_1$ 及两个符号，按 [287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md)，合并乘积列的代价在每层、每个 $e$ 用 (3) 后至多
$$
      \lesssim D_1^{2\theta}
         \left(1+\frac{H_1}{D_1 e}\right)
         \left(\frac1H+\frac1{D_1 e}\right)
       \lesssim 1+\frac P e+\frac{H_1}{e^2}.                         \tag{6}
$$
这里已除以 $JH^2$。实轴帽与 $k$ 块的 Bessel 变换先按两原始频率之外的 $j/J,kD_1/K_*$ 作光滑分离，费用如第 2 节。对实际位置合计 (6) 即可。因
$$
      H_1\le A^{.18103+o(1)},\quad
         S^2/\sqrt{A F_1}\le A^{-.0494+o(1)},
$$
(4) 的 $\mathcal R(E)$ 至多 $\lesssim A^{-.035}$，故 (5) 左边至多 $\lesssim A^{.00603}$。

以下设 $e\le A^{.070}$。在保留的 Maaß 低谱上先添回 $h h'=0,\ k\ne0$，两轴单独扣回。每轴上 $k=e n$ 的位置至多 $O(1+H/(D_1 e))$，非空时可去掉 1（允许对数幂），因为 $e$ 与 $a b s t$ 互素且另一频率非零。由 287 式 (7)，其归一费用至多
$$
    \lesssim\frac{D_1^{2\theta}}{H D_1 e}
                \left(1+\frac{H_1}{D_1 e}\right)\lesssim P .
$$
在实际位置合计已够。轴上可能有 $s\mid k$ 或 $t\mid k$，本处的层外要求只加给 $j$。

对添轴后的差值不用 $D_1$ 分块。按 [351 第 4 节](351-keeping-both-signs-through-the-cusp-transform.md) 把低谱 Bessel 积分的变量换回 $c/C$ 的实参数，固定此参数后给 $j$ 独立的光滑帽。由同一谱空间的共同奇偶性，把两个符号放在 $n=k/e$ 一侧。Bessel 核是该文式 (1) 中
$$
      \mathcal J_\tau(\epsilon\Lambda n/Y),\qquad
       Y=P H S/e,\qquad
       \Lambda=\frac{A g\,P H S |j|}{Q c^2}
                            \asymp_{\log}\frac G{F_1}\frac J S .     \tag{7}
$$
这里 $c$ 在实积分内，$\epsilon$ 随 $j$ 的符号选取。将 $j/J$ 以及其余紧坐标的光滑依赖按 351 式 (3) 在变换后分离，导数对 $\Lambda$ 用尺度导数，已在外面支付 $\Lambda^{-\theta}$。上面按 $D_1$ 扣回轴时用的是同一谱高截止下、按块积分后的核。

## 4. 分母 $b s$ 上的变换

因 $a\ne b$，给定 $n$ 后
$$
          h\equiv e n\overline{a t}\pmod{b s}.
$$
这一次要求的是包含 $b$ 的整除式。对 $h$ 作 Poisson，添轴后的系数为
$$
  \frac{H}{b s}\sum_{\ell\in\mathbb Z}
       \mathrm e_{bs}(\ell e\overline{a t}\, n)
               G_{\ell/R_0}(n/Y),                                   \tag{8}
$$
其中
$$
 G_\xi(y)=\int\psi_1(z)
       \overline{\psi_2\left(\frac{a t}{b s}z-\frac{P S}{b s}y\right)}
                    \mathrm e\left(-\xi\,\frac{P S}{b s}z\right)dz .
$$
帽在 $y$ 的整条实轴光滑，支撑及所需导数费用只为对数幂，对 $\xi$ 有任意次衰减。可限 $|\ell|\lesssim R_0$，且 $R_0$ 小于 $s$ 一个固定幂。

先看 $b\nmid\ell$。令 $p=b s,\ x_0\equiv\ell e\overline{a t}\bmod p$。尽管 $p\nmid Q$，[351 式 (2)–(3)](351-keeping-both-signs-through-the-cusp-transform.md) 的证明适用，所用导子是 $p^2 t$。具体地，$(p,t)=1$，取 $x_0 t d'-p z'=1$。矩阵
$$
            \frac1{\sqrt t}
                  \begin{pmatrix}x_0 t&z'\\p t&d't\end{pmatrix}
$$
属于层 $Q=s t$ 的 $W_t$ 左陪集，因为 $Q\mid p t$，$t$ 为正合因子。若与 $p=s$ 的代表比较，乘其逆后各项为整数，左下元是 $t$ 乘 $p d''-s d'$，被 $Q$ 整除。按 [283 式 (3)](283-voronoi-on-the-difference-of-two-frequencies.md)，它把 $-d'/p+i/(p^2t y)$ 送到 $x_0/p+i y$，在竖线上的导数仍为负实数。因此 Mellin 函数方程有同一对 Gamma 因子，反射及双符号消极点的证明也未变。对偶相位为
$$
         \mathrm e_{bs}(\pm m a\overline{\ell e}) ,                  \tag{9}
$$
不含 $t$。这一步若误用 $p Q$，对偶长度会少一个 $b$。

令 $M_*=S R_0 e$。除去原归一化 $H$ 和外部的 $\Lambda^{-\theta}$，对偶长度及 $|m|\asymp T$ 上的系数上界为
$$
 \begin{array}{c|c|c|c}
  \ell&\text{导子}& T_*&\text{每频率系数上界，均再乘 }(T_*/T)^\theta\\ \hline
  b\nmid\ell&b^2s^2 t&M_*&\sqrt S/M_*\\
  \ell=b r\ne0&s^2 t&M_*/P^2&P\sqrt S/M_*\\
  \ell=0&s t&M_*/(P^2 S)&H/(S e)
 \end{array}                                                        \tag{10}
$$
倍数均按尺度理解，$T\lesssim T_*$，超过上端有任意次衰减。确实，长度为导子除以 $Y$，前系数为 $Y/(bs\sqrt{\text{导子}})$。第二行用分母 $s$，相位 $\mathrm e_s(\pm m a\overline{r e})$，同样不含 $t$。第三行是无扭转变换。所有操作均在原旧空间内酉变换，未假设第一系数不为零。

## 5. 对第二个层素数求和，再合计 Hecke 除数

(10) 第三行的长度比 $S$ 小固定幂。用 287 式 (7)，除以 $JH^2$ 后的平方费用至多
$\lesssim H^2 T_* /(S e)^2=H/(P S e)\lesssim1$，因为 $T(T_*/T)^{2\theta}\lesssim T_*$。在实际位置合计已够。

前两行对固定 $e$ 使用 [435 式 (1)](435-an-inverse-phase-with-one-prime-outside-the-level.md)。实际每对 $s,t$ 只有除数个 $g$，以下在第二个 Cauchy 因子内扩大 $t$ 求和。固定 $s$ 后，(9) 及第二行的逆元相位均不含 $t$，系数对 $\ell/R_0,m/T,j/J$ 的光滑部分可以分离为对 $t$ 共用的权。精确地，先在每个归一化紧坐标上用共同 Fourier 基，按 [351 式 (3)](351-keeping-both-signs-through-the-cusp-transform.md) 把高阶导数费用并入系数的任意次衰减。谱、$g$、$t$ 的依赖仅留在这样提出的标量内，可逐模式取绝对值。各模式上再用 $W_t$ 的酉性。$\ell$ 的符号或两个 $m$ 的符号可在变换后分开，但不可在变换前分开 $n$ 的两种符号来使用 (10)。

第一行有 $\lesssim R_0$ 个 $\ell$。按 435 的归一化，乘回平方权得到
$$
   \frac{S T R_0}{M_*^2}(M_*/T)^{2\theta}
                 =\frac{(T/M_*)^\delta}{e}.
$$
若 $T\le b S$，435 式 (1) 首行上界
$\lesssim b+b S/T$，乘回后至多 $\lesssim P/e$，因为 $(S R_0)^\delta\ge S$ 且 $T\gg1$。长列用该式次行，故固定 $e$ 的归一化平方费用至多
$$
       \lesssim \frac P e+\frac{M_*^2}{e S^3}
                  =\frac P e+\frac{R_0^2 e}S .                      \tag{11}
$$
第二行有 $\lesssim R_0/P$ 个非零 $r$，分母中的外素数改成 1。乘回平方权为
$$
     \frac{P^2 S T (R_0/P)}{M_*^2}(T_*/T)^{2\theta}
                    =\frac{(T/T_*)^\delta}{P e}.
$$
由 $P(S R_0/P^2)^\delta\ge S$，短块至多 $\lesssim 1/e$，长块也符合 (11)。两份 $R_0$ 或 $R_0/P$ 均满足 435 的范围。以上长度判断只用了
$$
 \begin{gathered}
   .0809+o(1)\le\log_A R_0\le .0862+o(1),\qquad
     \log_A M_*\le .38622+o(1),\\
   \delta(.22999+.0809)>.23001,\qquad
         .016+\delta(.22999+.0809-.032)>.23001 .
 \end{gathered}
$$

最后变动 $e\asymp E$。在 $E\ll A^{.070}$ 时 $\mathcal R(E)\lesssim E^{-1/2}$。因 $e\mid A g$，每个 $e$ 都可写成一个 $A$ 的正除数乘一个 $\ll F_1$ 的正整数。所以即使把全部 $g$ 合起来，可能的 $e$ 也只有 $\lesssim\min(E,F_1)$ 个。由 (11)
$$
     \mathcal R(E)\mathcal E_E
           \lesssim P + \frac{F_1 R_0^2\sqrt E}S
           \lesssim P .                                             \tag{12}
$$
第二项的指数上界为 $.02403+2(.0862)+.035-.22999=.00144$。这里 (11) 先对每个 $e$ 估计，(12) 才据实付费。合并 (6)、两轴、(10) 的零模式和 (12)，得到 (5)。对二进块与分离模式在范数上合计，代回 (4) 即得 (2)。

## 6. 同一放大素数时不必再用六次矩

若两份放大素数同为 $a$，先把共同的 $a$ 提到 $B$ 中。记 $A'=aA$，在本篇各式把
$$
     A\mapsto A',\qquad (a,b,P)\mapsto(1,1,1),\qquad
       H_1\mapsto H,\qquad R_0\mapsto S/H ,
$$
保留 $F_1,H,C,S,g$。幂指数和导数预算仍以原 $A$ 计。新指标 $B=A'g$，只需 $(B,st)=1$，允许原来的 $a\mid g$。于是 (2) 的右端变为
$$
   S^2(1+\sqrt{A'F_1}/S^2)^{1/2}\sqrt S\,H(F_1/G)^\theta .           \tag{13}
$$
逐项检查如下。

* $A' F_1 H\asymp_{\log} C^2$，(3) 只需 $(s,e)=1$。$\theta(1+\log_A F)<.1138<x/2$，$(HS)^{2\theta}\lesssim H$，故原层短列仍适用。
* (4) 中 $S^2/\sqrt{A'F_1}$ 更小。大除数在 (6) 与 (4) 合计后的第三项指数至多 $.16503-.175<0$。轴的费用至多 1 乘小幂。
* (8) 中 $at$ 变为 $t$，模数变为 $s$，因而 (10) 只留第二和第三行。此时 $\log_A R_0\in[.0649,.0702]$ 至 $o(1)$，$\delta(.22999+.0649)>.23001$，$\log_A M_*\le.37022+o(1)$。零频费用为 $H/(S e)$。在 (12) 中第二项的指数至多 $.02403+2(.0702)+.035-.22999<0$，第一项为 1。这里 $e\mid A'g$ 且 $A'$ 固定，计数仍为 $\lesssim\min(E,F_1)$。

此推导用同一个有符号变换和 [435](435-an-inverse-phase-with-one-prime-outside-the-level.md)，不需要在 $b=1$ 时另外假设短列上有六次矩估计。

## 7. 复验范围

[DilatedDifference.lean](DilatedDifference.lean) 核八条局部命题，含矩阵行列式和陪集的左下元、逆元消去、三种导子对应的长度和系数平方、归一化及指数余量。[check_436.py](check_436.py) 复算 9792 个非轴差值、2304 个轴、3456 个短块计数、1296 个尺度和 14688 个矩阵（4896 个约分）。对 (8) 两帽取 $\exp(-\pi z^2)$ 时用其 Fourier 变换核 2592 例，最大绝对偏差小于 $10^{-14}$。该数值核验只检验 Poisson 的符号和尺度，未检验 Maaß 谱或换层估计。
