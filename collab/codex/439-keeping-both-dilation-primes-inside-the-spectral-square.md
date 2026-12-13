# 两枚放大素数一起留在谱平方内

## 1. 参数及结论

在 [436](436-the-difference-of-two-independently-dilated-frequencies.md) 中对固定的 $a,b$ 作变换，最后按绝对值合计 $O(P^2)$ 对。本篇把不同 $a,b$ 的差值当作**同一列**。为便于改变尺度，取如下参数。大参数 $A$ 为正整数，$L=\log(2A)$，$\lesssim$ 容许任意预定的小幂，$\asymp_{\log}$ 容许固定对数幂。所有量及其倒数为 $A$ 的固定幂以内。写
$$
 \begin{gathered}
   H_1=P H,\quad R_0=P S/H,\quad K_*=S H_1,\quad
   \theta=7/64,\quad d_*=1-2\theta=25/32,\quad \omega=1-4\theta=9/16,\\
   C^2\asymp_{\log} A F_* H_1,\quad
   \mathfrak L^2=1+\sqrt{A F_*}/S^2,\qquad
   \mathcal R(E)=\min(1,E^{-1/2}+S^2/\sqrt{A F_*}).
 \end{gathered}
$$
$P,S$ 至少是正固定幂，$H,F_*\gg1$。假设
$$
       H_1<S,\quad F_*<S,\quad P^2<H,\quad
                    (S H_1)^{2\theta}\lesssim H_1 .                 \tag{1}
$$
严格不等式要求固定幂余量。$\mathcal A$ 是 $(P,2P]$ 中不整除 $A$ 的素数的任意子集。$\mathcal I$ 为两两不交的 $\mathcal A$ 子集构成的族，允许单元素或整个 $\mathcal A$。$g\asymp G,\ 1\ll G\ll F_*$。每个 $g$ 可选一个大小 $\lesssim1$ 的子族 $\mathcal I_g$，所用的每个 $I\in\mathcal I_g$ 内所有素数均不整除 $g$。再取与 $A$ 互素的不同素数 $s,t\asymp S,\ g\mid s-t$，允许从这些位置中任选子集。

令 $\mathcal K_{g,s,t;I}$ 采用 [436 式 (1)](436-the-difference-of-two-independently-dilated-frequencies.md) 的两尖点归一化，$Q=s t,\ B=A g,\ 1/2\le J\ll_{\log} S$，把该式的 $d_k$ 换成
$$
 d_k(I)=
   \sum_{\substack{a,b\in I\\a\ne b}}\zeta_{a,b}
       \sum_{\substack{h h'\ne0\\a h t-b h' s=k}}
                 \psi_1(h/H)\overline{\psi_2(h'/H)} .                \tag{2}
$$
$|\zeta_{a,b}|\le1$ 对所有位置共用。两实轴帽和其余光滑权按 436，允许统一的对数幂伸缩和固定阶导数费用。$k$ 的两个符号必须保留为同一和，$j$ 可先定符号。定义
$$
 \begin{aligned}
 \mathcal B^2=1
   &+\frac{P^{2+2\theta}}H+\frac{P^2}{R_0^\omega}\\
   &+\sup_{E\ge1}\mathcal R(E)
             \min\left(\frac{H_1}{E^2},\frac{F_* R_0^2 E}S\right).
 \end{aligned}                                                       \tag{3}
$$
在 [438](438-a-smooth-first-column-and-arbitrary-second-coefficients.md)、[436](436-the-difference-of-two-independently-dilated-frequencies.md)、[353 式 (7)](353-the-six-prime-range-after-the-signed-transform.md) 的书面输入下，证明
$$
 \boxed{\displaystyle
   \sum_{g,s,t}\sum_{I\in\mathcal I_g}|\mathcal K_{g,s,t;I}|
       \lesssim S^2\sqrt S\, H_1 (F_*/G)^\theta
                             \mathfrak L\,\mathcal B .}               \tag{4}
$$
右端对块 $I$ 不再付 $\#\mathcal I$。同一放大素数的部分不含在 (2) 中。

## 2. 在谱展开前不拆有序对

把 $a h,b h'$ 记成 $n_1,n_2$。$|n_i|\ll_{\log} H_1$，由 (1)，$k=n_1 t-n_2 s$ 唯一确定非零的 $n_1,n_2$，先模 $s$ 再代回。故 $k\ne0,\ (k,Q)=1$，重数只有除数级。令 $\Delta=K_*/K$，在 $|k|\asymp K$ 上对 $e\mid B$ 有
$$
          \sum_{|e n|\asymp K}|d_{e n}(I)|^2
         \lesssim H_1^2\left(H_1^{-1}+(\Delta e)^{-1}\right) .       \tag{5}
$$
给定 $n_1$ 后 $n_2$ 在长 $\ll K/S$ 的至多两段中，模 $e$ 的类已定。

按 [287 第 2 节](287-the-spectral-bound-for-the-balanced-difference.md)、436 第 2 节截高，处理连续谱、全纯谱、Maaß 谱中 $(j,Q)>1$ 的项。用 (5) 在 $e=1$ 的估计及 $(S H_1)^{2\theta}\lesssim H_1$ 支付 $\Delta^{2\theta}$。非单位 $j$ 只须 $(A G)^\theta\lesssim \sqrt S\,\mathfrak L$，由后者至少 $(A F_*)^{1/8}$ 即得。计位置时每对 $s,t$ 有除数个 $g$，每个 $g$ 所用的 $I$ 也只有小幂个。余下用 287 式 (4) 的 Hecke 除数 $e\mid B$，$e\asymp E$。固定指标一份的平方上界为
$$
       \lesssim S^2\mathfrak L^2\mathcal R(E) .
$$
另一份即 [436 第 2 节](436-the-difference-of-two-independently-dilated-frequencies.md) 的 $\mathcal E_E$，本篇按 $S^2 J H_1^2$ 归一，仍在外面提出
$(F_*/G)^\theta(S/J)^\theta$。由 (5) 和 287 式 (7)，逐个实际位置对 $|k|$ 块分离后有
$$
 \mathcal E_E\lesssim
 \sup_{\Delta\gtrsim1}\Delta^{2\theta}
       (1+H_1/(\Delta E))(H_1^{-1}+(\Delta E)^{-1})
                 \lesssim 1+H_1/E^2 .                               \tag{6}
$$
在最短块使用 $\Delta\ll_{\log} S H_1$。下面给第二个上界，最后逐个 $E$ 取较小者。两种估计都只在同一低位 Maaß 谱截高上操作。

## 3. 添轴的费用

在此谱和中添回 $h h'=0,\ k\ne0$。由于同一轴上有一枚放大素数不出现在差值中，不能把 (5) 用到轴上。取 $h=0$，对每对 $a,b$ 分别估计。因 $(e,s b)=1$，在 $|k|\asymp K$ 上有 $h'=e m,\ |m|\asymp Y=H/(\Delta e)$，$k/e=-s b m$。非空时 $Y\gg_{\log}1$。按 436 的分离，$\Delta^\theta$ 以外只剩光滑帽。

用 [285 式 (6)](285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) 对 $R_f(s b m)$ 作旧形式展开，并保留同一层外本征值和。设本原层 $C_0\mid s t,\ D_0=s t/C_0$，旧缩放 $D_1\mid D_0$。因 $t>|m|$ 且 $t\ne b,s$，非零时 $D_1\mid s$。在本原归一化下，指标为 $(s/D_1)b|m|$。$s/D_1=s$ 时与 $b m$ 互素，若 $s\mid C_0$ 则 $|\lambda_\pi(s)|\le1$，否则 $s\mid D_0$，$s^{2\theta}$ 可由 $D_1/D_0$ 支付。$D_1=s$ 时无需此步。再按
$$
   \lambda_\pi(b m)=\lambda_\pi(b)\lambda_\pi(m)
                          -\mathbf1_{b\mid m}\lambda_\pi(m/b)
$$
对正指标提出 $b$。故由 [353 式 (7)](353-the-six-prime-range-after-the-signed-transform.md) 的本原低位光滑四次矩，在旧空间平方权计入后，$m$ 列的第四范数至多 $\lesssim P^\theta\sqrt Y$。具体地，先在固定的 $C_0,D_1$ 项中将 $(D_1/D_0)^{1/2}$ 放入该列，再用 $w_\pi$ 作四次矩权。负指标只改变奇偶因子。$j$ 列同理按该式得 $\lesssim\sqrt J$，剔除非单位 $j$ 的费用也在此内，因为 $J\ll_{\log}S$，非空时 $J\gg S$，逐个用 $|\lambda_\pi(j)|\lesssim J^\theta$ 和 $\sum w_\pi\lesssim1$ 即可。两列用 Cauchy 后，平方费用至多 $\lesssim J P^{2\theta}Y$。

按三角不等式合计至多 $O(P^2)$ 对，计回 $\Delta^{2\theta}$，除以 $J H_1^2$ 得
$$
          \lesssim \frac{P^{2+2\theta}}{H e}\Delta^{2\theta-1}
                    \lesssim \frac{P^{2+2\theta}}H .                 \tag{7}
$$
在实际位置合计即可。另一轴交换两枚素数。

## 4. 先在变换后的列上合计 $a,b$

按 [436 第 3–4 节](436-the-difference-of-two-independently-dilated-frequencies.md) 恢复有符号核，换回 $c/C$ 的实积分，先不在 $k$ 上截块。对每对 $a,b$ 用该文式 (7)–(10)。所需导子为 $b^2s^2t,\ s^2t,\ st$，列已除以 $H$，故还要除以 $P$。写
$$
      M_*=S R_0 e,\qquad M_2=M_*/P^2,\qquad M_3=M_2/S .
$$
对每一行在绝对值 $T$ 的对偶块上按 $a/P,b/P,\ell/R_0,m/T,j/J$ 作共同光滑分离。整数的互素、整除以及 $a\ne b,\ a,b\in I$ 全部留在系数内。436 式 (8) 的 $G_\xi$ 对 $a/P,b/P$ 有同样的固定阶导数控制，因为两者在固定正紧区间，支撑在 $z,y$ 方向至多为对数幂，关于 $\xi$ 的衰减可任意提高。[351 式 (3)](351-keeping-both-signs-through-the-cusp-transform.md) 同样允许正紧区间内的导子倍率随 $b/P$ 改变。对偶侧的相位不作光滑分离。每个模式的谱、$g,t$ 依赖仅在提出的有界标量里。前两行的 Atkin–Lehner 算子都是 $W_t$，第三行是 $W_{st}$，与 $a,b$ 无关。

在第二个 Cauchy 因子内固定 $e$ 和 $s$，由 $g\mid s-t$，每对 $s,t$ 只付除数级重数。把 $I$ 放宽到整个 $\mathcal I$ 中与 $e$ 互素的块，意思是每个 $a\in I$ 都与 $e$ 互素。每块可放宽到所有 $t$，在共同模式上用 [438 式 (1)](438-a-smooth-first-column-and-arbitrary-second-coefficients.md)，然后合计**各块的二范数平方**。同一 $s$ 上 $e$ 非单位的位置本来就没有。以下权 $z_{a,b,\ell}$ 模长至多 1，可以随 $e,s$ 改变。

**$b\nmid\ell$。** 取 $0<|\ell|\lesssim R_0$，由 (1) 可取 $|\ell|<s$，形成列
$$
  C_I(m)=\sum_{\substack{a,b\in I,\ a\ne b\\(\ell,bs)=1}}
             z_{a,b,\ell}\ \mathrm e_{bs}(m a\overline{e\ell}) .
$$
则
$$
     \sum_I\sum_{|m|\asymp T}|C_I(m)|^2
           \lesssim T P^2 R_0
               \min(P^2 R_0,1+P^2 S/T).                            \tag{8}
$$
第一界由项数给出。第二界中，相位分数的既约分母是 $b s$。不同分数在圆周上的距离至少为常数乘 $1/(P^2 S)$，因为两个分母均含 $s$。相同分数要求同一 $b$ 并且
$a\ell'\equiv a'\ell\bmod s$。固定 $a,\ell'$ 后有 $\lesssim1$ 个可能的 $a'\ell$，因为 $P R_0=P^2 S/H<S$ 小固定幂。非零乘积再按除数计。即使 $\ell$ 是 $a$ 的倍数也被计入。故合计各块的碰撞对数至多 $\lesssim P^2 R_0$。对相同频率先合并，再用加性大筛即得 (8)。也可直接展开平方，对不同频率之差用几何和界及 $2|u v|\le |u|^2+|v|^2$，按间距数各距离段，只多付对数幂。

**$\ell=b r\ne0$。** 此时 $|r|\lesssim R_0/P$，相位是 $\mathrm e_s(m a\overline{e r})$。先对 $b$ 合计，付至多 $O(P)$。每块在 $a,r$ 上的碰撞计数合计至多 $\lesssim R_0$，因为 $P(R_0/P)=R_0<S$。故同样的列满足
$$
      \sum_I\sum_{|m|\asymp T}|C_I(m)|^2
           \lesssim T P^2 R_0\min(R_0,1+S/T).                       \tag{9}
$$
(8)–(9) 用了 $I$ 两两不交。它们不要求变换前的 $\zeta_{a,b}$ 有乘积结构。

**$\ell=0$。** 可直接在实际位置每对按绝对值求和。$M_3=e S/(P H)$ 可能大于 $S$，此处保留乘积大筛的长列项。436 式 (10) 的第三行及 287 式 (7) 给归一费用
$$
     \lesssim P^2\frac{H^2}{S^2 e^2}M_3(1+M_3/S)
                  =\frac{H_1}{S e}+\frac1S\lesssim1 .               \tag{10}
$$
这里仍用 $T(M_3/T)^{2\theta}\lesssim M_3$，长端有任意次衰减。

## 5. 两次长度比较

在 (8) 乘回 $S/(P^2 M_*^2)$ 和 $(M_*/T)^{2\theta}$，在 (9) 乘回 $S/M_*^2$ 和 $(M_2/T)^{2\theta}$。用 438 式 (1) 后，两行在固定 $e$ 的归一平方和上都给出
$$
     \lesssim \frac1e (T/M_i)^{d_*}
             (1+T^2/S^3)\min(D_i,1+B_i S/T),\qquad
     \begin{array}{c|ccc}
      i&M_i&D_i&B_i\\\hline
      1&M_*&P^2 R_0&P^2\\
      2&M_2&R_0&1
     \end{array}                                                     \tag{11}
$$
其中 $T\lesssim M_i$，更长处按任意次衰减。两行均有 $B_i S/M_i=P^2/(R_0 e)\lesssim1$，由 $H_1<S$。故带 $T^2/S^3$ 的部分只须取 $T=M_i$，至多 $\lesssim R_0^2 e/S$。其余部分用
$$
  (T/M_i)^{d_*}\min(D_i,B_i S/T)
       \le D_i^{1-d_*}(B_i S/M_i)^{d_*}
       \le (P^2/R_0^\omega)\,e^{-d_*}.
$$
因此每个 $e$ 的费用至多
$$
            \lesssim \frac{1+P^2/R_0^\omega}{e}
                                  +\frac{R_0^2 e}S .                \tag{12}
$$
即使放宽了 $t$，原来 $e\mid A g$ 的可能取值仍只有 $\lesssim\min(E,F_*)$ 个。由 (7)、(10)、(12) 得
$$
           \mathcal E_E\lesssim
           1+P^{2+2\theta}/H+P^2/R_0^\omega+ F_* R_0^2 E/S .
$$
这与 (6) 取小，再乘 $\mathcal R(E)$，即得 (3) 的上界。最后用 $\sqrt J(S/J)^\theta\lesssim\sqrt S$，对二进块和模式合计，得到 (4)。

## 6. 可用于连续参数的形式

写 $(\sigma,\alpha,h,u)=\log_A(S,P,H,F_*)$，$h_1=h+\alpha,\ r=\sigma+\alpha-h$。则 $\mathcal B^2$ 的指数至多
$$
 \boxed{\displaystyle
 \max\left(0,\ (2+2\theta)\alpha-h,\ 2\alpha-\omega r,\
       \frac{h_1+5u+10r-5\sigma}{6},\
       \frac{h_1+2u+4r-2\sigma}{3}
              -\left(\frac{1+u}2-2\sigma\right)_+\right).}          \tag{13}
$$
事实上令 $D=F_* R_0^2/S$，分别用
$$
 E^{-1/2}\min(H_1/E^2,D E)\le H_1^{1/6}D^{5/6},
       \qquad \min(H_1/E^2,D E)\le H_1^{1/3}D^{2/3}.
$$
将 $\mathcal R(E)$ 上界为 $E^{-1/2}+\min(1,S^2/\sqrt{A F_*})$ 即得。平衡点上 $\gamma=0,\alpha=.016,\ u=.024$，对应 $r=.081,\ h_1=.181$，(13) 等于 0。也就是说，在这里两枚不同的放大素数合计后可在 [437 式 (9)](437-the-balanced-four-prime-box-by-simultaneous-dilation.md) 去掉 $P^{3/2}$。

## 7. 局部复验

[PairedDilations.lean](PairedDilations.lean) 的六条定理核对分数之差、轴与零模式费用、两种有扭转的归一化、(11)–(13) 的线性不等式。[check_439.py](check_439.py) 核 37440 个有理频率、4960 个有序异标签碰撞、35880 个圆周间隔、60 个合并计数、660 个归一化及 38400 次指数比较。不含谱估计的形式化。
