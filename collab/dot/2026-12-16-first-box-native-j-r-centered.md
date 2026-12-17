# 第一盒原 J：右局部余类中心化后的完整同余类块

沿 [原 J](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049)、[短 \(\nu\) 完成](2026-12-16-first-box-native-j-restricted-nu-diagonal.md)，仍取真 \(U=Y,l=D,p=P_0,b=e\) 支。\(u,r\) 为不同真素数；\(p\sim R,\ b\sim B\) 都小于 u,r，b 可合数。记 \(c=ur,\ r\asymp V_b=S/B,\ C_0=NV_b,\ F=N/P_l,\ J=C_0/P_l,\ V=S/R,\ C=NS=C_0 B,\ \mathscr D=V^3H/B\)。原 W 目标 \(C_0 N R B V^2\)、短 Fourier Gram 基准 \(\mathcal E_*=C_0^3 R V^2H^2\)。原第一容量 \(H\sqrt{R/(BS)}\) 最大 +.0038925；令小固定幂损失隐入星记号。此处是**同一短 \(\nu\) Gram 的新精确 r-中心化系数组合**，不移植旧 \(t=0\)、另选 Cauchy 的物理 \(l=l'\) 或其它已分支遮罩。

## 1. 原 \(\nu_r=0\) 轴与暂复零差

先对原非零差有号 W 删除 \(\nu\equiv0\ (r)\)，恰用 [平方传输原右轴](2026-12-16-first-box-native-j-transport-aperture.md) 的同一线性完成和共同权。这个原右 \(\nu\) 轴和过去 Poisson 的对偶 \(t=0\) 不同。暂不截任何模 u 频率。

然后只在 \(\nu_r\ne0\) 的余下有号 W 暂恢复原差值 \(a_1w-a_2v=0\) 的记录，以便 \(\gamma=0\) 中也能使用未经投影的原双列。原 I §3 的零差 \(O_*(VH)\) 计数乘 b（B 个）及 p（R 个）给系数 \(O_*(R B V H)\)；原外仍有 B，b 权是 \(b/B\)。这一暂复部分的 Kloosterman 因子恰为 \(c_u(\nu\bar r)c_r(\nu\bar u)=-c_u(\nu)\)。整个长度 J 的帽上 \(\sum_\nu |\widehat w(\nu/J)c_u(\nu)|\ll_*J\)，因为 \(J/u=V_b/P_l\gg1\)（用 \(u\mid\nu\) 和非倍数分开）。直接用 \(|G_r|\le F\)，W 的外 \(B/J\)，\(O(C_0)\) 个 c：补回零差的 W 绝对代价相对 \(C_0 N R B V^2\) 至多 \(BH/(V P_l)\)。不用声称原全提升零差的小界会自动下传至这个频率限制。

## 2. 在符号尚保留时中心化 r 组

令 \(\mathcal A_c(\lambda,\gamma)\) 为原 b-lift 后有效 \(k/(pQ)\) 在 u 和 r 上的共同系数组；包含刚恢复的零差。等价用原标签：\((v w,u r b)=1\)，\(\Delta=a_1w-a_2v\)，\(b\mid\Delta\)，以 \(\Delta/(p b v w)\) 在两个素数上分组。令 \(P_r\) 在完整加性类 \(\mathbb F_r\) 上减均值（**包括 γ=0**），\(B_c=P_r\mathcal A_c\)。恒有
\[
 K_c(\nu)=\sum_{\lambda,\gamma}B_c(\lambda,\gamma)
 S_u(A\lambda\bar r,-\nu\bar r)
 S_r(A\gamma\bar u,-\nu\bar u).
\]
原因是对非零 Kloosterman 逆元变量 x，用加性正交得右行对完整第一输入之和为零。这个等式先在有号 W 里成立，才用原同一正 Cauchy 和短 \(\nu\) 帽定义新 Gram。下面只估计这个新 Gram 的同 \(\gamma\) 正平方；不同 \(\gamma\) 的所有有号协方差仍在。

## 3. 同 γ：真正去掉右物理零轴后只需 #573 四次矩

在固定 \(u,r,\gamma\) 组中先对 r Kloosterman 用 \(O(\sqrt r)\)；\(\nu_r\ne0\) 所以也覆盖 \(\gamma=0\) 的值 −1。然后 \(\nu\) 的**正**平方补满模 u（\(J\gg u\)），Parseval 得 \(rJ\) 乘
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
（闭框 \(B V^3H\ll C^2\)）。所以此同 γ 的 \(\mathcal E/\mathcal E_*\ll_* R B^2/P_l\)，归一 W 最坏 −.002265。它付完整**已中心化**同 γ，不假称原未经去均值的 \(\xi_r=0\) 子项本身小。也没有给不同 γ 的有号交项、冻结第一盒或任何先前的 u 对角作新断言。



[有限复验](check_first_box_native_j_r_centered.py) 核对联合筛、相位、完整中心和尺度；未形式化。