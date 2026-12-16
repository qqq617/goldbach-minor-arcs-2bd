# 真倒数行的 Ramanujan 零腿相消及 \(b\le A^{.301}\)

沿 [原真行 Ramanujan 式](2026-12-16-first-box-physical-inverse-small-slope-denominator.md)、
[同权左中心](2026-12-16-first-box-physical-inverse-row-large-gcd-grh.md) 和
[跨左素数 Bessel](2026-12-16-first-box-physical-inverse-row-short-outer-frequency.md)。
这是另一条保留**完整 \(j=X/(p'g)\)** 的有号真行路线。
它不与任意硬截 \(j\) 的 .079 式自动交换；也不是 D8。

在已经同权去掉 \(|K|\lesssim A^{.298}\) 及
\(g\gtrsim A^{.291}\) 的剩余中，可用下式经共同光滑帽支付
\(b=|K|/g\le A^{.301}\)，相对 \(N^2S^5\)
最坏指数 \(-.00112\)。
在任一 \(|K|\sim L,\ g\sim G\lesssim A^{.291}\)
的共同光滑壳，还可支付到
\[
                  L\le A^{.303}G^{3/2}
\]
而不限制 \(b\)；最坏指数 \(-.00062\)。
下述估计还允许在准确的零腿相消**之后**只取展开的
内除数 \(d\le D_0\)，成本另见 (4)。
这最后一句是 **Ramanujan 展开内部的有号剪切**，
并非原 \((K,X)\) 点的独立掩码。

## 1. 整个零腿先精确相消

在真正非整数斜率中 \(b>1\)，
\(g=(|K|,|X|)\), \(K=\eta g b\), \(\eta=\pm1\)，
\(X=p'g j\)，\((j,b)=1\)。
令 \(Q=p_1p_2p_3p_4\) 为四异右素数组；
\(\epsilon_i\in\{1,-1\}\) 为原来两个角的符号，
\[
              B=Q\sum_i\epsilon_i a_i/p_i .
\]
原 \(a_i\) 非零、短，故 \(B\ne0,(B,Q)=1\)。
完整 \(j\) 后每个 \(K\) 的原式是 \(c_b(B)\) 乘
\[
       \frac{|B|}{K^2}w(|B|/(S|K|)) F_u(K/Q),
\qquad KB>0,\quad (K,Q)=1
\]
及四个原频率帽，\(F_u\) 是同权中心。
所有 \(K,g,b\) 同权切截在此完整 \(j\) 操作中不动。
对任何这样的原非整数项，\((b,Q)=1\)，故
\[
 c_b(B)=\sum_{d\mid b}\mu(b/d)
           \sum_{x\bmod d} e_d\!\left(x\sum_i\epsilon_i a_i\bar p_i\right)
       =\sum_{d\mid b}\mu(b/d)
           \sum_{\substack{x\bmod d\\x\ne0}}
             e_d\!\left(x\sum_i\epsilon_i a_i\bar p_i\right).     \tag{2}
\]
第一式是 \(d\,1_{d\mid B}\) 展开，原 \((b,Q)=1\)
已保证 \((d,Q)=1\)；对模 \(d\) 的全数 \(x\)
乘 \(\bar Q\)，原 \(d\mid B\) 因而等价于用真右分母逆
算得内和为零。此乘法保留零/非零两桶。
只在完成这个恒等式后，重排固定 d 的四右表；
缺席的 \(v\mid d\) 表定义为零，不先取其模 d 逆。
第二式的零腿全值是 \(\sum_{d\mid b}\mu(b/d)=0\)，
与 \(B,u,\ell,\eta\) 和原帽无关。
先完成此相消，再才允许在最后一式截 \(d\)；
不能把原 \(x=0\) 误说成逐 \(d\) 为零。

## 2. 真单位条件、双 Mellin、右表无零台

固定 \(d,x\ne0\) 与 \(\eta\)，写 \(n=b/d\)。
因 \(g\ll S\)，原 \((gdn,Q)=1\) 化成
\((d,Q)=1,\ (n,Q)=1\)，不对 \(g\bmod Q\) 另造删项。
令 \(s=g/G,\ t=n/(L/(Gd))\)，
\(U=Q/S^4,\ \zeta=(S^3/L)\sum_i\epsilon_i a_i/p_i\)。
在真 \(K\sim L,\ g\sim G\)，
\[
        \frac{|B|}{K^2}w(|B|/(S|K|))\,1_{KB>0}
        =\frac S L\frac{|U\zeta|}{(st)^2}
              w\!\left(\frac{|U\zeta|}{st}\right)
                        1_{\eta U\zeta>0}.
\]
在各符号侧，\(w\) 的紧支离零，故可作统一光滑延拓。
\(s,t\) 的正紧支帽可固定：\(s\asymp1\)，
\(st\asymp1\) 迫 \(t\asymp1\)。
由 \(U\asymp1\) 也有 \(\zeta\) 固定紧支且离零。
在这些共同区间，对 \(\log U,\zeta\) 作普通 Fourier、
对 \(s,t\) 作双 Mellin，实模式有一致任意阶衰减。
旧大小 K、大小 g 的共同光滑窗在各自过渡壳
有统一半范数；b 的新截止选共同光滑 \(b/B_0\) 窗
（在过渡带 \(L/(GB_0)=O(1)\)），由前注已付证明
也可保留同权小 b 的互补窗。不能在 \(n\) 中插锐短截
再用以下光滑 Mellin 估计。

用 \(F_u(gdn\eta/Q)\) 的真正非主特征展开：
原主特征零，左系数 \(\ll\sqrt{P/N}\)。
\(u\mid K\) 的原单元给零，恰由特征在非单位取零；
\(u<Q\) 的四个右因子均 \(>u\)，没有模 u 的右素数例外。
\(\chi(\eta d)\) 是共同标量。
两条 Dirichlet 级数是
\[
       L(s_1,\chi),\qquad
       \frac{1}{L(s_2,\chi)}
                     \prod_{v\mid Q}(1-\chi(v)v^{-s_2})^{-1}.
\]
第二条是原 \(\mu(n)\chi(n)1_{(n,Q)=1}\)，欧拉因子
方向为倒数。均移至 \(\Re s_j=1/2+\varepsilon\)，
除右欧拉因子外，在积分上的成本
\(\lesssim G^{1/2}(L/(Gd))^{1/2}=\sqrt{L/d}\)。
活跃区 \(L/(Gd)\gg1\) 可换成固定正下界，
无整数 n 的过短壳本来为空。

这里用与冻结项目相同的 Dirichlet GRH。
为同时控 \(L\) 与 \(1/L\)，在
\(Q_\chi=q_\chi(2+|\tau|)\) 上用
\(|\log L(\sigma+i\tau,\chi)|\ll_{\delta,\varepsilon}
\varepsilon\log Q_\chi+O_{\delta,\varepsilon}(1)\)
于固定 \(\sigma\ge1/2+\delta\)。
简证：GRH 给右半片的 Euler 分支全纯，
Borel–Carathéodory 应用于以 \(2+i\tau\) 为中心、
外片位于 \(\Re s>1/2\) 的圆，配合初等多项式上界
给 \(|\log L|\ll_\delta\log Q_\chi\) 于
\(\sigma\ge1/2+\delta/2\)。Euler 绝对收敛直线
\(1+\delta/2\) 上 \(|\log L|\ll_\delta1\)；
刻度 \(e^{(s-i\tau)^2}\) 避免竖直尾，
three-lines 给 \((\log Q_\chi)^{1-\eta_\delta}\)。
因此两端 \(A^\varepsilon\) 与实模式的温和增长可由
共同 Mellin 快速尾吸收。

固定实 Fourier 模 \(T\)（来自 \(\zeta\)），以及
\(d,x\) 和其余模式，每个右素数表系数含
\[
 A_v=\sum_{a}\phi_{v,H_i}(a/H_i)
          e_d(\epsilon_i a x\bar v)
                 e\!\left(\epsilon_i a T S^3/(L v)\right),
        \qquad v\nmid d .
\]
这样分离后的表对 \(u\) 与 \(\chi\) 仍无依赖；
只有待处理的 Euler 标签可改字符幂。
原混合帽在 \(a=0\) 为零，先完整化，再按两实际
尺度分开估计；不能先在每个分支分别补回一个新项。
\(a\)-Poisson 的对偶整次数 \(m\) 对应
\[
       k=(dm-\epsilon_i x\bar v)v,\qquad
         k\equiv-\epsilon_i x\bmod d .
\]
因 \(x\ne0\bmod d\)，\(k\ne0\)；
而 \(v\mid k\) 且 \(m\) 在给定 \(v,k\) 时唯一。
绝对权为一致包络
\[
      H_i\bigl(1+H_i|k-\epsilon_i d T S^3/L|/(d S)\bigr)^{-C};
\]
相同模 \(d\) 的整数 \(k\) 每步间距 \(d\)，
窗宽 \(dS/H_i\)，每一 \(k\) 只付非零整数除数级
的 \(v\)。两实际帽相加，因此
\[
                   \sum_v |A_v|\lesssim S,\qquad
                   \sum_v |A_v|^2\lesssim SH .                 \tag{3}
\]
单帽 Poisson 用完整 a；实际双帽在零处合为零，
故每支都完整化、最后线性相加，没有创造额外 a=0 质量。
\(v\mid d\) 正好是原禁位，直接系数置零。
模式尾和极远 k 可先用光滑衰减截多项式范围，
再使用除数界；这里不需要 d 小于 v。

## 3. Euler 标签与完整跨 \(u\) Bessel

用一次四色选择恢复四异，不拿实际任意右系数做
素数 GRH。各 Euler 因子依次展开
\(\sum_{\kappa\ge0}\chi(v)^\kappa v^{-\kappa s_2}\)。
与 \(\bar\chi(v)\) 合后，未标记
\(\kappa=0\) 两色的乘积二次完全由前注得到
\[
       \sum_u\mathbb E_\chi |S_i S_j|^2
                         \lesssim N(SH)^2+S^4\lesssim S^4 .
\]
等乘积有四色注入，不等乘积的非零差钉住 \(u\)。
若一色情况 \(\kappa\ge1\)，先用
\(\sup|S_i|\lesssim S\,S_*^{-\kappa\sigma_2}\)，
\(S_*\asymp S\) 为共同最小右素数、\(\sigma_2=\Re s_2\)。
若另一色未标记，余单色二次
\(\ll NSH+S^2\ll NSH\)，故成对二次
\(\ll NS^3H S_*^{-2\kappa\sigma_2}
      \lesssim S^4 S_*^{-2(\kappa-1)\sigma_2}\)，
只用 \(NH\ll S^2\)，而不是 \(NH\ll S\)。
两色均标记直接取 sup，给
\(N S^4 S_*^{-2(\kappa_i+\kappa_j)\sigma_2}
 \lesssim S^4 S_*^{-2(\kappa_i+\kappa_j-2)\sigma_2}\)，
只用 \(N\ll S^2\)。
每对的有限首标签及后续几何尾可绝对加总。
保留的四个 \(v^{-\kappa s_2}\) 都是同一 Mellin 模
的各自素数因子，不能先以依赖 \(\chi\) 的有界黑箱
替代再调用字符正交。四色综合最后取两对的 Cauchy。

## 4. 归一及剩余

对四色综合，由上一节两对 Cauchy
取 \(S^4\)（已合全部 Euler 标签），乘 \(N\sqrt{P/N}\)、半整数双 Mellin
\(\sqrt{L/d}\)、外 \(S/L\)、以及 \(d-1\) 个非零 x，
除 \(N^2 S^5\)，每个 d 至多
\(\sqrt d\,\sqrt P/(N^{3/2}\sqrt L)\)。
因此在已取消零腿的式 (2)，截 \(d\le D_0\) 的成本是
\[
             \boxed{\frac{D_0^{3/2}\sqrt P}
                                {N^{3/2}\sqrt L}.}              \tag{4}
\]
若处理一个整壳，\(D_0\lesssim L/G\)。
若只处理 \(b\le B_0\)，\(D_0\lesssim B_0\)。
角落上
\[
              \log_A(\sqrt P/N^{3/2})
                  =\tfrac12(q-\sigma)-\tfrac32 z
                  \le-.30362 .
\]
故 \(B_0=A^{.301}, L\gtrsim A^{.298}\) 给
\(.4515-.149-.30362=-.00112\)，
整耦合壳 \(L\le A^{.303}G^{3/2}\) 给 \(-.00062\)。
剔除旧大小 K 与大 g 用前次已核的同权
包含排除；不能把旧小 K 的完整 \(b\) 二次直接
用于任意已截 g 或已截真 j 的和。
若一起要保留短外 \(j\) 的 .079 路线，仍需处理
与此 Ramanujan 变换的相互截断，不作重叠的自动结论。

[配套脚本](check_first_box_inverse_row_ramanujan_nonzero.py)核 (2) 全/非零两种 \(x\)、有向原分母逆、
短峰非零及整数除数标签、Gauss Euler 因子和精确角落。
不代替 GRH 与 Poisson/Mellin 解析步骤。

