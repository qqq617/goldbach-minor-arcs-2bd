# 六因子余项可统一用一列自由整数和半权

## 1. 固定端点的结论

在 [318 式 (1)](318-removing-the-upper-six-prime-range.md) 的 $\mathcal U_{6,<}$ 内保持所有窗口和权，**仅将 $\mu(e)$ 换成**
$$
       W_Z(e)=-\sum_{\substack{d i=e\\i>Z}}\lambda_Z(d)\,\mu_2(d),
       \qquad
       \lambda_Z(d)=
          \begin{cases}1&d\le Z,\\1/2&d>Z,\end{cases}                \tag{1}
$$
其中 $Z=\lfloor A^{.0305}\rfloor,\ \mu_2=\mu*\mu$，$i$ 取普通正整数。记新和为 $\mathcal U_{6,\rm free}$。按 318 和 [310 第 1 节](310-seven-primes-and-the-two-six-prime-ranges.md)，明确写为
$$
 \begin{split}
 \mathcal U_{6,\rm free}(A)
   =-\!\!\!\sum_{\substack{d_1,\ldots,d_5,W,b,d,i\\
         R_1<d_j\le\lfloor A^{.189}\rfloor,\,
         \lfloor A^{.212}\rfloor<W\le\lfloor A^{.272}\rfloor\\
         n=d_1\cdots d_5 W\in I_A,\ b\in\mathcal B,\ i>Z\\
         di\le U,\ b d i>A^{.5495},\ (b d i,A)=1}}
     H_<(n,W) R_{z_0}(W)\prod_{j=1}^5 R_{z_0}(d_j)
                (\log b)\lambda_Z(d)\mu_2(d)D_{bdi}(n).
 \end{split}                                                       \tag{2}
$$
$H_<$ 是 318 第 1 节的两段权，$\mathcal B,I_A,U$ 和 $D$ 见 [319 第 1 节](319-the-right-divisor-in-the-lower-six-prime-range.md)，$L=\log(2A),\ R_1=\lfloor A^{.1336}\rfloor,\ z_0=\exp(L/\log^2(2L))$。$R_{z_0}$ 是最小素因子超过 $z_0$ 的指示。左边五个 $d_j$ 有序，和右边的 $d$ 无关。特别地
$$
 d\le\left\lfloor\frac{U}{Z+1}\right\rfloor<A^{.032}.
$$

对每个充分大的偶数 $A$，在所引书面估计下，有
$$
 \boxed{\displaystyle
   \mathcal U_{6,<}(A)=\mathcal U_{6,\rm free}(A)+O_J(A L^{-J}),\qquad
   I(A)=2\mathcal T_3(A)+\mathcal U_{6,\rm free}(A)/60+O(A L^{-1/2}).}  \tag{3}
$$
第一式允许任意固定 $J$。相比 319，(1) 不用按格改变 $B,C$，没有额外的双整数求和修正。要把各格合回 (2)，不能把原先合计过 $\mu(e)$ 前缀的薄段估计直接应用于 $W_Z(e)$。下面先在真素数的整个矩形上解决这一点。

## 2. 消除靠近平分的整格

以 (2) 左侧标签为互异素数，按升序记其指数 $x\le y\le z\le t\le u\le w$。$(n,A)=1$。加权比较可先用
$$
        |\mu(e)|+|W_Z(e)|\le1+\tau_3(e),
$$
$\tau_3=\mathbf1*\mathbf1*\mathbf1$。按 319 先作端带处理、物理分格和权分离，全程允许一致的 $o(1)$ 指数扰动。此时仅使用固定区间和排序，
$$
 \begin{gathered}
 .1336\le x,\qquad u\le.189,\qquad .212\le w\le.272,\qquad
 .99999\le x+y+z+t+u+w\le1,\\
 \pi=\log_A b,\quad\eta=\log_A e,\quad q=\pi+\eta,\quad
 .5495<q\le.5625,\qquad \pi\le.5,\quad\eta\le.0625 .
 \end{gathered}                                                     \tag{4}
$$
每个格中在差 $\mu(e)-W_Z(e)$ 上工作，以下整格估计都给出任意负对数幂精度。

**最大三枚超过模数。** 若 $t+u+w\ge q+.0002$ 且 $u+w+q\le.9998$，按 310 式 (2) 取最大三枚，指定 $t$ 作内列。若 $u+w+q\ge.9998$，则
$$
      q+.0002\le x+u+w\le.5992,\qquad x+w+q\le.981 .
$$
下界由 $x\ge.1336$ 和 $q\le.5625$，上界由补集及 $5x+w\le1$。按同一判据取 $x,u,w$，内列为 $u$。故只须处理
$$
               t+u+w\le q+.0002,\qquad w\le.27118.                  \tag{5}
$$
后式由 $2(.99999)+3w\le5(t+u+w)$。此处及下文两分支重叠时按前一分支取即可。

**最小两枚和最大一枚。** 令 $\nu=x+y+w$。若 $\nu\le\pi+.0002$，就有 $w\le.233$。以下选取指数和 $n_1$，固定 $w$ 为内列。

* $x+z+w\ge\pi+.0002$ 时，取 $n_1=x+z+w$。由 $x\le(\nu-w)/2,\ 3z\le1-\nu$，
$$
       n_1\le1/3+\nu/6+w/2\le.5333,\qquad
       3n_1-\pi+2\eta-1-w\le-.008 .
$$
第二式用 $\pi\ge\nu-.0002,\ x+y\ge.2672$。
* 其余取 $n_1=y+z+w$。由 $x+y+z\ge.43729$，$2x+w\le.5002$，有 $n_1\ge\pi+.005$。又 $z\le\pi+.0002-w-x$，故
$$
       n_1\le.5212,\qquad 3n_1-\pi+2\eta-1-w\le-.023.
$$

两种选择均用 [012 式 (3)](moments/012-splitting-the-centered-mobius-weight.md) 的 $j=1,\ \rho=\eta,\ \tau=w$。短积的另外两枚均大于 $A^{.1336}$，差商指数小于 $.047$。009 并未要求内列必须是三枚中的最小者。上面已检验对角，混合项指数至多 $-.1$，
$$
       n_1+\eta+1.5 w-1+7/192+2(1/4-w)/3\le-.006 .
$$
这样即使某个三元组与 $b$ 同时靠近 $\sqrt A$，也没有使用 [302 式 (2)](302-a-thin-left-product-and-the-endpoint-prime.md)。

**较低的 $w$。** 余下 $\nu\ge\pi+.0002$。若 $w\le q/2-.0626$，取内列 $y$，$\tau=y+\eta$，仍用 012。由 $5\nu\le 2+3w,\ y\ge(\nu-w)/2$ 得 $\nu\le.5312$ 和
$$
        3\nu-\pi+\eta-1-y\le2w-q+2\eta\le-.0002 .
$$
由 $4y\le1-w-x$ 得 $\tau\le.2261$，六阶谱指数至多 $-.014$，混合项至多 $-.1$。

**余下的格。** 满足 (5)，$\nu\ge\pi+.0002,\ w\ge q/2-.0626$。使用 319 式 (2) 的 $T,B,C$。该文第 2 节的尺度检验只须 $f\in[.0001,T]$，其中取 $j=1$ 时改用 $\nu-\pi\ge.0002$，完全足够。因此 $B\le0$ 的格仍可删。$B>0$ 时，对有除数落在 $[A^B,A^C]$ 的部分，按该文第 3 节作两列分离。原第 2 种权的 $d<A^B$ 改为 $d\le Z$ 或 $d>Z$，并加上 $i>Z$，仍然只有固定个乘积比较。允许 $e$ 有平方因子。

## 3. 半权的有限恒等式

现在只看无上述除数的整数。仍有 $C-B\ge.03053$ 和 319 式 (8) 的 $B\le\eta-.03043$。按 319 第 4 节，令 $a$ 是 $e$ 的全部 $>Z$ 素因子之积，含重数，$e=a g$。$a$ 只能是一枚素数或两枚素数之积。如果只有一枚，$a>A^C$ 且 $g<A^B$，故
$$
   2\log_A g < \log_A e -.03053\le .03197 .
$$
这里用的是同一个 $e$ 和两个固定门槛，不要求 $e$ 恰为格代表。两枚时 $g<A^{.0015}$。所以两种情形都有
$$
                          g\le Z<a,\qquad (g,a)=1 .
$$

对任意有该分解的整数，$d\mid e$ 时 $d\le Z$ 等价于 $d\mid g$，而 $e/d\le Z$ 等价于 $a\mid d$。由于 $\mu_2*\mathbf1=\mu$，有
$$
 \sum_{d\mid e,\ d\le Z}\mu_2(d)=\mu(g),\qquad
 \sum_{d\mid e,\ e/d\le Z}\mu_2(d)=\mu_2(a)\mu(g).
$$
第一组除数都满足 $e/d>Z$。于是
$$
       -2W_Z(e)=\mu(g)+\mu(e)-\mu_2(a)\mu(g).
$$
对于 $a=p,pr,p^2$，其中 $p\ne r$ 为素数，$\mu_2(a)$ 依次为 $-2,4,1$，都等于 $1+3\mu(a)$。即得 $W_Z(e)=\mu(e)$，包括 $g$ 含平方因子和 $a=p^2$ 的情形。至此在真素数矩形上已经证明所需的差估计。

## 4. 恢复左边的普通整数

两权之差仍以 $1+\tau_3(e)$ 控制。先恢复重复素数并使用 310 第 2、6 节，换成六个 $R_{R_1}$。最大素数槽多出的两枚素数乘积对应七枚估计，整模权允许相同的除数幂包络。再逐个改成 $R_{z_0}$，按 [003 第 3 节](moments/003-an-integer-expansion-through-six-factors.md) 及 [008](moments/008-a-longer-short-prime-range.md) 在两权的差上用所标记素数的方差，保留单位类中心。$e$ 上的权不改变左标记的独立性。可以先限 $\tau_3(e)\le L^{C_3}$，余项在真行用 $\tau(A-n)$ 的固定高阶矩、在中心用 $\sum_{be\le A}\tau(be)^{O(1)}/\varphi(be)$ 支付。原来对 $\tau(e)$ 的截断仍可另作，所有对数损失在应用各方差之前固定。这样得到 (3) 第一式。第二式直接代回 318。式 (1) 是整和中的替换，在可选除数存在的整数上并无逐项相等的断言。

## 5. 复核

运行 `python -B -X utf8 collab/codex/check_320.py`。[程序](check_320.py) 直接列举整数除数与卷积，检查 194,365 组 $(e,Z)$，含 1,087 个大素数平方和 34,897 个 $g$ 非平方自由的样本。另检查 468,464 组排序尺度，其中 4,260 组换到 $x+z+w$，29 组换到 $y+z+w$。[HalfDivisor.lean](HalfDivisor.lean) 新增 13 条局部引理，包括一般的 `six_weight_id` 及一枚、两枚大素因子的推论。与 319 一起在锁定 Lean 4.36.0 和 Mathlib 下复编 34 条，无警告，公理仅为三项标准公理的子集。第 2 节的实数估计不依赖离散抽样。式 (3) 的无穷估计仍是书面规约，四因子与六因子两份余项仍需估计。
