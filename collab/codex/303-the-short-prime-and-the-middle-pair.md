# 短素数判据和中间两枚素数的整段

## 1. 目标

采用 [298](298-the-lower-half-products.md) 第 1 节的 $W^\circ$、$\mathscr A_3$。本文证明其四枚左素数（包括 $a$）的对数依次为 $x\le y\le z\le w$ 时，在下述整格上有
$$
 \begin{gathered}
   \nu=y+z,\quad \sigma=y,\quad
   \pi=\log_A b,\quad \eta=\log_A e,\quad q=\pi+\eta,\\
     q\le 21/40,\quad \nu\ge q+.0005-o(1),\qquad \sigma\ge.219-o(1),\\
 \boxed{\displaystyle
       \sum (\log v)\,W^\circ(n;b,e)\ll_J A L^{-J}.}                 \tag{1}
 \end{gathered}
$$
先固定左边各枚素数的独立小区间及顺序和两个右倍区间，保留 $q\le21/40$，后两条只用来检查整格的尺度。可在非空格取一行检查，这时全格指数只变 $o(1)$。不在格内按 $p_y p_z$ 与 $be$ 的比较另作删选。先删去 $n<A/L^{C_0}$、重复素数及原端点穿格，按 298 取任意对数精度，使得 $.99999\le x+y+z+w\le1$。$C_0$ 足够大，以下亦允许一致的 $o(1)$ 扰动。

## 2. 一个独立的短素数判据

在全部 $111/256\le\pi\le1/2,\ 0\le\eta\le1/16$，若一枚左素数 $p\sim N$ 的指数 $x$ 满足
$$
       .1336\le x\le.173,\qquad -2+7/96+2q+6x\le-.0003,               \tag{2}
$$
则在独立格上有 (1) 的任意对数精度，长列 $m=n/p$ 可带任意有固定阶除数幂和对数幂包络的权。$b$ 为原区间真素数，可带固定对数幂权，$e$ 可有任意有界权，允许按 [012 式 (2)](moments/012-splitting-the-centered-mobius-weight.md) 的有限 Fourier 方法分开 $be$ 的区间条件。$p$ 上只取不整除 $A$ 的子区间素数与分部求和可去的对数。

用 [002 第 3–6 节](moments/002-reducing-the-left-cofactor-to-one-prime.md) 的 $P\asymp e,\ J_0=1,\ T=N,\ B\asymp b,\ M\asymp m$。完整周期、同一短素数和混合项分别用 $P/N\ll A^{-.071+o(1)},\, BP/M\le A^{-.2645+o(1)}$。小 $\delta$ 必为 1，$H\asymp_{\log}P B^2/M$ 的指数为 $h_1=x+\pi+q-1$，至少 $.0007875$。置 $K_0\asymp_{\log} N^4 B^2/A$，其指数 $k_1=4x+2\pi-1$。对角由 002 式 (9)，补全零频的 $H^2/B$ 指数至多 $2(.173)+2(9/16)+.5-2=-.029$。

在 002 式 (11) 的非零模式上，设 $K$ 为 $|y'|$ 的尺度（$y'$ 是该文的差值），$d_*=K_0/K$，补全指标 $|m'|\asymp D\ll_{\log} N^2$。保留 002 式 (10)，结合 [290 第 4 节](290-centered-prime-windows.md) 的共同光滑分离，得到相对平方上界，省略任意小幂，
$$
     A^{-2+2q+6x}
        d_*^{7/32}(1/H+1/d_*)\begin{cases}
                  1& K\le N^2,\\ A^{7/96}& K>N^2 .
                 \end{cases}                                       \tag{3}
$$
长段照 [011 式 (1)](moments/011-smooth-indices-at-arbitrary-levels.md) 取 $Q_*=N^4\gg\sqrt A$，每个层有界种分配，$D$ 列取共同光滑权。短段用 [295 式 (3)](295-two-cusp-product.md)，因为 $D K/(rs)\ll_{\log}1$，$rs\asymp N^4$，且 $(r,s)=(A,rs)=1$，无需层平方自由。两段的 $D$ 损失同 002，$\theta<1/2$，最坏仍在 $D\asymp N^2$ 乘允许的对数幂。这样两种输入不在同一段重复付费。

(3) 中 $1/d_*$ 由 (2) 控制。对 $1/H$，短段用 $d_*\ll K_0$，长段用 $d_*\ll K_0/N^2$。两个指数依次为
$$
 \begin{split}
   -2+2q+6x+(7/32)k_1-h_1&\le-.0017,\\
   -2+2q+6x+7/96+(7/32)(k_1-2x)-h_1&\le-.0044 .
 \end{split}                                                         \tag{4}
$$
用 $q\le1-7/192-3x,\ \pi\ge111/256,\ x\le.173$ 即可。回代两次平方，得到 (2) 的判据。本节直接估中心化差项。

## 3. 把 301 放回两素数的方差

列出后面整格复用的版本。写 $u=ds$，$s,d$ 为两枚左素数，$\sigma\le\nu/2$，$\nu=\log_A u,\ \sigma=\log_A s$。令 $l=b$ 或 $be$，其指数为 $\pi'$，内侧右除数为 $e$ 或 1，指数为 $\rho$。故 $\pi'+\rho=q$。检验
$$
\begin{gathered}
 .219\le\sigma,\qquad \nu+\rho\le.58,\quad
 f_*=\nu-\pi'\ge.0005,\quad h=\nu+q+\rho-1,\qquad
 2 f_*+h-\sigma\le-.001,\\
 \mathcal S=\nu+\rho+\tfrac32\sigma-1+
     (\tfrac14+\tfrac14 f_*-\sigma)_+
     +\tfrac12\max\left\{0,\min\left\{\tfrac23 h,\
        \frac{10\sigma-27h+40(\sigma/4-h)_+}{67}\right\}\right\}
       \le-.0005 .                                                   \tag{5}
\end{gathered}
$$
若 $H<1$，$h$ 相关两项不需要。这里只有 (1) 的 $q\le.525$ 用作上端，本节的证明还允许 $q\le9/16$。固定物理格和二进块后，(5) 足以给出 (1) 的估计。

沿 [284 第 2–5 节](284-the-balanced-three-prime-window.md) 与 012 第 3 节。外列 $(l,m)$，$M N\asymp_{\log} A$，$N\asymp u,\ F=N/l_{\rm scale},\ H\asymp_{\log}l_{\rm scale} A^{2\rho}/M$。只把 $be$ 完全合并或完全拆开。右边的限制在 $l=b$ 时先分离。因 $f_*\le .58-111/256<.147$，两枚素数均大于 $F$ 固定幂，284 式 (6) 中的 $d$ 仍可逆。完整周期及混合项用 $F\gg A^{.0005-o(1)}$ 和 $1.5(\nu+\rho)-1\le-.13$。取出容斥的 $t\mid(l,A)$ 时可在真项和均值上先舍去 $t>A^{.0001}$，同 284。第二次平方的对角由 (5)。补全零频相对指数为 $f_*+2h-\nu-\rho=2h-q\le 2(.58)+9/16-2<-.27$。非零模式时 $h\le.1425$，比 $\sigma$ 小固定量。不同 $s,s'$ 套 [301 式 (8)](301-the-difference-with-variable-hecke-divisor.md)，给 (5) 的 $\mathcal S$。$G$ 的合计同 284 式 (10)，因 $G\le F$ 而 $1-\theta>0$。

相同 $s$ 时非零 $k=s(h_1-h_2)$ 只有 $O(K/S)$ 个，各重数 $O(H)$，故二范数 $\lesssim H^{3/2}\sqrt{K/K_0}$，可吸收小频率而不需 $K_0^{2\theta}\le H$。又 $f_*+h<\sigma$，于是 284 中对层 $s^2$ 用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 仍可行。相对于 $\nu+\rho+1.5\sigma-1$，额外指数为
$$
              \theta+ f_*+h/2-\sigma
                    \le 7/64-\sigma/2-.0005<0 .
$$
其余光滑分离及实际 D 权重的恢复同 284。这里只用该文的方差结论，未对右列某一部分另行消去单位类中心。

## 4. 中间两枚给出的范围

设 (2) 对最小的 $x$ 不可用。于是
$$
     x\ge.146,\qquad
    x\ge .173\quad\text{或}\quad 2q+6x+7/96\ge 2-.0003 .              \tag{6}
$$
这是因为 $q\le.525$。取 $u$ 为中间两枚的积，$l=be,\ \pi'=q,\ \rho=0$。有 $\nu\le 2(1-x)/3\le.57$，$z\le w$ 还给出 $\sigma\ge2\nu+x-1$。因此对角指数
$$
          3\nu-q-1-\sigma\le\nu-q-x
                       \le .57-111/256-.146<-.009 .
$$
只余 (5) 的谱指数。因 $H\ge1$ 时 $h=\nu+q-1\ge0$（略去 $o(1)$），
$$
       (1/4+f_*/4-\sigma)_+\le \nu/2-\sigma .
$$
故首四项至多 $1.5\nu+.5\sigma-1$。末项在 $h\ge0$ 时可分别上估为
$$
    h/3,\qquad
          \max\{0,(10\sigma-27h)/134,(20\sigma-67h)/134\}.
$$
加回首四项后每个分支都关于 $\nu,\sigma$ 单调递增。置 $t=(1-x)/3$，代入 $\nu=2t,\sigma=t$。若 $x\ge.173$，用 $h/3$，得
$$
            3.5t-1+(2t+q-1)/3\le-.009 .
$$
另一种情形有 $t\le T(q)=(4+7/96+2q+.0003)/18$。取 $q\le.489$ 时仍用 $h/3$，最大值在 $q=.489$，为 $-.00107021\ldots$。取 $.489\le q\le.525$ 时用三分支上界，分别在 $.525,.525,.489$ 取最大值，为
$$
   -.00381898\ldots,\qquad -.00156837\ldots,\qquad -.00105807\ldots .
$$
所以 (5) 成立，证明 (1)。若整格检查时在 (2) 的分界附近，按选定的代表行决定用哪种估计，所有用于色散的余量仍为固定正数。第 2 节与第 3 节都不要求对 $A$ 求平均。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_303.py`。[有理数计算](check_303.py) 给出 (4) 的端点 $-2657/1536000,-6913/1536000$，末节四个分支分别为
$$
    -1387/1296000,\qquad -8249/2160000,\qquad
    -9079/5788800,\qquad -245/231552.
$$
另抽查 9,888 个有理尺度。[ShortPrimeMiddlePair.lean](ShortPrimeMiddlePair.lean) 的 `middle_pair_spectral` 对所有实数输入验证最后的 $-1/1000$，连同短列和方差的局部不等式共 7 条。锁定 Lean 4.36.0 与 Mathlib 下编译通过，标准公理检查通过。没有把谱平均作为 Lean 定理。
