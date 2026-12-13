# 五素数修正项的最大指数放宽到 0.27475

## 1. 整格结论

取 [384 第 1 节](384-the-middle-of-five-primes.md) 的五枚真素数，以 $\log n$ 归一的指数为
$$
      .13938\le a\le b_1\le c\le d\le k,\qquad a+b_1+c+d+k=1 .
$$
左积 $n$ 及右侧 $b,e$ 的原整数条件、独立区间、单位中心和可分离对数权如该文。这里用右**素数** $b$ 及 $\mu(e)$，$\pi=\log_A b,\ \eta=\log_A e,\ q=\pi+\eta$。不把 $b_1$ 与 $b$ 混用。对每个充分大的偶数 $A$，$L=\log(2A)$。在 [394](394-the-inverse-column-through-three-eighths.md) 和 [395](395-two-left-products-for-one-right-prime.md) 所列书面输入下，若
$$
        .529\le q\le.5625,\quad \pi\le.5,\quad \eta\le.0625,\quad
                    \boxed{\quad k\le.27475,\quad}                   \tag{1}
$$
则对任意固定 $J>0$，
$$
     \sum_{\rm 格}\lambda(n;\text{标签})(\log b)\mu(e)
      \left(\mathbf1_{be\mid A-n}-\frac{\mathbf1_{(n,be)=1}}{\varphi(be)}\right)
                         \ll_J A L^{-J}.                              \tag{2}
$$
沿用 $n,A-n\ge A/L^{C_0}$。当 $k\le.265$ 直接用 384，余下 $k\in[.265,.27475]$。以下先把 394 的改进带入三枚短积的整模估计。

## 2. 额外层因子及逆元列

在 [380 第 2 节](380-two-fourth-moments-at-multiples-of-the-original-level.md) 保留该节的 $d,v,V=dv,s,t,S$ 和 $Q=s d t$，其中 $s\asymp S,\ t\asymp dS$，$d,v,s,t$ 两两互素且平方自由。此节中的 $d$ 暂时与五枚指数无关。该文式 (2) 仍成立，改取
$$
                W=\max(SV^2,S^{1/4}X^2),\qquad X=VR .
$$
确实，$S^{1/7}\lesssim R\lesssim S^{2/7}$ 仍用 352，$W=SV^2$ 至允许损失。更长的 $R\lesssim\sqrt S$ 时，按 380 保留 $b_1\mid d$ 在 $d_*=D_s b_0 b_1 h_0$ 中，层的固定部分仍为 $s b_0$。因为 $W\ge d^2 S$，能将 $d t/b_0$ 提升至长度 $W/b_0$。380 式 (3) 正是 394 第 2–4 节所估计的提升后谱和。该处 $D_s b_0\mid d_*$、$d_* R\lesssim S$ 仍成立。392 式 (2) 的 $D$ 可有 $V$ 的素因子，$\gamma$ 估计正允许这种情况。与 $b_1$ 一起固定的公共除数不进入要求与 $V$ 互素的 $b_0$。其余原层、短列和大缩放的论证只用 $W\ge SV^2$。

因此 380 式 (4) 在该文条件下右边可取
$$
               1+\left(R_1/S_1^{3/8}\right)^{1/2}.                   \tag{3}
$$
在该式证明中取 $R=R_1/d,\ S=S_1/d$，固定 $d$ 的首个平方费用为
$d^{-1}(dv)^2\max(1,(R_1/d)^2/(S_1/d)^{3/4})$。对 $d\asymp D_1$ 合计，开四次方与 $1/\sqrt{D_1 v}$ 抵消后只需 $d^{-1+3/8}\le1$。其余一项仍由 $1/2-\theta>1/4$ 合格，$\theta=7/64$。

在 [381 式 (1)–(3)](381-auxiliary-primes-inside-the-signed-transform.md) 及 [383 式 (1)–(2)](383-the-repeated-prime-and-short-dual-blocks.md) 的整模判据中，若 $7(\sigma-h)>\sigma$ 有统一余量，则可改取
$$
      \beta=\sigma+\tau,\qquad
               K_c=\tfrac12(5\beta/8-h)_+ .                         \tag{4}
$$
确实长对偶块使用 381 第 6 节的 $d_1=1$ 或 $u'$，均达到 (3) 的 $R\gtrsim S^{1/7}$。其余包括 $v>H/U$ 的层外除数、加回两轴、重复标记、短对偶块、位置数及旧空间估计均如 381、383，未要求短对偶列也共用 (3)。

## 3. 选取一组短积

恢复 $a,b_1,c,d,k$ 的指数意义。取
$$
            B=a+c,\quad C=b_1+d,\quad \nu=a+c+k .
$$
有 $B\le C,\ B+C=1-k$，因此 $B\le.3675,\ C\ge.362625$。若 $B\ge.3546$ 或 $C\le.3746$，用 [390 式 (1)](390-returning-to-the-right-prime-on-a-product-interval.md) 的两槽选择。若都不满足而 $2C-B+q\le.9995$，用 395。至此可设
$$
       \nu\ge (1+a)/2\ge.56969,\qquad
                       3\nu\le 1+q+k+.0005 .                         \tag{5}
$$
前式用 $b_1+d\le c+k$，后式用 $2C-B+q\ge.9995$。取 $h=\nu+q-1,\ f=\nu-q$。**两种标记都用最小、居中、最大三枚**。

* $2h\le k+.0004$ 时，标记 $c$。由 (5) 以及排序关系得到 384 式 (3)。例如 $c\ge(1-2k)/3\ge.15016$，由 $2h\le k+.0004$ 和 (5) 消去 $q$ 得 $4\nu\le2.0007+1.5k$，故 $\nu<.604$。该文的第一组即可。
* $2h\ge k+.0004$ 时，标记 $k$。由 (5) 可取辅助素数指数 $\alpha=.0001$，即 $2\nu\le1+k$。对 $0\le\tau\le.0001$，置 $\beta=k+\tau$，有 $\beta<2h$ 和 $7(k-h)>k$。按 (4)，最主要的一式只须
$$
 \frac{\nu+q}2+\frac32\beta-1+
          \frac{(3(f+\tau)-25k/32)_+}4+
          \frac{(5\beta/8-h)_+}2<-.0001 .                           \tag{6}
$$
这里 $\beta>.25$，第一列第四矩费用用了 381 式 (8) 的第二个上界。

把两个正部分别取 0 或线性分支，(6) 左边是下面四式的最大值
$$
 \begin{array}{ll}
  (\nu+q+3k-2)/2+3\tau/2, &
     (5\nu-q+167k/32-4)/4+9\tau/4,\\
  29(k+\tau)/16-1/2, &
     (3\nu-3q+207k/32-2)/4+41\tau/16 .
 \end{array}
$$
由 (5) 依次使用 $\nu+q+3k\le1.999334$、$5\nu-q+167k/32\le3.93427$、$k\le.27475$、$3\nu-3q+207k/32\le1.99454$，四式均合格。381 的其余前提及 383 的重复标记与大除数项均有严格余量，连续验证见 [WideFive.lean](WideFive.lean) 的 `wide_large_ok`。该验证对 $J_c$ 用两个上界的较小值，(6) 已以较大的值证明所需式。按 383 对每个充分大的 $A$ 取得 (2)。

以上分界只用来选择整格估计。代表点按 $\log n$ 或 $\log A$ 归一的差异及每格指数变化都是一致的 $o(1)$，由各最终判据的严格余量吸收。特别是整数比较先按 390、395 或 381 的顺序处理，分界不用插进谱和。

例如 $(a,b_1,c,d,k)=(.166,.166,.16775,.2255,.27475)$，$q=.5625$ 时 $B=.33375,\ C=.3915,\ \nu=.6085,\ h=.171$。在 $\tau=0$ 处，若把 (6) 末项改回 $(11k/17-h)_+/2$ 则上界为正，(4) 给出的上界小于 $-.002$。这里展示的是同一标记和同一估计中的改进。

## 4. 复验

根目录运行 `python -B -X utf8 collab/codex/check_396.py`。[脚本](check_396.py) 对 395 的 $(B,d),(C,d),(B,d+\eta),(C,d+\eta)$ 四种分配分别核对 81,805、124,685、75,863、80,259 组有理尺度，包括两个判断各自的等号和相邻点。其中 3 组须从 307 的上界换到 389。本篇选择 $B,C$ 的单区间、双乘积、标记 $c$ 和标记 $k$ 五种分支分别检查 5,786、1,617、22,097、6,387、12,795 组。在最后一支，两个端点和内部的 $\tau$ 检查中有 13,265 次用旧逆元费用所得表达式非负。

锁定 Lean 4.36.0 和 Mathlib 下五个局部模块共 38 条定理通过，无警告，公理限于 `propext`、`Classical.choice` 和 `Quot.sound`。其中 [TwoProducts.lean](TwoProducts.lean) 的 5 条与 [WideFive.lean](WideFive.lean) 的 4 条为新增。连续指数结论 `wide_product_choice` 不依赖有理抽样。谱估计、右端筛权及 (2) 仍为书面推导。
