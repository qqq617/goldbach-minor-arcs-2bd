# 每个短除数同时选左右窗口

[006 式 (2)](006-simultaneous-windows.md) 中，所有 \(e\) 共用左窗口。这里去掉这项限制，仍得到一个多对数大小的例外集。对于相应的原复次弧积分，还可把阈值降至 \(X^{1-\lambda}\)，\(0<\lambda<1/640\) 固定。以下不假设 GRH。

## 1. 两个最大值

取 \(A\in[X,2X]\cap\mathbb Z\)，沿用 [006](006-simultaneous-windows.md) 的 \(L,U,D,V,B,C\) 以及 [005](005-exceptions.md) 的 \(I_A,\mathcal B_A\)。记 \(J\subset(B,C]\)，\(I\subset(U,D]\)，\(P\subset(0,2X]\)，\(N\subset(0,A)\)，均为整数区间。定义
\[
 T_{A,e}(I,P,N,J)=
 \sum_{\substack{ap+bet=A,\ ap\in N,\ a\in I,\ p\in P,\ p>V\\
                 p,b\ {\rm prime},\ b\in J,\ t\ge1}}
              M_U(a)(\log p)(\log b).
\]
可保留 \(b\nmid A\)，也可允许全部标记素数。对冻结积分的分量定义
\[
 \begin{split}
 F_{I,P,N}(\alpha)&=
   \sum_{\substack{av\in I_A\cap N,\ a\in I\\v\in P,\ v>U}}
     M_U(a)\Lambda(v)\,{\rm e}(av\alpha),\\
 B_{e,J}(\alpha)&=\sum_{b\in J\cap\mathcal B_A}(\log b)
                 \sum_{\substack{m\in I_A\\be\mid m}}{\rm e}(m\alpha),\\
 I_{A,e}(I,P,N,J)&=\int_{\mathfrak m_A}
                  F_{I,P,N}(\alpha) B_{e,J}(\alpha){\rm e}(-A\alpha)\,d\alpha .
 \end{split}
\]
这里 \(\mathfrak m_A\) 是[冻结任务的实际次弧](../../../docs/statement.md)，左列 \(v\) 一开始含高次素数幂。取各自全窗时
\(\mathcal I_A=\sum_{e\le U}\mu(e)I_{A,e}\)，因为冻结权两边原有的两个负号相消。令
\[
 \mathcal Z_A=\sum_{e=1}^U\max_{I,P,N,J}|T_{A,e}(I,P,N,J)|,\qquad
 \mathcal Y_A=\sum_{e=1}^U\max_{I,P,N,J}|I_{A,e}(I,P,N,J)|.
\]
**每个 \(e\) 可独立选取全部四个区间。** 尤其可令 \(I\) 或 \(P\) 的端点随 \(e\) 改变，\(J\) 可含 \(be\) 的任意前缀条件。对于固定 \(K\ge0\)
\[
 \boxed{\quad\#\{A:\max(\mathcal Z_A,\mathcal Y_A)>X L^{-K}\}
             \ll_K L^{2K+7}(\log L)^8.\quad}                         \tag{1}
\]
对于固定 \(0<\epsilon<1/640\)，有
\[
 \boxed{\quad\#\{A:\mathcal Y_A>X/T\}
       \ll_\epsilon T^2 L^7\log^8(2TL),
        \qquad 1\le T\le X^{1/640-\epsilon}.\quad}                   \tag{2}
\]
若只允许 \(I,P,N\) 中的 \(d\) 个窗口依 \(e\) 变化，其余取全范围，则右端的 8 可换为 \(2(d+1)\)。\(J\) 的选择不计入 \(d\)。

## 2. 全部 \(e\) 同时回到整数相关

对 \(y=A-n>0\)，记
\[
 h_{e,J}(y)=\mathbf1_{e\mid y}\sum_{b\in J}^{*}
             (\log b)(\mathbf1_{b\mid y}-1/b).
\]
星号表示上述选定的素数约定。\(b>e\) 使得两个真整除条件合并为 \(be\mid y\)。下面的目标是估计
\[
    \sum_{e\le U}\max_{I,P,N,J}
       \left|\sum_{\substack{ap=n\in N\cap N_A,\ a\in I\\
                        p\in P,\ p>V,\ p\ {\rm prime}}}
              M_U(a)(\log p)\,h_{e,J}(A-n)\right|,                  \tag{3}
\]
其中积分情形 \(N_A=I_A\)，原和情形 \(N_A=(0,A)\cap\mathbb Z\)。

对积分，每个 \(e,J\) 分开使用 [major_bridge/01](../major_bridge/01-major-arcs.md) 的几何和估计。写 \(D_e=\sum_{m\in I_A,e\mid m}{\rm e}(m\alpha)\)，\(c_J=\sum_{b\in J}^*\log b/b\)。有
\[
           \|\mathbf1_{\mathfrak M_A}B_{e,J}-c_J D_e\|_2
                                  \ll X^{1/3}L^3 .                   \tag{4}
\]
确实，在分母 \(q\le\lfloor A^{1/3}\rfloor\) 的主弧上，\(q\mid e\) 时逐 \(b\) 取差 \(O(1)\)。否则按 \(be\bmod q\) 求和，每个 \(be\) 的几何和用非零剩余类的倒距离界，乘积 \(be\) 在这里遍历间距为 \(e\) 的整数。令 \(s=q/(q,e)>1\)，则 \(b>s\) 且 \(b\) 在模 \(s\) 下为单位，在各剩余类的候选数至多 \(O(1+\sqrt X/s)\)，倒距离合计 \(O(sL)\)。弧内扰动因 \(be\ll X^{9/16}\) 可忽略至常数。\(D_e\) 一项直接用 \(O(q)\)，故主弧上一致为 \(O(\sqrt X L^2)\)。主弧测度 \(O(X^{-1/3}L^2)\)。次弧上 \(D_e\) 的平方积分为 \(O(X^{2/3})\)，见上述链接。这就证明 (4)，其误差没有预先对所有 \(e\) 求和。

左列由 Parseval 有二范数 \(O(\sqrt X L^{O(1)})\)，对所有窗口一致。于是 (4) 的配对误差对 \(e\) 取绝对值再合计仅 \(O(X^{1/2+1/3+1/16}L^{O(1)})=O(X^{9/10})\)。主弧中心用全周期正交性恢复，\(I_A=A-I_A\)。去掉所有高次素数幂的费用仍为 \(O(X^{3/4+o(1)})\)，因为给定 \(n=av\) 后仅计 \(e\mid A-n\)。因此 \(\mathcal Y_A\) 和 (3) 的差为 \(O(X^{9/10})\)。

对原和，只须估计每个 \(e\) 扣掉的中心，经选窗和选符号后给定 \(a,e\) 为一个素数区间上模 \(r=e/(e,A)\) 的单位类和，附加权 \(\ll L\)。[006 第 3 节](006-simultaneous-windows.md) 的证明仍适用。这里确认三处量词。第一，\((e,A)>X^{1/64}\) 的真项仍支于 \(n\) 的大公因子倍数并集。第二，固定 \(a,g=(e,A)\) 后使用 [Bombieri–Vinogradov 定理的最大端点形式](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3)，所以 \(I,P,N\) 依赖 \(e\) 不妨。第三，主项中固定 \(e\) 后，\(a\) 的区间仍为一个，且
\[
 w_e(a)=a\cdot{\rm length}\left((V,\infty)\cap P_e\cap (N_e/a)\right)
\]
为非负、上界 \(2X\) 的分段线性函数，段数为绝对常数。这里区间按首整数减一到末整数的半开实区间解释。总变差 \(O(X)\) 足以分部求和，不要求单调。故 \(\mathcal Z_A\) 与 (3) 之差对任意固定 \(J_0>0\) 都是 \(O_{J_0}(XL^{-J_0})\)。这一步只在 (1) 使用。

## 3. 靠近左窗口边界的项

先删 \(n\le X^{.96}\)，各 \(A\) 上对 \(e\) 的绝对费用 \(O(X^{.96+o(1)})\)。此后 \(n=ap\) 中 \(p>X^{.70}\) 唯一，定义 \(a(n)=n/p,\ p(n)=p\)，且 \(M_U(a)=M_U(n)\)。固定 \(T\) 在 (2) 的范围内，令
\[
                           \delta=T^{-2}L^{-60}.
\]
在三个坐标 \(a,p,n\) 的 \([1,2X]\) 上各按相对宽度 \(\delta\) 切成 \(O(\delta^{-1}L)\) 个单元，取整数部分并略去空单元。每个所选区间向内舍入，只删去至多两个单元。与其余条件合计时，删去的 \(e,a,p\) 仍满足 \(e\mid A-ap\)。不能把每个 \(e\) 的边界费用一律按整段长度收费。

对 \(p,n\) 的边界，固定 \(a,e\)，令 \(h=(a,e)\)。若 \(h\nmid A\) 则无项。否则 \(p\) 在模 \(e/h\) 的一个剩余类中，又处在长度 \(O(\delta X/a+1)\) 的区间中。故这些标签数至多
\[
 \ll \sum_{a\le D,e\le U}\big(1+\delta X (a,e)/(ae)\big)
 \ll UD+\delta X L^3 .
\]
对 \(a\) 的边界，固定 \(e\) 后设边界所在尺度为 \(Z_e\gg X^{1/16}\)。给定 \(h\mid(e,A)\)，相应 \(a\) 的数目至多 \(O(1+\delta Z_e/h)\)，再用 \(O(1+Xh/(Z_e e))\) 数 \(p\)。其中对 \(p\) 计数的 1 可在不拆公因子时合计为 \(O(UD)\)，因实际 \(h\) 唯一。其余合计至多
\[
  \ll \delta X\sum_{e\le U}\frac{\tau(e)}e
    + X^{15/16}\sum_{h\mid A}\sum_{j\le U/h}\frac1j
  \ll \delta X L^2+X^{15/16+o(1)} .                                 \tag{5}
\]
最后一步用到 \(h\mid A\)，即使每个 \(e\) 有不同的 \(Z_e\) 也成立。

每个标签的系数绝对值至多 \(O(L^2\tau(a))\)。即使把 \(p\) 扩为正整数，标签上的系数平方和也至多
\[
   \ll L^4\sum_{0<n<A}\tau(n)^3\tau(A-n)
   \ll XL^{37}.
\]
这是由 Cauchy、\(\tau^6\le\tau_{64},\ \tau^2\le\tau_4\) 及固定阶除数平均估计得到的。故全部舍入误差为
\(O(X\sqrt\delta L^{20}+X^{31/32+o(1)})=o(X/T)\)。全范围的坐标不必舍入，可直接留在公共左列或公共的 \(n\) 支撑上。

## 4. 不同区间的合并

选任意 \(m\) 个不同整数 \(A_i\) 并递增排序。对每个 \(i,e\) 先选择使 (3) 达到最大的四个窗口，再以 \(\gamma_{i,e}\) 吸收相应实数的符号。固定各轴的一个二进层、一个前缀符号。每个区间是两个前缀之差，每个前缀在一层至多用一个对齐段。因此一个 \(i,e\) 至多分到一个直积格 \(C\)，未分到的忽略。每个轴只需 \(O(\log(2TL))\) 层。令
\[
 \begin{split}
  f_{i,C}(n)&=\mathbf1_{(a(n),p(n),n)\in C} (\log p(n))M_{U_i}(n),\\
  g_{i,C}(n)&=\mathbf1_{n\in N_{A_i},\,n>X^{.96}}
      \sum_{e\ {\rm 分到}\ C}\gamma_{i,e} h_{e,J_{i,e}}(A_i-n).
 \end{split}
\]
在 \(p(n)\) 不存在时第一列取零，右列在其区间外直接置零。左列的单元格覆盖舍入后的三个坐标。不对右列另加 \(a(n),p(n)\) 条件。用 \(f_i^*,g_i^*\) 表示以 \((C,n)\) 为指标的两个向量，此层贡献正是 \(\langle f_i^*,g_i^*\rangle\)。

左列在各格中支撑不交。故 [005 式 (6)、(7)](005-exceptions.md) 对不交的 \(U_i\) 增量仍给每层变化量 \(O(XL^2)\)。若某个坐标要求原全范围而不舍入，公共左列保留 \(U_i<a\le D_i\) 时用该文式 (10)，\(p>V\) 在 \(p(n)>X^{.70}\) 时自动满足。

**右列使用同一组正负号。** 令 \(\varepsilon_C\) 为相互独立、等概率取 \(\pm1\) 的符号，\(G_i=\sum_C\varepsilon_C g_{i,C}\)。因每个 \(i,e\) 最多进入一个格，对每种符号实现，\(G_i\) 都恰为 [006 第 2 节](006-simultaneous-windows.md) 中允许的一个标量向量。对同一对 \(i,j\)，两列共用这些符号，故
\[
  \langle g_i^*,g_j^*\rangle
    =\sum_C\langle g_{i,C},g_{j,C}\rangle
    =\mathbb E_\varepsilon\langle G_i,G_j\rangle .
\]
这是在有限符号空间求平均，不使用任何素数随机性假设。由 006 式 (4) 和对角估计，立刻有
\[
   \|g_i^*\|_2^2\ll XL^5,\qquad
   |\langle g_i^*,g_j^*\rangle|\ll_\epsilon X^{1-1/320+\epsilon}
                  \quad(i\ne j).                                    \tag{6}
\]
这里没有格数因子。若逐个格先估内积再用三角不等式，会漏掉这一点。

## 5. 计数

设 \(d\le3\) 为独立变化的左坐标数。每组层的平方和由 [005 第 5 节](005-exceptions.md) 的二进样本分解给出
\[
 \ll_\epsilon XL^2\log^2(2m)
               \big(XL^5+mX^{1-1/320+\epsilon}\big).
\]
对至多 \(O(\log^d(2TL))\) 组层和固定个数符号在二范数中相加。若 (3) 超过 \(X/(2T)\)，舍入后仍超过 \(X/(3T)\)。先取 \(m\) 为此类整数的全部个数。由于 \(m\le 2X\) 且
\(T^2 X^{-1/320+\epsilon}\le X^{-\epsilon}\)，右端含 \(m\) 的项可吸收到左端。得到
\[
        m\ll_\epsilon T^2 L^7\log^2(2m)\log^{2d}(2TL).
\]
若 \(m=0\) 已无所需证明。先代入 \(\log(2m)\ll L\) 得 \(\log(2m)\ll_\epsilon\log(2TL)\)，再代回给 \(2(d+1)\) 次幂。积分使用 (4) 后的误差，原和取 \(T=L^K,\ J_0>K+1\)，得到 (1)、(2)。允许把阈值乘任意固定正常数。对任一固定 \(A\)，这些估计仍不能排除它是例外。
