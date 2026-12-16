# 仿射第一盒的直接逆换边：零轴与两层辅助公因子

这是对[投影仿射式](2026-12-16-first-box-affine-dual-projected-tensor.md) (1)
的精确复算：**对完整的四色本原投影作第二次 Poisson**，不是对任意两右对
正平方作替代。它检验人工共线项和 \(u\) 的零轴，并说明所得大径向裁剪为何主要
是已经用过的 Möbius 截尾的逆换边版本。不能由此得无共享素数的仿射配对均值界。

沿用真素数 \(u\) 从原非负扩大处保留不动、共同短整数 \(\ell\) 光滑大帽、近 \(N\) 的
\(G\) 壳、\((u,h A)=1\)。右素数 \(p_i>u\)、\(p_i\nmid A\)，共同 \(D=\prod_i p_i\)。
原截面是**全四**斜率互相远离并非零的原图，随后对四坐标均作有限均值投影，
得本原 \(\widetilde F_D\)（无穷远及局部非本原处取零）。径向同线论证只对该
\(\widetilde F_D\) 使用，不对拆成两对以后任意的图分量单独使用。
起始各帽可在原正性处选成共同光滑 \(\ell\) 乘缩放的 \((r,Z)\) 权；下列恒等式
也可先固定 \(\ell\) 嵌套证明，任何保留的 ℓ 权依赖外模式均不会进入 CRT。

## 1. 模 \(D\) 的精确逆换边

固定 \(u,\ell,h,m,D\) 和一单位 \(\xi_0\bmod u\)，写 \(\xi=\xi_0+u j\)、
\(\lambda=\xi_0/u\)、\(\alpha_D\equiv\xi_0\bar u\bmod D\)。
定义 \(\mathcal B(b,z)=\widehat{\mathcal W}_m(z/D,b/D)\)，其中
\(\mathcal W_m(d_1,a_1)=\mathcal W(m d_1,m a_1)\) 已含第一次 \(g\)-完成的
共同光滑系数（不含外标量 \(G\)）。给 \(\widetilde F_D\) 的输入是 \([u b:-\xi]_D\)，
可除以 **同一个模 \(D\) 单位 \(u\)** 变成 \([b:-(j+\alpha_D)]_D\)，
而真实变换变量仍是 \(z=j+\lambda\)。

令 \(j_1=j+\alpha_D\)，实权移位 \(\lambda-\alpha_D\)。
按模 \(D\) 二维 Poisson、用本原投影的有限射影 Fourier（见 [571]），
Fourier 频率 \((\nu_b,\nu_j)/D\) 的有限和为
\(D\widetilde F_D([\nu_j:\nu_b])\)。这来自
\(\det((\nu_j,-\nu_b),(b,j_1))=\nu_jj_1+\nu_b b\)，以及右表把第二
坐标取了负号；没有逐右素数不同的比例遗漏。实 Fourier 恰有
\[
       \widehat{\mathcal B}(\nu_b/D,\nu_j/D)
          =D^2\mathcal W_m(-\nu_j,-\nu_b).
\]
移位给 \(e_D((\lambda-\alpha_D)\nu_j)\)；因
\((\xi_0-u\alpha_D)/D\) 为整数，正好化为 \(e_u(\xi_0\nu_j\bar D)\)。
所以把 \((d_1,a_1)=(-\nu_j,-\nu_b)\)（同乘 \(-1\) 不改变右射影方向），有
\[
 \sum_{b,j}\mathcal B(b,j+\lambda)\widetilde F_D([ub:-\xi]_D)
 = D\sum_{d_1,a_1}\mathcal W_m(d_1,a_1)
       \widetilde F_D([d_1:a_1]_D)e_u(-\xi_0 d_1\bar D).
\]
与仿射式外系数 \(G/(uD)\) 合并，只剩 \(G/u\)。
特别地，先前 log-\(D\) 分离仅为估计所用；在计算这一**精确**逆变换前保留
原平滑帽符号以及 \(\log D\) 上的全积分，不能先固定不相容的两个右对相位。
上述公式对任一固定 \(D\) 精确成立，事后 (log-\(D\)) 导数仍是尺度一致的。

## 2. 真正 \(u\) 零轴与 Gauss 常量的对应

对 \(\xi_0\) 的全部单位类合计。若从 \(t\) 的形式起步，须先恢复其完整
Poisson 尾（或计入固定任意负幂的尾误差），不要把硬截断的有限 \(t\) 当成精确正交。
短 \(t\) 加性项在逆换边后给
\[
  G\left(\mathbf1_{\ell D h\equiv A m d_1\ (u)}-\frac1u\right),
\]
而 \(+1/(u-1)\) 的 Gauss 常量项给
\(G c_u(d_1)/(u(u-1))\)，因为 \(\sum_{\xi_0\bmod u}^* e_u(-\xi_0 d_1\bar D)
=c_u(d_1)\)。
若 \(u\nmid d_1\)，合计恰为
\(G(\mathbf1_{\ell D h\equiv A m d_1}-1/(u-1))\)；
若 \(u\mid d_1\)，原同余不成立（\(h\) 是单位），两项精确抵消。
这些是原非主特征锁的原系数，说明整体正好逆回，而非新的模 \(u\) 平均。
如果单独丢掉**已经支付**的 Gauss 常量，只留短 \(t\)，在 \(u\mid d_1\) 上
确为 \(-G/u\) 乘原 \(\ell\) 权。也可不靠全局抵消直接支付该幅度：
固定非零 \(d_1\)，\(u\mid d_1\) 为除数级，\(h\) 长 \(N/G\)，
\(\ell\) 长 \(P\)，所以左预算 \(P\) 而不是 \(NP\)。
按下节的整数非共线右锁及矩形 \(D_0 A_0/m^2\) 得原始归一指数
\((1+\sigma-2z-2\log_A G)-z\le-.148665\)（Möbius 壳平方衰减）。
整数共线位置仍用同一个四色投影计数。不是通过删除正 \(t\) 截距实现的振荡。

## 3. 辅助径向分解只重新表达原本原限制

\(\mathcal W_m(d_1,a_1)=\mathcal W(m d_1,m a_1)\)。
若再设 \(\rho=(a_1,d_1)>0\)，写 \(d_1=\rho d_2,a_1=\rho a_2\)，
则右表只需本原 \((d_2,a_2)\)，真正的辅助倍数是 \(s=m\rho\)。
不论从短 \(t\) Fourier 再展开乘性特征，还是直接在已恢复的非主锁式，
左非主因子是 \(\bar\chi(m)\bar\chi(\rho)\bar\chi(d_2)\)。
共同权依赖 \(m,\rho\) 只通过**实变量的乘积** \(s\)；不要把原仿射前短锁
\(h\xi\equiv A m t\bmod u\) 当成在 \(\xi\) 固定时对 \(m\) 平滑。
只有上述逆换边及字符分解后，\(m\rho\) 的尺度才可按 \(\log(m\rho)\) 分离。
非零 \(h\) 的 Fourier 衰减不变。

在固定 dyadic \(m\asymp M,\rho\asymp R\)，且 \(M R<A^{.15}\) 时，
\(m,\rho<p_i,u\)；右表不再有依赖这些倍数的附加单位条件。
在共同帽的 \(\log(m\rho)\) Fourier 分离后，再用 Dirichlet GRH
同时估 \(\sum\mu(m)\bar\chi(m)\) 的光滑和与
\(\sum\bar\chi(\rho)\) 的光滑和，分别付 \(\sqrt M,\sqrt R\)
（同[有号 Möbius 截点](2026-12-16-first-box-affine-twisted-mobius-cut.md)
的固定半平面 Mellin，后一项用 \(L\) 而非 \(1/L\)）。
这些估计在右 level 的固定阶 log 导数前后一致；再分离 log-\(D\) 模式。
这里令 \(s/(MR)\) 在固定紧区间，尺度微分
\(s\partial_s=d_*\partial_{d_*}+a_*\partial_{a_*}\) 作用在第一次 Poisson 后的原权；
不会微分模同余，次数有限时仍同阶并保留 \(Gh/u\) 衰减。几何体积以 \((MR)^{-2}\) 缩小，保留两对乘法大筛，故近 \(N\) 非主预算
\(A^{.0254475}(MR)^{-3/2}\)，当 \(MR\ge A^{.0212}\) 至多
\(A^{-.0063525}\)。大 \(MR\ge A^{.15}\) 的人工非共线部分改用原同余锁
的 \(NP\) 粗预算和 \(\mathcal V/(MR)^2\) 位置数，合计仍为 \(-.008715\)。
投影图的非共线粗误差同原仿射稿；若只在 \(s\ge A^{.0212}\) 截尾，绝对
\(\sum_s \tau(s)s^{-2}\) 预算的最坏指数为 \(-.024965\)。
整数共线若有至少两枚未平均槽，
相同的斜率迫使全球疏离张量为零，故只能有三枚以上平均槽，
可按原人工共线的 \(S V^4\) 及 \(-.16929\) 支付。上述绝对预算均是全锁
与减去的主特征之和，而不是把非主权假称等于正的同余指示。

最后须区分其含义：完整 Möbius 式重排为固定 \(s=m\rho\) 后，\(\sum_{m\mid s}\mu(m)\)
精确选择 \(s=1\)。上面只是控制**逆换边的人工截尾**，使平滑截去较大的 \(m\rho\)
与原本原表一致到小误差；不是将实际的无共享右素数仿射配对交叉项降低。
真实 \(m=\rho=1\) 的小 \(t\)有号平均未被这一步估计。

[571]: ../codex/571-primitive-components-at-prime-powers.md

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_affine_direct_reverse_audit.py}\)
核右表反向 CRT 单位、两重实 Fourier（Gaussian）、Gauss 常量/短 \(t\)
的精确均值、联合辅助因子预算。
