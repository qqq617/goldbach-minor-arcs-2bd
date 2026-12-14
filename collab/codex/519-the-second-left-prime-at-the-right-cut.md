# 在两个闭盒的右截点改用第二枚左素数

## 1. 剩下的范围

沿用 [446 式 (2)](446-six-remaining-right-factorizations-in-two-boxes.md) 的六项、标签、格和端点。写 $e=jP,\ b=DV$，记 $a=\log_A j,\ d=\log_A D,\ v=\log_A V$，$q=\pi+\eta$。本篇的 $V$ 按以下固定位置取。

| 盒 | 字串 | $V$ | $v$ 范围 |
|---|---|---|---|
| I | $56,036$ | 编号 6 | $[.29965,.30280]$ |
| I | $445$ | 两枚编号 4 之积 | $[.29965,.30280]$ |
| II | $45,135,1115$ | 编号 5 | $[.28965,.29580]$ |

第三项用 $v=\pi-d$，$d$ 是编号 5 的指数。对独立小格用代表值，保留 $d+v=\pi$，允许实际值的一致 $o(1)$ 偏移。在 446 及下文所用书面输入下，六项可同时换为只留以下格的和，逐个充分大偶数 $A$ 的总误差为 $O_J(A L^{-J})$，$J>0$ 任取。
$$
 \boxed{\begin{array}{ll}
    {\rm I}:  & y+a+v-q<.00001,\\
    {\rm II}: & v>.29390,\quad y+a+v-q<.00001 .
 \end{array}}                                                       \tag{1}
$$
符号和系数不变。特别地
$$
 \boxed{\begin{aligned}
 {\rm I}: &\quad v+a<.30256,\\
 {\rm II}: &\quad v+a<.29556,\quad a<.00166,\quad
                  d>.20439+a .
 \end{aligned}}                                                     \tag{2}
$$
(2) 只列必要条件，实际保留 (1)。盒 II 中 $a<.00166$ 把 446 的 $.0059$ 换掉。两盒分别取 $(y,v)=(.260,.300),(.267,.295)$ 且 $a=0,\ q=.5625$ 都还没有通过。

## 2. 独立地核两套输入

盒 II 先用 [517 式 (6)](517-a-right-prime-and-the-actual-projective-sample.md) 去掉 $v\le.29390$ 的三段。余下六项中取
$$
         U=Y,\quad m=XZT,\quad l=DP,\quad t=jV,\qquad
              f=y+a+v-q=y+a-d-\eta,\quad h=2q+f-1 .
$$
仍按 [446 第 3 节](446-six-remaining-right-factorizations-in-two-boxes.md) 和 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 作端点及比较的有限分离，分离 $jP$ 和 $DV$ 的原区间。$j<P$，故 $\mu(e)=-\mu(j)$。$445$ 中两枚编号 4 的严格次序只在 $V$ 上，其余各项中同号素数间的次序只在 $D$ 上。每个整数的表示重数为除数幂。标记 $Y$ 保持独立，原左对数权按槽分部求和。两次使用分离时按所需总精度预留对数幂。

设 $f\ge.00001$。两盒的 $f$ 上界依次为 $.00335,.00635$。对于 $V$ 为素数的五项，直接取 [518](518-reduced-fractions-for-a-composite-right-column.md) 中 $w=v,\ \nu=y$，甚至可用联合内权的版本。确实 $y+a+v<2/3,\ y+a<2v$，并且
$$
 2h+a-v\le-.025,\qquad 2h-y\le-.00355 .
$$
后一个上界在盒 II 还可换为 $-.00455$。这里 $j$ 可与 $V$ 一起进内列，外列不再承受其长度。

$445$ 的 $V$ 是合数。这里改用 [417 第 2–5 节](417-a-marked-prime-in-any-short-product.md)，该方法也给前五项的另一证明。须交代 $f<.00015$ 的小段。取该文的 $\sigma=y$，右内列 $t$ 任意。第 2 节大导子界中的 $Q/N\le A^{-.00001+o(1)}$ 仍压过任意对数幂，第 3 节的 $1/F$ 也一样。$q+f\le.56885$，故混合项仍有幂节省；$h\ge.1248,\ f\le.00635,\ h<y$，第 4 节的短积单位条件和非零差处理不变。第 5 节的费用直接代入，得
$$
 \begin{gathered}
    2f+h-y\le-.1,\qquad q+1.25f+y/2\le.71,\quad q+f+1.5y\le.97,\\
    .25+f/4<y,\qquad 10y<27h,\quad 20y<67h .
 \end{gathered}
$$
分别还有 $2h-q<-.29,\ 3q+3.25f-1.75-y/2<-.17$。因此这里不需要 417 第 5 节为较大参数域所选的 $.00015$。这也说明 (1) 中 $Y$ 的使用和 517 中 $Z$ 的使用有不同的来源。若只有本节的 $Y$，当 $j=1$ 时不能越过 $v=q-y$。

## 3. 局部检查

[程序](check_519.py) 核两盒共 64 个端点、417 的 8 组端点和两套严格判据都不通过的三个例子。以 $10^{-5}$ 为步长，按 $y$ 的下端和 $q$ 的上端作必要条件，(1) 中 $(v,a)$ 的格点数分别为 42,486 和 13,695，未要求其余槽可实现。[SecondLeftSlotAtTheRightCut.lean](SecondLeftSlotAtTheRightCut.lean) 中 8 条定理只核局部代数和连续余量。运行 `python -B -X utf8 collab/codex/check_519.py`。解析估计和 (1) 尚未形式化。
