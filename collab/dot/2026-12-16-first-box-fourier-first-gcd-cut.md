# near-N：第一右颜色先做 Fourier Cauchy 后的公共分母裁剪

沿[普通四色张量](2026-12-16-first-box-affine-ordinary-tensor-cleanup.md)和[稀疏素数对](2026-12-16-first-box-near-n-sparse-character-cuts.md)。在真素数 \(u\)、原短 \(\ell\) 和 \(A^{.2895}\le G\le A^{.29010}\) 的近 \(N\) 非主区，保留原 \((d,a)=1\)、对数帽及 \(D_0=HS^2/G,\ A_0=S^3/G,\ U=D_0A_0,\ V=S/H,\ T_0=N^2S^4V^2\)。先照[宽中心稿 §1](2026-12-16-first-box-wide-two-center.md)在原一次和付掉全部 \(d=\pm1\)，不是在后续平方内随意删。余 \(|d|>1\)，真峰锁 \(a-dv\ne0\)。本稿是**另一个充分平方**，不继承宽双中心或其物理近峰掩码。

## 1. 真实非零 Fourier 模式

固定原 \(h\) 及共同光滑分离模式。第一表的完整有限展开 \(B_p(v)=\sum_{b\bmod p}\beta_p(b)e_p(bv)\) 有 \(\beta_p(0)=0\)。两实际帽的反演给
\[
 |\beta_p(b)|\lesssim H^{-1}\sum_{n\in\mathbb Z}(1+((b+np)/H)^2)^{-M}
\]
（窄频尺度 \(H_0\) 的真实振幅补偿 \(1/H_0\)）。取原尺度的光滑偶正 majorant \(q_p(b)=C H^{-1}\sum_n q_0((b+np)/H)\)，\(q_0(t)=(1+t^2)^{-M}\)；则 \(q_p\ge|\beta_p|,\ q_p\ll H^{-1},\ \sum_b q_p\ll1\)。零模排除基于完整精确均值，非就截尾后武断宣称。固定其它三色的 \(Q\asymp S^3,F_Q\)，与第一颜色 \(p,b\) 无关；第一表在 \(p\mid d\) 的无穷远上为零。

对 \((u,\chi,p,b)\) 用 \(q_p(b)\) Cauchy，其中 \(b\ne0\)。第一份放入固定左模、\(\chi(p)\)、短 \(L_{u,\chi}\) 与 \(\beta_p/q_p\)；由 \(\sum|\beta_p|^2/q_p\ll1\) 及原短 \(\ell\) 的完全 Parseval，提出 \(P\) 后第一份 \(E_1\ll NS\)。第二份为
\[
 E_F=\sum_{u,\chi\ne\chi_0,p,b\ne0}\frac{q_p(b)}{u-1}
 \left|\sum_{d,a} W(u,h;d,a)\overline{\chi(d)}e_p(b a\overline d)
                       \sum_Q\chi(Q)F_Q(d,a)\right|^2,
\]
照旧保留原单位、本原和全部真实帽。随 \(G\sum_h\ll N\)，第二份 \(E\) 的归一贡献为 \(N\sqrt P\sqrt{NS E}/T_0\)。

## 2. 大公共分母壳

在真实展开中取 \(g=\gcd(|d_1|,|d_2|)\sim T\)，\(d_i=gk_i\)，两 signed \(k_i\) 互素。固定同一 \(u,\chi,p,b,g\)，只有真 \(u\nmid gk_i,\ p\nmid gk_i\) 才非零，此后才消去公共 \(\chi(g)\)。用 \(|Y_{k_1}\overline{Y_{k_2}}|\le (|Y_{k_1}|^2+|Y_{k_2}|^2)/2\) 付每个 \(k\) 的 \(O(D_0/T)\) 个同壳真实伙伴；不假定 gcd 切片本身正。对固定 \(u,\chi,g,k\)，\(a\) 系数（含原 \(gk,a\) 单位、帽及右表）独立于首个 \(p,b\)。\(p\nmid gk,\ b\ne0\) 的频率 \(b\overline{gk}/p\) 在模一上都是既约分母 \(p\) 的不同值；圆距离 \(\gtrsim S^{-2}\)。因此加性大筛带 \(\sup q_p\ll H^{-1}\) 给
\[
 \sum_{p,b}q_p(b)\left|\sum_a c_a e_p(ba\overline{gk})\right|^2
       \ll (A_0+S^2)H^{-1}\sum_a|c_a|^2\ll (A_0/H)\sum_a|c_a|^2 .
\]
真实快尾按 dyadic 窗扩并由衰减收回，不引入 \(p,b\) 依赖的其它掩码。

每固定非零 \(k\)，\((gk,a)=1\) 蕴含 \((g,a)=1\)。右表的素数 \(p_i\mid k\) 在原位置恒为零，固定后可删除；\(p_i\nmid k\) 的 \([g:a]\mapsto[kg:a]\) 是模 \(p_i\) 单位对角拉回，保持局部射影表的零值与能量。右三色先以一色的原真点态 \(A^\epsilon V\) 放大；余两色的真稀疏字符平方在本原面积 \(TA_0\) 内以 [#567(1)](../codex/567-primitive-directions-at-prime-level.md) 的射影占位，再按不同乘积的非零整数差计真 \(u\)，给
\[
 N(TA_0+S^2)V^2+TA_0V^4\ll TA_0 V^4 A^\epsilon .
\]
这里 \(A_0/S^2\) 和 \(V^2/N\) 各有固定正幂余量；放宽到完整角色仅在这个正二次。最后固定 \(k\) 个数、先前伙伴数各付 \(D_0/T\)，得
\[
  |E_F[g\sim T]|\ll A^\epsilon U^2 V^6/(TH).
\]
归一 \(\sqrt P UV/(\sqrt N\, S^{7/2}\sqrt{HT})\)，指数 \(1/2+(3/2)\sigma-2\log_A G-\log_A N-(1/2)\log_A T\)；\(T\ge A^{.175}\) 最坏 \(-.0061725\)。整壳付款无须假定另外三色之间是否共享。

## 3. 同一平方的整数轴与共享画像

展开再合第一 \(p,b\)，设实际模差 \(x=a_1/d_1-a_2/d_2\bmod p\)。首核恰为
\[
     K_p(x)=C\sum_{v\equiv -x\ (p)} \widehat q_0(Hv/p)-q_p(0).
\]
若两真实分数差非整数，原 \(\Delta=a_1d_2-a_2d_1\) 每个整数代表锁 \(\Delta+v d_1d_2\) 非零，因此每个有效 \(v\ll VA^\epsilon\) 只允许除数级个 p。尾快衰减，额外的 \(\sum_p q_p(0)\ll V\)；故 \(\sum_p|K_p(x)|\ll A^\epsilon V\)，不假定核正。整数差时两本原分数的既约正分母相同，\(|d_1|=|d_2|\)；两位置计数 \(O(U+A_0^2\log(2D_0))\ll A^\epsilon UV\)。粗付首 p 量 S、六表 \(V^6\) 和真 u 数 N，得 \(E_{\rm int}\ll A^\epsilon NSUV^7\)，归一 \(-.010595\)。该绝对付款允许同时限制其它画像。

在整数差之外，对每个“至少共享”的右颜色集先固定实际共同素数，再固定对应的原平方；多重重合由有限容斥恢复，不能按正性任意删。若 \(Q\ne Q'\)，真实 u 锁为 \(u\mid Qd_2-Q'd_1\)（另减单位主均值）；整数差不为零，因为任一只属于 Q 的右素数与实际 \(d_1\) 互素，按等式却须整除它。真 u 数按除数级付款，负均值的 \(\sum 1/(u-1)\) 另付。共享两色的固定 \(Q_J\) 有 \(\sum_{d,a}|F_J|\ll A^\epsilon UV^2/S^2\)（本原射影线占位）；另一侧合共同两色点态 \(V^2\)、面积 U，两未固定色各 V、第一核 V、左异积除数级，得 \(E_{2,\rm diff}\ll A^\epsilon U^2V^7/S^2\)，归一 \(-.068765\)。同积三色全固定，类似一侧占位 \(UV^3/S^3\)，另一侧合 Q 点态 \(V^3\)、左 N，得 \(E_{\rm eq}\ll A^\epsilon NU^2V^7/S^3\)，归一 \(-.0738825\)。

若至少共享一色且再限制精确 gcd 壳 \(g\sim T\)，在 §2 的 \(c_a\) 内带固定共享 \(p_*\) 的实际系数，一直对第一 p,b 独立。合共享标记后 \(\sum_{p_*}|B_{p_*}(a/d)|^2\ll A^\epsilon V\)，代替未固定一色点态平方 \(V^2\)；因此成本为 \(U^2V^5/(TH)\)，归一 \(.0075525-\frac12\log_A T\)；\(T\ge A^{.0285}\) 才有 \(-.0066975\)。同法若没有 gcd 改善，指数仍为正。前述已付轴的交集由同一绝对上界控制，故这些付款可以在该备选平方内按精确容斥依序组合。**剩余小 gcd 的六异及很小 gcd 的一共享有号项未估。** [复验](check_first_box_fourier_first_gcd_cut.py)核既约频率、单位拉回、壳正放大、整数轴和端点。
