# 第一盒原 J：双局部余类去均值后的两条 Gram 对角

沿 [原 J](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049)、[短 \(\nu\) 完成](2026-12-16-first-box-native-j-restricted-nu-diagonal.md)，仍取真 \(U=Y,l=D,p=P_0,b=e\) 支。\(u,r\) 为不同真素数；\(p\sim R,\ b\sim B\) 都小于 u,r，b 可合数。记 \(c=ur,\ r\asymp V_b=S/B,\ C_0=NV_b,\ F=N/P_l,\ J=C_0/P_l,\ V=S/R,\ C=NS=C_0 B,\ \mathscr D=V^3H/B\)。原 W 目标 \(C_0 N R B V^2\)、短 Fourier Gram 基准 \(\mathcal E_*=C_0^3 R V^2H^2\)。原第一容量 \(H\sqrt{R/(BS)}\) 最大 +.0038925；令小固定幂损失隐入星记号。此处是**新的同一短 \(\nu\) Gram 的精确系数组合**，不移植过去未中心化的 r 或 u 遮罩、旧 \(t=0\)、物理 \(l=l'\) 或其它已分支遮罩。

## 1. 真实两条 \(\nu\) 轴，以及暂复零差

先对有号 W 除去 \(\nu\equiv0\ (r)\)：用 [平方传输原右轴](2026-12-16-first-box-native-j-transport-aperture.md) 的真非零差版本。再在其余部分除去 \(u\mid\nu\)。在这第二轴令 \(\nu=u n\)，短帽的正平方按 \(J/N\gg1\) 个 n 计，\(|G_r|\ll F\)，所以原 Cauchy 第一正因子相对 \(\ll F/N\)。对于 \(u\nmid k\)，模 u 因子为 −1；固定 u 并在 n 正平方内补满 r，Parseval 后用 #578 变换前加性界模 \(r\asymp V_b\)（\(\beta\) 固定这枚 u 的 \(u\nmid k\) 掩码），p 平凡 Cauchy，两组相对 W **平方**因子至多
\[
 \frac{F R(V_b^2+\mathscr D)}{N^3 V_b^2},
\]
这是 \(E/E_*\) 与 \(F/N\) 的乘积。对于 \(u\mid k\)（k 非零），模 u 因子至多 u，令 \(k=uk_1\)，r 相位的 u 恰消；\(|k_1/Q|\) 孔径再除 u。固定 u 用 #578 后保留 \(\sum_u\|\beta_{u\mid k}\|^2\ll_*\|\beta\|^2\) 的除数级（包括原 I(7) 加权范数）。这一组相对 W **平方**因子为
\[
                 \frac{F R(V_b^2+\mathscr D/N)}{N^2 V_b^2}.
\]
详见附算术分解。两个轴的线性掩码互斥；第二轴估计中放大全轴只在它自己的正辅助因子。下文只用 \(u r\) 均不整除 \(\nu\)。

为使用真实 b-lift 的原双列，在余下 W 暂恢复原来另算的 \(a_1w-a_2v=0\)。在已除 u/r 两轴后它的 Kloosterman 值恰为 \(c_u(\nu)c_r(\nu)=1\)。零差总系数 \(\ll_*R B V H\)（原 I §3 的 \(VH\)，b 共 B 个，p 共 R 个；权 \(b/B\) 有界）。故这个临时恢复在 W 侧相对至多 \(BH/(V P_l)\)，使用 \(B/J\)、真实 G≤F、C₀ 组 c 和 O(J) 个 \(\nu\)。之后在新 Gram 保持零差和非零差同一真实原表，必要时在自己的辅助范数分开；不把零差虚作可除整数。

## 2. 双去均值与精确剩余

令 \(\mathcal A_c(\lambda,\gamma)\) 为原 b-lift 后有效 \(k/(pQ)\) 在 u 和 r 上的共同系数组；包含刚恢复的零差。等价用原标签：\((v w,u r b)=1\)，\(\Delta=a_1w-a_2v\)，\(b\mid\Delta\)，以 \( \Delta/(p b v w)\) 在两个素数上分组。所有逆元仅按这些真门出现。令 \(P_u,P_r\) 分别在完整加性类 \(\mathbb F_u,\mathbb F_r\) 上减均值，\(B_c=P_uP_r\mathcal A_c\)。恒有
\[
 K_c(\nu)=\sum_{\lambda,\gamma}B_c(\lambda,\gamma)
 S_u(A\lambda\bar r,-\nu\bar r)
 S_r(A\gamma\bar u,-\nu\bar u).
\]
原因是两条 Kloosterman 行各自对第一输入完整求和为零：对逆元变量 x 非零作加性正交，连输入零类一起求和。应用于同一真 \(\nu\) 帽的正 Cauchy 与 Gram。在这个新 Gram 用四项线性容斥：全平方，扣同 λ、扣同 γ、加两者同。三条对角分别估计如下；最后只剩 \(\lambda\ne\lambda'\) **且** \(\gamma\ne\gamma'\) 的有号交项。三条对角都是真实当前系数，不通过对旧估计的任意截项取得。

## 3. 同 γ：真正去掉右物理零轴后只需 #573 四次矩

在固定 \(u,r,\gamma\) 组中先对 r Kloosterman 用 \(O(\sqrt r)\)；\(\nu_r\ne0\) 所以也覆盖 \(\gamma=0\) 的值 −1。左 \(P_u\) 不改变已配左 Kloosterman 的组。然后 \(\nu\) 的**正**平方补满模 u（\(J\gg u\)），Parseval 得 \(rJ\) 乘
\(\sum_{u,r,z\bmod u}^*\sum_{\gamma\bmod r}|P_r L_{u,r,\gamma}(z)|^2\)。单位 \(A\bar r\) 吸收进 \(z\)。真实 \(L_\gamma(z)\) 由原双列生成：给定 \(p,b\)，以
\(D=a_1/v-a_2/w\) 在单位模的值写联合筛 \(D\equiv b p\gamma\pmod{br}\)，这正好合并了原 \(b\mid\Delta\) 和有效 γ 判别。原 u 相位 \(e_u(zD/(bp))\)。打开联合筛，用 \(\omega\bmod br\)，并令 \(M=ubr\)，
\[
   \xi\equiv r z/p\ (u),\qquad \xi\equiv u\omega\ (br).
\]
这是真 CRT：u,r 与 b 两两互素不要求 b 平方自由，且 \(e_M(\xi D)\) 恰有上述 u 相位及 \(e_{br}(\omega D)\)。筛的剩余相位为 \(e_r(-p\gamma\omega)=e_r(-\gamma p\xi\bar u)\)。两张原共同右表现在只是
\[
 T_i(M,\xi)=\sum_{\substack{v:(v,M)=1\\0<|a|\lesssim H}}
  z_{i;v,a}\,e_M(a\xi\bar v).
\]
可对真正实模式分开独立估计，\(z_i\) 对 \(u,r,b,p,\omega\) 共用。此处完全不必逐一打开两个短数字的 Poisson 或贴任何额外物理 h 掩码。原数字不取零；恢复的是两分数之差为零的记录，故能够在 \(\gamma=0\) 也按两表因式分解。

因为 p 为 r 单位，\(P_r\) 恰把 \(\xi\equiv0(r)\) **整条精确消去**。余下做完整 γ Parseval。每个 \((z,\eta=p\xi\bmod r)\) 和给定 p,b，\(\xi\) 有恰 b 个模 M 原像。权为 \(w_p(b/B)/b\)（外 \(1/r\) 已按 Parseval），这些权平方和 \(\ll_*R\)，因为 \(\sum_{b\sim B}b/B^2\ll1\)。对这一锚组 Cauchy，再把 \((z,\eta)\) 合回 \(\xi\)（每个 p,b 一个原像），得
\[
  \sum_{u,r,z}^*\sum_\gamma |P_r L_{u,r,\gamma}(z)|^2
   \ll_* \frac{R^2}{V_b}\sum_{u,r,b}
                    \sum_{\substack{\xi\bmod M\\u,r\nmid \xi}}
                      |T_1(M,\xi)T_2(M,\xi)|^2 .
\]
这里 \(u,r\nmid\xi\) 明指 u 不整除且 r 不整除。延拓是带 ξ 真实筛的正平方；否则 r 零轴会令形状项大一个 r。

在每项令 \(d=(M,\xi)\mid b,\ M'=M/d,\ \xi'=\xi/d\)。换模后 \((v,M)=1\) 等于 \((v,M')=1\) 加固定 d 的 \((v,d)=1\)，后者并入共用表。固定 d 后 \((u,r,b/d)\mapsto M'\) 的重数除数级，\(\xi'\) 为单位。用 [#573 (1), \(m=2\)](../codex/573-even-moments-for-integer-denominators.md) 得总和
\[
 \ll_*\sum_{d\lesssim B}\big((C/d)^2+V^3H\big)V^2H^2
 \ll_* C^2 V^2H^2
\]
（闭框 \(B V^3H\ll C^2\)）。所以此同 γ 的 \(\mathcal E/\mathcal E_*\ll_* R B^2/P_l\)，归一 W 最坏 −.002265。它付完整**已中心化**同 γ，不假称原未经去均值的 \(\xi_r=0\) 子项本身小。

## 4. 同 λ 及两者相同

交换哪侧先看，\(P_r\) 不改变已配右 Kloosterman 的组。用 \(\nu_u\ne0\) 上的统一 u Weil，再在未加权的 λ 二范数中用 \(P_u\) 投影为收缩，最后在正 \(\nu\) 平方内补满模 r。对于 \(\lambda\ne0\) 得原 [同 u 组](2026-12-16-first-box-native-j-u-collision.md) 的同一个 \(NJ\) 后置框架/相同 \(\lambda p,z/p\) 乘法卷积；这里只复用该未加权范数的相应不等式，未复用旧遮罩。它给 \(P_l^{-1}+\mathscr D/(N V_b^2 P_l)+B^2H^2/(N P_l R)\)。\(\lambda=0\) 的非零差列有 \(u\mid k\)，以 \(k/u\) 应用 #578，p 平凡 Cauchy、外 u 除数级，不再付 u² 的劣质 Kloosterman 界。此项相对 \(\ll_* R(V_b^2+\mathscr D/N)/(N V_b^2 P_l)\)。临时零差与它分开估：它只在原 \(\lambda=0\) 且真 \(\nu_r\ne0\) 时右因子绝对值 1；收缩并乘 u Weil 平方后，相对 \(\ll_* R B^2/(V_b P_l)\)。以上均严格过第一容量。

当 λ,γ **两者相同**，直接用两侧统一 Weil 和 O(J) 个 \(\nu\) 得 \(C_0 J\sum_{c,\lambda,\gamma}|B_c|^2\)。两边加性 Fourier 后，所有模 u 或模 r 零频已被两个 \(P\) 取消，在双单位频上的函数保持原完整 p 卷积。用 [原非单位输入文的完整范数](2026-12-16-first-box-native-j-input-axes.md)，再除以 c，非零差相对为 \(J/C_0=1/P_l\)。以投影收缩给临时零差单独计算：原组仅 \((\lambda,\gamma)=(0,0)\) 质量 \(O_*(RBVH)\)，故相对 \(\ll_* R B^2/P_l\)。这里未以一个较大正对角自动覆盖其有号交集。

因此这一步真正付两条中心化对角及交集（以及实际两条 \(\nu\) 轴），但**没有**付同一正 \(\eta(\nu/J)\) 下，同时不等 \(\lambda\ne\lambda',\ \gamma\ne\gamma'\) 的有号协方差。在该双不等项上只需归一二次量有足够强的**单侧上界**；不能从已付的三份正界推出这一项。不能宣称原第一盒或冻结陈述已证。


[有限复验](check_first_box_native_j_double_centered.py) 核对双中心、容斥与归一端点；未形式化。