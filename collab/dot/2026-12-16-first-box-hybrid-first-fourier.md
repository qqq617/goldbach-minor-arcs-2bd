# near-N：首色混合窗口同时保留原 Fourier 削减与所有共享付款

本稿只给普通四色张量上另一充分的正平方，不证明最后全异主项。不混入旧宽双中心负秩一核或其物理峰差，或把任何截后的带符号平方看作正量。

## 1. 同一高通帽确有频谱空窗

[主轴付款 §3](2026-12-16-first-box-divisor-character-principal-axes.md) 的原帽已可选 \(\Psi_p(a)=\psi_p(a/H)(1-\rho(a/H_0))\)，其中 \(\rho=1\) 在 0 的固定邻域；其低帽照 [#554 §1](../codex/554-completing-every-solution-of-the-congruence.md) 用 \(H_0\) 付款。[近斜率稿 §1](2026-12-16-first-box-near-slopes-four-active.md) 正以 \(\phi_p(t)=\psi_p((H_0/H)t)\rho(t)\) 定第二帽，[对称双图](2026-12-16-first-box-symmetric-separated-dual.md) 的 \(B_p\) 两帽共同带 \(\theta_p S/p\)。完整周期化后其有限系数为
\[
 \beta_p(b)=\frac{\theta_p S}{pH}\sum_{a\equiv-b\;(p)}
              [\psi_p(a/H)-\phi_p(a/H_0)] .
\]
共轭槽只改方向或共轭。紧原支撑 \(O(H)\ll p/2\)，故在居中 \(|b|\le cH_0\) 时系数**正好为零**，不是从两个独立帽假定抵消。实际[近 N 对数分离](2026-12-16-first-box-near-n-common-factor-spectrum.md) 只添首素数标量，\(\ell/P\) 模留在共同 \(W,L\)，先付原图差后才取普通张量，均不卷积 \(b\)。若需要光滑逐 a 模，它乘完整 \(\Psi_p\)，空窗不变。

先按旧原一次和付 \(|d|=1\) 两轴和初始图差。取 \(W_\sharp=V_0 A^{.0005}\)，\(V_0=S/H_0\)，用一个固定 \(C^\infty\) 实紧支 \(0\le w_0\le1\) 且在 \([-1,1]\) 为 1 的函数，令 \(w_p(v)\) 为 \(w_0(v/W_\sharp)\) 的周期化。因 \(W_\sharp\ll p\) 有 \(0\le w_p\le1\)。只在第一份原线性表用 \(w_p(v)B_p(v)\)：两实际 Schwartz 帽在该窗外给任意小尾。保留 \(B_p\) 的**原始** \(\beta_p\)，不把 \(w_pB_p\) 的新系数假称同一空窗。取
\[
 q_p(b)=\frac{C}{H}\eta_0(b/p)(1+(b/H)^2)^{-M}[1-\rho_c(b/H_0)]
\]
于居中代表，\(\eta_0\) 在真 \(b\) 支撑为 1 并紧在半周期内，\(\rho_c\) 的支严格在精确空窗内并在更小窗为 1。适当选常数则 \(q_p\ge|\beta_p|,\ q_p\ll H^{-1},\ \sum_b q_p\ll1\)；支撑严格避开 \(|b|\ll H_0\)。对 \(q_p\) 的正 Cauchy 如[首色 Fourier 平方](2026-12-16-first-box-fourier-first-gcd-cut.md)，第一份在提出 \(P\) 后 \(NS\)。第二份仅在真实 \(p\nmid d\) 使用 \(w_p(a/d)e_p(b a/d)\)，其余系数与首色标签独立。

## 2. 同一平方的两项估计

**固定共享颜色。** 对其它三色一切指定的真实共享集 \(J\)，先固定这些标签。在剩余第一 \(b\) 上用 Parseval，
\[
 \sum_b q_p(b)\left|\sum_v w_p(v)e_p(bv)C_p(v)\right|^2
                 \ll (p/H)\sum_v w_p(v)^2|C_p(v)|^2 .
\]
\(p/H\asymp V\)，恰恢复原按第一实际斜率的第一份 \(NSV\)；用 \(a=vd+pc\) 的真本原拉回，第二份的首正权为 \(w_p^2\)。因 \(|d|>1\) 且 \((d,a)=1\)，整数 \(a-dv\) 不为零，短 \(v\) 代表的真 \(p\) 整除条件给 \(\sum_p w_p(a/d)^2\ll W_\sharp A^\epsilon\)。故[原本原直线共享估计](2026-12-16-first-box-primitive-line-overlap.md)的三预算只多 \(W_\sharp/V\)，原归一最坏 \(-.067165,-.00665,-.085115\)。宽度 \(S/F\) 也可独立改用[宽稿 §2](2026-12-16-first-box-wide-two-center.md)的改进双共享占位，不由窄窗旧预算外推。以固定共享 \(J\) 的正平方作精确有限容斥，不在已带号的结果任意放宽。

**保留真实 d 的加性大筛。** 对固定 d，拆 \(w_p\) 有限 Fourier；\(\sum_k|\widehat w_p(k)|\ll1\)，居中 \(|\widehat w_p(k)|\ll_M(W_\sharp/p)(1+W_\sharp|k|/p)^{-M}\)。对公共同一 \(a\) 表 \(F_d\)，有限加权 Cauchy 把 \(b\) 范数放大为按 \(s=b+k\) 的权 \(q_p*|\widehat w_p|\)，一致 \(\ll H^{-1}\)。当 \(s=0\)，因 \(|b|\gg H_0\) 且 \(W_\sharp H_0/p\gg A^{.0005}\)，真周期零别名只剩任意幂小的 Fourier 尾；不是删掉一个新常数项。所有剩余 \(s\ne0\) 在 \(p\nmid d\) 时给真的既约 \(s\bar d/p\)，间距 \(\gtrsim S^{-2}\)，故原 \((A_0+S^2)/H\ll A_0/H\) 大筛仍成立。有限卷积步骤由 [Lean 局部定理](HybridFirstFourier.lean)及[检查](check_first_box_hybrid_first_fourier.py)核；Lean 不形式化平滑尾。

于是可以在同一备选平方用[真 gcd 壳的伙伴 Cauchy](2026-12-16-first-box-fourier-first-gcd-cut.md)付 \(g\ge A^{.175}\)，用[对侧分母交叉付款](2026-12-16-first-box-fourier-first-cross-denominator.md)付所有交叉右素数。固定共享 \(J\) 后重跑那些正伙伴估计；不把已带号的不相关剪裁代入。原整数实斜率差可用粗核有界与 \(w_p\le1\) 照旧付款。剩余在这一个平方里是真小 \(g\)、其它六枚右素数全异且两侧对所有七右素数均为单位的有号项；首色 Fourier 正平方保留其实际 \(b\) 配对。

## 3. 可选保留两条原短 ℓ 权

另一个合法 Cauchy 分配把 \(L_{u,\chi}\) 留第二份，首份 \(NS\) 且外不再提出 \(\sqrt P\)。如宽稿全 t 锁，真非主 \(t,t'\) 可先把**完整**正平方增为全角色锁（保留实际 \(t,t'\) 短权），增加的实际主系数 \(|L_{u,0}|^2/[u(u-1)]\ll P^2/N^2\)。此处全部新增主平方已可付，不仅共享扇区：d-Cauchy 与真混合 a 大筛因子 \(U/H\)，无角色 #572 两色预算 \((U+S^4)V^2\)，第三逐点平方 \(V^2\)，合 u 得 \(E_{\rm princ}\ll (P^2/N)(U/H)S^4V^4 A^\epsilon\)，归一最坏 \(-.01695\)。命名的真 gcd 壳在展开后用原伙伴数不超过 \(D_0\) 的正 Cauchy；固定共享标签改用较少自由色的 #572；对侧交叉标记照旧 \(D_0/S\) 的缩水除数进程与首标记点态，故这些画像的新增主预算都不超过其正相应上界。真非主画像只在对应正 Cauchy 中使用 \(|L_{u,\chi}|^2\ll P A^\epsilon\)，不能给一般有号子和点态代入。这样仅作为备选留下带两条真短权的全 \(t\) 锁 \(Qd_2t'=Q'd_1t\ (u)\)；没估它的全异带符号主项，亦未套用独立宽双中心的近峰截断。
