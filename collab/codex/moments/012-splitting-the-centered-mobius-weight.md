# 在中心化以后按 Möbius 除数分组

本篇给出 [011 式 (6)](011-smooth-indices-at-arbitrary-levels.md) 中间接近 \(4/15\) 的三素因子项的部分估计，也给出下篇处理五素因子项所用的分组工具。以下论证不依赖 283–284。

## 1. 先处理完整中心

在 [007](007-odd-numbers-of-prime-factors-over-the-full-window.md) 的原始余项取 \(R_1=\lfloor A^{167/1250}\rfloor\)，允许附加 011 式 (6)。写 \(n=av,\ b\in\mathcal B\)，即 \(\lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor\) 为真素数且 \(b\nmid A\)。置
\[
  D_q(n)=\mathbf1_{q\mid A-n}-\frac{\mathbf1_{(n,q)=1}}{\varphi(q)},
  \qquad
  W^\circ(n;b,e)=(\log b)\mu(e)D_{be}(n)
                     \quad(1\le e\le U,\ (e,A)=1).
\]
合回完整的 \(e\) 时
\[
     \sum_{\substack{e\le U\\(e,A)=1}} W^\circ(n;b,e)
       =(\log b)\mathbf1_{b\mid A-n} M_U((A-n)/b)
                       +O_J\big((\log b)L^{-J}/\varphi(b)\big).      \tag{1}
\]
右边真项仅在 \(b\mid A-n\) 时求值。用 \(b>U\) 及 [002 第 2 节](002-reducing-the-left-cofactor-to-one-prime.md) 的完整 Möbius 中心即得。对 \(n,b\) 可以先施加不含 \(e\) 的任意原标签限制。合计误差至多 \(O_J(AL^{-J})\)，只要在 (1) 先多取几个对数幂。随后给 \(e\) 加条件时，从头至尾都保留 \(D_{be}\)。不声称 \(\sum\mu(e)/\varphi(e)\) 在所选的除数子集上仍然很小。

## 2. 一个可以分离的除数选择

固定 \(0\le\alpha<\beta\) 且 \(\beta-\alpha\ge\delta_0>0\)。允许 \(e\) 先取任一子区间。若要在平方自由的 \(e\le U\) 中对有 \(j\mid e\)、\(A^\alpha\le j\le A^\beta\) 的行取和，可以每个 \(e\) 恰取一次，并在 \(e=j r\) 后将权分离为
\[
       \sum_\lambda c_\lambda\, a_\lambda(j)\, b_\lambda(r),
       \qquad |a_\lambda|,|b_\lambda|\le1,\qquad
       \sum_\lambda |c_\lambda|\ll_{\delta_0} L^{O_{\delta_0}(1)} .  \tag{2}
\]
此式指选中有序对 \((j,r)\) 的指标乘 \(\mu(jr)\)，另可要求 \((jr,A)=1\)。也可删去全部限制而取 \(j=e,r=1\)，或取 \(j=1,r=e\)。这里的分离是在有限的正整数范围内进行，模式个数无须只有固定对数幂。

证明采用 [276 的前缀选择](../276-using-composite-divisors-of-the-right-variable.md)。取 \(\gamma=\delta_0/2\)，分解
\[
             e=e_0 p_1\cdots p_k,\qquad
          P^+(e_0)\le A^\gamma<p_1<\cdots<p_k .
\]
约定 1 没有素因子。\(k\le1/(16\gamma)\) 为定常数级。按固定次序检查大的素数的每个子集乘积 \(z\)，取第一组满足
\(z\le A^\beta,\ ze_0\ge A^\alpha\) 的子集。存在合格 \(j\) 则必有这样的 \(z\)。反过来若 \(z\ge A^\alpha\)，取 \(j=z\)；若不够则按递增顺序将 \(e_0\) 的素因子乘入 \(z\)，直到首达 \(A^\alpha\)。因最后一枚至多 \(A^\gamma\)，不会越过上端。故该选择存在当且仅当有真实的所需除数。

固定 \(k\) 及所选的槽位子集，\(j,r\) 各自的大小素因子按唯一分解确定，分别限制平方自由。核对大素数的交错次序用两列相邻值的严格比较。两份小素因子也作严格次序检验，确保 \(j\) 上的小因子是前缀。前缀非空时，\(j\ge A^\alpha,\ j/P^+(j_{\rm small})<A^\alpha\) 即为首达条件。两侧严格次序同时保证 \((j,r)=1\)，从而 \(\mu(e)=\mu(j)\mu(r)\)。先前各组未达标、指定组达标、原 \(e\) 区间等条件都是固定多个单列条件和 \(X(j)\le Y(r)\) 类比较的布尔组合。比如 \(z e_0\) 可拆成分别取自 \(j,r\) 的两个乘积。对于一次比较，将两边所有可能值合并排序并按相同值取相同秩。比较变成两个整数秩之差的区间指示，放在长度为总秩数四倍的循环群上作有限 Fourier 展开。由等比数列，系数绝对和 \(O(L)\)，因为总秩数至多 \(A^{O(1)}\)。严格比较、补集和有限次乘法同样成立，得到 (2)。

## 3. 一般的中心化判据

对 \(a,p_1,\ldots,p_k\) 取独立素数区间。选若干槽组成 \(u=ds\)，其中 \(s\) 单枚，\(d\) 至少一枚，余下槽积为 \(m\)。允许使用原条件、[011 式 (6)](011-smooth-indices-at-arbitrary-levels.md) 以及固定多个这样的子乘积区间。把 \(e\) 按 (2) 拆开，令
\[
  l=bj,\qquad
  \nu=\log_A u,\quad \sigma=\log_A s,\quad
  \pi=\log_A b,\quad \xi=\log_A j,\quad \rho=\log_A r,\quad
  \omega=\pi+\xi+\rho,\quad f_0=\nu-\pi-\xi .
\]
尺度端点有一致 \(o(1)\) 扰动，\(f_0\) 的下界另以明确的对数比分离为准。取 \(\iota=0\) 或 \(1\)，\(\tau=\sigma+\iota\rho\)。若 \(u/l\ge L^B\) 且下列三个量均有固定负上界，则对该格内的 \(W^\circ\) 和可取任意负对数幂节省。
\[
 \begin{split}
 E_{\rm mix}&=\tfrac32(\nu+\rho)-1,\\
 E_{\rm diag}&=2f_0+\nu+\omega+\rho-1-\tau,\\
 E_{\rm sp}&=\nu+\rho+\tfrac32\tau-1+
    \min\{\tfrac7{128}+\tfrac12(1/4-\tau)_+,\,
                   \tfrac7{192}+\tfrac23(1/4-\tau)_+\}.             \tag{3}
 \end{split}
\]
须在整个二进格及实际使用的分离支撑上检查，必要时先把 \(b,j,r\) 各自切成二进区间。仅对有原标签的区间组合分离，故归一化尺度的不等式至多有常数倍的扰动。

证明。因 \(b>U\)，合并 \(l=bj\) 没有重数。对每个模式，在 \(m,l\) 上 Cauchy，合并权 \(\ll L^{O(1)}\tau(m)^{O(1)}\)。由 [009 式 (2)–(3)](009-including-the-mobius-divisor-in-the-inner-sum.md) 和 [011 式 (5)](011-smooth-indices-at-arbitrary-levels.md)，以 \(l\) 为共用模数、\(r\) 为剩余右除数，三式正是其三项费用。009 的 \(P\ll\sqrt A\) 此处可放宽至 \(P\ll A^{9/16}\)。逐项说明，完整周期只需 \(P/N\le L^{-B}\)，混合项只需 \(O(P)<N\) 和 \(E_{\rm mix}<0\)，两者均保持。第二轮仅按 \(F=N/P,H=L^4 P r_{\rm scale}^2/M\) 进入 (5)–(8)，没有单独的 \(P\le\sqrt A\) 使用。归一化下 \(P\gg A^{111/256}\) 仍成立。原素数槽都超过 \(A^{.1336}\)，仍与 \(r\le U\) 互素。

原 \(I_A\)、排序、\(l(v)\) 等用 [011 第 4 节](011-smooth-indices-at-arbitrary-levels.md) 的物理格处理。真项可按移位约数矩估计穿格代价。新增中心对每个固定 \(n\) 在全体 \(b,e\) 的绝对和至多 \(L^{O(1)}\)，故固定端点同理。对 \(U_-=bL^{B_*}\) 的移动端点，给定 \(U_-\) 则相应 \(b\) 的 \(1/b\) 和至多 \(O(A^{-111/256}+L^{-C})\)，亦足够。先定精度、格数及 (2) 的总费用，再确定所需的 \(B\) 和 \(B_*\)。所谓任意负对数幂是在各选择固定后按目标精度使用 (3)，若有依赖 \(B_*\) 的附加端点则一次选到足够目标精度即可。

## 4. 覆盖三素因子中的一整族条件

在 \(\mathscr A_3\) 中选择两枚左素数，较小一枚记为 \(s\)，两枚的积为 \(u\)。允许 \(a\) 参与选择。要求
\[
               .501\le \nu\le .54,\qquad .20\le\sigma\le .267 .
\]
按左槽的固定次序取第一组合格者。分 \(\nu\) 为宽 \(1/10000\) 的格，令 \(n_0=\lfloor 10^4\nu\rfloor/10^4\)。另取 \(b\) 的任意区间，\(\pi\le p_*\le .5\)，令
\[
          \alpha=n_0-.5003,\qquad\beta=n_0-p_*-.0001.
\]
有 \(\beta-\alpha\ge .0002\)，\(\alpha>0\)。下列**并集**在 (1) 的中心化和内可以消去：
\[
 \boxed{\displaystyle e\le A^\beta\quad\text{或}\quad
          \exists j\mid e,\quad A^\alpha\le j\le A^\beta.}           \tag{4}
\]
这里的 \(\log v\) 权、原素数条件和 \(e\le U\) 均保留。每个充分大的偶数上的费用为 \(O_J(AL^{-J})\)，若带 011 的移动端点则按所选精度取 \(B_*\)。

对第一类取 \(j=e,r=1,\ \iota=0\)，故 \(f_0\ge.0001-o(1)\)；(3) 中混合项至多 \(-.19\)，对角项至多 \(3(.54)-1-111/256-.20=-.01359375\)，谱项至多 \(.54+1.5(.267)+7/192-1<-.023\)。第二类只在 \(e>A^\beta\) 时使用，按 (2) 取 \(j\)，仍有 \(f_0\ge.0001-o(1)\)。因 \(\nu-\xi\le .5004,\ \rho\le1/16-\xi\)，取 \(\iota=0\)，三项依次至多
\[
 \begin{split}
 &1.5(.5004+1/16)-1=-.15565,\\
 &3(.5004)-1-111/256+2/16-.20=-.00739375,\\
 &.5004+1/16+1.5(.267)+7/192-1=-17/120000.
 \end{split}
\]
末式利用 \(1.5\sigma+\frac23(1/4-\sigma)_+\) 递增。应用 (3) 即得 (4)。

例如 \(\nu\in[.5333,.5334)\)、\(\sigma\in[.2666,.2667]\) 时，在真素数整个 \(b\) 窗可取 \(\alpha=.0330,\ \beta=.0332\)。对 \(b\le A^{.481}\) 则可取 \(\beta=.0522\)，对 \(b\le A^{.4707}\) 可取 \(\beta=.0625\) 从而覆盖所有 \(e\)。在之前两个范围中，若 \(e\) 超过相应的上端且又没有所需除数，该类仍然保留。特别不能从 (4) 推出已消去全部 \(4/15\) 附近的行。
