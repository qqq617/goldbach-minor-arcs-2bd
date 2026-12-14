# 在既约分母上选择正权

## 1. 把交叉项还原到同一个平方

取 [555](555-two-simultaneous-denominator-cutoffs.md) 的 $Z=C N/G,\ f_0,U$ 及 $Q=st,\ k=a t-b s$。为避免混淆，原位置的右外素数改记为 $r_0$，这里的 $r,p$ 仅为正整数。可在下述任意上端选择两列实权
$$
       1\le r\le R,\quad 1\le p\le P_1,\quad
       R\ge C,\quad P_1\ge N,\quad R P_1\ll C N A^{.118}.
$$
实际使用时上端取足以包括原范围的固定倍数。设 $0\le U_r\lesssim1/r,\ 0\le L_p\lesssim1/p$，写
$$
   \Phi(\alpha)=\sum_{n\in\mathbb Z}f_0(Z(\alpha-n)),\qquad
   J_s(r,x)=\mathbf1_{s\nmid r}\sum_{a\ne0}
              \psi_s(a/H)\mathrm e_r(A a x\bar s).
$$
沿用 [554](554-completing-every-solution-of-the-congruence.md) 的 $T$，所以 $\sum_s J_s(r,x)=T(r,A x)$。定义正泛函
$$
     \mathcal P(W)=Z\sum_{r,p}U_r L_p
                \sum_{x\bmod r}^*\sum_{y\bmod p}^*
                             \Phi(x/r-y/p)W(r,x) .
$$
令 $\mathcal B$ 使用 555 式 (2) 的 $U_r,L_p$。则
$$
 \boxed{\displaystyle
    \sum_{s\ne t}\sum_{a,b\ne0}
        \psi_s(a/H)\overline{\psi_t(b/H)}\mathcal B(st,A(a t-b s))
      =\mathcal P\!\left(|T(r,A x)|^2-\sum_s |J_s(r,x)|^2\right).}    \tag{1}
$$
对 555 式 (2) 先看 $s\mid r$ 或 $t\mid r$ 的项。每项的非零行列式 $B$ 满足
$$
     (r,Q)\mid B,\qquad
               |B|\le U R P_1/Z\ll A^{.118}G=o(S),
$$
故这些项全为零。其余用 $x\equiv Q i\bmod r,\ y\equiv-j\bmod p$，两次都是既约类的双射。实权成为同一个 $\Phi(x/r-y/p)$。复相位中 $k i\equiv a x\bar s-b x\bar t\bmod r$。于是可以先合回 $s,t$，得到 (1)。即使 $r\mid A$ 也包含在内。

两列的正性只加在既约分母上。若要用回除数和，取
$$
    u_c=c\sum_{m\le R/c}\mu(m)U_{mc},\qquad
    z_d=d\sum_{m\le P_1/d}\mu(m)L_{md}.
$$
由 $\sum_{m\mid n}\mu(m)=\mathbf1_{n=1}$ 得到 555 的两列，且 $|u_c|,|z_d|\lesssim1$。它们都可以取负值。

## 2. 对角只按两列的质量支付

写 $M_r=r U_r,\ N_p=p L_p$，则
$$
 \boxed{\displaystyle
   \mathcal P\!\left(\sum_s |J_s|^2\right)
       \lesssim S H\left(\sum_r M_r\right)\left(\sum_p N_p\right)
              +(S H)^2\left(\sum_{r\mid A} M_r\right)\left(\sum_p N_p\right).}
                                                                    \tag{2}
$$
确实 $b=(r,p)$ 整除 $x p-y r-n r p$，这个整数不为零，且绝对值至多 $U r p/Z$。每个值至多有 $b$ 组解，先模 $r$ 决定 $x$ 再取 $y,n$。所以
$$
              \sum_{x\bmod r}^*\sum_{y\bmod p}^*\Phi(x/r-y/p)
                            \ll (r p/(Z b))b=r p/Z .
$$
$r\nmid A$ 时既约性给 $A x\not\equiv0\bmod r$。支集强制 $r\gg Z/P_1\gg C/(G A^{.118})$，因而 $r>S$ 有固定余量。按 554 第 3 节在 $a$ 上 Poisson 及除数计数，$\sum_s |J_s|^2\lesssim S H$。余下 $r\mid A$ 用平凡界即得。以
$$
                          \mathcal N=\frac{G^2}{F N^2 S^3}
$$
归一化，(2) 的两项至多
$$
     \lesssim A^{.118}\frac{G^2 H}{F S}
              + A^{.118}\frac{G^2 H^2}{F C}
        \lesssim A^{-.00132}+A^{-.138535}.
$$
这里用 $P_1\ll N A^{.118}$ 和 $\sum_{r\mid A}1\lesssim1$。上端的多余长度可以全部给 $r$ 列，也可由两列分摊。

## 3. 直接装入原位置

在 [554 第 1 节](554-completing-every-solution-of-the-congruence.md) 的原位置 $c=u r_0,\ u-d=l g$ 上，要求
$$
            U_c\gg1/c,\qquad L_d\gg1/d .
$$
只需在这两种分母各自的投影上要求下界。取 $r=c,p=d$，以 $x$ 代表 $g\bar d\bmod c$，令 $y=(d x-g)/c$。因 $(g,cd)=1$，两份分数都既约，且 $x/c-y/d=g/(cd)$。因此 $Z U_c L_d\Phi(x/c-y/d)\gg 1/G$，这里在已知固定倍区间上选 $f_0\ge1$。重数按 554 第 1 节。由正性和原位置数
$$
       \left(\frac{\mathcal R_G}{N^2 S^2}\right)^2
               \lesssim\mathcal N \mathcal P(|T|^2).
$$
结合 (1)–(2)，**只要构造一对**符合条件的权，使 (1) 左端乘 $\mathcal N$ 后具有固定幂的上界节省即可。它是实数，下界由 (2) 自动给出。这也说明为何可以在除数和内使用有符号的 $u_c,z_d$，同时扩大两列的支集。

## 4. 复验

[脚本](check_556.py) 采用反演后两列都含负数的权。核对 867 块的交叉项和 756 个邻近分数对，其中 108 个满足 $r\mid A$，另查 48 个原位置的两个既约分数。[PositiveWeightsOnReducedFractions.lean](PositiveWeightsOnReducedFractions.lean) 的 8 条局部定理核相位、行列式、邻居和对角尺度。运行 `python -B -X utf8 collab/codex/check_556.py`。第 3 节所需的单侧上界尚未得到。
