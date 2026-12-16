# 586(2) 的相对尖点精确式：普通谱大筛仍不足

固定底稿 \(5cde371d\)，沿用 [586(2)–(4)](../codex/586-fejer-rows-with-composite-moduli.md) 的不同右素数、真实 \(r\mid k\)、Fejér 权和 \(\mathcal D_4=N^2S^4H^2\)。本稿给出有限尖点识别及一条现成谱界的参数核对；不证明 586(4)。

## 1. 几何模数是 \(u\sqrt Q\)，不是 \(u\) 或 \(uQ\)

取 \(Q=\prod_{i=1}^4s_i\)，\(y=k/r\ne0\)，\(m=Ah\)。在 \(\Gamma_0(Q)\) 用标准 \(\sigma_\infty=1\) 和
\[
 \sigma_0=\left(\begin{smallmatrix}0&-1/\sqrt Q\\ \sqrt Q&0\end{smallmatrix}\right).
\]
任一 \(\gamma=\left(\begin{smallmatrix}a&b\\Qc&u\end{smallmatrix}\right)\) 给 \(\gamma\sigma_0\) 的左下角 \(u\sqrt Q\)、左上角 \(b\sqrt Q\)、右下角 \(-c\sqrt Q\)。行列式 \(au-Qbc=1\) 等价于 \(c\equiv-\overline{Qb}\bmod u\)，故 \((Qb,u)=1\)。左右乘平移分别可把 \(b,c\) 改变 \(u\) 的倍数，每个单位 \(b\bmod u\) 正好给一个双陪集（取唯一的 \(c\bmod u\)，再由行列式恢复 \(a\)）。因此相对尖点的经典相位是
\[
 e_u(mb-yc)=e_u(mb+y\overline{Qb}).
\]
用 \(b=\bar x\) 后，
\[
 S_{\infty,0}(m,y;u\sqrt Q)=\operatorname{Kl}(m,y\bar Q;u)
\]
正是 586 的约定，所有 \((u,Q)=1\) 的正整数 \(u\) 都适用。这里所有右素数 \(s_i>u\)，不能把 \(Q\) 的非平凡因子分到整除 \(u\) 的那侧来降低互补层。对比 [Pascadi 的 (3.12)、(5.29)](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of-n21/DC9B30CB4824955671C7B018C473863A) 可改写成其 \(r=Q,s=1\) 形式；调换经典和的两个参数也可达到同一结果。

## 2. 把真实稀疏系数保留在谱输入里

对 \(h,|y|\) 按符号和二分区间分开。\(m=Ah\) 的系数只支在 \(A\) 的倍数，保留其 \(\ell^2\) 范数 \(\lesssim F^{-1/2}\)（Fejér 权最大 \(\lesssim 1/F\)，共有 \(O(F)\) 项），不能把它的长度误写成 \(F\) 后又当成连续的谱指标。记
\[
 B_{Q,y}=\sum_{\substack{s_1\cdots s_4=Q,\ r\asymp S\\k=ry}} r\,v(r/S)\prod_i b_{s_i,a_i},
\]
并把所有有序素数组合合并。同一固定顺序、\(r,y\) 时，根据 \(k\bmod s_i\) 唯一恢复 \(a_i\)（把 Schwartz 尾截在 \(2|a_i|<s_i\)，有固定幂余量）。对每个频率四元组，\(k\ne0\) 且 \(r\mid k\) 只给除数级个 \(r\)。因而
\[
 \|B_{Q,\cdot}\|_\infty\lesssim S^2,\quad
 \|B_{Q,\cdot}\|_1\lesssim S H^4,\quad
 \|B_{Q,\cdot}\|_2\lesssim S^{3/2}H^2.
\]
这一步没有把 \(r\mid k\) 移到谱界外再当作光滑自由权。

在每个二分块，谱的 \(M\le AF\)、\(Y\le S^2H\)，几何尺度 \(C_g\asymp N\sqrt Q\)。三者都远小于 \(Q\asymp S^4\)，而 \(\sqrt{MY}/C_g\lesssim 1\)，只在较大指标的块才是同量，不能统一声称下界。直接使用 [Pascadi 推论 5.9](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of-n21/DC9B30CB4824955671C7B018C473863A) 的一般系数版本，取普通异常谱输入 \(Y_M=Y_N=1\)。其异常参数 \(\lesssim C_g/Q\ll1\)，其余尺度因子为 \(O(C_g)\)。因此每个 \(Q\) 的上界仅为
\[
 \lesssim N S^2 F^{-1/2}\|B_{Q,\cdot}\|_2.
\]
该界已允许稀疏 Fejér 列、真 \(r\mid k\) 系数和双符号；不足不是因为误把 \(m\) 当成全整数列。对 \(O(S^4)\) 个级数逐一取绝对值，归一为 \(S^{7/2}/(N\sqrt F)\)，最坏指数 \(+.7468800\)。即使假设所有 \(r,y\) 的标签重合只到除数级，取 \(\|B_Q\|_2\lesssim S H^2\)，这条界仍为 \(S^3/(N\sqrt F)\)，最坏 \(+.5967875\)。这里只是现成方法的上界量纲，不是原问题的下界。Pascadi 推论 5.11 的常规谱部分也是先逐级数取绝对值，异常谱侧的节省在 \(C_g/Q\ll 1\) 的现有参数不产生新幂节省。

作为单纯逐项 Weil 的校对，先按 \(u\asymp N\) 合计 \((m,y,u)^{1/2}\)（上界 \(\lesssim N\)），再按 \(r\mid k\) 的除数计数，归一所得 \(S H^2/\sqrt N\)，最坏 \(+.46063\)。这比 586(3) 的既有矩界还弱，也不是其他归约链中所报相对于 Weil 的约 \(A^{.015}\) 缺口。要从当前相对尖点公式推进，需要共享右素数组合或不同 \(Q\) 的真正符号平均，不能只靠减小谱异常指数。

有限归一与双陪集检查：运行 check_first_box_586_opposite_cusps.py。

有限部分亦由 FejerOppositeCusp.lean 核验，适用于任意正复合模数。integral_reduce / integral_lift 是双向整数行列式归约，integral_lift_same_label 检查左右两个平移恰给同类，opposite_cusp_naturalLevel 给实际自然数层 (Q) 的有限指数和。仓库连同固定的 Lean/Mathlib 下，从 lean/ 运行：

```sh
lake env lean -DwarningAsError=true ../collab/dot/FejerOppositeCusp.lean
```

6 条 #print axioms 仅依 Lean/Mathlib 标准公理；谱不等式及其书面量纲不在 Lean 文件内。
