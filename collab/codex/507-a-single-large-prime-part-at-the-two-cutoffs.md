# 含小素因子的行只须保留一个截点和一个大素因子积

## 1. 要估计的原行

用 [504 式 (2)](504-cutting-the-original-prime-row-at-the-product.md) 的原窗和缺段指示 $\mathcal Z_K$。本篇取 $\epsilon=10^{-5}$，以精度 $J\ge 2$ 选段。$A$ 逐个为充分大的偶数，$L=\log(2A)$。令
$$
 \begin{gathered}
 \alpha=.055,\qquad \beta=.12,\qquad
 \Delta=L^\alpha,\qquad H=\exp(L^\beta/2),\qquad \kappa=1.36,\\
 p=P^-(c),\qquad s=\prod_{\substack{q\mid c,\ q<H\\q\ {\rm 素数}}} q,\qquad
 R(d)=\prod_{\substack{q\mid d,\ q\ge H\\q\ {\rm 素数}}}q .
 \end{gathered}
$$
在 $p\le\exp(\Delta)$ 的行上有 $p\mid s$。记 $\mathcal W$ 为下列全部**带端点标签**的除数，
$$
   (E,d),\qquad E=U\ \text{或}\ V_b,\qquad
                  d\mid c,\quad \mu(d)\ne0,\quad E e^{-\Delta}<d\le E.
$$
两端数值即使相同也按两个标签计。不要求 $p\nmid d$。令 $\mathcal L$ 为原行中 $\mathcal Z_K(c)=1,\ p>\exp(\Delta)$ 的部分。令 $\mathcal S$ 为原行中满足下列全部限制的部分，
$$
 \begin{gathered}
 \mathcal Z_K(c)=1,\quad p\le\exp(\Delta),\quad
          \omega(c)\le\kappa\log L,\quad \log(U/V_b)>L^{.13},\\
 \mathcal W\ne\varnothing,\qquad
           \#\{(E,R(d)):(E,d)\in\mathcal W\}=1 .
 \end{gathered}                                                       \tag{1}
$$
对 $\mathcal S$ 中的每行，写唯一的值为 $(E,R)$。则 $R\mid c$ 平方自由，$P^-(R)\ge H$，且 $E\exp(-L^{.13})<R\le E$。用 $\varsigma_U=1,\ \varsigma_{V_b}=-1$。下式中 $\sum_{\mathcal L},\sum_{\mathcal S}$ 已包含原来的 $(\log v)(\log b)$。在 504 的书面输入下有
$$
 \boxed{\displaystyle
 P(A)=\sum_{\mathcal L}\big(M_U(c)-M_{V_b}(c)\big)
    +\sum_{\mathcal S}\varsigma_E\mu(R)
        \sum_{\substack{j\mid s/p\\ E/(pR)<j\le E/R}}\mu(j)
    +O(A L^{-.002}).}                                                \tag{2}
$$
第二项仍可能有很多 $j$，并未把它们的带符号和取成 $\pm1$。第一项不要求 $c$ 有任何 $\le\exp(L^{.055})$ 的素因子，仍需估计。对 (1) 中的筛选，下面证明的是被删原行的**绝对**费用。

## 2. 两个不同的权参数

令 $W=\#\mathcal W$，$d_b(c)=M_U(c)-M_{V_b}(c)$。[505 式 (2)](505-pairing-the-two-endpoints-before-the-odd-transform.md) 对 $m=\operatorname{rad}(c)$ 和 $p=P^-(c)$ 给出
$$
     |d_b(c)|\le W\qquad(p\le\exp(\Delta)).
$$
这一步只使用平方自由除数，允许 $p^2\mid c$。在 $\mathcal Z_K(c)=1$ 上用 [494 式 (7)](494-wider-bands-by-charging-only-first-appearances.md) 放大到固定有限组避开条件之并。每一组均满足 [506](506-tilting-one-and-two-divisors-near-moving-cutoffs.md) 的假设。以下用该文的 $\sum^*$，以及只允许 $(1+\log L)^{O(1)}$ 损失的 $\ll_\ell$。$V_b\ge A^{.028}$ 使两个端点都可使用 506 式 (1)。

先在 $\omega(c)>\kappa\log L$ 上用 $u=\kappa>1$，将 $W$ 乘 $u^{\omega(c)}L^{-\kappa\log u}$。合计费用至多
$$
             \ll_\ell A L^{\alpha-1+\kappa(1+2\epsilon)-\kappa\log\kappa}
                    \ll_\ell A L^{-.0024}.                         \tag{3}
$$
现在只在 $\omega(c)\le\kappa\log L$ 上计 $R(d_1)\ne R(d_2)$ 的有序对。用 506 的 $g,x,y$。一枚 $\ge H$ 的素数只整除其中一个 $d_i$，所以 $\max(x,y)\ge H$。若 $\min(x,y)<\exp(\sqrt L)$，用 $B_s$，费用指数
$$
                         2\alpha-\beta+4\epsilon<-.0099 .
$$
若两个商都大，用 $B_l$，取 $u=\kappa/2=.68$。这时
$u^{\omega(c)}L^{-\kappa\log u}\ge1$，方向由 $u<1$ 给出。费用指数为
$$
     2\alpha-2+2u(1+2\epsilon)-\kappa\log u < -.0049 .               \tag{4}
$$
每种情况都合计四种端点组合。设一行中有两个或更多不同值 $R(d)$。给每个 $(E,d)\in\mathcal W$ 配上任一具有不同值的标签，组成一个以它为第一项的有序对。映射是单射，即使只有一份标签具有第二种值。故这一行的 $W$ 至多是所计有序对总数。这就支付了所有被删行的权重，在 (4) 上不用再乘除数函数。

为核对余量，只需 $\log(34/25)\ge.307$ 及 $\log(17/25)\ge-.386$。对 $h=.307,-.386$ 分别有
$$
     (256/(256-h))^{256}\le 34/25,\ 17/25
$$
（依次取对应右端）。用 $\log r\ge1-1/r$ 即得。以上有理幂比较在 Lean 中按原整数计算。

## 3. 区分两个截点

当 $V_b=U$ 时原项为零。当 $0<\log(U/V_b)\le L^{.13}$ 时，
$$
            T/U<b\le T\exp(L^{.13})/U.
$$
确实 $V_b=\lfloor T/b\rfloor<U$，给出 $T/b<U$，且 $T/b\ge V_b$。这一段的 $\sum_b(\log b)/b\ll L^{.13}$。在 506 第 2 节只将 $b$ 合计到这段，用第一式 $u=1$，因此 $\sum^* W$ 在此段的费用至多 $\ll_\ell A L^{\alpha+2\epsilon+.13-1}$。

余下有 $\log(U/V_b)>L^{.13}$。对每个候选 $d=R(d)j$，$j\mid s$，有
$$
     \log s\le\omega(c)\log H
          \le(\kappa/2)(\log L)L^{.12},\qquad
                    \Delta+\log s<L^{.13}.
$$
所以 $\log E-L^{.13}<\log R(d)\le\log E$，两个端点的区间不交。第 2 节已保证所有候选的 $R(d)$ 相同，故只可能出现一个端点。这也给出了第 1 节的 $R$ 范围。配对后精确要求 $p\nmid d$ 和 $E/p<d\le E$，所以 $j\mid s/p$，且 $\mu(d)=\mu(R)\mu(j)$。反过来每个 (2) 所列 $j$ 自动产生一个满足上述条件的 $d=Rj$。不再附加由其他行选出的条件。没有候选时整行抵消。结合 (3)–(4) 和 504 式 (2)，吸收有限段数、$\ell^{O(1)}$ 及前缀误差，即得 (2)。

## 4. 这组参数允许的范围

把 $\epsilon$ 取得足够小，给定 $1<\kappa<2$，两种权的最优选择分别是 $\kappa,\kappa/2$（先令 $\epsilon=0$）。微分 $u-\kappa\log u$ 和 $2u-\kappa\log u$ 可见。可取
$$
 0<\alpha<
 \min\left(1-\kappa+\kappa\log\kappa,\
       1-\frac{\kappa}2+\frac{\kappa}2\log(\kappa/2)\right),\qquad
                         2\alpha<\beta<1/2 .
$$
第一项递增，第二项递减，两者相等时 $\kappa=\exp(1)/2$。故在这种计数下 $\alpha$ 可取到
$$
                    \alpha<1-\frac{\exp(1)}2\log2=.0579153\ldots .
$$
此时用任一 $\beta<\beta'<1-\alpha$ 代替 $.13$，(2) 的对数节省改成依赖余量的某个正数。该上限只比较 (3)–(4) 所用的估计。

## 5. 复验

执行 `python -B -X utf8 collab/codex/check_507.py`。[脚本](check_507.py) 用整数幂核对两个对数界，在 14,600 行中枚举 276,070 个带端点的候选，其中 12,151 行出现不止一种大素因子积。另核对 9,816 组有限单射和 2,090 组指数。[OneLargePartAtTheCut.lean](OneLargePartAtTheCut.lean) 的 9 条定理核对两个对数界及其应用、端点分离、大素因子与两商和提取固定符号。与 506 合计 19 条，用锁定 Lean 4.36.0 和 Mathlib 通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。上界筛、图估计与 (2) 未形式化。
