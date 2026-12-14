# 只留一个硬截点，最小素因子很大的行只用短频率和

## 1. 三部分

用 [511](511-averaging-the-lower-product-away-from-the-upper-cut.md) 的原整数窗与 $\sum^\#$，$b>A^{.4665}$，取 $\epsilon=10^{-5}$ 并固定所需的段。$W$ 取该文的光滑下端，密度在 $I$ 内部有紧支撑。令
$$
  L_0=\log A,\quad L=\log(2A),\quad\ell=1+\log L,\quad
  \ell^2\le Q\le L^{1/10},\quad Y=A^{1/Q}.
$$
$Q$ 可随 $A$ 改变。定义 $p=P^-(c),\ \Delta=L^{.055},\ H=\exp(L^{.12}/2)$，并写
$$
 s=\prod_{\substack{q\mid c\\q<H}}q,\qquad
 R(d)=\prod_{\substack{q\mid d\\q\ge H}}q,\qquad
 \mathcal D=\{d\mid c:\mu(d)\ne0,\ A^{2113/4000}/b<d\le U\}.
$$
两个积都只取素数。用下列三个互不相交的条件。

* $\mathcal S$ 要求 $p\le e^\Delta,\ \omega(c)\le1.36\log L$，并要求
$$
              \{R(d):d\mid c,\ \mu(d)\ne0,\ Ue^{-\Delta}<d\le U\}
                       =\{R\}
$$
是单元素集，记其元素为 $R$。于是 $Ue^{-L^{.13}}<R\le U$。
* $\mathcal M$ 要求 $e^\Delta<p\le Y,\ \mathcal D\ne\varnothing$，且 $c\in\mathcal R_{.01}$，即 [510](510-an-adaptive-factor-count-before-fourier-inversion.md) 的共同限制。
* $\mathcal G$ 要求 $p>Y,\ \mathcal D\ne\varnothing$，$c$ 平方自由且 $\omega(c)\le7\log Q$。此时因 $Y>\exp(\sqrt L)$，缺段指示自动为 1。

取非负光滑函数 $\psi$ 支于 $(0,1)$，积分为 1。对 $x\in[0,1]$ 令
$$
 \begin{aligned}
    J_Q(x)&=\int_{Q^3(x-1/16)+1}^\infty\psi(t)\,dt,\\
    h_b(x)&=J_Q(x)-W(\log_A b+x),\qquad
    a_b(n)=\int_0^1 h_b(x)e^{2\pi i n x}dx .
 \end{aligned}
$$
用 $f_t(c)=\prod_{q\mid c,\ q\ {\rm 素数}}(1-e^{-it\log_A q})$。则在 511 的书面输入下，逐个充分大的偶数 $A$ 有
$$
 \boxed{\begin{split}
  P(A)={}&
   \sum_{\mathcal S}^\#\mu(R)
                    \sum_{\substack{j\mid s/p\\U/(pR)<j\le U/R}}\mu(j)
         +\sum_{\mathcal M}^\# M_U(c)\\
    &+2\Re\sum_{1\le n\le Q^4}
                   \sum_{\mathcal G}^\# a_b(n) f_{2\pi n}(c)
            +O\left(A L^{-.002}+\frac{A\ell}{Q}\right).
 \end{split}}                                                       \tag{1}
$$
例如 $Q=\ell^2$ 时第三部分至多 $\ell^8$ 个正频率，仅保留 $\omega(c)\le14\log\ell$，总误差 $O(A/\ell)$。取 $Q=L^{.003}$ 时为 $L^{.012}$ 个正频率，误差 $O(A L^{-.002})$。两个选择的 $\mathcal M$ 不同。与 [507 式 (2)](507-a-single-large-prime-part-at-the-two-cutoffs.md) 相比，第一部分没有下端标签，第二部分也不用 $V_b$。第三部分的两端信息保留在 $a_b(n)$ 中。

## 2. 两个有硬截点的和

从 [511 式 (1)](511-averaging-the-lower-product-away-from-the-upper-cut.md) 出发。先只在 $p\le Y$ 上用 [512 式 (1)](512-smooth-divisor-weights-on-the-original-prime-row.md)，取 $u=k=1,\ y_1=1/Q$，则
$$
          \sum_{p\le Y}^\# |B_W(b,c)|\ll A\ell/Q.                  \tag{2}
$$
在 $e^\Delta<p\le Y$ 时，先将 $\mathcal D=\varnothing$ 的原差（恰为零）删掉，再由 (2) 去掉下端，然后在 $M_U$ 上用 [510 式 (1)](510-an-adaptive-factor-count-before-fourier-inversion.md) 取 $\delta=.01$，费用 $O(A L^{-.005})$。这给出 $\mathcal M$。

在 $p\le e^\Delta$ 时直接由 (2) 去掉下端。配对给出精确式
$$
      M_U(c)=\sum_{\substack{d\mid c,\ p\nmid d\\ U/p<d\le U}}\mu(d).
$$
故按 [507 第 2 节](507-a-single-large-prime-part-at-the-two-cutoffs.md)，只用 $U$ 的一个标签。简述计数，令 $N$ 为 $(Ue^{-\Delta},U]$ 内平方自由除数个数。用 [506 式 (1)](506-tilting-one-and-two-divisors-near-moving-cutoffs.md) 的第一式取 $u=1.36$，支付 $\omega(c)>1.36\log L$ 的 $N$，费用 $\ll A\ell^{O(1)} L^{-.0024}$。其余行若有不止一个 $R(d)$，每个候选都可作为一份不同大素因子积的有序对的第一项。按 506 后两式及 507 式 (4) 付 $O(A\ell^{O(1)}(L^{-.0099}+L^{-.0049}))$。这里 506 的两窗口可相等。空集上 $M_U=0$，单值时 $\Delta+\log s<L^{.13}$，写 $d=Rj$，$p\nmid d$ 正好要求 $j\mid s/p$。这给出 $\mathcal S$ 的精确式。所有费用都在原行的绝对值上支付。

## 3. 粗糙行的宽度和频率

先在 $p>Y$ 时删去 $\mathcal D=\varnothing$ 的原差。这条限制一直保留。在 [500 式 (1)](500-positive-products-on-the-prime-row.md) 取 $g(q)=u\mathbf1_{q>Y}$，$1\le u\le6$。因 $\sum_{Y<q\le z}1/q\le\log Q+O(1)$（$q$ 为素数），对 $w\le U$ 且 $P^-(w)>Y$，
$$
         \sum_{p>Y,\ w\mid c}^\# u^{\omega(c)}
                       \ll A\ell Q^u\frac{u^{\omega(w)}}w.           \tag{3}
$$
这里 $D(w)=\prod_{q\mid w}q/(q-2)\ll1$，因为 $w\le U$，每枚素因子 $>Y$，数目至多 $Q$。$w=1$ 也适用。原差绝对值至多 $2^{\omega(c)}$，因为两个端点权在 $[0,1]$ 内。对 $\omega(c)>7\log Q$ 取 $u=6$，费用 $\ll A\ell Q^{6-7\log 3}\ll A\ell/Q$。若 $q^2\mid c,\ q>Y$，则 $q^2\mid A-rv$。按 $A-rv$ 计，母整数至多 $\sum_{q>Y} A/q^2\ll A/Y$ 个，$r<v$ 仅一种分解，$b$ 至多两种，已留行的权至多 $L^2 2^{7\log Q}$。这给出 $\mathcal G$ 的限制。

将 $M_U(c)$ 中的指示换成 $J_Q(\log_A d)$，只对
$$
                A^{1/16-1/Q^3}<d\le A^{1/16}
$$
可能付费。正整数 $d\le A^{1/16}$ 与 $d\le U$ 等价。由 (3) 取 $u=1,\ w=d$，总费用至多
$$
    \ll A\ell Q
      \sum_{\substack{1/16-1/Q^3<\log_A d\le1/16\\P^-(d)>Y}}\frac1d
              \ll A\ell/Q.                                         \tag{4}
$$
第二步中每项乘 $\log d\gg L$。写 $\log d=\sum_{q^m\parallel d}m\log q$，固定 $d/q^m$ 时，$q^m$ 落在对数长度 $L_0/Q^3\gg1$ 的区间中，故 $\sum_{q^m}m\log q/q^m\ll L_0/Q^3$，一次用 Chebyshev，二次以上绝对收敛。余下因子的倒数和由 $\prod_{Y<q\le A}(1-1/q)^{-1}\ll Q$ 控制，证毕。

因 $Q^{-3}<1/4000$ 对充分大的 $A$ 成立，两个过渡区间不交，且 $h_b$ 在 $[0,1]$ 两端附近均为零。作周期 1 延拓，对 $n\ne0$ 分部积分，有
$$
           |a_b(n)|\ll_j |n|^{-1}(1+|n|/Q^3)^{-j}.
$$
先作一次分部积分，两项导数的绝对积分均为 1，再做 $j$ 次时每次至多引进 $O_j(Q^3)$。每个 $d\mid c$ 满足 $\log_A d\in[0,1]$，故含下端的光滑差为
$$
     \sum_{d\mid c}\mu(d)h_b(\log_A d)
                =\sum_{n\in\mathbb Z} a_b(n) f_{2\pi n}(c).
$$
零频为零，因为 $c>1$。正负频率互为共轭。用 $j=4$，由 (3) 取 $w=1,\ u=2$，$|n|>Q^4$ 的费用至多 $O(A\ell Q^2 Q^{-4})$。合并 (2)–(4) 得 (1)。三部分的相消尚未解决，不能以第三项的频率数替代对前两项的估计。

## 4. 复验

[程序](check_513.py) 核 14,999 行单端配对，其中 6,729 行有唯一的大素因子积，1,790 行有多种，6,480 行为空。另用六重均匀分布的两个过渡测试 40 组 Fourier 还原，合计 24,000 个正频率，最大绝对误差小于 $10^{-9}$。这是有限数值测试。[OneHardEndpointAndShortFrequencies.lean](OneHardEndpointAndShortFrequencies.lean) 的 8 条局部定理核大因子数尾、过渡尺度、空支撑及误差。运行 `python -B -X utf8 collab/codex/check_513.py`。原行的渐近式仍为书面证明。
