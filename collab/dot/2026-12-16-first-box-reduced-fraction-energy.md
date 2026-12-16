# h-first Gram 的短分母加法能量

令 $d\asymp N$ 为素数，$G\ll N$，考虑实物理标签 $u=d+g\ell\asymp N$, $g\asymp G$；可任意再取子集。令
\[
 X_d=\{g/u\in\mathbb Q:\ (g,u)\text{ 为上述标签}\}.
\]
因为 $(g,u)=(g,d)=1$，标签注入既约分数。$\#X_d\ll N$。各大小应为 $A$ 的多项式，以下 $\lesssim$ 允许任意固定小幂 $A^\epsilon$。

**有理加法能量。** 固定非零既约和 $t/v=g_1/u_1+g_2/u_2$（正支撑时自动非零）。写 $u_1=e a,u_2=e b$、$(a,b)=1$；由于每个 $(g_i,u_i)=1$，
\[
 (g_1 b+g_2 a,ab)=1,quad ab\mid v,quad
 \rho=v/(ab),\quad e=\rho h,\quad g_1b+g_2a=t h.
\]
给定 $a,b$ 至多分母 $v$ 的除数平方级选择。每个 $g_1$ 有 $(\rho a,g_1)=1$，故把 $\rho h a=u_1\equiv d\pmod {g_1}$ 乘 $t$ 后，得到
\[
                   \rho a^2 g_2\equiv td\pmod {g_1}.
\]
这把 $g_2$ 限到恰一个同余类；$g_2\asymp G\asymp g_1$ 只给常数级候选。由 $h=(g_1b+g_2a)/t$ 恢复 $e,u_1,u_2$。因此每个和至多 $\lesssim G$ 个表示，四元加法能量
\[
                          E_{\mathbb Q}(X_d)\lesssim N^2 G .
\]

**平均右模数。** 若 $B=s t$，$s,t\asymp S$ 互异为素数，只在四分母均与 $B$ 互素时谈模逆元，并从 $X_d$ 逐 $B$ 去掉其他点。固定有理四元差，用四分母乘掉分母后得到固定整数 $\Delta$。$\Delta$ 若不为零，模 $B$ 碰撞须 $B\mid\Delta$，至多除数级多个 $B$；若为零，可在 $O(S^2)$ 个右对出现。故
\[
                  \boxed{\sum_{s,t}E_{st}(X_d)
                                 \lesssim S^2N^2G+N^4.}
\]
此结论也适用于任意逐模数再取子集及绝对有界权的四元绝对包络。$E_{st}$ 为原标签四元组数，允许不同有理标签约化后恰落到同一剩余类。实际 $NG\ll S^2$ 下，约化在单标签上甚至已注入，因为非零 $g u'-g'u$ 不够大，但平均证明不需此点。

**保留的困难。** 在 h-first Gram 的逐点右混合变换中，未中心完整局部可精确写为
\[
 D_B(\alpha,\beta;\Omega)=B\!
 \sum_{\substack{\xi,\eta\bmod B\,\mathrm{units}\\
                         \bar\xi+\bar\eta=-\Omega}}
                     e_B(\alpha\xi+\beta\eta).
\]
证明：开两条 Kloosterman，以 $m$ 正交得到 $\alpha/x-\beta/y=-\Omega$，换 $\xi=x/\alpha,\eta=-y/\beta$。所以右侧联系两条加法 Fourier 表的是一个随 $\Omega$ 变化的 Möbius 匹配。仅用上述四元能量再对该匹配 Cauchy，最自然的量级是 $B^2\sqrt{K K'}$（$K,K'$ 为行标签数），与逐点 Weil 量级 $B^{3/2}KK'$ 的比为 $\sqrt{B/(KK')}$；$K,K'\asymp N/G$ 时大于 1，聚合 $g$ 至 $K\asymp N$ 也仍略大于 1。不能宣称四元稀疏自动带来两表间的符号抵销。

对 $\Omega=\nu\bar D$ 的平滑短带，先在倒数坐标中变成平移再 Fourier 会显式看到低谱，但物理左权也有 $e_d(C\overline{\ell\nu})$，不能视为固定表。仍缺保留这些左权的同步 $\nu,\ell$ 移位估计。有限检验只验证表示恢复与模 $B$ 碰撞必整除 $\Delta$。
