# 两枚真实大素数的进程上余下哪些频率

固定原 Dirichlet GRH 和一个充分大的偶数 \(A\)。使用 [243 式 (3)](243-the-progression-for-the-two-actual-large-primes.md) 中真实的 \(p,b,F,G,N\)，以及 [245 式 (1)](245-rational-frequencies-on-the-joint-prime-progression.md) 的两个单位均值。置 \(Q_0=V_0=\lfloor A^{.007}\rfloor\)。在每条进程上定义
\[
 \mathcal M_{p,b}=\{h\bmod N:\ \exists\,1\le q\le Q_0,\ (v,q)=1,\
                   \|h/N-v/q\|\le V_0/N\},
\]
其中 \(\|x\|\) 表示到最近整数的距离。取 \(q=1\) 的窗口包括零频率。对某个固定 \(c>0\)，有
\[
 \boxed{\displaystyle
  L^2\sum_{p,b}\frac1N\sum_{h\in\mathcal M_{p,b}}
             |\widehat F(h)\widehat G(h)|\ll A^{1-c}.}              \tag{1}
\]
这里 \(\widehat G\) 保留素数标记和双素数标记的原符号，\(\widehat F\) 保留真实的 \(a,P\) 及 \(P>pA^\Delta\)。式 (1) 在取出两族之差以后才对频率取绝对值。

## 两个单位均值在共同频率上的乘积

写 \(s=N|\beta|\le V_0\)，\(\beta=h/N-v/q\bmod1\) 取靠近零的代表。存在固定 \(\eta>0\)，充分大时一致有
\[
 |M_F|\ll \frac{NL^{O(1)}}{\varphi(q)(1+s)},\qquad
 |M_G|\ll \frac{NL^{O(1)}A^{-\eta}}{\varphi(q)}.                   \tag{2}
\]
左式固定 \(a\)，在中央区间对 \(P\) 的素数测度使用 RH 的素数定理和分部求和，主项为 \(dP/\log P\)。所需平方根误差也可将模 3 的两个单位类估计相加得到。这里 \(P\ge\sqrt{A/(3a)}\)，故每个二进段 \(P\asymp Y\) 上，相对尺度 \(Y\) 的误差至多 \(O(A^{-.20}(1+s)L^{O(1)})\)。左对数 \(\log(pP)/L\) 的上界和总变差有界，删去 \(P\mid A\) 只损 \(O(L)\) 个素数。对连续项，变量 \(d=aP\) 的相位导数的绝对值是 \(|\beta|/b\asymp s/(A/p)\)（\(s>0\)）。分部积分给固定 \(a\) 的界 \(O((A/(pa))L^{O(1)}/(1+s))\)，端点 \(P>pA^\Delta\) 只切出一个区间。合计 \(\sum_a1/a\ll1\)，再除以 \(\varphi(bq)=(b-1)\varphi(q)\)。因 \(A^{-.20}(1+s)^2\ll1\)，得到左式。[Lee，推论 1.1](https://arxiv.org/pdf/2301.13457#page=2)

右式要在同一个物理位置比较两类 \(e\)。将原有序右素数槽 \(h_1,u_1\) 按大小写为 \(w<Y'\)，保留哪一槽须在 \(I\) 及其对数权。由 \(h_1u_1\ge A^{.491}/3\)，较大槽 \(Y'\ge A^{.2455}/\sqrt3\)。固定 \(e,w\)，同样用 RH 将 \(Y'\) 的素数测度换成 \(dY'/\log Y'\)。在二进段 \(e\asymp E,\ w\asymp W,\ Y'\asymp Z\) 上有 \(EWZ\asymp A/b\)。每个 \(e,w\) 的误差为 \(O(\sqrt Z(1+s)L^{O(1)})\)，包括删去整除 \(A\) 的素数。全部误差为 \(O((A/b)A^{-.12}(1+s)L^{O(1)})\)。

在连续项作 \(x=e wY'\) 的代换。现在 \({\rm e}(\beta(x-g_0)/p)\) 与 \(e\) 无关，测度含 \(dx/(ew)\)。固定 \(x,w\) 和有序槽的位置后，中央条件、\(I\)、\(Y'/w>A^\Delta\) 及各二进端点对 \(e\) 给出区间。余下的 \(1/\log Y'\) 与 \(\log u_1/\log(wY')\) 的乘积，在此区间内上界和总变差为 \(O(1)\)，这可由 \(Y'=x/(ew)\) 直接微分。由 [186 式 (2) 的带互素条件的 \(1/e\) 版本](186-matching-prime-and-semiprime-critical-divisors.md)，任意该区间内 \(\sum_{(e,A)=1}\sigma(e)/e=O(A^{-\xi})\)，其中 \(\xi>0\) 固定。分部求和、合计 \(1/w\) 并对 \(x\) 作绝对积分，得右侧原整数均值的分子为
\[
    \ll (A/b)L^{O(1)}\big(A^{-\xi}+A^{-.12}(1+s)\big).
\]
两个有序位置分别计数，因而也保留了只有一枚右因子在 \(I\) 内时的互补对数。乘回至多为 1 的 \((\log b)/L\) 和局部因子 \(C_G/\varphi(pq)\)，即得 (2)，例如可取 \(\eta=\min(\xi,.10)\)。

## 合计既约分数及其两侧的频率

对落入所述窗口的每个 \(h\)，有
\[
 \frac{|\widehat F\widehat G|}{N}\le
  \frac{|\widehat F|}{N}|\widehat G-M_G|
 +\frac{|M_G|}{N}|\widehat F-M_F|+\frac{|M_F M_G|}{N}.
\]
前两项的系数分别至多为 1 和 \(O(L^{O(1)})\)。固定 \(q,v\) 后，由 \(h\) 距 \(Nv/q\) 最近整数的偏移来统一枚举，只有 \(O(1+V_0)\) 个。利用 245 式 (2)，前两项连同 \(L^2\) 的全部费用至多
\[
    A^{.9635}L^{O(1)}(1+V_0)^2 Q_0^{5/2}
                                      = A^{.995+o(1)} .             \tag{3}
\]
最后一项用 (2)。在每个中心旁 \(\sum_h(1+s)^{-1}\ll L\)，所有分子的合计只留下 \(\sum_{q\le Q_0}1/\varphi(q)\ll L^{O(1)}\)。再用 \(\sum_{p,b}N\ll A\)，因为 \(\sum_p1/p,\sum_b1/b\ll1\) 且 \(pb\ll A^{.9135}\)，得到 \(O(A^{1-\eta}L^{O(1)})\)。这证明了 (1)。

令 \(\mathcal U_{p,b}\) 为 \(\mathcal M_{p,b}\)，也可并入 245 式 (3) 中在每对 \(p,b\) 上另选的一段窗口。结合 243 式 (3) 和有限 Parseval，有
\[
 \boxed{\displaystyle
   \sum_i R_i(h_i^+-h_i^-)
    =L^2\sum_{p,b}\frac1{N_{p,b}}
       \sum_{h\bmod N_{p,b},\ h\notin\mathcal U_{p,b}}
          \operatorname{Re}\!\left(\overline{\widehat F_{p,b}(h)}
                                      \widehat G_{p,b}(h)\right)
           +O_D(D_A+AL^{-D}+A^{1-c'}).}                             \tag{4}
\]
这里 \(c'>0\) 可取固定常数。对 \(|\log(p/b)|\le L/\ell^{J+2}\) 的整条进程，还可用 243 式 (4) 先删其物理总和，再用 (1) 支付其中已估的频率。对其余每条进程，\(\mathcal M_{p,b}\) 至多覆盖 \(O(Q_0^2(1+V_0))=O(A^{.021})\) 个位置，而 \(N_{p,b}\gg A^{.0865}\)。例如最接近 \(N_{p,b}/(2Q_0)\) 的整数在 \(\mathcal M_{p,b}\) 外。式 (4) 余下的两份真实傅里叶系数的带符号相关在每个例外偶数上是否为 \(o(A)\)，仍待证明。[有限复算](check_243_246.py)
