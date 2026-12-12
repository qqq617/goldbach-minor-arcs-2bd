# 在第二次平方中一起估计所有差商

## 1. 要估计的和

[275 式 (4)](275-the-full-e-window-with-two-right-primes.md) 在第二次 Cauchy 后已经去掉 $f\mid u_1-u_2$。此时 $f$ 取整段。若固定每个 $f$ 后用 [301](301-the-difference-with-variable-hecke-divisor.md)，还须付整个区间的长度。这里保留 $f$ 的和，取其 Hecke 多项式的高次矩。目标是改进 [276 式 (2)](276-using-composite-divisors-of-the-right-variable.md) 在内除数为素数、指数靠近 $1/4$ 时的第三个限制。

用 [287 式 (1)](287-the-spectral-bound-for-the-balanced-difference.md) 的 $a_j,b_k,\mathcal K_{f,s,s'},\Phi$ 和权的光滑性。明确写出
$$
\begin{gathered}
 q=ss',\quad \theta=7/64,\quad K_0=C_0 HS,\quad D=K_0/K,\qquad
 Z\asymp_{\log}\sqrt{(G/F)(K/K_0)(J/S)},\\
 b_k=\chi(k/K)\!\!\sum_{\substack{h,h'\ne0\\hs'-h's=\iota k}}
       \psi_1(h/H)\psi_2(h'/H),\quad a_j=W(j/J),\quad \iota=\pm1,\\
 \mathcal K_{f,s,s'}=\sum_{j,k\ge1} a_j b_k
   \sum_{(c,q)=1}\frac{S(Afk\bar q,\pm j;c)}{\sqrt q\,c}
       \Phi\left(\frac{4\pi\sqrt{Afkj}}{\sqrt q\,c}\right).
\end{gathered}
$$
这里 $S(m,n;c)$ 为经典 Kloosterman 和，$\Phi$ 支于 $x\asymp Z$。$s,s'\asymp S$ 是不同素数，$(q,A)=1$。各光滑权在同一对素数上不随 $f$ 改变，允许先对归一化变量作共同 Fourier 分离。$\lesssim$ 允许任意预定的 $A^\epsilon$ 损失。设所有长度在 $A$ 的固定幂内，$m\ge2$ 为固定整数，并设
$$
\begin{gathered}
 S\ge A^{c_0},\quad c_0>0,\quad
 1\le G\ll F\le S A^{-c_0},\qquad F^m\lesssim S^2,\\
 F S^{8/25}\lesssim H\le S A^{-c_0},\qquad FH\lesssim S,\qquad
 1/2\le J\ll_{\log} S,\quad 1/2\le K\le K_0,\\
 \mathcal L_m=A^{\theta/m}(1+\sqrt A/S^2)^{(1-1/m)/2}.
                                                                    \tag{1}
\end{gathered}
$$
对每对素数可各取一列 $|\xi_f|\le1$。在这些条件下
$$
 \boxed{\displaystyle
   \sum_{s,s'}\left|\sum_{f\asymp G}\xi_f\mathcal K_{f,s,s'}\right|
      \lesssim S^2 \sqrt{JG}\,H\,\mathcal L_m (FS/(GJ))^\theta .}       \tag{2}
$$
允许只用其中一些素数对。$f$ 上无 $f\mid s-s'$ 要求。(2) 的证明依赖 283、287、299–301 的书面估计。特别是换层部分沿用 [300 式 (1)](300-two-averages-and-the-inverse-twist.md)。

## 2. 指定倍数上的差值列

对任意正整数 $w$，有
$$
              \sum_{s,s'}\sum_{n\ge1}|b_{w n}|^2
                    \lesssim S^2 H^2/(D w).                          \tag{3}
$$
每对素数下由 $k\bmod s$ 确定 $h$ 再确定 $h'$，重数有界，且 $(k,q)=1$。固定两个非零频率，设 $g=(|h|,|h'|),\ M=\max(|h|,|h'|)$。只计正 $k\ll K$，必须 $[g,w]\mid k$。每种 $k$ 至多 $O(Sg/M)$ 对整数解。因此总数至多常数倍的
$$
 \frac{K S}{w}\sum_{0<|h|,|h'|\ll H}\frac{(g,w)}M
      \ll\frac{K S H}{w}\sum_{a\mid w}\frac1a .
$$
最后用 $(g,w)\le\sum_{a\mid g,\,a\mid w}a$，同时除两频率以 $a$，再按较大绝对值求和。若有非零项则 $w\ll K$。这给出 (3)，包括 $K/w<S$。

## 3. 一个固定 $w$ 的混合二阶矩

在 Maaß 低谱上，记 $R_g(n)$ 为 287 的归一化 Fourier 系数，$\lambda_g(j)$ 为层外 Hecke 本征值。谱高 $V_0$ 取足够小的固定幂，后文省略求和中的高度上标。设 $d\mid w,\ 1\le d\ll F$。将证明
$$
 \mathcal E(w)=\frac1{S^2 J H^2}\sum_{s,s'}\sum_g
   \left|\sum_{(j,q)=1}a_j\lambda_g(j)
              \sum_n b_{wn} R_g(n)\right|^2
                 \lesssim D^{-2\theta}/d .                           \tag{4}
$$
只需保留 $(w,q)=1$。设 $Y=K/w,\ \beta=D w$。若 $Y\le S$，用 [287 式 (7)](287-the-spectral-bound-for-the-balanced-difference.md) 及 (3)，得 $\lesssim 1/\beta$。

若 $Y>S$，则 $\beta\ll H$。回到 [301 第 5 节](301-the-difference-with-variable-hecke-divisor.md) **合计除数前** 的估计，以固定 $w$ 作该节的 $v$。其证明只需 $(w,q)=1$。每对素数只有一个位置，无须再按 $s-s'$ 计数。由 $H\gtrsim S^{8/25}$ 可把 $\Pi_R$ 计入任意小幂。具体各步如下。

* 补入 $h=0$ 或 $h'=0$ 和 [283 式 (7)](283-voronoi-on-the-difference-of-two-frequencies.md) 的零模式，费用分别 $\lesssim 1/\beta^2$ 和 $\lesssim 1/(R\beta)$，这里 $R=S/H$。前者由轴上 $O(Y/S)$ 项和 $1+JY/q\lesssim Y/S$。
* 置 $M_*=S^3/Y\asymp S^2\beta/H$，对偶 $T\lesssim M_*$。$T<S$ 的非零模式由 301 第 5 节的两项最小值给 $\lesssim1/\beta$。$T\ge S$ 时 $w$ 已固定，模 $s$ 的逆元扭转对 $s'$ 共用。300 式 (1) 给出的界是
$$
    \lesssim\frac S{M_*^2} T R(M_*/T)^{2\theta}
                       (1+T^{9/8}/S^2)
        \lesssim \frac1\beta+\frac{S^{1/4}\beta^{1/8}}{H^{9/8}} .
$$
其中先按 287 第 4 节分离各权，允许列在两尖点间作酉变换。

第一项足够。第二项利用 $D\ll H/d,\ \beta\ll H$，有
$$
       d D^{2\theta}\frac{S^{1/4}\beta^{1/8}}{H^{9/8}}
          \lesssim S^{1/4}(d/H)^{1-2\theta}\lesssim1
$$
因为 $(8/25)(1-2\theta)=1/4$。这就证明了 (4)。这里仅要求对 $d$ 有 $1/d$，不要求对 $w$ 有同样的界。

## 4. 把整个 $f$ 区间接到固定指标

在 $\infty,0$ 使用 [Pascadi 第 3 节式 (3.12)、命题 E 和引理 D、G、H](https://arxiv.org/html/2404.04239#S3)。截断同 287 第 2 节，Bessel 权在低谱高花 $\lesssim(FDS/(GJ))^\theta$。谱高尾项可以在取矩前用任意高阶衰减支付。令 $W_q$ 为 Fricke 算子。

先给固定层上的高次矩。设 $a\mid A$，$L_1\ll F$，$X_g=\sum_{r\asymp L_1}c_r\lambda_g(r)$，$|c_r|\le1$，有项的 $r$ 与 $q$ 互素。则
$$
 \sum_g |R_{g|W_q}(1)|^2 |X_g|^{2m}\lesssim L_1^m,\qquad
 \sum_g |R_{g|W_q}(a)X_g|^2\lesssim L_1\mathcal L_m^2 .              \tag{5}
$$
展开 $X_g^m$，依次用层外 Hecke 乘法。设每次的公除数为 $d_2,\ldots,d_m$，$D_1=\prod_{i=2}^m d_i$，输出指标 $n=r_1\cdots r_m/D_1^2$。固定这些除数和 $n$，由 $nD_1^2$ 的有序分解知重数 $\lesssim1$。因此系数二范数 $\lesssim L_1^{m/2}/D_1$。用 $R_{g|W_q}(1)\lambda_g(n)=R_{g|W_q}(n)$、$L_1^m\lesssim q$ 和引理 H，在二范数中合计 $1/D_1$ 即得首式。次式由 Hölder 给出
$$
 \left(\sum_g|R_{g|W_q}(a)|^2\right)^{1-1/m}
 \left(\sum_g|R_{g|W_q}(1)|^2|\lambda_g(a)|^2|X_g|^{2m}\right)^{1/m}
 \lesssim (1+\sqrt a/q)^{1-1/m} a^{2\theta/m} L_1 .
$$
第一因子用引理 G，第二因子用层外 $\lambda_g(a)\lesssim a^\theta$。这里没有除以旧形式的第一系数。

现在在 $\infty$ 对 $R_g(Afk)$ 先抽出 $A$，得
$$
 R_g(Afk)=\sum_{v\mid(A,fk)}\mu(v)\lambda_g(A/v)R_g(fk/v).
$$
固定 $v\mid A$，取 $v_1=(v,f),\ v_2=v/v_1$，则 $v_1\mid f,\ v_2\mid k,\ (f/v_1,v_2)=1$。再对 $R_g((f/v_1)(k/v_2))$ 用同一 Hecke 反演，因 $f<S$ 乘固定小幂，全部层外条件成立。写 $f=v_1 d r,\ k=v_2 d n$，每项的附加权为 $\mu(d)$，要求 $(d r,v_2)=1$。其余谱因子恰为
$$
                         \lambda_g(A/v)\lambda_g(r)R_g(n).
$$
$k$ 始终为原差值的正绝对值。反向给定 $v=v_1v_2$ 和这两个表示，$(dr,v_2)=1$ 保证 $v_1=(v,f)$，故无多计。

在 $(j,q)=1$ 的 Maaß 项上，把 $R_{g|W_q}(1)$ 与 $\lambda_g(A/v)$ 合并，将 $f$ 的权放入 $X_g$，$L_1=G/(v_1d)$。固定 $v,v_1,d$，对所有位置及谱用 Cauchy。去掉变换损失后，由 (5) 及 (4)（$w=v_2d$）两边二范数之积为
$$
       \lesssim S\sqrt{\frac G{v_1 d}}\,\mathcal L_m
                     \cdot S\sqrt J\,H\, D^{-\theta}d^{-1/2} .
$$
这只用方向一致时的谱因子乘积，若有共轭则用层外本征值为实数。按 $1/d$ 作调和求和，$v,v_1$ 各按 $A$ 的除数计。乘回变换损失后正是 (2)。

余下的谱项可以先将 $f k$ 合并成 $y$。用除数界及 (3) 取 $w=1$，合并后的系数 $c_y$ 满足
$$
                \sum_{s,s'}\|c\|_2^2\lesssim S^2 G H^2/D,
                 \qquad y\ll G K\lesssim S^2 .
$$
故连续谱和全纯谱用 287 第 2 节的两次大筛，平移取 $A$，长度取 $GK$ 和 $J$。其余 Maaß 中 $(j,q)>1$ 的短列长至多 $O(J/S)$ 项，逐层至多 $\lesssim A^\theta\sqrt{J/S}\|c\|_2$，均未计变换损失。由 $\sqrt S\mathcal L_m\ge A^\theta$ 得 (2)。确实令 $\sigma=\log_A S$，$\sigma/2+(1/4-\sigma)_+\ge1/8>\theta$，而 $1/m$ 份中单独的 $A^{\theta/m}$ 已足够。以上合计用 $D^{\theta-1/2}\le1$。

## 5. 代回内除数为素数的方差

保留 275 式 (3)–(7) 的 $B=NR,\ S,\ F= N/P,\ H\asymp_{\log} PR^2S^2/M$，$N M\asymp_{\log}A$。用
$$
 \beta=\log_A B,\quad \sigma=\log_A S,\quad \omega=\log_A(PRS),\quad
 f_*=\beta+\sigma-\omega,\quad h_*=\beta+\sigma+\omega-1.
$$
这一步 $\beta$ 又表示 $B$ 的指数。须先验证 275–276 的完整周期和混合误差等前置条件。选作 $s$ 的**内除数是单枚素数**，要求 (1) 和 $2\beta+\sigma<1$，不改变对角与零频限制。另须使下面的指数严格小于零
$$
 \boxed{\quad -2+\beta+\omega+4\sigma+
       \frac{7}{32m}+2(1-1/m)(1/4-\sigma)_+ .\quad}                 \tag{6}
$$
此时不同素数对的非零谱项有固定幂节省，所有严格不等式都用统一余量。

具体地，在 275 式 (3) 后把 $s_1$、$h$ 两个坐标光滑分离，保留 $h/H$ 上的光滑帽。$s_1$ 原有的硬区间可原样留在内系数上，其他参数只在光滑函数中出现，归一化导数至多花固定对数幂。用 287 的 Fourier 方式在固定帽上分离，取各模式的上界后作第二次 Cauchy。扩大非负平方和到 275 式 (4) 时，$f$ 已取整段，每个 $f$ 的权至多 1。取 $f\asymp G$，$j$ 为 275 式 (7) 的补全频率。使该式的权变成此处 $\Phi$ 时同时对 $f/G,k/K,j/J$ 作有限阶光滑分离，所以同一模式下 $f$ 的系数不依赖 $j,k,h_1,h_2$。注意此处要保留 (2) 绝对值内部的和。按符号分开后提出 $B\sqrt{ss'}\asymp BS$，用 (2)，再以 $G\ll F,\ J\ll_{\log}S,\ \theta<1/2$ 合计。除以 275 的 $B^2S^3$ 后得
$$
                    \lesssim \mathcal L_m H\sqrt{FS}/B .
$$
其平方比值的指数就是 (6)。

相等素数的非零差值可单独合并 $y=f s(h_1-h_2)$。固定 $s$ 时系数二范数至多 $\lesssim\sqrt G H^{3/2}(K/K_0)^{1/2}$，因为 $k=s(h_1-h_2)$ 最多 $O(K/S)$ 个，每个重数 $O(H)$，$f\mid y$。用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 和 $GK\lesssim S^2$，相对于上述不同素数对上界额外的因子至多
$A^\theta \sqrt H/(S\mathcal L_m)\lesssim 1$。
因而上界也覆盖这一项。若选定的内除数为合数，不使用 (6)。

## 6. 有理端点及复验

例取 $m=7$，$.362\le\beta\le.3745,\ .245\le\sigma\le.25,\ .555\le\omega\le9/16$。有 $f_*\ge.04,\ 7f_*\le2\sigma,\ h_*-f_*\ge8\sigma/25,\ 2\beta+\sigma\le.999$。最后一式又给 $f_*+h_*\le\sigma-.001$。(6) 至多 $-.031$。在 $\sigma=1/4$，(6) 的附加项是 $1/32$。例取 $\beta=.3685,\ \omega=9/16,\ \sigma=1/4$，加上 $7/96$ 会得 $47/12000>0$，(6) 给 $-151/4000$。

运行 `python -B -X utf8 collab/codex/check_305.py`。[脚本](check_305.py) 对 30,096 组三个正整数核验两次 Hecke 反演，86,543 个分解标签中有 472 个同时满足 $v_1,v_2,d>1$ 且两次符号均非零。另查 120,376 个非零差值的倍数标签、39,642 个直线计数、8 个有理顶点和 10,648 个对偶尺度点。[FreeQuotient.lean](FreeQuotient.lean) 共 12 条局部引理，锁定 Lean 4.36.0 复编通过，公理为标准三项的子集。核验覆盖整数恒等式及实数区间，不覆盖 (2) 的无穷谱估计。
