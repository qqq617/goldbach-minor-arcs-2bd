# 仿射短锁的真实大频率公因子

只估[仿射四色投影式](2026-12-16-first-box-affine-dual-projected-tensor.md) 中真正
的短加性 \(t\) 项，保持原真素数 \(u\) 和 \(A^{.2895}\le G\le A^{.29010}\)。
在该式的仿射频率 \((u b,\xi)\) 上，证明
\[
             (u b,\xi)\ge A^{.162}
\]
的部分为 \(O(A^{-.00775+\epsilon}T_0)\)，\(T_0=N^2S^4 V^2\)。
这是**实际仿射频率上的径向截尾**，不是逆 Poisson 后原本原方向的人工 \(m\rho\) 截尾。
不估小公因子，也不把拆开的两对不同右模数视为正范数。

## 1. 在右帽分离后保留左短锁

原正性处可选独立的共同平滑 \(\ell\) 大帽，故取这一版。保留真素数 \(u\)，
在仿射化前用[有号 Möbius 截点](2026-12-16-first-box-affine-twisted-mobius-cut.md)
去掉 \(m>A^{.0212}\)。固定 \(m\asymp M\le A^{.0212}\)，记
\[
 {\cal V}=(K/G)(S^3/G)=S^6/(G^2 V),\qquad B=SGM,\qquad D\asymp S^4.
\]
完成后的 Fourier 权标量 \(\ll {\cal V}/M^2\)，含外 \(G/(uD)\)
和 \(\ell\)-Poisson 标量 \(P\)。实权在 \(|b|\ll B\)、\(|\xi|\ll NBV\)、
\(|h|\ll N/G\) 外有 Schwartz 尾，独立的 \(\widehat\psi(Pt/u)\) 对
\(|t|\gg F=N/P\) 同样快速衰减。任意固定阶 \(\log(D/S^4)\) 导数
有原包络，故先按此变量 Fourier 分离，保留右侧有号四槽积；
模式积分可绝对估。下面允许任意小幂的 Schwartz 截断/壳损。

\(\xi\) 是 \(u\) 的单位；若 \(b=0\)，右表在无穷远/非本原处为零。
令
\[
 \rho=(u b,\xi)>0,\qquad (c,\zeta)=(u b/\rho,\xi/\rho),\qquad(c,\zeta)=1.
\]
由 \(u\nmid\xi\)，有 \((\rho,u)=1,\ \rho\mid b,\ u\mid c,\ u\nmid\zeta\)。
固定 \(R\le \rho<2R\)（可在阈值处硬截），位置 \((c,\zeta)\) 在
\[
       |c|\ll NB/R,\quad |\zeta|\ll NBV/R,\quad
       {\cal U}_R=(NB/R)^2 V,\qquad R\ll B
\]
的矩形内。\(c\ne0\)，给定 \(c\) 的 \(u\asymp N\) 为除数级。
给定 \((c,\zeta),u,h,t,m\)，真左锁
\[
                  h\rho\zeta\equiv A m t\pmod u
\]
只允许 \(\rho\) 在一个单位余类，所以每壳有 \(O(1+R/N)\) 个。
特别是该计数**独立右模数 \(D\)**。固定任一 log-level 模态后，实权剩下的
系数是共同有界光滑权；可留到全部右色已求和后再取绝对值。
不对原有号余式逐右色删去左锁。

## 2. 允许删去 \(\rho\) 的少数右素因子

若 \(p\mid\rho\)，原二维频率在该局部两个坐标都为零；
每项有限斜率投影都按定义延拓为零，故整项值零。
若 \((\rho,D)=1\)，用同一局部单位除 \(\rho\) 后右投影为
\(\widetilde F_D([c:-\zeta]_D)\)。
在整个频率壳 \(R\ll B\)，每个 \(\rho\) 只有 \(O(1)\) 个 \(\asymp S\) 的素因子。
这不允许直接扩大有号素数和：把未受图约束的完整色和写成全集减去这些素数，
其余已取绝对值的图分量才可以扩大。下面的逐点包络与删去哪些素数无关。

对于未受图约束的完整色和 \(X_i(c,\zeta)\)，所有局部表为本原且平方能量
\(\ll V/S\)。对删去 \(\rho\) 素数的版本逐点有
\(\left|X_i^{(\rho)}\right|\le |X_i|+O(1)\)，因为每个局部峰值有统一常数。
因此正矩可统一用 [572](../codex/572-projective-moments-from-local-projections.md) 的
\[
 \|\,|X_i|+1\,\|_2^2\ll ({\cal U}_R+S^2)V,\qquad
 \|\,|X_i|+1\,\|_4^4\ll ({\cal U}_R+S^4)V^2 .
\]
是在**本原** \((c,\zeta)\) 的行列式一形变区域应用。去掉
\(u\mid c,u\nmid\zeta\) 的条件只用于这些正矩；
不把非本原原点或局部无穷远添入有号项。

近边/小顶点图按 [Gauss 常量轴](2026-12-16-first-box-affine-constant-axis.md)
§2 的容斥，全局 \(\prod_i(1-P_i)\) 展开后再算。未平均槽的真锁
\(\zeta+c v\) **不可能是零**，因为 \(u\mid c,\,u\nmid\zeta\)；
按非零整数素因子收费。已平均槽的 \(1/p\) 按 \(\sum_{p\asymp S}1/p\ll1\) 收费。
没有图约束的已平均槽严格为零。孤立小顶点点态 \(\Delta\)，
一条边 \(\ll V\Delta\)，连通三色 \(\ll V\Delta^2\)，连通四色
\(\ll V\Delta^3\)，两个不交边 \(\ll V^2\Delta^2\)。
这些是绝对包络，允许扩大到全右素数；独立的未受约束孤立色
则仍使用上一段的 \(|X_i|+O(1)\)。这些包络先在真实 \(u\) 掩码位置排除零锁后
才用；不能先放掉 \(u\) 掩码再枚举图的右素数。
因 \({\cal U}_R\gtrsim N^2V\gg S^2\)，
无边图用四次矩；一边加两孤立颜色用两个二次矩；
两不交边纯点态；三点连通加孤立色用 \(L^1\ll{\cal U}_R\sqrt V\)；
全连通纯点态。孤立小顶点每次可用 \(\Delta\ll\sqrt V\) 代替相应孤立范数。
故全部图的共同正包络总计
\[
                 \ll ({\cal U}_R+S^4)V^2\Delta^2 .
\]
包络逐 \((c,\zeta)\) 一致，所以原可变的 \(\rho\) 单余类计数可外提，
即使哪些右素数排除随 \(\rho,u\) 和位置都变化。

## 3. 归一

对每个本原位置枚举 \(u\mid c\)，再付 \(h\) 长 \(N/G\)，\(t\) 长 \(F\)，
以及选同一个 \(\rho\) 余类的 \(1+R/N\)。除数及 dyadic 损失记作 \(A^\epsilon\)。
每个 \(M\) 壳的 \(m\) 此处直接付 \(M\)，不再声称 Möbius 消去。用 \(PF=N\) 得
\[
 \frac1{T_0}\frac{G P}{N S^4}
   \frac{{\cal V}}{M^2}\,M\,\frac NG\,F(1+R/N)
             \big\{(NB/R)^2 V+S^4\big\}V^2\Delta^2
 \ \ll\ \Delta^2(1+R/N)
        \left( \frac{MN}{R^2} + \frac{{\cal V}}{N S^4 M}\right).
\]
第一项在 \(R\ge A^{.162}\) 上两份预算为
\(\log_A N+.0212-2(.162)+.005\le-.00775\) 和
\(.0212-.162+.005=-.1358\)。
第二项常数份 \(\lesssim\Delta^2 S^2/(N G^2 V M)\)；
\(R/N\) 份用 \(R\ll B\)，\(\lesssim\Delta^2 S^3/(N^2 G V)\)。
全框最坏分别 \(-.41113,-.111395\)（见精确端点核验）。
故真正仿射各高径向壳均可付。低径向上不允许把
\(1+R/N\) 误作 \(R/N\)：实际短同余的单点误差仍在。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_affine_frequency_radial_cut.py}\)
核单位锁、多倍伸缩与预算；总体解析估计仍为书面论证。
