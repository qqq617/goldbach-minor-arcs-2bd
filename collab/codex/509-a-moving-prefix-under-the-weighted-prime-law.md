# 带素因子权的移动 Möbius 前缀和两个频率的相关

## 1. 估计

沿用 [508](508-a-finite-model-for-weighted-divisor-squares.md) 的原行、$A,L,\ell,U,Z,g,G,w_p,\mathcal N$。取固定的 $K\ge1$ 和整数 $m\ge1$。设
$$
   \ell^4\le Y\le L/\ell^2,\quad X=L/Y,\qquad
   g(p)=h(\log p)\quad (e^Y<p\le Z),
$$
其中 $1\le h\le K$，在 $[Y,L]$ 至多分成 $m$ 个常值区间。其余素数仍可任给 $0\le g(p)\le K$。记
$$
 B=\sum_{\substack{p\le e^Y\\p\nmid A}}\frac{g(p)}p,\qquad
 E=\int_Y^L h(u)\frac{du}{u}.
$$
$E\ge\log X$。任取 $A^{.028}\le D\le U$，对 $M_D(n)=\sum_{d\mid n,\ d\le D}\mu(d)$ 有
$$
   \boxed{\displaystyle
   \mathbb E M_D(\mathcal N)^2
           \ll_{K,m} \ell^{O_{K,m}(1)}
                             \frac{\exp(3B+E)}{X}.}                 \tag{1}
$$
特别地，$D=D_{r,b}$ 可随 $r,b$ 移动。对任意固定 $\eta>0$，取 [508 式 (3)](508-a-finite-model-for-weighted-divisor-squares.md) 中的 $\lambda=\mu\mathbf1_{d\le D_{r,b},\,(d,A)=1}$ 或 $\lambda=\mathbf1_{d=1}$，得
$$
 \begin{split}
  \sum_{rv+bc=A}(\log v)(\log b)G(c)M_{D_{r,b}}(c)^2
          &\ll A L^\eta\frac{\exp(4B+2E)}X,\\
  \sum_{rv+bc=A}(\log v)(\log b)G(c)
          &\ll A L^\eta\exp(B+E).
 \end{split}                                                       \tag{2}
$$
此处先用 $\eta/2$，Mertens 公式分段给 $\sum_{p\le Z,\ p\nmid A}g(p)/p\le B+E+O_{K,m}(1)$。$c$ 与 $\mathcal N$ 都只含不整除 $A$ 的素数。对 $h\equiv u\ge1,\ B=0$，两式的主因子分别为 $X^{2u-1}$、$X^u$。式 (1) 中的分母 $X$ 来自保留 Möbius 符号的二重积分。

## 2. 频率相关

写
$$
 f_t(n)=\prod_{p\mid n}(1-p^{-it}),\qquad
 R(t)=\exp\!\left(\int_Y^{\max(Y,L/(1+L|t|))}
                             h(u)\frac{du}u\right).
$$
对任意固定 $C>0,\ |s|,|t|\le L^C$，
$$
 \left|\mathbb E f_t(\mathcal N)\overline{f_s(\mathcal N)}\right|
       \ll \ell^{O_{K,m}(1)} e^{3B}\frac{R(t-s)}{R(t)R(s)}.          \tag{3}
$$
事实上，左边为下列有限乘积的模
$$
    \prod_{\substack{p\le U\\p\nmid A}}
       \big(1+w_p(p^{-i(t-s)}-p^{-it}-p^{is})\big).
$$
用 $|1+z|^2\le\exp(2\Re z+|z|^2)$，$w_p\ll_K1/p$，平方项合计 $O_K(1)$，不必假设每个因子非零。$p\le Z$ 时 $w_p=g(p)/p+O_K(1/p^2)$，所以 $p\le e^Y$ 的实部至多 $3B+O_K(1)$，$Z<p\le U$ 的贡献为 $O(\log\ell)$。中段补入 $p\mid A$ 所付为 $O_K(\log\ell)$，由 $A/\varphi(A)\ll\ell$ 即得。

对 $|\tau|\le2L^C$，分段使用[带余项的素数定理，Fiori、Kadiri 和 Swidinsky](https://arxiv.org/abs/2206.12557)，同 [501](501-removing-small-and-repeated-factors-by-frequency.md) 的分部求和，
$$
 \sum_{e^Y<p\le Z}\frac{h(\log p)\cos(\tau\log p)}{p}
      = \int_Y^L h(u)\cos(\tau u)\frac{du}{u}+O_{K,m}(\log\ell)
      = \log R(\tau)+O_{K,m}(\log\ell).                              \tag{4}
$$
第一步使用 $O_{K,m}((1+|\tau|)e^{-c_1\sqrt Y})=o(1)$ 的素数误差，补 $\log Z$ 到 $L$ 的积分付 $2K\log\ell$。第二步当 $\tau=0$ 直接成立。否则在 $u\le1/|\tau|$ 用 $1-\cos(\tau u)\le(\tau u)^2/2$，其上每段分部积分为 $O(K)$。将 $\min(L,1/|\tau|)$ 换为 $L/(1+L|\tau|)$ 至多改两倍端点，截在 $Y$ 处不增误差。三次使用 (4) 即得 (3)。

## 3. 处理正好在整数上的截点

取 $\delta=L^{-J_1}$，$J_1$ 取依赖 $K$ 的充分大常数。将 $[-1,\log D]$ 的指示同支于 $[-\delta,\delta]$ 的光滑非负单位积分函数卷积，记为 $W$。所用函数是一个固定函数的缩放。对 $\log d\ge0$，只有 $|\log(d/D)|\le\delta$ 可能有误差。包括 $d=D$ 在内，替换 $M_D(\mathcal N)$ 为 $\sum_{d\mid\mathcal N}\mu(d)W(\log d)$ 的平方误差至多
$$
    4^{\omega(\mathcal N)}
       \sum_{\substack{d\mid\mathcal N\\|\log(d/D)|\le\delta}} 1.
$$
其期望为 $O_K(L^{-10})$。为看清这里的均匀性，先记
$\mathbb E 4^{\omega(\mathcal N)}=\prod(1+3w_p)\ll_K L^{O_K(1)}$。强制 $d\mid\mathcal N$ 时，期望带上指示会再乘 $\prod_{p\mid d}4w_p/(1+3w_p)\le C_2^{\omega(d)}/d$，$C_2$ 只依赖 $K$。不在模型支集内的 $d$ 给零。故用 Cauchy，
$$
 \sum_{|\log(d/D)|\le\delta}\frac{C_2^{\omega(d)}}d
 \le\left(\sum_{d\le2D}\frac{C_2^{2\omega(d)}}d\right)^{1/2}
       O\big((\delta+1/D)^{1/2}\big)
 \ll L^{O_K(1)}(\delta+1/D)^{1/2}.
$$
首因子可直接用 Euler 乘积。这里需要 $D$ 的幂下界。

写 $\widehat W(t)=\int W(u)e^{itu}du$。Fourier 反演给
$$
 \sum_{d\mid\mathcal N}\mu(d)W(\log d)
      =\frac1{2\pi}\int_{\mathbb R}\widehat W(t) f_t(\mathcal N)\,dt,
 \qquad |\widehat W(t)|\ll\frac L{1+L|t|}(1+\delta |t|)^{-2}.
$$
$\sup_t|f_t|\le2^{\omega(\mathcal N)}$，故 $|t|>L^{2J_1}$ 的尾在平方均值中至多 $L^{O_K(1)}(\delta L^{2J_1})^{-4}\ll L^{-10}$。以下 (3) 可用 $C=2J_1$，没有让频率依赖于随机积的大小。

## 4. 沿频率差积分

对截断积分展开平方，按 (3) 放缩。令 $a=Lt,\ b'=Ls$，用
$$
    H(a)=\frac{\mathbf1_{|a|\le L^{1+2J_1}}}
                       {(1+|a|)R(a/L)}.
$$
因 $h\ge1$，
$$
 H(a)\le\min\{X^{-1},(1+|a|)^{-1}\},\qquad
 R(u/L)\le1+\frac{e^E}{1+|u|}\mathbf1_{|u|\le X}.
$$
前式从下端积到 $L/(1+|a|)$，后式从 $L/(1+|u|)$ 积到上端。于是 $\int H\ll_{J_1}\ell,\ \int H^2\ll1/X$。对每个 $u$，$\int H(a)H(a-u)da\le\int H^2$。因此
$$
 \begin{split}
  \iint H(a)H(b')R((a-b')/L)\,da\,db'
     &\le\left(\int H\right)^2+
               e^E\int_{-X}^X\frac{du}{1+|u|}\int H^2\\
     &\ll \ell^2+e^E\ell/X\ll \ell^2 e^E/X .
 \end{split}
$$
这就控制了 $t$ 接近 $s$ 的整条带。乘回 (3) 的外因子，再加第 3 节两处误差，得到 (1)。

## 5. 复验

[程序](check_509.py) 核 144 个复相关、264 个边界项、144 个移动平方和，另在 35 个离散模型中核 1,975 个平移和 1,056,275 对频率。[FourierCovarianceAtMovingCuts.lean](FourierCovarianceAtMovingCuts.lean) 的 8 条定理核局部实虚部、平方模、核的不等式和有限平移。`python -B -X utf8 collab/codex/check_509.py`。解析估计、连续积分和素数定理未形式化。
