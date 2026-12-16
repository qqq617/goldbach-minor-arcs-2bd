# near-N 本原直线：双中心与宽左斜率权

沿 [near-N 本原直线共享右素数准则](2026-12-16-first-box-primitive-line-overlap.md) 和[普通四色张量](2026-12-16-first-box-affine-ordinary-tensor-cleanup.md)，保留真素数 \(u\) 的非主部分、原始 \((d,a)=1\)、原权和归一 \(T_0=N^2S^4V^2\)。本稿给独立的双中心平方：即使把第一斜率的正外 Cauchy 权扩到 \(V_\sharp=S/F\)，有共享右标签的项全部可付，而第一斜率的对偶中心只需要 \(F\) 尺度。**六枚其余右素数互异的有号项仍未估。** 不套用未作双中心时的近峰削减。

## 1. 全部 \(d=\pm1\) 先付，外中心精确

记 \(D_0=HS^2/G,\ A_0=S^3/G,\ U=D_0A_0,\ V=S/H,\ F=N/P\)。已付投影图差以后才使用普通张量。原短有效代表窗内 \(d=\pm1\) 的真共线项 \( \ll A^\epsilon NP S^4V\) 照前稿支付，归一指数至多 \(-.17489\)。在短有效代表窗外的 \(d=\pm1\)，对每个非零峰余整数用 \(p\mid a-dv\ne0\) 的除数界，四颜色点态合计 \(\ll A^\epsilon V^4\)；零整数峰在有效窗外只有任意幂小的帽尾。真 \(u\) 锁的除数费用与主均值仍分别照原一次和，计 \(A_0\) 个 \(a\) 给 \(\ll A^\epsilon NP A_0 V^4\)，归一最多 \(-.32153\)。可先删除所有 \(d=\pm1\)。其余 \(|d|>1\) 在本原层不可能有任意整数 \(a=dv\)，故后续对 \(a\) 的平滑 Poisson 不带硬共线掩码。

固定 \(p_0\) 及原平滑分离模式；依赖 \(d,a\) 的所有帽与单位条件仍在余下内和 \(C(v)\) 内。完整第一表 \(B_{p_0}(v)\) 在有限斜率上和恰为零，无穷远为零。模式对其只乘与 \(v\) 无关的标量，不先截断 \(B\)，因此
\[
 \sum_v B_p(v) C(v)=\sum_v B_p(v)\left(C(v)-\sum_{v'}w_p(v')C(v')/W_p\right).
\]
取
\[
 w_p(v)=C_*\sum_{n\in\mathbb Z}(1+((v+np)/V_\sharp)^2)^{-M},
 \qquad W_p=\sum_{v\bmod p}w_p(v)\asymp V_\sharp,
 \qquad V_\sharp=S/F .
\]
\(M,C_*\) 固定，选择共同两帽包络给 \(w_p\ge |B_p|\)，无穷远仍赋零；\(V_\sharp/V=H/F\)。第一份 Cauchy 仍为 \(E_1\ll NSV\)（\(\sum |B|^2/w\le\sum|B|\)）。第二份用精确正投影，\(p_0\) 的有号核是
\[
 K_p(v,v')=w_p(v)1_{v=v'}-w_p(v)w_p(v')/W_p.
\]
对固定 \(d,a\) 的非共线位置合 \(p_0\) 时，把权写成整数 \(v\) 的和；每个 \(p_0\) 需整除非零 \(a-dv\)。多项式范围内除数界加平滑尾给 \(\sum_{p_0}w_{p_0}(a/d)\ll A^\epsilon V_\sharp\)。不存在把其余颜色的帽放进第一 \(B_p\) 的步骤。

## 2. 共享项留有固定余量

对每个非空固定共享色集 \(J\)，先定 \(J\) 的实际素数再取它的正投影平方。投影是 \(L^2(w_p)\) 压缩，故任何重叠 \(E[J]\) 的整个量可用未投影但取 \(w_p\) 的平方；共享并集仍按精确容斥，不把删重合视为正量。沿前稿 \(j=1,3\) 只以 \(V_\sharp\) 替换最后一次外斜率汇总 \(V\)。

\(j=2\) 用较强的绝对占位。在固定 \(v_0,p_0,Q_J\asymp S^2\) 后，\(a=v_0d+p_0c\) 保持 \((d,c)=1\)。每个 \(Q_J\) 射影类由 [#567(1)](../codex/567-primitive-directions-at-prime-level.md) 在面积 \(O(U/p_0)\) 的本原椭圆中至多有 \(O(1+U/(p_0Q_J))\ll U/S^3\) 个方向（两个符号花常数）；合固定双表的完整 \(\ell^1\) 得
\[
 \sum_{d,c}|F_J(d,c)|\ll A^\epsilon (U/S^3)V^2.
\]
以 \(|F_J|\) 作权 Cauchy，再换回 \(d,a\)。此时共享标签逐点 \(A^\epsilon V^2\)，第一斜率合计 \(A^\epsilon V_\sharp\)，剩一色用真素数 \(u\) 的稀疏字符 Gram \(A^\epsilon NUV\)。所以
\[
 E[J]\ll A^\epsilon(H/F)NU^2V^6/S^3\qquad (j=2).
\]
其余两式为 \((H/F)\) 乘前稿各 \(E[J]\)。归一后的三个最坏指数（在同一角点先算 \(H/F\)）为 \(-.006265,-.0113825,-.024315\)。若要保留 \(\ell\) 的确切二次而非先作均方，另可把 \(L_{u,\chi}\) 完全留在第二份平方，第一份 \(E_1\) 不变；共享项在各自正平方内由原 Dirichlet GRH 一致 \(|L_{u,\chi}|^2\ll A^\epsilon P\) 再付同样预算。

## 3. 两份不同的 \(F\) 截断

在 \(a\) 的平滑 Poisson 这一步才精确展开 \(m\mid d,\ a=mb,\ d_m=d/m\)，按 \(\mu(m)\) 加总；不借旧 Möbius 截断。其余实际 \(p_0,Q\) 均与 \(d\) 互素。固定一个三色有限 Fourier 模 \(n\bmod Q\)，\(n=\sum_i b_i Q/p_i\)，原尺度 \(b_i\ll H\)（Schwartz 尾），各 \(b_i\) 为对应非零单位。令 \(r\equiv n\overline{d_m}\pmod Q\)。外斜率为 \(v\) 时
\[
\begin{split}
 \sum_{b\equiv v d_m\ (p_0)} W(d,mb)e_Q(rb)
 &=\frac1{p_0m}\sum_{k\in\mathbb Z}
 \widehat W_a\!\left(d,\frac{\nu}{p_0mQ}\right)e_{p_0}(v\kappa),\\
 \nu&=Qk-p_0r,\qquad
 \kappa=(d_m\nu+p_0 n)/Q\in\mathbb Z,\qquad
 \kappa\equiv d_m k\pmod {p_0}.
\end{split}
\]
这里实变换取负号，第一个变量的原帽始终保留在物理 \(a\) 而非剪切后的坐标；改 \(r\) 的整代表只重编号 \(k\)。\(\nu\) 的实帽长 \(p_0 m Q/A_0\)，且 \(\nu\) 在组成 \(Q\) 的三个右素数上为单位。因为 \(|d|\ll D_0\)、\(D_0/A_0=1/V\)，\(\kappa\ll H\)（两边都容许固定任意小幂的尾缓冲），不随 \(m\) 放宽到较大的频率。

记 \(\widehat w(j)=\sum_v w(v)e_p(jv)\)。周期化使 \(\widehat w(j)\ll_L V_\sharp(1+V_\sharp\|j/p\|)^{-L}\) 对任意 \(L\) 成立。在此选定 \(w\) 下它也非负：\((1+x^2)^{-M}\) 是正 Gaussian Laplace 混合，实 Fourier 非负后周期化仍保持。真实双边核 Fourier 为
\[
   \widehat w(\kappa-\kappa')-\widehat w(\kappa)\widehat w(-\kappa')/W_p .
\]
因此在第一项是 \(|\kappa-\kappa'|\lesssim F\) 的窗，而带负号的秩一项要求 \(|\kappa|,|\kappa'|\lesssim F\) 两条**分别**的窗；不得把第二项仅截差。用任意小幂松弛作硬尾时，\(\kappa,\kappa'\ll HA^\epsilon\ll p_0\)，故无模折返。先按原光滑帽将 \(b_i,\nu\) 放在多项式有效支撑，\(m\mid d\) 只费除数级；所有总系数和项数有固定多项式包络。之后选足够高的 Fourier 衰减阶数，差窗与两条单窗外的贡献均任意小；原实帽的远尾按 dyadic Schwartz 同样付款。这里不是把秩一项删去。

在上一节将 \(L\) 留进第二份的可选形式内，有限 Gauss 和真整数 \(\ell\)-Poisson 给
\[
 |L_{u,\chi}|^2=\frac{P^2}{u}
 \sum_{u\nmid tt'}\widehat\psi(tP/u)\overline{\widehat\psi(t'P/u)}
                       \bar\chi(t)\chi(t') .
\]
适用于完全保留的光滑短 \(\ell\) 模式（符号半轴可合为一光滑权）；零频率及 \(u\) 的倍数因非主 Gauss 精确消失。两条 \(t,t'\) 各自 \(F\) 长，在真 \(u\nmid dd'tt'\) 上留下 \(1_{Q d't'=Q' d t\ (u)}-1/(u-1)\)，不把它替成绝对值或分别的 Parseval。这个真 \(u\) 中心和上述 \(p_0\) 双项都保留，但共同尺度不能单独给余下六异主项一个幂节省。相关有限恒等式与参数检查见[脚本](check_first_box_wide_two_center.py)，解析估计没有形式化。

## 4. 可选：真 \(u\) 的总平方改用全 \(t\) 锁

采用 §2 把 \(L_{u,\chi}\) 放在第二份的实际平方。固定 \(\ell\) 的平滑模式后，\(t,t'\) 仅出现在各自的 \(\widehat\psi(tP/u)\) 与字符，没有额外的 \(t\)-掩码；原物理 \(W\) 和 \(p_0\) 投影跟 \(t,t'\) 独立。对整数 \(t\) 精确 Poisson 得
\[
 \sum_{u\nmid t}\widehat\psi(tP/u)
 =\frac uP\sum_{j\in\mathbb Z}\psi(ju/P)-\frac1P\sum_{\ell\in\mathbb Z}\psi(\ell/P)
 =-\frac1P L_{u,0}.
\]
第二个等号用实际光滑 \(\ell\) 帽避开 \(0\) 与一切 \(u\) 的倍数。故扩展到**整个**正平方的全 \(t\) 同余锁，额外的主特征项恰为 \(|L_{u,0}|^2/[u(u-1)]\) 乘相同 \(p_0\) 正投影平方。系数合真 \(u\) 至多 \(P^2/N\)。不能直接在六异项中按符号删主成分：这里只先以完整的全锁正平方上界，随后对全锁平方重新结算各共享画像。

对于固定 \(J\)，全锁共享正平方 = §2 非主共享正平方 + 额外主特征正平方；后者同样可先用 \(L^2(w_{p_0})\) 压缩，且 \(d=\pm1\) 仍已在原一次和中付过。[#572(1)](../codex/572-projective-moments-from-local-projections.md) 在真实本原 \((d,a)\) 椭圆给剩余两色的未加字符 \(L^2\) 上界 \(A^\epsilon(U+S^4)V^2\)，一色 \(A^\epsilon(U+S^2)V\)，因为单表局部平方均值 \(O(V/S)\)，而每色的水平大小为 \(S\)。所以：

- 一共享：乘单共享线 Bessel \(UV/S^2\)、两色预算 \(S^4V^2\) 和首权 \(V_\sharp\)，得 \((P^2/N)US^2V^3V_\sharp\)。
- 两共享：沿 §2 的固定共享双积占位与 \(\ell^1\)-权 Cauchy，乘点态 \(V^2\)、一色 \(UV\) 与首权 \(V_\sharp\)，得 \((P^2/N)U^2V^5V_\sharp/S^3\)。
- 三共享：三色本原占位、点态和与首权给 \((P^2/N)UV^6V_\sharp\)。

三式容许 \(A^\epsilon\)，乘 \(N\sqrt{NSV\,E'}/T_0\) 后角点分别至多 \(-.104395,-.170175,-.182960\)。因此可以改求**带实际两条 \(t\) 短权、完整同余锁及 \(p_0\) 双中心的全锁六异有号上界**，共享扇区仍付。这是另一充分上界，不给该六异项本身任何节省。
