# 真素数角窗对偶：约分分母含左素数平方的支

接 [真素数三轴角窗](2026-12-16-first-box-angular-dual-short-beta.md) 的共同有号 Fourier 模和记号。已在**原正性**处保留真素数 \(u\)，单独外放整数 \(r\)。这里只付实际约分分母的 \(u^2\mid \beta\) 支；允许 \(|\beta|\) 到真频窗顶，既不使用短分母截止，也不声称 \(u\mid\beta,\ u^2\nmid\beta\) 或 \((u,\beta)=1\)。以下 \(b=(|k|,|\xi|),\,k=b k_0,\xi=b\beta,\Xi=SGm\)，\(m\) 为真实 Möbius 尺度。可按 \(\beta\) 的符号分别计（改变共轭相位不改变同余计数）。写 \(c=u|\beta|\)。保持 \((mb,D)=1\) 的逐右色零系数，且 \(u\nmid mb,\ (k_0,u|\beta|)=1\)。

## 1. 保留左单位中心再作两次 Poisson

已分离 \(\log D\) 模的共同三频帽是 \(W(k_0/(N\Xi/b),\,b\beta/\Xi,\,j/G;\,u/N)\)；每右色只剩有界独立对数乘子。固定 \(u,m,b,\beta,k_0\) 的真实 \(k_0\) 是单位，对 \(j\) Poisson，左核变成
\[
 \frac{G}{u}\sum_{t\in\mathbb Z:\,u\nmid t}
 \widehat W_j(k_0/(N\Xi/b),\,b\beta/\Xi,\,tG/u;\,u/N)
 \left(e_u\!\left(\frac{t\ell b k_0}{Am}\right)+\frac1{u-1}\right).
\]
这里 \(t\) 求和在整数上、删 \(u\mid t\)，帽的正负号约定可反转 \(t\)；\(t=0\bmod u\) 两个真实中心项恰抵消。核依旧只在 \(u\nmid k_0\) 上声明。若原 \(\ell\) 帽有共同光滑模式，先作统一的 \(\ell/P\) 分离；常数项的 \(\ell\) 绝对质量才用 \(O(P/(u-1))\)。有效 \(t\) 长度 \(O(1+u/G)\)，归一衰减；乘 \(G/u\) 为 \(O(1)\)，因 \(G\ll N\)。不把右表变成依赖 \(t\) 的表。

展开真实四个 \(B_{p_i}\) 的短 Fourier 帽，每槽 \(H^{-1}\sum_{0<|a_i|\lesssim H}\gamma_{p_i,a_i}\)（含原 \(\varepsilon_i\) 符号，零频为零），记 \(D=\prod p_i,\ n=\sum_i a_i D/p_i\)。所有实际远尾用原光滑短帽；可统一加 \(A^\epsilon\) 余量。用 \(\sum_{e\mid(k_0,|\beta|),\,u\nmid e}\mu(e)\) 及显式 \(u\nmid k_1\)，令 \(k_0=e k_1,\ d=|\beta|/e\)。因 \(u^2\mid\beta,\ u\nmid e\)，有 \(u^2\mid d\)。现在右相位中模 \(D\) 的实分母为 \(u d\)（负 \(\beta\) 由标量符号吸收）。选择每槽 \(a_i\) 的符号使右相位为 \(e_D(-n\overline{ud} k_1)\)；互反给模 \(ud\) 的频率 \(n\bar D k_1\) 与实相位 \(e(-n k_1/(udD))\)。原 \(k_1\) 长 \(L=N\Xi/(b e)\)，在模 \(ud\) 的加性 Poisson 给：
\[
     n_\nu:=n+\nu D\equiv \beta\cdot c_{u,m,b}\, t\ell D
             \pmod{ud},
 \qquad \text{幅度 }\ \ll L\,\Big(1+\frac{|\nu+n/D|L}{ud}\Big)^{-M_0},
\]
其中这组约定取 \(c_{u,m,b}=-b\overline{Am}\) 是固定单位，\(t,j\) 帽和 \(\beta\) 帽还有任意固定阶衰减。常数中心项右端为零，并保留 \(1/(u-1)\)。这里 \(|n/D|\ll A^\epsilon/V\)，且真 \(\xi\) 帽使 \(ud/L\asymp b|\beta|/\Xi\lesssim A^\epsilon\)，所以 \(\nu\) 可统一截于 \(A^{O(\epsilon)}\) 后付任意小幂尾；不要求先把 \(\nu\) 的实偏移从各右色逼近为零。上一节共同模式的离散重排在此完全保留，精度阶数先固定。

掉显式门 \(u\nmid k_1\) 是一次精确全和减 \(k_1=u k_2\)，不是取绝对后扩大。减项右相位模 \(d\)，不含左 \(\ell,t\) 加性频率，幅度 \(L/u\)，且仍有 \(u^2\mid d\mid n_\nu\)；此处 \(\ell\) 真序列价 \(P\)，由 \(P/u\ll1\) 支付。二次 Poisson 的 \(\nu\) 尺度不变（模数与长度同除 \(u\)）。

## 2. 齐次两坐标唯一性与整体尺度

保留的两个真正必要条件是 \(d\mid n_\nu\) 和 \(u^2\mid n_\nu\)。后者包括全和、显式减项和常数中心。固定 \(u,\nu\) 及前三个真实右素数和短 digit，置 \(D_3=p_1p_2p_3,\ L_3=\sum_{i\le3}a_i D_3/p_i\)。第四色满足
\[
  p_4(L_3+\nu D_3)+a_4D_3\equiv0\pmod {u^2}.
\]
消两解的齐次系数、用 \(D_3\) 单位，推出 \(u^2\mid p_4 a'_4-p'_4 a_4\)。真短窗 \(|p_4a'_4-p'_4a_4|\ll SH A^\epsilon\ll N^2\) 给等号。由于 \(p_4> |a_4|>0\) 是素数而使 \((p_4,a_4)\) 本原，两个 \(p_4,p'_4>0\) 的方向只能完全相同。这不是对固定 \(u\) 当作概率 \(u^{-2}\) 的估计。并且 \(n_\nu\ne0\)，因为模 \(p_4\) 留下真正单位 \(a_4D_3\)。所有除数均处固定多项式高度。

现在 \(d\mid n_\nu\) 仅除数级，\(e\asymp B/d\) 的 \(1/e\) 和有界。全和左锁在模 \(u\) 除 \(d\)：\((n_\nu/d)\equiv e\cdot(\text{固定单位})\cdot t\ell D(u)\)，故每个保留 \(t,d,e\) 至多一个真短 \(\ell\)，不重复数 \(\ell\) 顺序；常数项用 \(P/(u-1)\)，减项用 \(P/u\)。不对真实 \(u\)-非单位 \(e,t,\ell\) 作逆。

幂预算上，固定 \(m,b\) 和真 \(\beta\) 倍壳只剩 \(N S^3 H^3\) 个上述标记元组。以 \(H^{-4}\)、\(G/u\) 的 \(t\) 总价 \(O(1)\)、\(k_1\) 幅度中的 \(N\Xi/b\) 乘回角窗外因 \(X^2/(S^4m^2)\)，归一 \(T_0=N^2S^4 V^2\)，得到
\[
 \frac{X^2}{S^4 m^2 T_0}\frac{N S^3H^3}{H^4}\frac{N\Xi}{b}
    =\frac{H}{m b G}.
\]
所有 \(m,b\) 调和、倍壳和整数高度除数级及模式尾允许任意小统一幂损。闭框 \(\log_A(SH/N^2)=2\sigma+q_*-1-z\le-.12708\)，\(\log_A(H/G)=z+\sigma+q_*-1-g\le-.126165\)（\(g\ge.2789\)）。这里仅证明一个新真算术分母切片，不是复合 \(u\) 转用，不是致密约分分母整体闭合。
[有限核查](check_first_box_angular_prime_square_beta.py)独立复算 12,312 个互反补全相位、12,312 个左非单位减项、2,052 个短 ℓ 定位、662 个中心系数、988 个本原末槽方向及闭框幂次。不是对整体解析估计的 Lean 核查。
