# 短和判据的三种应用与例外导子的个数

## 1. 两个逐点范围和一个带例外集的范围

沿用 [502](502-bessel-in-the-long-factor-of-the-modulus.md) 的 $C,\eta,J,\mathcal E,w_q$ 和书面输入。固定 $0<\beta<1/3$，考察
$$
   \sum_{\substack{q\le A^{1-\beta}\\(q,A)=1}} w_q\mathcal E(q)
        \ll A L^{-1/2+\eta}\sum_{\substack{q\le A^{1-\beta}\\(q,A)=1}}
                               \frac{w_q}q + A L^{-J}.               \tag{1}
$$
仍对每个 $q$ 分别取绝对值和三个区间的最大值。定义
$$
  B_3(n)=\prod_{\substack{p^a\parallel n\\a\ge3}}p^a,\qquad
  R_z(n)=\prod_{\substack{p^a\parallel n\\p>z}}p^a .
$$
固定任意 $0<\lambda<\beta$。结论如下，所有起点和常数允许依赖已固定参数。

* 如果 $B_3(A)\le A^\lambda$ 且 $\beta>(1+3\lambda)/4$，则 (1) 对每个充分大的这样的偶数成立。特别是 $A$ 无立方因子时可到 $q\le A^{3/4-\delta}$，其中 $\delta>0$ 任意固定。
* 如果 $R_z(A)\le A^\lambda$，其中 $z=A^{(\beta-\lambda)/10000}$，则 (1) 也逐个成立。例如 $A$ 只含有限组指定的素数时，$q$ 可到 $A^{1-\beta}$，$\beta$ 可任意小而固定。
* 对每个足够大的 $X$，存在一个至多含 $(\log X)^{O(1)}$ 个正整数的集合 $\mathcal D_X$，使 (1) 对 $X\le A\le 2X$ 中不被任何 $m\in\mathcal D_X$ 整除的所有偶数成立。给定 $\nu>0$ 可要求 $m\ge X^{3\beta-\nu}$，故至多例外 $O(X^{1-3\beta+\nu})$ 个 $A$。在无立方因子情形，指数中的 $3\beta$ 可换成 $4\beta$。

第三项是对所有允许的 $w_q$ **同时**成立的结论。例外集合只由特征和定义。上列范围以外仍保留 [497 式 (1)](497-absolute-averages-with-the-residue-equal-to-the-shift.md)，不从例外集结论推出逐点结果。

## 2. 从诱导特征回到本原特征

固定 $B>0$ 和 $0<\rho'<\rho<\beta$。若对所有 $f\mid Ad,\ d\le L^B$ 的本原非主特征 $\psi\bmod f$ 和 $A^{\rho'}\le H\le A$ 有
$$
           \left|\sum_{n\le H}\psi(n)\right|\ll H L^{-D-2},         \tag{2}
$$
则 $\Delta_\rho(A,B)\ll L^{-D}$。事实上，$\chi\bmod Q$ 由 $\psi$ 诱导时
$$
      \sum_{t\le N}\chi(t)=\sum_{\substack{b\mid Q\\(b,f)=1}}
           \mu(b)\psi(b)\sum_{u\le N/b}\psi(u).
$$
对 $b\le A^{\rho-\rho'}$ 用 (2)，损失至多 $\sum_{b\mid Q}|\mu(b)|/b\ll 1+\log L$。对余下部分，$v=1/\log L$ 给出
$$
    \sum_{\substack{b\mid Q\\b>A^{\rho-\rho'}}}\frac{|\mu(b)|}b
       \le A^{-(\rho-\rho')v}\prod_{p\mid Q}(1+p^{-1+v})
                 \ll A^{-(\rho-\rho')v}(1+\log L)^{O(1)}.
$$
积中 $p\le L^2$ 时 $p^v\le\exp(2)$，更大素数至多 $O(L)$ 个，每项中的 $p^{-1+v}\ll L^{-2}$。故尾部也够。后面只需按 502 先取 $B,C_*$，再取 $D>J+C_*+1$。

## 3. 对 $A$ 的因子作两种切分

若 $f=bc,\ (b,c)=1$，本原 $\psi$ 分解为本原的 $\psi_b,\psi_c$。按 $n\bmod b$ 分成 $b$ 条进程。在任一进程上，若 $c>1$，$\psi_c(a+bm)=\psi_c(b)\psi_c(m+a\bar b)$。即得到平移区间上的和，每条长度为 $H/b+O(1)$。若 $c=1$，原非主特征有周期 $b$ 且整周期和为零，直接取 $O(b)$。

第一种切分取 $b=B_3(f)$，则 $c$ 无立方因子。逐素数检查
$$
       b\le B_3(A)d^3,\qquad b\,c^{1/4}=b^{3/4} f^{1/4}.            \tag{3}
$$
当 $p^2\parallel A$ 且 $p\mid d$ 时第一式仍成立，这里需要三次幂。在第 1 节第一种情形，取 $(1+3\lambda)/4<\rho'<\rho<\beta$，则 $H/b\ge A^{\delta_0}c^{1/4}$，其中 $\delta_0>0$ 固定。若 $c>1$，由 [Heath-Brown 第 1 页式 (1)](https://arxiv.org/pdf/1203.5219v2#page=1) 的无立方 Burgess 界，对长度 $V\asymp H/b$ 的和，相对费用
$$
         \ll V^{-1/r}c^{(r+1)/(4r^2)+\tau}
           \ll A^{-\delta_0/r+(1+o(1))(1/(4r^2)+\tau)} .
$$
先取整数 $r>1/\delta_0+2$，再取 $0<\tau<\delta_0/(4r)$，得到固定幂节省。$c=1$ 时同样足够。于是有 (2)。

第二种切分取 $b=R_z(f)$，则 $b\le A^\lambda$，因为 $d\le L^B<z$。取 $\rho'=(\lambda+\beta)/2,\ \rho=(\rho'+\beta)/2$，令 $u=\beta-\lambda$。每条长度 $V\gg A^{u/2}$。若 $c>1$，先去掉完整周期。余段长度 $N<A^{u/3}$ 时直接计数。其余情形
$$
            c>N\ge A^{u/3}>P^+(c)^{1000}.
$$
以 $c'=\operatorname{rad}(c)$ 记根基，则
$$
      \log\left(2\frac{\log c}{\log c'}\right)\log c'\ll\log c,
$$
因为 $x\log(2/x)$ 在 $0<x\le1$ 有界。所以 [Chang 定理 5 的 (0.3)、(0.4)](https://arxiv.org/pdf/1201.0299#page=2) 中的第二个长度条件亦成立，右边为 $o(\log c)$，而 $\log N\gg_u\log c$。该定理给余段和 $\ll N\exp(-\sqrt{\log N})$。合计得到 (2)，只需定理原文的平方根对数节省，无需其后评注中的加强。这里 $c=1$ 也由周期处理。经第 2 节和 502 式 (1) 得到两种逐点范围。

## 4. 例外导子用高次矩计数

设 $0<\nu<\beta$，更大的 $\nu$ 由此即得。取
$$
       \rho'=\beta-\nu/16,\quad \rho=\beta-\nu/32,\quad
       L_X=\log(4X),\quad R=2X L_X^B .
$$
在 $2\le f\le R$ 的全部本原非主特征中，取出存在 $X^{\rho'}\le H\le2X$ 满足
$$
                   \left|\sum_{n\le H}\psi(n)\right|
                              >H L_X^{-D-2}                         \tag{4}
$$
的特征。总数 $\ll L_X^{O(1)}$。说明细节。

给定长为 $N$ 的复数列 $a_n$，正整数 $1\le n\le N$，记 $S(t)=\sum a_n\mathrm e(nt)$。有
$$
  \sum_{2\le f\le R}\frac f{\varphi(f)}\sum_{\psi\bmod f}^{*}
                 \left|\sum_n a_n\psi(n)\right|^2
       \le\sum_{\substack{2\le f\le R\\a\bmod f,\ (a,f)=1}} |S(a/f)|^2
       \le (R^2+4\pi N)\sum_n|a_n|^2 .                              \tag{5}
$$
星号为本原特征。第一步对每个 $\psi$ 用
$\sum_{a\bmod f}\overline{\psi(a)}\mathrm e(an/f)=\psi(n)\tau(\bar\psi)$，
其中 Gauss 和模长为 $\sqrt f$，非单位处为零的证明见 [490 第 4 节](490-positive-major-arcs-at-the-full-shift.md)。平方后把单位群上的特征补齐，正交即得。第二步在圆上按 $R^{-2}$ 长度取以各既约分数为中心的小弧。因不同分数间距至少 $R^{-2}$，各弧内点不交。用 $|S|^2$ 弧平均加上弧上 $\int 2|S S'|$ 控制中心值，合计后 Parseval 及 $\|S'\|_2\le2\pi N\|S\|_2$ 给出结果。

在 $[X^{\rho'},2X]$ 用比 $1+L_X^{-D-4}$ 的端点，补入右端点。向上取邻近端点只增加 $\le H L_X^{-D-4}+1$ 个整数，所以只须在 $O(L_X^{D+5})$ 个端点检验 (4) 阈值的一半。固定一个端点 $H_1$，取整数 $m>3/\rho'$，写
$$
     \left(\sum_{n\le H_1}\psi(n)\right)^m=\sum_{n\le H_1^m}a_n\psi(n).
$$
系数满足 $0\le a_n\le\tau_m(n)$，其中 $\tau_m$ 为 $m$ 个正整数的有序分解数。由 $\tau_m(p^a)\le(a+1)^{m-1}$ 和 Euler 积，
$$
       \sum_{n\le H_1^m}|a_n|^2
           \le H_1^m\sum_{n\le H_1^m}\frac{\tau_m(n)^2}{n}
           \ll_m H_1^m L_X^{O_m(1)} .
$$
因 $H_1^m\ge X^3\ge R^2$，(5) 给出 $2m$ 次矩 $\ll H_1^{2m} L_X^{O_m(1)}$。除以阈值的 $2m$ 次幂后合计端点，得到所述个数。这里没有对 $A$ 或 $q$ 的权作平均。

对满足 (4) 的特征，必有 $f>X^{3\beta-\nu/2}$。否则对一般模数用第 3 节所引 Burgess 界的 $r=3$，相对费用
$$
    \ll H^{-1/3} f^{1/9+\tau}
        \le X^{-5\nu/144+(1+o(1))\tau}
$$
对充分小的固定 $\tau$ 矛盾。在只计无立方因子 $A$ 时，先去掉 $B_3(f)>L_X^{3B}$ 的特征，由 (3) 它们不会出现。若 $f\le X^{4\beta-\nu/2}$，则 $B_3(f)^{3/4} f^{1/4}\le X^{\rho'-\nu/16+o(1)}$，再按第 3 节无立方因子的切分，仍与 (4) 矛盾。

对每个留下的 $f$、每个 $d\le L_X^B$，把 $f/(f,d)$ 放入 $\mathcal D_X$。必要时在无立方因子版本中另建一份集合。因为
$$
                f\mid Ad\quad\Longleftrightarrow\quad f/(f,d)\mid A ,
$$
不被这些数整除的 $A$ 都满足 (2)。每个入选数大于 $X^{3\beta-\nu/2}/L_X^B$，其倍数按 $2X$ 除以该数计，故可把集合大小和全部对数幂吸收入 $X^{\nu/2}$。无立方因子版本同理。由 502 得 (1)。

## 5. 与原问题的距离

这里估计的是给定平移量、任意模数权下的绝对偏差。对原 $q=be\le A^{9/16}$，[497](497-absolute-averages-with-the-residue-equal-to-the-shift.md) 已经覆盖其长度。加长模数可用于将右侧分解为更多指定因子的和，但 (1) 右侧的调和质量不能省去。尤其是 (4) 的例外集再小，也不能代替逐个偶数所需的估计。[501 式 (1)](501-removing-small-and-repeated-factors-by-frequency.md) 中大素数与多素因子项合计的抵消仍需证明。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_503.py`。[有限复算](check_503.py) 核对 7,000 组导子、1,711 个诱导和、85 个矩及其中 3,740 次 Gauss 反演、14,400 组尺度。[SparseShortConductors.lean](SparseShortConductors.lean) 的 10 条局部定理与 502 合计 20 条，锁定 Lean 4.36.0 和 Mathlib 下通过，公理限于 `propext`、`Quot.sound`、`Classical.choice`。这里未形式化 (1)、(5) 及引用的特征和定理。
