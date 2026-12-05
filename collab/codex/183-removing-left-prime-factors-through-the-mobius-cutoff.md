# 逐偶数删去左余因子中一直到 Möbius 截断的素因子

在 [181 式 (6)](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) 的 Dirichlet GRH 假设下，固定每个充分大的偶数 \(A\)。记 \(L=\log(2A),\ \ell=\log L,\ U=\lfloor A^{1/16}\rfloor,\ X=\lfloor A^{1/4}\rfloor,\ V=\lfloor A^{15/128}\rfloor,\ B=\lfloor A^{111/256}\rfloor,\ C=\lfloor\sqrt A\rfloor\)。以下求和均有 \(ap+bc=A,\ U<a\le X,\ p>V,\ B<b\le C,\ b\nmid A\)，其中 \(p,b\) 为真素数，\(c\ge1\)。令 \(T(a)=-\sum_{d\mid a,d\le U}\mu(d)\)，\(\delta_0=1-(1+\log\log2)/\log2\)。

**定理。** 固定指数满足
\[
 7/16<\beta<15/32,\qquad 0<\lambda<15/128,\qquad
                      5\lambda+7\beta<7/2.                          \tag{1}
\]
则对原来的每个 \(A\)，
\[
 \sum_{B<b\le A^\beta}\log b\
 \left|\sum_{\substack{ap+bc=A\ {\rm 如上}\\P^-(a)\le A^\lambda}}
                     T(a)T(c)\log p\right|
 \ll_{\beta,\lambda} A L^{-\delta_0/2}\ell^{O_{\beta,\lambda}(1)}.  \tag{2}
\]
即使只取任意一部分 \(b\)，此界仍成立。在内和中，若要求 \(a\) 有一个 \(L^H<u\le A^\lambda\) 的素因子，右端可取 \(O_{\beta,\lambda,K}(AL^{-K})\)，其中 \(H\) 依 \(K,\beta,\lambda\) 选定。

## 从原权到双因子模数

先估计有上述标记 \(u\) 的行。在还原右侧的完整 \(T(c)\) 后工作。[181 (1)、(2)](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md) 及 [177](177-the-exact-prime-ratios-and-a-double-zero-height-window.md) 保证这种原式与 181 (6) 有相同的零点和，误差 \(o(A)\)。此处先在完整原和上作估计，以免把依赖 \(c\) 的筛选放入短除数系数。

展开 \(-T(c)\)，写 \(e=gs,\ g=(e,A)\)。因 \(e\) 平方自由、\(b>U\) 且 \(b\nmid A\)，原条件等价于
\[
 g\mid n=ap,\quad n/g\equiv A/g\bmod bs,\quad
 s\le U/g,\quad(s,A)=1 .
\]
删去 \(n\le A/L^{T_0}\)，或某个标记素数 \(u\) 有 \(u^2\mid n\) 或 \(u\mid(A,n)\) 的行。再删 \(g>Y=\exp(c_K\ell^2/\log\ell)\) 的行。这些真进程以及随后的单位中心，在上述集合上的总费用为 \(O_K(AL^{-K})\)。具体用 \(O(A/L^H+AL^{1-H})\) 个受标记影响的整数、\(\sum_{g\mid A,g>Y}1/g\) 的 Rankin 界，以及 \(\tau(n)^{O(1)}\tau(|A-n|)^{O(1)}L^{O(1)}\) 的固定阶矩。[178 的公因子界与式 (4)](178-primitive-conductors-at-the-mobius-cutoff-on-the-exact-prime-rows.md) · [180 的舍弃与端点估计](180-the-original-primitive-rows-with-a-short-prime-in-the-left-cofactor.md)

固定 \(g\le Y\)。因 \(p>V>U\)，\(g\mid a\)。对 \(a\) 的各个标记以 \(1/\omega_{(L^H,A^\lambda]}(a)\) 计重，写 \(a=guv\)。在保留的整数上，\(u\nmid gv\) 且
\[
 T(guv)=T_U(gv)-T_{U/u}(gv),\qquad T_z(t)=-\sum_{d\mid t,d\le z}\mu(d).
\]
依 180 的相对宽度 \(L^{-T_1}\) 划分 \(u\) 并冻结 \(U/u\)、\(U<guv\le X\) 及乘积截断。冻结误差的并集只涉及 \(ju\mid n\) 接近 \(U\)，\(a\mid n\) 接近 \(U,X\)，或 \(n\) 接近两个乘积端点。对每个因子端点 \(D'\) 受影响的 \(n\) 至多 \(O(A(L^{-T_1}+1/D'))\)，所有格子共同支付一次除数矩。最后可补回分离后的稀疏整数，\(u\mid A\) 始终排除。

短列现在是在单区间的真素数 \(u\nmid A\)，长列是 \(m=vp\) 上的系数，绝对值 \(\ll L\tau(g)\tau(m)^2\)。在任一二进 \(b,s\) 盒中，\(\xi_s=\mu(s){\bf1}_{(s,A)=1,\ s\le U/g}\)，而 \(\gamma_b\) 可带任意依赖于 \(b\) 的相位和 \((\log b)/L\)。原 \(e=gs\) 上剩下的系数独立于 \(b\)。令 \(R,S,N,M\) 分别为 \(b,s,u,m\) 的尺度，\(x=MN\)。有
\[
 A/(gL^{T_0})\ll x\ll A/g,\qquad
 R\le A^\beta,\quad S\le U/g,\quad N\le A^\lambda .
\]
对 \(s=1\) 可取 \(S=1/2\)。\(g=A^{o(1)}\)，故 \(|A/g|\le x(\log 2x)^{O(T_0+1)}\)（放宽固定常数）。由 \(2\beta+1/16<1\) 与 \(5\lambda/4+7\beta/4+1/8<1\)，[182 (1)](182-dispersion-with-the-two-original-modulus-factors.md) 的两项均有固定幂余量。同时 \(R>2\max(S,N)\) 且 \(RS,N\) 均比 \(M\) 小一个固定幂。这对原左权的各个乘积尺度成立。182 (2) 可按所需精度支付全部格子，再用 \(\sum_{g\mid A}\tau(g)^{O(1)}/g\ll L^{O(1)}\)。

单位中心先在每个 \(b\) 上合计 \(s\)。对 \(g\mid(A,n)\) 得到
\[
 \frac{\mu(g){\bf1}_{b\nmid n}}{b-1} M_\varphi(U/g;An),\qquad
 M_\varphi(t;d)=\sum_{\substack{s\le t\\(s,d)=1}}\frac{\mu(s)}{\varphi(s)} .
\]
这里 \((s,n/g)=1\) 与 \((s,n)=1\) 在 \((s,A)=1\) 上等价，且 \(b>U\)。\(T(c)\) 另有外部负号。因 \(U/g\ge U/Y\)，178 (4) 的任意对数节省适用。这样得到有标记部分的逐 \(b\) 结论。给未标记的 \(P^-(a)\le L^H\) 部分取任一固定 \(0<\kappa_*<\min(\lambda,1/16)\)。这些整数也没有 \((L^H,A^{\kappa_*}]\) 的素因子，181 (1) 在整个 \(b\) 窗口的绝对估计直接覆盖它们。取固定精度即得 (2)。

## 新的左权和一个可以整个删去的窗口

* 在 \(b\le A^{29/64}\) 取 \(\lambda=1/16\)。182 的两项余量分别为 \(1/32,1/256\)，最大 \(be\) 可达 \(A^{33/64}\)。剩下所有 \(P^-(a)>U\)，所以 \(T(a)=-1\)。因 \(a\le X\)，至多有三枚素因子，重数也计入。一般可取 \(\lambda=1/16,\ \beta<51/112\) 满足 (1)。
* 在 \(b\le A^{11/25}\) 可取 \(\lambda=1/12\)。此时剩下的 \(a\) 至多有两枚素因子，且 \(T(a)=-1\)。
* 对每个固定 \(7/16<\beta<15/32\) 都可取 \(\lambda=1/24\)。剩下的 \(a\) 至多有五枚素因子，且任何两个都满足乘积 \(>U\)。因此
  \[
    T(a)=\#\{r\mid a:\ r\le U,\ r\ {\rm prime}\}-1.                \tag{3}
  \]

还可对式 (2) 之外的行取得局部上界。若 \(I=(B_1,B_2]\subseteq(B,A^\beta]\)，令 \(H_I=\log(B_2/B_1)\)，则
\[
 \sum_{b\in I}\log b\
 \left|\sum_{ap+bc=A\ {\rm 如上}} T(a)T(c)\log p\right|
 \ll_{\beta,\lambda} A(1+\ell+H_I)L^{-\delta_0/2}\ell^{O_{\beta,\lambda}(1)} .
                                                                         \tag{4}
\]
证明时先用 (2)。在 \(P^-(a)>A^\lambda\) 的余项中 \(|T(a)|\ll_\lambda1,\ \sum_a1/a\ll_\lambda1\)（将 \(A^\lambda<r\le X\) 的 Euler 乘积展开）。若 \((a,c)>1\)，有 \(r>A^\lambda\) 同时整除 \(A,n\)，总费用 \(A^{1-\lambda+o(1)}\)。删 \(bc<A/L^{T_0}\) 用端点的除数矩。在其余行
\[
            A/(B_2 L^{T_0})\le c<A/B_1 .
\]
因此 \(c\) 只走 \(O(1+\ell+H_I)\) 个二进区间。固定互素 \(a,c\)，两条线性式上的素数上界是 \(A\ell^{O(1)}/(ac)\)。在每个 \(c\) 区间用 181 (5) 的 \(h=1\) 情形，再合计 \(a\) 的倒数和即得 (4)。这里先对剩余的行逐项取绝对值，故不需指定 \(I\) 的位置。[181 的双素数上界和右权均值](181-rough-left-cofactors-in-a-power-range-of-the-true-prime-window.md)

特别令
\[
       B_*=\frac{\sqrt A}{U}\exp(L^{1/25}).                          \tag{5}
\]
177 已按 \(b\) 处理 \(b\le B_0=\max(B,\sqrt A/(UL^E))\)。在 \(I=(B_0,B_*]\) 用 (4)，有 \(H_I\le L^{1/25}+E\ell\) 且 \(1/25<\delta_0/2\)。因而 **全部** \(B<b\le B_*\) 在每个原偶数上合计为 \(o(A)\)，可在各 \(b\) 内和后取绝对值。(4) 同样处理任一 \(H_I\le L^{\delta_0/2-\varepsilon}\) 的窗口，常数对位置一致。[184 的剩余带符号和](184-compensating-the-prime-rows-at-the-original-even-shift.md)
