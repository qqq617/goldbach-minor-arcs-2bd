# 扩大整数范围以前引入单位变量

## 1. 对四素数中间一对的改进

在 [335 式 (10)](335-the-short-prime-through-13392.md) 的 $\mathcal C_4^*$ 中，保持 [322](322-the-four-prime-intervals.md) 的原素数、端点和中心。令 $A$ 逐个取充分大的偶数，$L=\log(2A)$。照 [333](333-the-middle-pair-with-one-congruence.md) 取整格，用代表点的 $\log n$ 归一左侧，令
$$
 \begin{gathered}
 x\le y\le z\le w,\quad x+y+z+w=1,\qquad
 \nu=y+z,\quad\sigma=y,\quad q=\log_A(be),\quad f=\nu-q,\quad h=\nu+q-1,\\
 \alpha=\max(.0001,2\nu+3\sigma-2+.00005),\qquad\theta=7/64 .
 \end{gathered}
$$
实际指数与代表值有一致的 $o(1)$ 差异。此支已有 $.5705\le\nu\le.5776,\ .281\le\sigma\le\nu/2,\ .529\le q\le.5625,\ x>.13392$ 及 $2q+6x+7/96\ge1.9997$。以下整格可消去
$$
 \boxed{\quad q\le.5347\quad\text{或}\quad
 \left(\alpha\le.016,\quad\alpha+.00005\le f,\quad
                  (17/4+\theta)\alpha+\sigma/4-h\le-.0001\right) .\quad} \tag{1}
$$
具体地，沿用 (10) 中的权，在每个这样的整格上证明
$$
        \sum_{\rm grid}(\log v)(\log b)\mu(e)D_{be}(n)\ll_J A L^{-J}
                      \qquad (J>0).                                \tag{2}
$$

若 $q\le.5347$，由 $3\nu\le 2(1-x)$ 和上列条件有
$$
 1/4+f/4-\sigma\le0,\quad \sigma/4-h\le0,\quad
 \nu+1.5\sigma-1+(10\sigma-27h)_+/134\le-.00004 .
$$
末式把两分支分别代入 $\sigma\le\nu/2,\ \nu\le2(1-x)/3$ 即得。使用 322 第 3 节的整模估计，式 (3) 中的谱指数正由这里控制。其余对角、零频、同素数项的条件由该节列出的 $f,h$ 上界及 $\sigma\ge.281$ 直接满足。

## 2. 第二次 Cauchy 前后

以下 $q>.5347$，使用 (1) 第二部分。在中间两枚素数上写 $ds$，$s\asymp S=A^\sigma,\ d\asymp D$。另外两枚的积为 $m\asymp M$。置 $N=DS,\ MN\asymp_{\log} A,\ l=be\asymp Q,\ F=N/Q,\ H=L^4 Q/M$。外权可依赖 $m,l$。先按 [318 第 3 节](318-removing-the-upper-six-prime-range.md) 与 333 第 5 节平均辅助素数 $a\asymp A^\alpha,\ (a,lA)=1$，按 $ds\bmod a$ 分组，作第一次 Cauchy。完整周期在合计 $a$ 后用两素数的大筛，$QA^\alpha/N\le A^{-.00005+o(1)}$。混合项的相对费用 $\lesssim\sqrt N/M$，同一标签至多 $\lesssim A^\alpha/F$。

非相同的两份写为 $c,ds$，有 $c-ds=l f_0\ne0,\ (c,ds)=1$。这是由于 $(l,cds)=1$ 且 $|f_0|\ll F$ 小于每个素因子。按 318 分别去掉 $a^2\mid f_0$、撤去 $a\nmid l$，总相对费用 $\lesssim A^\alpha/F+A^{-\alpha}+1/F$。留下 $f_0=\pm ag,\ (a,g)=1,\ g\asymp G\ll F/a$。以 $\delta\mid(l,A)$ 容斥。Poisson 后按 318 第 4 节分离光滑权，提取 $M/Q$。对每个 $a,\delta,G$ 和符号，目标是比 $N^2/a$ 省固定幂。

关键是在原位置上 $(c,g)=1$。事实上若素数整除 $c,g$，由 $c-ds=\pm lag$ 它也整除 $ds$，矛盾。同理 $(a,c)=1$。所以存在唯一单位 $z_0\bmod c$ 使 $g z_0\equiv d\bmod c$，并且
$$
             \mathrm e_c(A a g h_1\overline{ds})
                  =\mathrm e_c(A a h_1\overline{z_0 s}).             \tag{3}
$$
这里取一种符号，另一种可作同样的共轭处理。$z_0$ 在给定 $g,c,d$ 后固定，不依赖 $s,h_1$。

在 $g,c,d$ 上作第二次 Cauchy，位置数 $\ll GND$。照 318 只对 $g\delta$ 放宽到全部余类的平方和，保留 $ds\equiv c\bmod a$，因为原位置上 $d$ 是模 $ag\delta$ 的单位且 $(a,g\delta)=1$。现在以非负光滑权扩大 $c,d$，并对 **每个** 满足 $g z_0\equiv d\bmod c$ 的单位分开取平方。所需的上界为
$$
\begin{aligned}
 \mathcal W^\natural={}&\sum_{\substack{g\asymp G\\(g,a)=1}}
 \sum_{\substack{c,d\ge1\\(c,a)=1}}w_1(c/N)w_2(d/D)
 \sum_{\substack{z_0\bmod c\\g z_0\equiv d\bmod c}}^*
 \sum_{i\bmod g\delta}
 \left|\sum_{\substack{s\asymp S,\ (s,c)=1\\s\equiv i\bmod g\delta\\
                                      ds\equiv c\bmod a}}
       \lambda_s\sum_{h_1\ne0}\eta(h_1/H)
                         \mathrm e_c(A a h_1\overline{z_0s})\right|^2,\\
 \mathcal D={}&\frac{(N^2/a)^2}{GND}=\frac{D^2S^3}{G a^2}.
\end{aligned}                                                        \tag{4}
$$
要证 $\mathcal W^\natural/\mathcal D$ 省固定幂。素性和 $(s,A)=1$ 均在 $\lambda_s$ 中。新位置允许 $(g,c)>1$ 或 $(d,c)>1$，只增加非负项。若把单位变量放在绝对值内求和，新增交叉项便没有这个保证。

## 3. 补全时差商自动落在第二个指标

展开为 $s,t$，则 $ag\delta\mid s-t$。记 $k=h_1t-h_2s$。若 $k=0$，因 $H\ll S$，只能 $s=t,\ h_1=h_2$。每个 $c$ 至多选 $O(D/a)$ 个 $d$，每个 $d$ 至多有 $(c,g)$ 个 $z_0$，由
$$
          \sum_{c\asymp N}(c,g)\ll N\tau(g)
$$
可知相对费用至多 $\lesssim aG^2 H/S\lesssim F^2H/(aS)$，指数 $2f+h-\sigma-\alpha\le-.082$。

若 $k\ne0$，在 $d$ 上按下列两个条件作 Poisson
$$
       d\equiv c\bar s\bmod a,\qquad d\equiv g z_0\bmod c .
$$
模 $a,c$ 互素。故补全指标为 $j$ 时产生 $\mathrm e_a(j\bar s)\mathrm e_c(jg z_0\bar a)$。单位变量换为 $z_0=a y_0\bmod c$，则连同原相位 $\mathrm e_c(A a k\overline{z_0 st})$ 合得
$$
   \frac{D}{ac}\sum_{j\in\mathbb Z}\widehat w_2(j D/(ac))
              \mathrm e_a(j\bar s) S(A k\overline{st},g j;c).        \tag{5}
$$
该式兼容 $(g,c)>1$。直接交换 318 式 (6) 的 $g$ 一般是错的。例如 $c=g=3$，$3\mid A,\ 3\nmid jst$，(5) 内的和为 2，而把 $g$ 放回第一指标后为 $-1$。

$s\ne t$ 时位置数 $\lesssim S^2/a$，$s=t$ 时 $\ll GS$。在 $j=0$ 用 Ramanujan 和及 $\sum_{c\asymp N}(Ak,c)/c\lesssim1$，相对费用 $\lesssim GH^2/(DS)$，指数至多 $2h-q\le-.28$。其余 $0<|j|\ll_{\log}aS$，照 318 第 5 节在 $a_0=1,a$ 上容斥 $(a,c)=1$，用 $|k|\asymp K,\ |j|\asymp J$ 分离 $c/N$ 与归一化光滑权。提取 $D\sqrt{st}/a$，余下正是 [336 式 (2)](336-a-variable-quotient-on-the-second-index.md) 的形式，因
$$
   X^2\asymp\frac{A G K J}{S^2 N^2}\asymp_{\log}
       \frac{aG}F\frac{K}{K_0}\frac{J}{aS},\qquad K_0=C_0 H S .
$$
处于 $s=t$ 时用 [277 式 (11)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 取 $r=s^2,\ t_*=a_0$。第二指标 $g j$ 的系数二范数 $\lesssim\sqrt J$，长度 $\lesssim S^2$。第一指标中 $k=s(h_1-h_2)\ne0$ 的二范数 $\lesssim H^{3/2}\sqrt{K/K_0}$，足以支付小频率。相比于下式只另付 $A^\theta(aG/S)\sqrt H$，指数至多 $\theta+f+h/2-\sigma\le-.05$。

当 $s\ne t$ 时，$\delta$ 的限制只截取位置子集，适用 336 式 (3)。相对于 (4) 的费用为
$$
 \lesssim \frac{(D S/a)(S^2/a)\sqrt{a S}\, H}{D^2 S^3/(G a^2)}
                \left(\frac{F}{aG}\right)^\theta
 \lesssim \frac{F H\sqrt S}{D\sqrt a}
      = A^{\nu+1.5\sigma-1-\alpha/2+o(1)}
      \le A^{-.000025+o(1)} .
$$
$\delta\mid A$ 及二进块只损任意小幂。两次 Cauchy 前所需对数精度于最后选定，得到 (2)。

## 4. 余项与复验

从 $\mathcal C_4^*$ 再删去 (1) 的整格，所得记为 $\mathcal C_4^\natural$，格内真素数权不变，得到书面规约
$$
       I(A)=2\mathcal H_4^*(A)+2\mathcal C_4^\natural(A)
                +\mathcal V_6^*(A)/60+O(A L^{-1/2}).                \tag{6}
$$
由排序给出的 $2y\le\nu,\ 3\nu\le2(1-x),\ y\ge2\nu+x-1$ 及 (1) 的否定，$\mathcal C_4^\natural$ 的代表点必满足
$$
       q>.5505,\qquad .13392<x<.13763,\qquad
                \nu>.5749,\qquad y>.2869 .
$$
在这里 $\alpha\le f-.00005$ 是首次平方中相同标签给出的限制。例 $x=.134,\ y=.288,\ z=.2885,\ w=.2895,\ q=.5625$ 有 $2\nu+3\sigma-2=.017,\ f=.014$，仍未处理。另一例 $x=.1378,\ y=.2873,\ z=.2874,\ w=.2875,\ q=.5625$ 有 $2\nu+3\sigma-2=.0113$，超过 333 的 $.0103$，满足 (1)。最大右端点作尺度极限。

运行 `python -B -X utf8 collab/codex/check_337.py`。[脚本](check_337.py) 在模 $ac$ 的整数群代数中比对了 84,513 个补全相位项。含 2,955 个由非单位 $g$ 新增的单位解、670 个多解纤维和 1,122 组直接移项会改变余数分布的情形。另核对 20,000 个 Hecke 乘积专门化及其中 72,143 个除数项。尺度网格上有 1,864 个低 $q$ 位置和 667,559 个满足高段判据的位置，后者含 130,316 个不符合 333 式 (1) 的位置。还剩 9,479 个位置，均通过本节的必要条件检查。这里数的是取 $w=z$ 时可行的 $(\nu,\sigma,q)$ 抽样，没有把网格比例解释为原和的比例。

[LiftedColumn.lean](LiftedColumn.lean) 的 14 条局部声明通过锁定的 Lean 4.36.0 和 Mathlib 复编，无警告，只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。包括单位相位、CRT、非负放大、调和权、固定指标的指数、两段尺度判定及 `lift_scale_residual`。336 的无穷谱估计及 (2)、(6) 尚未形式化。
