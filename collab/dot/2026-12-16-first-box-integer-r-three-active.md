# 整数 r 除数谱：至多三枚活跃右局部已付

沿用 [短 ℓ 目标](2026-12-16-first-box-short-ell-fourth-moment-target.md)、
[完整等差列](2026-12-16-first-box-integer-ur-progression.md) 及
[真素数 r 的乘性补全](2026-12-16-first-box-divisor-character-principal-axes.md) 的右局部中心。
这里是**整数 r、短 ℓ 实际有号和**的直接 Poisson 路线，不先作非主特征 Gram；
给出至多三枚活跃右局部的固定幂上界，**全四活跃仍未付**。

置 \(K=HS^2,\ V=S/H,\ L=NSV,\ C=NS,\ E_4=N^2S^4H^2\)。
大小等式允许固定常数、原日志预算和任意小幂。右帽 \(\psi_p(a/H)\) 平滑、有界、可截紧支尾；
保留 \(a\ne0\)。在这里 \(u,r\) 都可为整数，\((u,A)=(u,\ell)=1\)，\(u<p\)，
不要求 \((u,r)=1\)。右素数 \(p\mid A\) 已按完整等差列稿第 1 节的单表四次矩付掉。
记四枚有序不同右素数的积为 \(D\)。先固定四色，槽 \(i\) 的素数只从颜色 \(i\) 取，
故下文各表独立且自动互异；最后对独立随机四色取期望并乘 \(4^4\)，逐个有序四元组正好恢复。

## 1. 局部中心与精确的 \(k\)-Poisson

由完整等差列，令 \(n=\sum_i \varepsilon_i a_i D/p_i\)，\(n=r k\)。
取固定光滑 \(\kappa(k/K)\) 在实际 \(k\) 支撑上为 1，整个新支撑仍使 \(|rk|+|n|<D\)。
模 \(D\) 的条件 \(rk\equiv n\) 因此等价于整数等式。
定义模 \(p_i\) 的短表 \(\Psi_{p_i}(z)=\psi_{p_i}(\varepsilon_i[z]_{p_i}/H)\) 在允许的
短非零代表上取值，其余取零，包含需要的共轭；特别 \(\Psi_p(0)=0\)。
通过 \(D/p_i\) 的逆，\(C_D(k)\) 中右权正是 \(\prod_i \Psi_{p_i}(r k\overline{D/p_i})\)。
若 \(p_i\mid r\) 则原项为零；整个切分也都在这一掩码上保留。

写
\[
 \Psi_p(z)=m_p\mathbf1_{z\ne0}+f_p(z),\qquad
 m_p=\frac{1}{p-1}\sum_z\Psi_p(z),\quad f_p(0)=\sum_z f_p(z)=0.
\]
固定活跃槽集合大小 \(j\)，其素数积 \(U\)，未活跃积 \(D/U\)。未活跃槽只付 \(m_p\ll H/S\) 和
\(k\) 的单位掩码。展开这个掩码 \(\sum_{a\mid(D/U),a\mid k}\mu(a)\)，置 \(k=a m\)、
\(B=D/(Ua)\)。因为 \((r,D)=1\)，未活跃槽的掩码正是这样分出的；不会对 \(\bar r\) 作模 \(u\) 的计算。

记 \(\widehat f_p(v)=p^{-1}\sum_z f_p(z)e_p(-vz)\)。展开活跃表后，模 \(U\) 的频率 \(z\)
在 \(p\mid U\) 的局部频率是 \(v_p=z B\bar r\pmod p\)：
确实 \(e_U(zm)\) 的 \(p\)-分量为 \(e_p(zm\overline{U/p})\)，与
\(e_p(v_p r a m\overline{D/p})\) 比较即得。另有
\(e_u(-A a m\overline{\ell D})\)，令其频率为 \(\alpha\)。对 \(m\) 作分模 \(uU\) 的 Poisson，
给出下式（\(y\) 的符号由这里的 Fourier 定义固定）：
\[
 \boxed{\quad \frac K a\sum_{\substack{y\in\mathbb Z\\
           \ell B y\equiv-A\ (u)}}
     \widehat\kappa\left(-\frac{K y}{a u U}\right)
       \prod_{p\mid U}\widehat f_p\big(y B\overline{ur}\bmod p\big).\quad}       \tag{1}
\]
这里 \(y\equiv u z+U\alpha\bmod uU\)，所以减模 \(u\) 给 \(\ell B y\equiv-A\)，
减模 \(U\) 给 \(z\equiv y\bar u\)。CRT 仅用 \((u,U)=1\)，成立是因 \(u<p\)；没有用 \((u,r)=1\) 或 \(r\) 素性。
逆 \(\overline{ur}\) 只在各右素数上用，且由原掩码合法。
活跃非空时 \(m=0\) 因 \(f_p(0)=0\) 不贡献；空集时 \(k=0\) 在未活跃掩码的完整 Möbius 展开中精确抵消。
故可用完整 Poisson，不另加破坏分解的 \(k=0\) 边界。

## 2. 至多两枚活跃槽：两个除数锁

取 \(i=\omega(a)\) 表示 \(a\) 中未活跃素数个数。\(y\) 的有效宽度
\(Y=N S^{i+j}/K\)。在每个 \(T\ge1\) 的倍区间可先取 \(|y|\le TY\)，再由 Schwartz 衰减付 \(T\)。
\((y,u)=1\)，故 \(y\ne0\)；即使 \(TY<1\) 也没有一枚伪零频。
对任意固定用到的阶，\(v\) 取居中代表时
\[
 |\widehat f_p(v)|\ll \frac H S
    \left((1+|v|/V)^{-B_1}+\frac1H\right)\quad(v\ne0),\qquad \widehat f_p(0)=0.   \tag{2}
\]
由短帽的整数 Poisson：删去本来 \(a=0\) 项付 \(O(1/p)\)，再扣乘性主分量付 \(O(H/p^2)\)；
两者均包含在 (2)。括号作为对 \(|v|\le O(S)\) 的权，绝对和 \(O(V)\)，不因平滑尾放大。

固定 \(\ell\)、全部未活跃标签、\(y\) 后，\(u\) 被非零整数 \(\ell B y+A\) 的除数锁住。
此整数为零仅可能 \(B=1\) 和 \(\ell\mid A\)（已删 \(p\mid A\)）；该组 \((\ell,y)\) 仅除数级，
且此时 \(i+j=4,\ PY\gg N\)，故直接放开 \(u\) 的 \(O(N)\) 位置仍由 \(PY\) 支付。
部分 \(y\) 窗因 Schwartz 尾增厚时也有 \(\#\{0<|y|\le TY\}\ll TY\)，费用同样按倍区间合计。
固定以上位置及 \(r,v_p\) 后，每个活跃 \(p\) 是 \(ur v_p-yB\) 的素除数。
这个整数不为零：若为零就有 \(u\mid yB\)，与 \((u,yB)=1\) 矛盾。对所有 \(v_p\) 窗及其尾都成立，
不是只在主峰中心成立。极远尾可用任意固定幂精度截去，余下被除数均为固定幂高度。
因此活跃素数选择只付除数级，且各 \(v_p\) 的带权总和仍只付 \(V\)。

计入 \(S^{4-j}\) 枚未活跃选四组，\(r\) 个数及其权 \(S^2\)，式 (1) 的 \(K/S^i\) 和
四个 \(H/S\)，每个固定活跃模式和未活跃容斥模式的界为
\[
 \lesssim P S^{4-j}\cdot\frac{N S^{i+j}}K\cdot S^2 V^j\cdot
                   \frac K{S^i}\left(\frac H S\right)^4
 = NP S^2 H^4 V^j .
\]
归一即 \(F^{-1}V^{j-2}\)，\(j\le2\) 全有固定幂余量。若改用精确单位均值中心，减项的
\(\ell\) 表为长度 \(O(N)\) 的完整单位代表乘 \(O(P A^\epsilon/N)\)，同一计数成立。

## 3. 三枚活跃槽：先汇合右表，三次绝对矩足够

此处恰一枚未活跃右素数 \(p_0\)，所以 \(a=1\) 或 \(p_0\)。在 (1) 统一令 \(Z=yB\)，则
\[
 \widehat\kappa\left(-\frac{K y}{a u U}\right)=\widehat\kappa\left(-\frac{K Z}{uD}\right),
 \quad \widehat f_p\big(y B\overline{ur}\big)=\widehat f_p\big(Z\overline{ur}\big),
 \quad \ell Z\equiv-A\pmod u .                                 \tag{3}
\]
\(Z\ne0,(Z,u)=1\)，且 \(|Z|\ll L A^\epsilon\) 足供任意小尾，因 \(K L\asymp N S^4\)。
固定 \(u,Z\) 后，\(\ell\) 是独立于所有右素数的同一个模 \(u\) 类，短帽的重数 \(O(1)\)。
可以**等右表汇合后**再放去这一短掩码，但仍保留 \((Z,u)=1\) 排零。
完整单位均值的 \(\ell\) 权更小，同样合法。

帽 (3) 对右素数唯一的剩余连续依赖是积 \(D\)。在固定紧区间 \(t=\log(D/S^4)\) 上做 Fourier 分离：
对 \(\widehat\kappa(-K Z e^{-t}/(u S^4))\) 乘固定光滑截断，再反演。系数统一
\(O_B((1+|Z|/L)^{-B}(1+|\xi|)^{-2})\)，各槽只引入独立的单位模因子 \((p/S)^{i\xi}\)。
四色互异已在此之前固定。若 \(a=p_0\)，对未活跃槽有 \(\sum_{p_0}|m_{p_0}|/p_0\ll H/S\)；
若 \(a=1\)，\(B=p_0\) 必须整除非零 \(Z\)，故该槽至多除数级，仍付 \(H/S\)。
整个 \(p_0\nmid r\) 掩码只影响这一非活跃槽；可以在其绝对上界里放掉。
因此可保留三个活跃素数的**有号合计**，不是分别估 (2)。

对每个固定模式，写三张活跃表
\[
 U_i(ur,Z)=\sum_{p\text{ 属颜色 }i,\ (p,ur)=1}
           \theta_{p,i}\frac{S}{H}\widehat f_p(Z\overline{ur}),\quad |\theta_{p,i}|\le1,
\]
其中仍排 \(p\mid A\)。由于
\(
 \widehat f_p(v)=p^{-1}\sum_b\Psi_p(b)e_p(-bv)
                    -\frac{m_p}{p}(p1_{v=0}-1),
\)
最后的补项对 \(U_i\) 的总改动至多除数级：非零 \(v\) 的小常数合计 \(O(1)\)，而 \(v=0\) 强制
\(p\mid Z\)；因 \(Z\ne0\) 只有除数级个。余下的每项用
\(e_p(-b Z\overline{ur})=e_{ur}(b Z\bar p)e(-b Z/(p u r))\)。
在 \(|Z|\le L A^\epsilon\) 上，按 [573 §2](../codex/573-even-moments-for-integer-denominators.md)
的方法分离实因子。可按 \(T=\max(1,|Z|/L)\) 分倍区间，将 \(Z/(urVT)\) 放入固定紧支；
分离后的平滑帽及积分包络只付 \(T\) 的固定幂，已由 (3) 的 Schwartz 尾支付（或吸入任意小幂）。
这里每个 \(X\bmod ur\) 有 \(O(VT)\) 枚 \(Z\) 代表，\((Z,u)=1\) 确保 \(X\ne0\)，
且 \((u,r)\mapsto ur\) 仅除数级重数。故 [585(1)](../codex/585-mixed-moments-off-the-zero-class.md) 对
二、四次矩分别给出（已吸收尾壳）
\[
 \sum_{u,r,Z}|U_i|^2\lesssim C^2V^2,\qquad
 \sum_{u,r,Z}|U_i|^4\lesssim(1+S/N)C^2V^3 .                   \tag{4}
\]
两式来自原 \(T\) 的尺度分别 \(C^2 SH\)、\((1+S/N)C^2 (SH)^2\)，逐枚 \(U_i\) 除 \(H\) 并乘 \(V\) 枚代表；
前述除数级补项由位置数 \(O(C^2V A^\epsilon)\) 支付。

用 \(2,4,4\) Hölder 乘三表，保留 \(r\) 权至多 \(S\)，并乘 \(K(H/S)^4\)（其中三个活跃槽已以 \(S/H\) 归一、
余下 \(H/S\) 是未活跃槽），得
\[
 |\text{恰三活跃的签名和}|\lesssim
 K S(H/S)^4(1+S/N)^{1/2} C^2 V^{5/2}
   = E_4(1+S/N)^{1/2}V^{-1/2}.                                \tag{5}
\]
归一最坏指数 \((h-z)/2\le-.0686575\)，与需支付的 \(-.006\) 有宽余量。
没有对 \(u,r\) 采用互素假设，也没有在活跃表汇合前逐右组合取绝对值。
此法不需在 \(a=0\) 附近另改原右帽；\(p\mid Z\) 的补项已控制。

**余项是四活跃槽的短逆元掩码。** 若将 (4) 同样用于第四槽并丢掉短掩码，归一仅有 \(1+S/N\)，
没有幂节省；不能把 (5) 套给全四活跃。有限指数式及尺度检查见 [配套检查](check_first_box_integer_r_three_active.py)。

[局部 Lean 复验](RightActivePhaseCancellation.lean)核对有限 Fourier 中心、CRT 两侧的精确频率和非零除数，为六条局部引理；独立在固定 Lean 4.36.0 环境启用告警即错误通过，只依赖通常的 `propext`、`Classical.choice` 与 `Quot.sound`。Poisson、矩界及四活跃解析余项没有在这一文件中形式化。
