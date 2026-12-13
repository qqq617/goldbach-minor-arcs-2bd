# 真实扇形内剩下的行列式与两种短向量检验

## 1. 余下的单侧估计

采用 [419 式 (1)–(2)](419-the-sector-selected-by-the-two-right-primes.md) 和 [424 第 1 节](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 的整盒、$a=A r,\ L,S,X,C,D_*,V,T,F,H$，固定 $r\le L^{B_1}$ 和单位类 $i\bmod r$。仍然逐个处理充分大偶数 $A$。另记
$$
   N=C/R,\qquad D=D_*/R,\qquad R=A^{\eta-\gamma+o(1)},\qquad
   \mathcal D=C D_* T^2.
$$
对 $S$ 槽取 [419](419-the-sector-selected-by-the-two-right-primes.md) 的长 $\lceil T\rceil$ 不交区间 $I$ 及代表 $s_I$。每个表只取 $s\in I$ 为素数，$s\nmid A,\ s\equiv i\bmod r$。对表按次序二分，固定一层；可补空位使诸树等高。$s,t$ 为同一节点内**相异**的有序对。取 $u,v\asymp R$ 为不同的素数且 $(uv,A)=1$。用正整数 $c_0,d_0$，写
$$
 \begin{aligned}
  c&=v c_0,\quad d=u d_0,\quad (c,d)=1,\quad (c,st)=1,\\
  W_I&=w_1(c_0/N)\,w_2\!\left(\frac{d_0-c_0/s_I}{D/F}\right) .
 \end{aligned}                                                       \tag{1}
$$
按 [419 第 4 节](419-the-sector-selected-by-the-two-right-primes.md) 取二阶 Gevrey 非负大权，$w_2$ 覆盖所需的对数幂宽度。只需 [419 第 2 节](419-the-sector-selected-by-the-two-right-primes.md) 用到的非负实帽 $\Phi$。以下 $\sum^\star$ 表示对这一层的 $I$、节点、有序对及 (1) 全部标签求和。记 $\kappa=\int\Phi$。

取 $\delta=.001,\ M=T A^{-\delta},\ G=(V/F) A^{-\delta}$。$|k|\le V L^{B_3}$，$B_3$ 取到覆盖所有命中与实积分的支撑。在 $|k|>G$ 时作以下检验，$b$ 遍历 $a$ 的全部正除数，$\xi=s,1$。对任意非零整数 $m,n$，
$$
 \boxed{\begin{gathered}
    0<|m n|\le M,\qquad b k m\equiv \xi n\pmod t\\
   \Longrightarrow\quad b k m=\xi_0 n,\qquad |n|>G,\qquad
          \xi_0=\begin{cases}s-t,&\xi=s,\\1,&\xi=1.\end{cases}
 \end{gathered}}                                                     \tag{2}
$$
把 $\xi=s,1$ 理解为两种选择。通过 (2) 和把 $(s,t,k)$ 换成 $(t,s,-k)$ 的 (2)，且 $|k|>G$ 时称三元组合格。常数 $.001$ 是为了留下统一的余量。

对合格者求下列真计数。$Y,Y',Z,\ell$ 为正整数，满足
$$
        Z=sY,\qquad Z-kc=tY',\qquad
         \det\begin{pmatrix}c& Z\\d&\ell\end{pmatrix}=a.             \tag{3}
$$
取 $\Phi$ 支于 [410 第 6 节](410-positive-determinant-and-a-local-density.md) 的正轴窗口，允许伸缩到对数幂宽度。记
$$
 \begin{aligned}
 \mathcal P&=\sum\nolimits^\star\sum_{k\ {\rm 合格}}
        \frac{c^2}{X^2}\sum_{\text{满足 (3)}} \Phi(Y/X)\Phi(Y'/X),\\
 \mathcal B&=\sum\nolimits^\star\sum_{k\ {\rm 合格}}
        \frac c{t X}\int_{\mathbb R}\Phi(y)
                      \Phi\!\left(\frac{s y}t-\frac{k c}{tX}\right)dy .
 \end{aligned}                                                       \tag{4}
$$
这里 $\sum^\star$ **包含权 $W_I$**。要证明的单侧估计是，对所有上述参数和层一致，对某个固定 $\epsilon>0$，
$$
             \boxed{\mathcal P\le\mathcal B+O(\mathcal D A^{-\epsilon}).} \tag{5}
$$
**(5) 尚待证。** 下文证明其充分性，特别是检验 (2) 可以在真实样本上实行。区别于 [410 式 (1)](410-positive-determinant-and-a-local-density.md)，这里的 $r$ 只到对数幂，$\ell$ 由 (3) 唯一确定，没有另一条独立的行列式条件。

## 2. 数不合格的三元组

每对 $s,t$ 至多属于一个 $I$ 和本层一个节点，$0<|\Delta|=|s-t|\ll T$。记 $\mathscr E$ 为所有不合格三元组，包括 $|k|\le G$。断言
$$
        \#\mathscr E\lesssim S T G+T V M
                    \lesssim S T V\,F^{-1} A^{-\delta}.             \tag{6}
$$
$G\ge A^{.02395+o(1)}$，第一项足付小差商。固定 $b\mid a$，下文只考虑 $|k|>G$，四种方向的费用相同数量级。

* **非零差。** 对 $\xi=s$，若 $b k m-\Delta n\ne0$，$t$ 整除这个差。先选整数 $\Delta,k,m,n$，$0<|mn|\le M$ 有 $O(M\log(2M))$ 个有符号解。上述非零整数大小至多 $A^{O(1)}$，$t$ 至多有除数级选择，$s=t+\Delta$ 已确定。对 $\xi=1$ 时改用 $b k m-n$，也先选 $\Delta$。这给 (6) 第二项。此处若先选 $t$ 就会丢掉短区间的长度。
* **零差。** $\xi=1$ 时 $b k m=n$ 自带 $|n|>G$。$\xi=s$ 时只需数存在 $0<|n|\le G$ 且 $b k m=\Delta n$ 的情形。将 $(m,n)$ 同除以最大公因子，仍用 $m,n$ 表示，得到 $n\mid bk$。固定 $k$ 和这个 $n$，由 $|\Delta|\ll T$ 知 $0<|m|\ll T|n|/(b|k|)$。不含零，故即使上界小于 1 也无须多加 1。每个 $m$ 确定 $\Delta$，再给 $t$ 至多 $O(S)$ 个选择。合计 $\lesssim S T G\sum_{1\le |k|\le V L^{B_3}}1/|k|\lesssim S T G$。

合计 $b$ 仍只损任意小幂。交换两枚素数时差商变号，检验所删的并满足 (6)。

**真项和比较量。** 给定合格或不合格三元组，(3) 恰好等价于 [424 式 (1)](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 的两个同余和支撑内的正性。$\ell=(a+d Z)/c>0$，且 $d tY'+a=c(\ell-dk)$ 自动成立。固定 $(c,d)$，$u\mid d,\ v\mid c$ 分解只有常数种。取固定非负外帽覆盖 (1) 的全部 $c\asymp C,d\asymp D_*$，在不合格项上去掉两标签和扇形限制。由 [424 式 (11)–(12)](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 及 (6)，这些双命中合计 $\lesssim\mathcal D A^{-\delta}$。比较量直接用 $c/(tX)\lesssim1/V$ 和 (6) 得同一界。这里只对非负量放宽；没有先对真项减比较量取绝对值并比较两种样本的有符号和。

## 3. 接回扇形内的平方

令 $X_s=(c/X)\sum_{d sY\equiv-a\bmod c}\Phi(Y/X)$，在 $s\nmid c$ 的位置有 $Z_s^0=X_s-\kappa$，其余按 [419](419-the-sector-selected-by-the-two-right-primes.md) 记 $Z_s^0=0$。固定一层，记
$$
  \mathcal W_{\rm lev}=
   \sum_{I,\ \text{节点 }J'\subset I}
   \sum_{u,v,c_0,d_0,\ (c,d)=1} W_I
                       \left|\sum_{s\in J'} Z_s^0(c,d)\right|^2 .
$$
内层位置不要求与整张表互素。将证
$$
         \mathcal W_{\rm lev}=\mathcal P-\mathcal B
                                         +O(\mathcal D A^{-.0008}).  \tag{7}
$$

**单列。** 固定 $u,v,s$ 和所属 $I$，有
$$
   \left|\sum_{c_0,d_0,\ (c,d)=1}W_I Z_s^0(c,d)\right|
                             \lesssim\frac{N D}{F} A^{-.0012}.      \tag{8}
$$
按 [419 式 (5)](419-the-sector-selected-by-the-two-right-primes.md) 对 $d_0$ 补全，只有 $\ell\ne0$ 一枚频率，模数 $v\mid c,\ (c,u s)=1$，首指标 $-a\ell\overline{us}$。$j=0$ 的相对费用 $\lesssim H/N$，因为 $\sum_{c_0\asymp N}(a\ell,c_0v)/(c_0v)\lesssim1$。其余有平移相位 $\mathrm e(-j/(v s_I))$，作为有界系数留在 $j$ 上。用 [295 式 (3)](295-two-cusp-product.md)，$Q=usv$，$|j|\ll_{\log}FSR,\ |\ell|\ll_{\log}H$。两列平方和开方的长度因子支付小块损失，和 [410 式 (6)](410-positive-determinant-and-a-local-density.md) 中 $G=F$ 的数值相同。在除以 $ND/F$ 以前为
$$
  \lesssim \frac D F\sqrt{R S}\sqrt{F S R H}
       (1+\sqrt A/(R^2 S))^{1/2}(1+F H/R)^{1/2}.
$$
相对指数 $f+h-w+1/4-x/2-(\eta-\gamma)/2\le-.001225$。几何归一化只对 $c/C$ 及两份帽分离，未对平移相位按光滑尺度求导。

**展开各节点。** $s=t$ 用 [419 第 4 节](419-the-sector-selected-by-the-two-right-primes.md)，合计 $\lesssim\mathcal D A^{-.0249}$。$s\ne t$ 时
$$
     Z_s^0 Z_t^0=\mathbf1_{(c,st)=1}
           \big(X_s X_t-\kappa^2-\kappa(X_s-\kappa)-\kappa(X_t-\kappa)\big).
$$
混合项先暂时不管另一枚 $t\mid c$ 的删项。用 (8) 乘每个 $s$ 的至多 $O(T)$ 种搭档，得到 $\lesssim S T R^2 (N D/F) A^{-.0012}=\mathcal D A^{-.0012+o(1)}$。再补删 $t\mid c$ 的位置，每个 $c$ 只有常数枚这样的 $t$。对 $\mathbf1_{s\nmid c}|X_s-\kappa|$ 用 $X_s+\kappa$，由 (8) 及 (1) 的支撑对每个 $s,u,v$ 合计 $\lesssim ND/F$。故这一误差 $\lesssim\mathcal D/T$，另一份同理。

$X_s X_t$ 中两次命中的差给唯一的 $k$，由第 2 节可删不合格的部分。对比较量先把全部 $k$ 加起来，固定 $y$ 时
$$
     \frac c{t X}\sum_{k\in\mathbb Z}
        \Phi\!\left(\frac{s y}t-\frac{k c}{tX}\right)
                   =\kappa+O(L^{O(1)}/V)
$$
由实轴总变差即得。再乘 $\Phi(y)$ 积分得到 $\kappa^2+O(L^{O(1)}/V)$。取 $B_3$ 足够大时这段全在截断内。按 (1) 数支撑，$\sum^\star 1\lesssim\mathcal D$，再删不合格比较量，得 (7)。任一子区间用二分树上的对数个节点表示，故 (5) 对各层成立即给 [419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 所需的固定幂节省，继而给出该文整盒的原算术和的任意对数精度。

## 4. 合格条件的含义

记 $\|x\|$ 为到最近整数的距离。对 $b\mid a,\ \xi=s,1$，(2) 蕴含
$$
   1\le |n|\le G\quad\Longrightarrow\quad
      \left\|\frac{\xi\,\overline{b k} n}{t}\right\|
                  > \frac{M}{t |n|} .                              \tag{9}
$$
取最小绝对值代表 $m$ 即知，因为 $|n|<t,\ t\nmid \xi b k$。对 $\xi=1$，这是 [424 式 (6)](424-the-translation-variable-at-a-fixed-pair-of-primes.md) 变换后相位的间距条件。对 $\xi=s,\ b=1$，这给出 (3) 的顶行所用格
$$
       \Lambda=\{(m,n)\in\mathbb Z^2:k m\equiv s n\bmod t\}
$$
的最短向量下界。它的指数是 $t$，$(c,Y)\in\Lambda$。按 $c$ 与 $Y$ 的实际尺度，置
$$
       M_0=\sqrt{S H}\, F^{-1/2} A^{-.0006},\qquad
       N_0=\sqrt{V}\, F^{-1/2} A^{-.0006}.
$$
则
$$
         M_0/N_0=C/X,\qquad M_0 N_0=T A^{-.0012}<M,\qquad N_0<G .
$$
整盒上 $M_0\le A^{.176905+o(1)},\ N_0/G\le A^{-.012075+o(1)}$。两轴非零点的非零坐标至少为 $t$，其余由 (2) 排除。所以矩形 $|m|\le M_0,\ |n|\le N_0$ 内只有原点。中心 $\gamma=0$ 两边半长的指数为 $.1769,.0119$。

检验 (2) 还保留了矩形以外的乘积条件。例如固定 $b$，若 $|mn|\le M$ 且 $b k m\equiv s n\bmod t$，只要 $|n|$ 已超过 $G$，仍须有 $b k m=(s-t)n$。这条**整数等式**有时可以发生。证明 (6) 时只删除了其中 $|n|\le G$ 的部分。现有估计还没有控制所有通过检验的行列式在 $u\mid d,\ v\mid c$ 及 (1) 所选扇形中的分布。

## 5. 复验

运行 `python -B -X utf8 collab/codex/check_425.py`。[程序](check_425.py) 检查 3,882 组参数上的 379,934 对实际双命中，含 188,478 个负差商。对 19,840 组方向参数分别枚举短向量和最小代表，核对 32,224 个间距及 32 个有理顶点。单列指数在有序顶点最大为 $-.001235$，第 3 节用了放宽后的 $-.001225$。锁定 Lean 4.36.0 下 [DeterminantTests](DeterminantTests.lean) 的 11 条局部定理通过，公理限于 `propext`、`Classical.choice`、`Quot.sound`。内容包括行列式、互素化后的整除、间距、协方差与指数上界。未形式化解析估计、(7) 的渐近式或 (5)。
