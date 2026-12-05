# 在原大平移的色散估计中保留模数的两个因子

[181 式 (6)](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) 中右素数 \(b\) 与右短除数上的 Möbius 系数可以分别加权。这使原模数有比 [179](179-dispersion-with-a-short-prime-at-the-original-large-shift.md) 的一般模数更大的可用范围。以下保留 Dirichlet GRH。

**引理。** 记 \(x=MN,\ L_x=\log(2x)\)。固定 \(c,\eta,C,t>0\)。长系数满足 \(M<m\le2M,\ |\alpha_m|\le\tau(m)^t\)。短系数 \(\beta_u\) 是任一子区间 \(I\subset(N,2N]\) 内、且 \(u\nmid a_0v\) 的素数指标，其中 \(0<|a_0|\le xL_x^C,\ 1\le v\le x^C\)。取 \(R>2\max(S,N),\ S\ge1/2,\ R\ge x^c,\ \max(RS,N)\le Mx^{-c}\)，以及
\[
 R^2S\le x^{1-\eta},\qquad N^{5/4}R^{7/4}S^2\le x^{1-\eta}.       \tag{1}
\]
令 \(R<b\le2R\) 为素数，\(S<s\le2S\) 平方自由，\((bs,a_0)=1\)。任取两列独立系数 \(|\gamma_b|,|\xi_s|\le1\)，令
\[
 E(q)=\sum_{m,u}\alpha_m\beta_u
 \left({\bf1}_{mu\equiv a_0\bmod q}
              -\frac{{\bf1}_{(mu,q)=1}}{\varphi(q)}\right).
\]
对每个 \(J>0\)，存在只依赖于上述固定参数及 \(J\) 的 \(H\)，使得 \(N\ge L_x^H\) 时
\[
 \left|\sum_{b,s}\gamma_b\xi_s E(bs)\right|\ll xL_x^{-J}.          \tag{2}
\]
选 \(\gamma_b\) 时允许给每个 \(b\) 的完整内和取绝对值。\(s\) 上则保留同一列 \(\xi_s\)。

## 短素数长度至少为固定幂

取 \(0<\nu<\eta/10\)。当 \(N\ge x^\nu\)，使用 Fouvry 的两因子色散定理 (C.2)。原文取 \(x_F=4MN\)，四列都是固定阶除数有界列，分布假设 (1.3) 加在短列上。对 \(k\le(\log 2N)^{D}\)，GRH 进程公式给素数子区间的误差 \(\ll\sqrt N L_x^{O_D(1)}\)。删去整除 \(a_0v\) 或 (1.3) 中辅助整数 \(d\) 的素数，只损 \(O_C(L_x+\tau(d))\)。其余 \(k\) 用 \(N/k+1+2N/\varphi(k)\)，因 \(\varphi(k)\gg\sqrt k\)，可依精度取 \(D\)。这里 \(\log N\asymp_\nu L_x\)，故得到原文所需的任意对数精度，常数对区间一致。将 \((b,a_0)=(s,a_0)=1\) 分入相应列。原定理的两个指数条件恰是 (1)。[Fouvry，主定理及条件 (1.3)、(C.2)，第 617–619 页](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4)

原文定理陈述的平移一致性止于 \(|a_0|\le x_F\)。本处还需核对 \(x_F<|a_0|\le xL_x^C\)。作者在 (4.10) 之后指出，(C.2) 的证明里只有两处使用平移的大小。在引理 1 的除数估计中，对涉及 \(a_0\) 的非零整数仍有 \(\tau(|a_0|d')\ll_\varepsilon x^\varepsilon\)，因为这里的 \(d'\) 均至多为 \(x\) 的固定幂。在 III.6 中，实相位对 \(a_0\) 为仿射函数，每个变量至多求导一次，一共五个变量。把平移上界乘上 \(L_x^C\)，文中各尺度化混合导数界至多多出 \(O((1+L_x^C)^5)\) 倍。选择证明内部的 \(\varepsilon\) 充分小，这个损失被 (1) 和 \(N\ge x^\nu\) 的固定幂余量吸收。若长列光滑扩展恰经过 \(mu=a_0\)，短列 \(u\nmid a_0\) 已排除此行。由此得到 (2) 对本处大平移所需的一致性。[Fouvry，III.6 的分部求和](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=13) · [IV.2 末尾对平移依赖的说明](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=17)

## 从对数幂到 \(x^\nu\)

现在 \(L_x^H\le N<x^\nu\)。写 \(Q=RS,\ D=L_x^{D_0}\)。大素因子 \(b>2S\) 使标签 \(q=bs\) 唯一，故 \(c_q=\gamma_b\xi_s\) 满足 \(|c_q|\le1\)，且 \(Q<q\le4Q\)。用 179 的长列 Cauchy、光滑权 \(\psi(m/M)\) 及其式 (3)–(5)。方差目标是 \(MN^2L_x^{-J_1}\)，其中 \(J_1\) 可比 \(2J\) 大任意固定量。混合单位项、完整周期均值、\(u_1=u_2\) 及 \(\delta=(q_1,q_2)>D\) 的余量，除以 \(MN^2\) 合计为
\[
 \ll L_x^{O_{C,t}(1)}
          \big(D^{-1/2}+D/N+Q/M\big).
\]
这些步骤只用 \(q\asymp Q,\ N<M,\ Q/M\le x^{-c}\)。例如固定 \(\delta\) 时 \(\sum_{(q_1,q_2)=\delta}1/[q_1,q_2]\ll1/\delta\) 对四倍长区间也成立。先取 \(D_0\)，再取 \(H\)，可支付所需对数精度。[179 的周期项、对角和大公因子估计](179-dispersion-with-a-short-prime-at-the-original-large-shift.md)

余下固定 \(\delta\le D\)、\(u_1\ne u_2\) 且 \(\delta\mid u_1-u_2\)。在第二模数中 \(r=b_2>D\)，故可写
\[
 q_1=\delta k,\quad q_2=\delta rw,\quad
 r\asymp R,\quad w=s_2/\delta\asymp W=S/\delta,\quad k\asymp Q/\delta.
\]
非空时 \(W\ge1/2\)。设 \(t_0=(u_1-u_2)/\delta\)。实际真指标的 CRT 相位为
\[
 e\!\left(\frac{a_0h}{\delta u_1krw}\right)
 e_{u_1rw}\!\left(a_0t_0h\,\overline{u_2 k}\right),
 \qquad e_j(v)=\exp(2\pi i v/j).                                   \tag{3}
\]
这是 179 (5) 消去 \(\delta\) 后的公式，\((u_2k,u_1rw)=1\)。特别允许 \(u_1\mid w\) 或 \(u_2\mid k\)。

若 \(Q^2/M<x^{-\xi}\)，光滑 Poisson 和的非零频率由快速衰减处理。其余情形截为 \(0<|h|\le H_1=x^{2\xi}Q^2/M\)，这里 \(\xi>0\) 最后依 (1) 选取。对 \(h,k,r,w\) 作矩形部分求和，可以去掉 (3) 的第一个实相位以及 \(M\widehat\psi(hM/[q_1,q_2])/[q_1,q_2]\)，总因子为
\[
 (M/Q^2)D^{O(1)}x^{O(\xi)}L_x^{O_C(1)} .
\]
事实上第一个实相位的自变量至多 \(\ll D x^{2\xi} L_x^C\)，傅里叶因子的自变量至多 \(\ll D x^{2\xi}\)。各变量按盒长归一化后，每次求导至多增加上述界的固定次幂。

在外层 \(k,r\) 用 Cauchy，去掉 \(c_{\delta k},\gamma_r\)，付 \(O(\sqrt{QR})\)。在平方和中放宽 \(k\) 为全区间，并在内和保留 \((k,u_1rw)=1\) 以定义逆元。其余限制分别依赖 \(k\)、\(r\) 或 \(w\)，因为 \(r>2S,2N\)。展开后 \((h,w),(h',w')\) 两项之差相位的模数可取
\[
 D_1=u_1rww',\qquad j=a_0t_0(hw'-h'w).
\]
它关于 \(k\) 是 \(e_{D_1}(j\,\overline{u_2}\,\bar k)\)，即使 \((w,w')>1\) 也成立。若 \(j=0\)，因 \(hw'=h'w\ne0\)，用除数界可知有 \(O(H_1W x^\varepsilon)\) 组。此时在平方和中将 \(k,r\) 平凡求和，贡献 \(\ll RQH_1 S x^\varepsilon\)。

若 \(j\ne0\)，\(k\) 区间长 \(O(Q/\delta)=O(D_1)\)，完成求和及 Weil 的 Kloosterman 界给 \(\ll_\varepsilon D_1^{1/2+\varepsilon}(j,D_1)^{1/2}\)。由
\[
 (j,D_1)^{1/2}\le (2N)^{1/2}(j,r)^{1/2}
                      \big((j,w)+(j,w')\big)/2
\]
可保留对 \(r,w,w'\) 数量的节省。先对 \(r\) 求和，\(\sum_{r\asymp R}(j,r)^{1/2}\ll R\tau(|j|)\)，且 \(j\) 与 \(r\) 无关。固定 \(h,h',w'\) 时，\((j,w)=(a_0t_0h w',w)\)，故对 \(w\asymp W\) 的和 \(\ll W x^\varepsilon\)。交换两份标签给另一项。所有非零整数参量至多为 \(x\) 的固定幂。非对角平方和因此
\[
 \ll H_1^2 R S^2\, (NRS^2)^{1/2} N^{1/2}x^{O(\varepsilon)} .
\]
[完成倒数指数和所用的 Weil 界，Fouvry 引理 3](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=8)

取平方根，乘回 \(\sqrt{QR}\) 与 \(M/Q^2\)，合计至多 \(O(DN^2)\) 个 \((\delta,u_1,u_2)\)。相对目标尺度 \(MN^2\)，两项除 \(D^{O(1)}x^{O(\xi+\varepsilon)}L_x^{O_C(1)}\) 外分别为
\[
       (NR^2S/x)^{1/2},\qquad N^{3/2}R^{7/4}S^2/x.                 \tag{4}
\]
因 \(N<x^\nu,\ \nu<\eta/10\)，两者由 (1) 都有固定幂节省。先依此余量选 \(\xi,\varepsilon\)，即得 (2)。[对合并相位及指数的有限核验](check_182_184.py)
