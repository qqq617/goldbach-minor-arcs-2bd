# 近 \(N\) 真本原位置：固定第一右直线后支付共享右素数

沿[普通张量化简](2026-12-16-first-box-affine-ordinary-tensor-cleanup.md)与[稀疏素对字符](2026-12-16-first-box-near-n-sparse-character-cuts.md)，只在 \(A^{.2895}\le G\le A^{.29010}\) 的真素数 \(u\) 非主部分，回到本原 Möbius 之前的 \((d,a)=1\) 层。本稿是独立充分正平方，不借逐 \(m\) 的仿射或平移估计。先支付原非空斜率图差及真正短共线 \(a=dv\)（本原迫使 \(d=\pm1\)）。以下 \(B_p\) 始终是完整周期化高通表，有限斜率和为零、无穷远及局部原点取零，\(\sum_v(|B_p|+|B_p|^2)\ll V\)。非共线所在短窗内 \(p\mid a-dv\ne0\) 给 \(\sum_p|B_p(a/d)|\ll A^\epsilon V\)；Schwartz 尾单独付。只在点态估计使用短窗，不改投入 Bessel 的完整表。

## 1. 真本原直线与外正平方

记 \(D_0=HS^2/G,\ A_0=S^3/G,\ U=D_0A_0,\ V=S/H,\ T_0=N^2S^4V^2\)。固定第一枚右素数 \(p_0\) 与有限斜率 \(v_0\)，因第一表在无穷远取零，有 \(p_0\nmid d\)。精确写 \(a=v_0d+p_0c\)；在此 \((d,c)=1\) 等价于 \((d,a)=1\)，第一表在整条直线恒为 \(B_{p_0}(v_0)\)。保留实际真矩形、共线排除以及 \(\overline\chi(d)\) 的单位约定。先按对数模分离共同实权为逐素数模式；若还依赖 \(\ell/P\)，先在其固定紧区间光滑延拓并精确展开 Fourier 级数，归一导数给快速模态衰减。固定模式后的实帽 \(W(u,h;d,a)\) 与 \(\ell,\chi\) 及右素数标签独立；外短和记 \(L_{u,\chi}\)。

对 \((u,\chi,p_0,v_0)\) 以 \(|B_{p_0}(v_0)|\) 作同一正权 Cauchy。外 \(\chi(p_0)\) 和固定左相位留第一份，\(\ell\) 支撑 \(\ll P<u\)，完整特征 Parseval 给 \((u-1)^{-1}\sum_\chi|L_{u,\chi}|^2\ll P\)。提出 \(P\) 后第一份 \(E_1\ll NSV\)，原 \(G\sum_h\) 快衰仍付 \(N\)。第二平方量 \(E'\) 归一为 \(N\sqrt P\sqrt{E_1 E'}/T_0\)。

第二份是
\[
 E_3=\sum_{u,\chi\ne\chi_0,p_0,v_0}
 \frac{|B_{p_0}(v_0)|}{u-1}
 \left|\sum_{d,c}W\bar\chi(d)\sum_{Q=p_2p_3p_4}
                              \chi(Q) F_Q(d,c)\right|^2 .
\]
其中 \(F_Q\) 是三枚其余右素数的完整拉回表的乘积，仍按真实单位及共线掩码选位置。非空共享颜色集 \(J\) 令每枚 \(p_j\) 两边相同，先固定这些标签再平方得 \(E[J]\ge0\)，外 \(\chi(\prod_{j\in J}p_j)\) 相消。整个共享并集是 \(\sum_{J\ne\varnothing}(-1)^{|J|+1}E[J]\)。各 \(E[J]\) 分别估计，不在一份正平方里随意删重合。

## 2. 真射影拉回与三个预算

其余 \(p\ne p_0\) 时，\(\mathrm{GL}_2(\mathbb F_p)\) 映射 \([d:c]\mapsto[d:v_0d+p_0c]\) 置换全 \(\mathbb P^1\) 并固定无穷远，故完整均值及能量保持。取 \(T=\sqrt{U/p_0}\) 及
\[
 B=T\begin{pmatrix}D_0^{-1}&0\\ v_0/A_0&p_0/A_0\end{pmatrix},
 \qquad \det B=1 .
\]
真实矩形包含在 \(|B(d,c)|\ll T\) 的椭圆，常数与 \(v_0\) 无关；实尾按原衰减。共线与单位条件只是测试向量支撑，可零延拓；正负两个本原向量合并到射线只付固定系数。

对 \(j=|J|=1,2\)，共享模 \(Q_J\asymp S^j\) 唯一恢复其各色标签，局部平方均值 \(\ll(V/S)^j\)。[#571(2)](../codex/571-primitive-components-at-prime-powers.md) 对偶 Bessel 因子为
\[
 A^\epsilon(U/S+S^{2j})(V/S)^j .
\]
在真正本原 \((d,c)\) 上应用于 \(W\bar\chi(d)\) 乘未共享 \(3-j\) 色的合计。换回真 \((d,a)\)，合计第一 \(p_0,v_0\)，其非共线点态第一权 \(\ll A^\epsilon V\)。只在这正平方层提出统一帽和左模包络。未共享两色的稀疏特征平方 \(\ll A^\epsilon(NUV^2+UV^4)\)（同积付 \(N\)，异积只计 \(u\mid Q-Q'\ne0\)）；一色 \(\ll A^\epsilon(NUV+UV^2)\)。用 \(U/S\gg S^2,\ U/S\ll S^4,\ V^2\gg N\) 得
\[
 E[J]\ll A^\epsilon U^2V^6/S^2\quad(j=1),\qquad
 E[J]\ll A^\epsilon NU S^2V^4\quad(j=2).
\]
对 \(j=3\) 不用 Bessel：固定 \(Q\asymp S^3\)，椭圆面积 \(U/p_0<Q\)，[#567(1)](../codex/567-primitive-directions-at-prime-level.md) 每条本原模 \(Q\) 射影线占位 \(O(1)\)，三份局部 \(\ell^1\) 给 \(\sum_{d,c}|F_Q|\ll A^\epsilon V^3\)。固定 \(Q\) 内和平方 \(\ll A^\epsilon V^3\sum|F_Q|\)，换回原位置后点态合 \(Q\) 为 \(V^3 A^\epsilon\)，第一权 \(V A^\epsilon\)、面积 \(U\)、左模 \(N\)，故 \(E[J]\ll A^\epsilon NUV^7\)。

## 3. 归一及未证部分

\(N\sqrt P\sqrt{E_1 E[J]}/T_0\) 各为
\[
 \sqrt{P/N}\,US^{-9/2}V^{3/2}\quad(j=1),\qquad
 \sqrt{PU}\,S^{-5/2}V^{1/2}\quad(j=2),\qquad
 \sqrt{PU}\,S^{-7/2}V^2\quad(j=3).
\]
其独立角点最坏分别 \(-.068765,-.008250,-.086715\)，共享并集均可付。**仅在这一新充分平方**的六枚右素数互异项仍未估；若直接在一个颜色逐素数 Cauchy，在 \(j=1\) 的平方加因子 \(S\)，整个上界最坏 \(+.0813275\)，没有闭合。它与已推送的双平移平方是备选准则，不重复计进展、不新增第一盒覆盖。有限核查见[脚本](check_first_box_primitive_line_overlap.py)。
