# 在共同素因子处保留可逆比例

## 1. 目标和记号

要对 [354 式 (4)](354-a-determinant-after-two-fourier-transforms.md) 的所有几何模数 $c=Q v_{\rm out}$ 作第二次二维 Poisson，使得三个新指标的有效长度都含因子 $g^2/(c,g)$，并能用 [357 式 (2)](357-character-average-at-a-fixed-translated-cusp.md)。这里 $(g,Q)=1,\ (\lambda,g)=1$，沿用该文的 $X,Z,W,\mathcal W$；先设 $g\ge2$。记
$$
       h=(g,c),\quad G=g/h,\qquad
       c=c_{\rm out}c_{\rm in},\quad
       (c_{\rm out},g)=1,\quad c_{\rm in}\mid g^\infty .
$$
记号 $k\mid g^\infty$ 表示 $k$ 的每个素因子都整除 $g$，不限定其指数。原来两个 Fourier 坐标仍记 $u,v$，外层的 $v_{\rm out}$ 不在这两个坐标中。

只在 $c_{\rm out}$ 上用 354 第 4 节的本原分解，得到
$$
 \begin{gathered}
  D\mid c_{\rm out},\quad C=c_{\rm out}/D,\quad b,d\mid C,\quad
  L_*=(C,bd),\quad \Delta=D b d/L_*,\\
  i=D b I',\quad v=D b V,\quad u=D d U,\quad k=D d K,\qquad
  \mathfrak d=\mu(b)\mu(d)\frac{\varphi(c_{\rm out})}{\varphi(C)} .
 \end{gathered}
$$
$C/L_*\mid UV-I'K$。在 $c_{\rm in}$ 上保留原比例，把它乘单位 $b/d$ 后，精确条件为
$$
      U\equiv\alpha I',\qquad K\equiv\alpha V\bmod c_{\rm in},
                 \qquad \alpha\in(\mathbb Z/c_{\rm in})^\times .       \tag{1}
$$
每个可行的 $\alpha$ 都计一次，不能只看行列式。令
$$
 \begin{gathered}
     P_0=c_{\rm in}/h,\quad P'=(C/L_*)P_0,\qquad (G,P')=1,\\
     R'=G U+\lambda(L_*/d)P',\qquad
     S=G V-\lambda(L_*/b)P',\qquad
     M'=(R'S-G^2 I' K)/P' .
 \end{gathered}
$$
由 (1) 与外部行列式条件，$M'$ 是整数。354 的 $r,s,m$ 依次为 $h D d R', h D b S,h\Delta M'$。

## 2. 去掉与 $g$ 互素的行公因子

先设 $M'\ne0$。取 $a$ 为 $(R',I')$ 中与 $g$ 互素的最大因子，取
$$
    a_0=(a,C/L_*),\quad a_1=a/a_0,\quad P_1=C/(L_* a_0),\quad
    P=P_0P_1 .
$$
有 $(a_1,P_1)=1,\ a_1\mid M'$。以后写
$$
 R'=a R,\quad I'=a I,\quad M'=a_1 m,\qquad
 R S-G^2 I K=P m,\quad (R,I)\mid g^\infty .                         \tag{2}
$$
本篇余下的 $m$ 是这个新指标。记
$$
  A_1=\lambda L_*/(d a_1),\quad B_1=\lambda L_* a_0/b,\quad
  \kappa=\lambda D d,\qquad \omega=\lambda D b a .
$$
$A_1$ 的分母与 $g$ 互素，故在 $p\mid g$ 处可作单位使用。此时
$$
    U/a=(R-A_1P)/G,\qquad V=(S+B_1P)/G,\qquad
              m\equiv-A_1B_1P\bmod G .                             \tag{3}
$$
$U$ 为整数只要求 $R\equiv A_1 P\bmod G$，而在 (1) 中取 $U/a$ 与 $I$ 即可。反过来，(2)、(3) 连同这两个坐标的整性、(1) 恢复全部条件。特别地，$C/L_*\mid UV-I'K$ 是由 (2) 模 $C/L_*$ 且 $(G,C/L_*)=1$ 得到的。

定义局部附加权 $F(R,S)$ 为在这些条件下的 $\mathrm e_g(-\kappa K)$ 乘 (1) 中的单位比例数，条件不成立时置零。$K=(R S-Pm)/(G^2 I)$，符号由光滑权限制。对固定 $I,m$ 写
$$
  L=g G^2 I,\qquad
  \mathcal A(\ell,n)=\sum_{R,S\bmod L} F(R,S)
                                    \mathrm e_L(\ell R+n S).
$$
第 3–4 节将证明 $F$ 按这两个周期定义良好，并给出
$$
 \boxed{\begin{gathered}
   \mathcal A(\ell,n)=
    G\sum_{\alpha\bmod h}^{*}
          \zeta_\alpha\,S_{j_\alpha}(\ell P_0,n m P_1;L),\\
    n\equiv\kappa A_1P,\qquad \ell\equiv-\kappa B_1 P\bmod G .
 \end{gathered}}                                                     \tag{4}
$$
若任一余类不符，左边为零。$S_{j_\alpha}$ 是 357 第 2 节的限制和，内部单位 $j$ 在模 $g$ 的固定单位类 $j_\alpha$。固定 $I,P_1\bmod g$ 和其余除数标签后，$j_\alpha$ 与 $\ell,n,m$ 无关，$\zeta_\alpha$ 模长 1，可写成 $\ell$ 的权乘 $(n,m)$ 的权，不再依赖 $I,P_1$ 的高位。

## 3. 还有 $p\mid G$ 的地方

逐素数计算 (4)。下文在 $p$ 处写「模 $t$」均指模 $p^{v_p(t)}$，$\mathrm e_{t,p}$ 表示 $\mathrm e_t$ 在中国剩余分解中的 $p$ 分量。准确地，令 $t_p=p^{v_p(t)}$，则
$\mathrm e_{t,p}(z)=\mathrm e_{t_p}(z\overline{t/t_p})$，允许 $z$ 是 $p$ 整的有理数。这一定义满足 $\mathrm e_{rt,p}(r z)=\mathrm e_{t,p}(z)$。若 $p\nmid g$，则 $R$ 对 $I$ 为单位，直接取 $j=R/P_0,\ S\equiv mP_1/j\bmod I$，得到所需的完整局部 Kloosterman 和。

以下 $p\mid g$。先给两类素数共用的换元。对 (1) 的一个比例及其任选提升，令
$$
      T=(R-G I\alpha)/P,\qquad T\equiv A_1\bmod g .
$$
这是 (1) 第一个同余的等价写法，因为 $G h P_0=g P_0$，$P_1$ 为单位。由 (2) 得
$$
 P(T S-m-B_1 G I\alpha)=G^2 I(K-\alpha V),
 \qquad
 T S\equiv m+B_1G I\alpha\bmod g G I .                             \tag{5}
$$
在 $V$ 整时，第二个同余等价于 $K$ 整且满足 (1) 的第二式。由 $T\equiv A_1\bmod g$ 及 (3)，(5) 已保证 $S\equiv-B_1P\bmod G$。换 $\alpha$ 的提升不改变这些条件。

现在设 $p\mid G$，于是 $P_0,P$ 是单位，$c_{\rm in}$ 与 $h$ 的 $p$ 部分相等。对每个 $\alpha\bmod h$ 的单位，$R$ 在模 $g$ 的类
$$
        R_*\equiv A_1 P+G I\alpha\bmod g
$$
内任取，必为单位，$T$ 也是单位。$S$ 由 (5) 给出一个模 $g G I$ 的类，故在模 $L$ 下有 $p^{v_p(G)}$ 个提升。这说明条件和重数有周期 $L$，相位也是如此，因为
$$
  \mathrm e_{L,p}(\ell R+n S)\,\mathrm e_{g,p}(-\kappa K)
   =\mathrm e_{L,p}\big(\ell R+(n-\kappa R)S+\kappa P m\big).
$$
和过提升时要求 $n\equiv\kappa R\equiv\kappa A_1P\bmod G$。用 (5) 有
$$
     S-Pm/R\equiv
            \frac{G I\alpha(m+B_1 R)}{T R}\pmod{g G I}.
$$
故相位化为 $\mathrm e_{L,p}(\ell R+n Pm/R)$ 乘
$$
 \boxed{\displaystyle
  \zeta_{\alpha,p}
    =\mathrm e_{h,p}\left(
        \frac{n-\kappa R}{G}\,\frac{m+B_1 R}{G}
                                    \frac{\alpha}{T R}\right).}      \tag{6}
$$
两个商都为 $p$ 整。由于 $h G=g$，只需 $R\bmod g,\ T\bmod g$，可取 $R_*,A_1$。所以 (6) 与 $I,P_1$ 的高位无关。取 $j=R/P_0$，其类 $j_\alpha\equiv R_*/P_0\bmod g$。即得 (4) 在此素数的因子，包括提升倍率。

为看 $\ell$ 的限制，在限制和中以 $L/G$ 的局部倍数平移 $j$。因 $g\mid L/G$ 且 $L\mid(L/G)^2$，逆元的一阶式已精确成立。非零要求
$$
          \ell P_0\equiv n m P_1/j_\alpha^2\bmod G .
$$
代入 $j_\alpha\equiv A_1 P_1$ 及 $m,n$ 的类，得到 (4) 的第二个同余。即便 $p\mid I$，上述步骤亦不需要对 $I$ 取逆。

## 4. $p\mid g$ 但 $p\nmid G$ 的地方

此处 $G$ 为单位，$g,h$ 的 $p$ 部分相同，$P$ 可以含任意次 $p$。直接用 $R$ 作 Kloosterman 变量会遇到非单位，改用 $T$。把 (1) 的比例暂记为 $\widetilde\alpha\bmod g P_0$，令 $\alpha=\widetilde\alpha\bmod g$。对固定的 $R$，下列两组数据等价，且逐个计数：
$$
 \begin{array}{ll}
 \widetilde\alpha\bmod g P_0\ \text{单位},&
       R\equiv A_1P+G I\widetilde\alpha\bmod g P_0,\\
 \alpha\bmod g\ \text{单位},\quad T\bmod L,\ T\equiv A_1\bmod g,&
       R\equiv P T+G I\alpha\bmod L .
 \end{array}
$$
正向取 $T=(R-G I\widetilde\alpha)/P$。反向取
$\widetilde\alpha=(R-P T)/(G I)$，后一同余保证它是 $p$ 整且模 $g$ 等于 $\alpha$。因为 $L$ 与 $g I$ 的 $p$ 部分相同，改变 $T$ 的提升恰只改变 $\widetilde\alpha$ 的提升。由此在 $R$ 上求和时每个 $(T,\alpha)$ 只给出一个 $R\bmod L$。由 (5)，
$$
              S\equiv (m+B_1G I\alpha)/T\bmod L .
$$
特别地，$R$ 改变 $L$ 的倍数时，(1) 中的可行比例可以被置换，重数保持不变；$K\bmod g$ 亦不变。

代入相位，令 $j=P_1 T$。于是 $j_\alpha\equiv P_1 A_1\bmod g$，从 $\mathrm e_{L,p}(\ell P_0j+n mP_1/j)$ 以外余下
$$
 \boxed{\displaystyle
  \zeta_{\alpha,p}=\mathrm e_{gG,p}
    \left(\alpha\left(\ell+\frac{B_1 n}{T}
                     -\kappa\left(B_1P+\frac mT\right)
                     -\frac{\kappa B_1G I\alpha}{T}\right)\right).}   \tag{7}
$$
这里 $T$ 可直接取 $A_1$，只用 $P_1,I\bmod g$。该式是 $\ell$ 的权乘 $(n,m)$ 的权，无需估计二次 Gauss 和。联立各处，$\zeta_\alpha=\prod_{p\mid g}\zeta_{\alpha,p}$，便完整证明 (4)。

## 5. 再作一次 Poisson

写 $\widehat{\mathcal W}$ 为 354 第 5 节的二维 Fourier 变换。固定 $D,b,d,a,I,m$ 后，354 式 (4) 中含 $X^{-2}$ 的这一项（尚须乘 $\mathfrak d$）等于
$$
 \boxed{\begin{aligned}
 &\frac{\mathrm e_g(\omega I)}{D^2 b d a I}\,
    \frac1h\sum_{\alpha\bmod h}^{*}
      \sum_{\ell,n}\zeta_\alpha
          \frac{S_{j_\alpha}(\ell P_0,n m P_1;L)}{L}\\
 &\qquad\qquad \cdot
      \widehat{\mathcal W}_{Z,h\Delta a_1 m/g^2,D b a I/X}
           \left(\frac{\ell G X}{D d a L},\frac{n G X}{D b L}\right).
 \end{aligned}}                                                      \tag{8}
$$
和的类由 (3)、(4) 给出。确实，$R,S$ 的尺度分别是 $G X/(D d a)$ 和 $G X/(D b)$。由二维 Poisson 及 (4) 的提升因子，外面是
$$
        \frac{G^3}{D^2 b d a L^2}
               =\frac{1}{D^2 b d a I}\frac{1}{h L}.
$$
因此余下单位比例按 $1/h$ 归一化，取绝对值合计这些标签不损幂。由 354 式 (5)，有效长度为
$$
       |m|\lesssim\frac{gG}{\Delta a_1},\qquad
       |n|\lesssim\frac{gG}{a_0 a_1},\qquad
       |\ell|\lesssim\frac{gG d}b .                                \tag{9}
$$
当 $G>1$ 时由余类限制，三者均不能为零。$G=1$ 时，$M'=0$ 尚未作上述变换，$n=0$ 或 $\ell=0$ 也需另估。因 $I>0$，即使 $R=0$，$a$ 的定义和 (2) 均不变。

## 6. 复验

运行 `python -B -X utf8 collab/codex/check_358.py`。[脚本](check_358.py) 直接从 (1)、(2) 逐个数比例，另算 (4)、(6)、(7) 的整数相位直方图。有 1,690 组周期检验，共计 588,241 个可行比例。其中 712 组同时出现第 3、4 节的不同素因子，521 组有 $P_0>I$，409 组出现重复比例，1,157 组有 $(g,I)>1$。对 6,760 组允许类和另 2,412 组含零频率的情形，直方图完全相同；对 1,772 组不允许类，直接检查原相位重数在完整非平凡周期下不变。这里包括某些 $m=0$ 的局部检验，后文对原和的零行列式仍将单独计数。
