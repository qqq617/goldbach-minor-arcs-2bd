# 两份右因子在外时保留差商同余

## 1. 可用的充分条件

$A$ 逐个取充分大的偶数，$L=\log(2A)$，在 [326 第 2 节](326-the-complementary-right-factor.md) 的独立物理格上取 $d s$ 为一至三枚左素数之积，指定其中一枚为 $s$，剩余左积为 $m$。允许 $d=1$。每枚素数各在子区间内，均大于 $A^{.1336}$ 且不整除 $A$。写右模数为 $l r$，$(lr,A)=1$。$l,r,m$ 上分别允许固定次除数幂及对数幂包络的权，$d,s$ 上取独立的素数区间标签，允许分部求和去掉的对数权。$D,S,M,P,R$ 是 $d,s,m,l,r$ 的尺度，$N=DS,\ NM\asymp_{\log} A$。令
$$
  \begin{gathered}
    \log_A N=\nu,\quad \log_A S=\sigma,\quad
    \log_A R=\rho,\quad \log_A(PR)=q,\quad
    F=N/P,\quad H=L^{C_0} PR^2/M,\\
    f=\nu+\rho-q,\quad h=2q+f-1,\qquad E=q+f/2+1.5\sigma+2\rho-1 .
  \end{gathered}
$$
$F,H$ 的指数为 $f,h+o(1)$，$C_0$ 足够大。以下取任意固定正余量，允许格上实际尺度一致 $o(1)$ 变化。要用的充分条件为
$$
 \boxed{\begin{gathered}
  .529\le q\le .5625,\qquad f>0,\quad f+h<\sigma,\quad
     q+f<2/3,\qquad 2h<q+f,\\
     2(\sigma+\rho)>1/2,\qquad 2\theta(h+\sigma)<h,\quad\theta=7/64,\\
  E+\max\{0,\ (f+h-2\rho)/2,\ f+h-3\rho/2,\
       (f+2h-\sigma-\rho)/2,\ (f-\rho)/2\}<0,\\
  E+ f-\sigma+h/2+(f+h-\rho)_+/2<0 .
 \end{gathered}}                                                     \tag{1}
$$
在这些条件下，按所引书面输入，有
$$
       \sum_{d,s,m,l,r}\alpha_m\beta_l\gamma_r
       \left(\mathbf1_{lr\mid A-md s}
             -\frac{\mathbf1_{(mds,lr)=1}}{\varphi(lr)}\right)
            \ll_J A L^{-J}                                           \tag{2}
$$
对任意固定 $J>0$ 成立。取整及端点由原始格给出。这里对右因子的素因子大小没有额外下界。例取 $q=.529,\ \nu=.499,\ \sigma=.18,\ \rho=.071$，则 $f=.041,\ h=.099,\ E=-.0385$，(1) 第三行左端为 $-.005$。该组有 $2f+h-\sigma=.001>0$。

## 2. 第一次平方与精确约分

按 326 第 2 节先在 $l,m$ 上 Cauchy，用光滑大权；所需方差为 $MN^2 L^{-J}/P$，$J$ 可任意加大。两份左短积为 $c_0,ds$，两份右因子为 $r_1^0,r_2^0$，令
$$
 \delta=(r_1^0,r_2^0),\qquad
        r_1^0=\delta u,\quad r_2^0=\delta v_0,\quad (u,v_0)=1.
$$
以下先对 $\delta$ 限至足够大的固定对数幂。完整周期及删去大 $\delta$、共同左素数和相同左积的步骤同 326。具体地，$\delta$ 大时相容条件为 $c_0\equiv ds\bmod l\delta$，真项固定 $m,c_0$ 后从非零 $A-mc_0$ 选 $l,r_1^0,\delta$，再计 $ds$。在真项取绝对值时，两个差的除数幂之积先以两者的平方和覆盖并交换两份，使最后的计数无需带第二差的权。按固定阶移位除数矩，损失只为对数幂，$1/\delta+1/F$ 的节省足够。这一项和相应周期先按对数精度删去。共同左素数另给模该素数的条件，代价 $\lesssim A^{-.1336}+1/F$。小 $\delta$ 的完整周期在 $l\delta$ 的单位类上用乘性大筛及 $s$ 上的 Siegel–Walfisz，因 $P\delta/N$ 小固定幂。删去与各自 $r_i^0$ 不互素的类向量按 326 的平方范数计数。混合与双中心的周期替换费用分别为 $\lesssim R\sqrt{NR}/M$ 和 $\lesssim 1/M$，前一指数为 $1.5(q+f)-1$。这些步骤仅用上述范围的左素数下界、$f>0$ 与 $q+f<2/3$。

余下真乘积减真周期中，$(c_0,ds)=1$ 且 $(c_0v_0,ds u)=1$，有
$$
       c_0-ds=\pm l\delta f_0,\qquad
       f_0>0,\quad b=(f_0,v_0),\quad v=v_0/b,\quad g=f_0/b.
$$
于是 $(g,v)=1$，且 $(f_0,c_0ds)=1$。取充分小的固定 $\xi>0$，先删 $b>A^\xi$。真项先固定 $m,ds$，从非零 $A-mds$ 的除数选 $l,r_2^0,\delta,b$，再计模 $l\delta b$ 的 $c_0$，从另一非零差选 $r_1^0$。真周期用 $\lesssim N(1+N/(P\delta b))$ 个相容对、乘 $M\delta/(l r_1^0r_2^0)$，按 $b\mid v_0$ 求和。两者相对界 $\lesssim A^{-\xi}+1/F$。以下固定 $b\le A^\xi$，在有幂余量的估计中容许 $A^{O(\xi)}$；$b$ 的选择数也在内。$u,v$ 的尺度均以 $R$ 记，实际为 $R/\delta,\ R/(b\delta)$。对 $(l,A)=1$ 完整容斥，固定 $t'\mid A$ 且 $t'\mid l$。令 $g\asymp G\ll F$，先取一符号。

对 $m$ 用 Poisson，按 326 的 CRT 公式，非零频的有理相位是
$$
     \mathrm e_{c_0v_0}\big(A f_0 h_1\overline{dsu}\big)
                  =\mathrm e_{c_0v}\big(A g h_1\overline{dsu}\big).   \tag{3}
$$
另一符号取共轭。这里精确消去 $b$，因而 $(g,c_0v)=1$。原来 $d,s$ 的素数均大于 $b$，故撤去 $b$ 后保留 $(c_0v,dsu)=1$ 足够。$l$ 的单位条件中涉及 $A$ 的部分已展开，其余由 $(c_0,ds)=1$ 和差式保证。归一化实相位参数 $\ll_{\log} AH/(NPR^2)$，只为对数幂。提出 $M/(P R^2)$ 后目标尺度为 $N^2R^2 L^{-J}$。截到 $0<|h_1|\ll H$ 并在 $h_1/H$ 保留光滑帽。随后按 [284 第 4 节](284-the-balanced-three-prime-window.md) 对 $s$ 分部求和及分离，因 $l/P$ 关于 $s$ 单调，光滑权的总变差没有 $F/G$ 损失。所得 $\lambda_s$ 可依赖固定的外标签或分离模式，但与稍后放宽的 $d,c_0$ 无关，且模长 $\lesssim1$。

## 3. 第二次平方

固定 $g,c_0,d,u,v$，原位置的 $s$ 在唯一指定的 $\bmod \delta b g t'$ 的类中，因 $d$ 是该模数的单位。用所有类的平方和作上界，**仍保留** $ds\equiv c_0\bmod g$。对每个单位类 $i\bmod\delta b g t'$，令
$$
       \lambda=\overline{i v}\bmod g,\qquad
          c=c_0 v,\qquad d=c\lambda+g z .
$$
模 1 时取 $\lambda=0$。该参数化在原位置唯一且 $(z,c)=1$。式 (3) 变成
$\mathrm e_c(A h_1\overline{z s u})$。这时才用非负光滑大权放宽 $c_0,d$，不再限制 $(g,c_0)=1$。新位置上也直接使用 $z$ 的相位并要求 $(z,c)=1$；原位置的等式已在放宽以前用完。若 $d=1$，取一张覆盖 1 的光滑帽，$D=1$ 即可。

对上述外位置 Cauchy，位置数 $\ll G N D R^2$。所需平方和及其目标为
$$
 \begin{split}
 \mathcal W_G={}&\sum_{g,u,v}\sum_{c_0} w_1(c_0/N)
  \sum_{i\bmod\delta b g t'}^*
  \sum_{z\in\mathbb Z,\ (z,c)=1}
    w_2\big((c\lambda+g z)/D\big)\\
    &\hspace{9mm}\cdot
     \left|\sum_{\substack{s\equiv i\bmod\delta b g t'\\(s u,c)=1}}
       \lambda_s\sum_{h_1\ne0}\psi(h_1/H)
                    \mathrm e_c(A h_1\overline{z s u})\right|^2,\\
 \mathcal D_G={}&\frac{N^4 R^4}{G N D R^2}
                         =\frac{D^2 S^3 R^2}{G}.
 \end{split}                                                         \tag{4}
$$
保留 $(g,v)=1$ 及 $(u v,A)=1$，$s$ 仍为素数且 $s\nmid A$。重数按除数界。目标是 $\mathcal W_G/\mathcal D_G$ 省固定幂。

展开为 $s,t$ 两素数，$\delta b g t'\mid s-t$，差值 $k=h_1t-h_2s$。由 $H\ll S A^{-c_1}$，$k=0$ 只可能 $s=t,\ h_1=h_2$。此时对每个 $d,s$ 按 $c_0\equiv ds\bmod g$ 数 $c_0$，至多 $O(N/G)$ 个。给定 $d,c_0,i$ 时 $z$ 唯一，所以相对费用为
$$
      \lesssim GH/S,\qquad f+h-\sigma<0 .                            \tag{5}
$$
这里用 $G\ll N$，不需要 $G\ll D$。

当 $k\ne0$ 时，按 $z\bmod c$ 补全，$\widehat w_2(\zeta)=\int w_2(x)\mathrm e(-\zeta x)\,dx$，所得为
$$
       \frac{D}{g c}\sum_{j\in\mathbb Z}
           \widehat w_2\left(\frac{j D}{g c}\right)
            \mathrm e_g(j\overline{s v})\,
               S(A k\overline{u s t},j;c).                          \tag{6}
$$
取另一固定符号只改变相应相位。$s\ne t$ 时 $(g,s,t)$ 不超过 $\lesssim S^2$ 种，因 $g\mid s-t$。相同时至多 $O(GS)$ 种。$j=0$ 时先合计 $v,c_0$。固定 $A,k$ 时
$$
     \sum_{v,c_0}\frac{(Ak,c_0 v)}{c_0v}
         \lesssim\sum_{c\ll NR}\frac{(Ak,c)}c\lesssim1
$$
用乘积表示数、调和和及除数界。故相对费用 $\lesssim H^2/(N R)$，指数 $2h-q-f<0$。

## 4. 非零谱和

取 $|j|\asymp J\lesssim J_*=G S R,\ |k|\asymp K\ll K_*=H S$。按 [277 式 (11)–(12)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 及 287 的光滑分离将 (6) 的权换成 Bessel 帽。这里 $w_1,w_2$ 对全部 $u$ 共用，若有随 $u$ 变化的光滑参数，先对归一化变量作共同 Fourier 展开；外标量 $\lambda_s\overline{\lambda_t}$ 可以逐 $u$ 在绝对值外计。前因子及 Bessel 尺度为
$$
   \frac{D\sqrt{u s t}}g\asymp\frac{D\sqrt R S}G,\qquad
   Z^2\asymp_{\log}\frac{A K J}{R S^2 (N R)^2}
       \asymp_{\log}\frac G F\frac{J}{J_*}\frac K{K_*},              \tag{7}
$$
各处容许前述 $A^{O(\xi)}$ 扰动。快速衰减的尾可先在实际尺度截断。若实际 $Z$ 超过固定对数幂，可直接按真实 $R/\delta,\ R/(b\delta)$ 及 $G\ll F/(b\delta)$ 计算，得 $Z^2\ll_{\log}1$。具体地 $J$ 的上限按 $G S R/(b\delta)$，分母中的 $u,c$ 分别按 $R/\delta,\ NR/(b\delta)$，$H$ 按 $H/\delta$，故最大 $Z^2\ll_{\log} b\delta G/F$。

$s\ne t$ 时，(6) 满足 [346 式 (1)–(2)](346-two-outer-right-factors-in-the-spectral-sum.md) 的条件。尤其 $(g,s t v)=1$，$v$ 固定，$u$ 不在加性相位里，且 $\sqrt A\ll S^2R^2$。$u,v$ 尺度不同时，在 345 中直接用 $U\asymp R/\delta$，346 中的层按 $S^2 R^2/(b\delta^2)$ 计算，每一上界至多增大 $A^{O(\xi)}$，原来非严格的 $J_*,K_*\lesssim S^2R^2$ 在此由 $f+h<\sigma,\ h>0$ 有固定余量。小 $J,K$ 由
$$
        \sqrt J (J_*/J)^\theta\lesssim\sqrt{J_*},\qquad
       (H^{-1}+K/K_*)^{1/2}(K_*/K)^\theta\lesssim1
$$
支付。按 $S^2$ 个 $(g,s,t)$ 位置及 $R$ 个 $v$ 合计，由 (4)、(7) 得相对费用
$$
 \begin{aligned}
  &\lesssim
     \frac{(D\sqrt R S/G)S^2R^2\sqrt{G S R}\, H}{D^2 S^3 R^2/G}
        (F/G)^\theta\mathcal L
    \lesssim \frac{R H\sqrt{F S}}D\left.\mathcal L\right|_{G=F} .     \tag{8}
 \end{aligned}
$$
第一因子的指数为
$
   \rho+h+(f+\sigma)/2-(\nu-\sigma)
          =q+f/2+1.5\sigma+2\rho-1=E .
$
这里用 $\nu=q+f-\rho$。两份右因子分别放在外面需计入 $2\rho$。例如 $q=.5625,\ \nu=.41,\ \sigma=.26,\ \rho=.20$ 给 $E=.37625$，不能由 (8) 处理。第二因子取 346 的四项及常数，故由 (1) 倒数第二行有幂节省。

$s=t$ 时 $k=s(h_1-h_2)$。第二列二范数 $\lesssim H^{3/2}\sqrt{K/K_*}$，因为至多 $O(K/S)$ 个非零差且重数 $\ll H$。用 295 式 (3)，层仍为 $u s^2 v$，额外长度因子至多 $(1+GH/R)^{1/2}$。位置改为 $G S$，相对于 (8) 中第一因子多付
$$
                   \lesssim (F/S)\sqrt H(1+FH/R)^{1/2}.
$$
由 (1) 末行足够。选 $\xi$ 及各任意小幂远小于上述固定余量，先还原 (4)，再还原原方差便得 (2)。这是书面估计，没有对 $A$ 取平均。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_347.py`。[脚本](check_347.py) 在整数多项式模分圆多项式的商环中核对 28,440 次 346 式 (4)–(5) 的完整降模，含 7,256 个 $h>1$ 的容斥项。另验 168,120 组约分及补全相位、6,745 组倍数类范数，以及本篇可用和排除的两个例子。[OuterPeriod.lean](OuterPeriod.lean) 的 17 条局部声明在 Lean 4.36.0 和锁定 Mathlib 中编译通过，公理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。`outer_relative_exponent` 对前因子独立换算，保留 $2\rho$；首轮核算中漏掉过这一项。以上不涵盖无穷谱估计，也不表示已消去六素数临界段。
