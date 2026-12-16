# 短 ℓ 第四矩：保持整条加法等差列后可同时放宽 u、r

这是 [548 的短 ℓ 目标](2026-12-16-first-box-short-ell-fourth-moment-target.md)
及 [整数 r 除数切换](2026-12-16-first-box-integer-r-divisor-switch.md) 的独立旁路。
给出一条无真素数左模数、无 \((u,r)=1\) 要求的精确有号目标；**未估计其主体**。
记 \(u\asymp N,r\asymp S,|\ell|\asymp P=N/F\)，右素数 \(s\asymp S\)，
短频 \(a\) 的尺度为 \(H\)，参考量 \(E_4=N^2S^4H^2\)。正的光滑帽
\(\rho(u/N),\omega(r/S),w(\ell/P)\) 覆盖原来的实区间；可截短频尾使
\(0<|a|\ll H A^\epsilon<\min(r,s)\)，且右素数尺度仍有 \(u<s\)。
在本稿中和式可取正负有界多个 \(\ell\) 区间。不动原命题。

## 1. 先整列补全正四次矩，再放宽整数

给定 \((u,A)=1,(u,\ell)=1\)，令 \(x=-A\bar\ell\bmod u\)。对任意正整数
\(u,r\)，包括 \((u,r)>1\)，下式中的 \(h\) 正好枚举模 \(ur\) 的整个加法纤维：
\[
                   X=x+u h,\qquad h\bmod r .
\]
这不需要 CRT：两代表相等当且仅当 \(ur\mid u(h-h')\)，即 \(r\mid h-h'\)。
在原真素数样本上，合法的非零 \(r\)-坐标都在这一纤维中。
因此可先给 **非负** \(|T(ur,X)|^4\) 添整列，再把 \(u,r\) 放宽到所有
光滑加权的正整数，只保留上面的 \((u,A)=(u,\ell)=1\)；不能在有号分支内擅自添项。
这里 \(T=\sum_s Z_s\)，\(Z_s=\sum_{a\ne0}\psi_s(a/H)e_{ur}(a\bar sX)\)，
在 \((s,ur)>1\) 时令 \(Z_s=0\)。

正性也允许先把 \(s\mid A\) 的至多 \(O(1)\) 张表单付，不必以整列逐点四次幂差估计。
固定 \(u,r,\ell,s\) 后，整列上 \(\sum_h|Z_s|^4\ll r H^3\)：
四个短频的有号和必须被 \(r\) 整除，因 \(H\ll r\) 只剩整数零。
合计费用 \(\ll NP S^2 H^3\)，归一为 \(H/(F S^2)\)。
删掉这些表以后所有保留的右素数都不整除 \(A\)。

令 \(B=\sum_s|Z_s|^2\)，\(\mathcal E_{\rm dist}\) 为前两号正、后两号负的四枚右素数全异四次展开。
由 [521 §3](../codex/521-the-fourth-moment-on-primitive-directions.md)，
\(|T|^4\le 2\Re\mathcal E_{\rm dist}+O(B^2)\)，且
\(|\mathcal E_{\rm dist}|\ll |T|^4+B^2\)。后式逐种相等标签容斥即可，
消去至少两个标签后的上界为 \(B|T|^2,B^{3/2}|T|\) 或 \(B^2\)。
固定 \(u,\ell\)，对 \(B^2\) 作整列正交：异 \(s,t\) 的短差需满足
\(r\mid mt+ns\)。整数零只在 \(m=n=0\)；其余每组 \((s,t,m,n)\)
只给除数级个 \(r\)，短频对重数至多 \(O(H^2)\)。同 \(s\) 沿用 \(rH^3\)。
故全体费用与整数 r 稿相同，\(\ll NP(S^4H^2+S^3H^4+S^3H^3)\)，
归一指数最大 \(-.02245\)。这个论证只在 \(h\) 上正交，不用 \((u,r)=1\)。

## 2. 去掉零模式不需要素数 Ramanujan 公式

对四异表写 \(D=\prod_{i=1}^4s_i\)，\(n=D\sum_i\varepsilon_i a_i/s_i\)，
权为 \(b_{\mathbf s,\mathbf a}\)。每个 \(s_i\) 上仅对应频项非零，故 \((n,D)=1\)，尤其 \(n\ne0\)。
在合法表上记 \(d_0=\bar D\bmod ur\)。精确等式为
\[
 \sum_{h\bmod r} e_{ur}\big(n d_0(x+uh)\big)
  =r\,1_{r\mid n}\,e_u\big((n/r)\bar D x\big).                 \tag{1}
\]
左侧的 \(h\) 相位是 \(e_r(nd_0h)\)，且 \((d_0,r)=1\)；若 \(r\mid n\)，
则把整数 \(n=r k\) 代回，\(e_{ur}(r k d_0 x)=e_u(k d_0 x)\)。
由 \(D d_0\equiv1\bmod ur\) 减模 \(u\)，同一个 \(d_0\) 的像就是 \(D\) 在模 \(u\) 的逆。
没有约掉两个模数的公因子。反过来在除数式里 \(r\mid n\) 保证 \((r,D)=1\)，
而 \(u<s_i\) 保证 \((u,D)=1\)。因此无需再留不相容右表。

记 \(c_u(t)=\sum_{v\bmod u}^{*}e_u(tv)\)，\(\operatorname{Kl}_u(j,\gamma)=\sum_{v\bmod u}^{*}e_u(jv+\gamma\bar v)\)。
在 \(\ell\) 上作分模 \(u\) 的整数 Poisson，\(\gamma=-A k\bar D\) 时有
\[
 \sum_{\ell:(\ell,u)=1}w(\ell/P)e_u(\gamma\bar\ell)
       =\frac P u\sum_{j\in\mathbb Z}\widehat w(jP/u)\operatorname{Kl}_u(j,\gamma).  \tag{2}
\]
其中 \(j=0\) 给 \(c_u(\gamma)=c_u(k\bar D)\)，因为 \(A\) 是模 \(u\) 的单位。
结合 (1)，该项恰等于在每个 \(u,r\) 的整个单位 \(x\) 上求和后的同一个四异四次形式，
乘 \(P\widehat w(0)/u\)。这在 \(k\) 与 \(u\) 不互素时仍是准确的 Ramanujan 和，
不换成 \(-1\)，不删 \(u\mid k\) 子类。

其绝对值由下式支付：
\[
 \begin{aligned}
 &\sum_{u,r}\sum_{x\bmod u}^{*}\sum_{h\bmod r}
       \big(|T(ur,x+uh)|^4+B(ur,x+uh)^2\big)\\
 &\hspace{3em}\lesssim(1+S/N)E_4.                              \tag{3}
 \end{aligned}
\]
确实，各 \((x,h)\) 双射到 \(X\bmod ur\) 且 \((X,u)=1\) 的类；这排除 \(X=0\)，
但不要求 \((X,ur)=1\)。\((u,r)\mapsto ur\) 只有除数级重数，故 [585(1)](../codex/585-mixed-moments-off-the-zero-class.md)
适用。对 \(B^2\) 用独立符号 \(\epsilon_s\) 与 \(B^2\le\mathbb E|\sum_s\epsilon_sZ_s|^4\)，
每个符号表之帽仍满足 585。乘 \(P/u\) 后归一费用 \(F^{-1}(1+S/N)\lesssim A^{-.0174}\)。

**可选的另一种中心**是精确单位均值。写 \(L(u)=\sum_{(\ell,u)=1}w(\ell/P)\)。
把原 \(\ell\) 和减去 \(L(u)c_u(\gamma)/\varphi(u)\) 时，精确剩下
\[
 \frac P u\sum_{j\ne0}\widehat w(jP/u)
    \left[\operatorname{Kl}_u(j,\gamma)-\frac{c_u(j)c_u(\gamma)}{\varphi(u)}\right]. \tag{4}
\]
因 (2) 取 \(\gamma=0\) 可恢复 \(L(u)\)，且 \(\operatorname{Kl}_u(0,\gamma)=c_u(\gamma)\)，
\(j=0\) 精确抵消。此选择所减的物理单位均值也由 (3) 支付，
因 \(L(u)/\varphi(u)\lesssim A^\epsilon P/N\)。两条路径择一；下面用 (2)，不重复扣均值。

## 3. 纯非零模式与真正谱层

令 \(C_D(k)=\sum_{\mathbf s:\prod_i s_i=D,\,r,\mathbf a:\,n=rk}r\,\omega(r/S)b_{\mathbf s,\mathbf a}\)。
它与 \(u,j\) 无关，\(0<|k|\ll H S^2 A^\epsilon\)，\((k,D)=1\)，
且已删 \((D,A)>1\) 的右表。对任意 \(\epsilon>0\)，将非零 \(j\) 截在 \(O(F A^\epsilon)\)
只付任意负幂误差：用 \(|\operatorname{Kl}_u|\le u\)，并取足够高 Schwartz 阶，所有其余标签数至多为固定幂。
因此足够证明以下**有号**上界，非逐项或逐层绝对值：
\[
\boxed{\quad
 \sum_D\sum_{k\ne0}C_D(k)
   \sum_{\substack{u\asymp N\\(u,A)=1}}\rho(u/N)\frac P u
    \sum_{0<|j|\ll F A^\epsilon}\widehat w(jP/u)\operatorname{Kl}_u(j,-A k\bar D)
       \ \,\ll\, A^{-.006}E_4 . \quad}                            \tag{5}
\]
可只取其实部。最终幂预算与短 ℓ 真素数稿相同：\(.006>\max(2h-\sigma)=.005285\)，
且以上误差均有严格余量。

四枚右素数与 \(A k\) 互素，故 CRT 给
\[
                      \operatorname{Kl}_u(j,-A k\bar D)
                      =\operatorname{Kl}_{uD}(jD,-A k).            \tag{6}
\]
模 \(u\) 的两个输入分别乘 \(\bar D\) 后是 \(j,-A k\bar D\)；每个 \(s_i\mid D\)
处第一输入为零，第二输入为单位，故局部因子都是 \(-1\)，四个相乘为 \(+1\)。
最后用 \(1_{(u,A)=1}=\sum_{d\mid A,\,d\mid u}\mu(d)\) **等式**拆分 (5)。
固定 \(D,d\)，几何模数 \(c=uD\) 跑过 \(dD\) 的倍数、帽依旧光滑（\((d,D)=1\)）。
双线的典型 Bessel 参数 \(\sqrt{|jD A k|}/(uD)\asymp1\) 当 \(|j|\asymp F,|k|\asymp HS^2\)，
因为 \(f+1+h-2\sigma=2z\)；低块只会更小。这个同尖点写法与
[586 的相对尖点](2026-12-16-first-box-586-opposite-cusps.md) 对应。
它去掉真实 \(u,r\) 的素数及互素掩码，但**不解决跨右组合的有号平均**。
即使仅 \(d=1\)，逐层常规谱大筛配本征系数平方和仍失约 \(+.596\) 个幂，而非闭合 (5)。

有限检验见 [配套检查](check_first_box_integer_ur_progression.py)：非互素的整列双射和指数归约、复合模单位中心、四局部 CRT 乘子、角点与曲线尺度。脚本不检验 585 或谱估计。

## 附：直接 Möbius 路线的大 \((A,u)\) 及不能单付的整除轴

将 (5) 的互素指示按 \(d\mid A,d\mid u\) 拆分后，先在整个 \(d\) 和中
**精确划去** \(u\mid A\)：固定该 \(u>1\)，\(\sum_{d\mid u}\mu(d)=0\)，
所有其他权相同。不可把这条轴作为单个谱层的绝对小误差。例取
\(u=pq\mid A\)，其中 \(p,q\) 是不同素数，\(p\asymp P\) 但大于整个 \(\ell\) 帽的绝对支撑上界，\(q\asymp F\)。
此时 \(\gamma=0\)，非零 \(j\) 的 \(\ell\)-因子恰为
\[
 L(u)-\frac P u\widehat w(0)\varphi(u)
     = (P/p)(1-1/q)\widehat w(0)+O_K(A^{-K})\asymp1.
\]
因为 \(p\) 不删任何 \(\ell\)，而排除 \(q\) 的倍数用 \(P/q\gg A^\eta\) 的光滑 Poisson。
尺度可取随 \(A\) 变化的固定倍率：先在所需幂次的固定倍区间取 \(p,q\)，再把大参数取为最近的
\(2pq\) 倍数，幂尺度只变 \(1+o(1)\)。在 584/586 允许的共同光滑帽中，取一张固定非负、非零
的短频帽给所有右素数。则 \(\sum_{D,k}C_D(k)\asymp S^5H^4/\log^4 S\)：整列在
\(x=0\) 降为模 \(r\) 的完整表，其零类的四异项有这个量级；非零类合计
\(O(S^6 A^\epsilon)\)，由 585 的逐点界及 \(|\mathcal E_{\rm dist}|\ll |T|^4+B^2\)，且
\(H^4\gg S A^\eta\)。因此 \(d=1\) 的这**一个未抵消位置**可有归一量级
\(S H^2/N^2=A^{3\sigma+2q-2+o(1)}\)，指数为正；这不声称全层有号和的下界，
也不声称每张原实 Fourier 模式的帽都非负。使用 586 的单位 \(x\) 三角权（或
直接周期化 \(w\big((-A\bar x+u\mathbb Z)/P\big)\)）是已知的另一种放宽，原本没有此非单位轴。

在去掉 \(u\mid A\) 后，直接路线的所有 \(g=(u,A)\ge A^{.017}\) 可在各个
\(d\mid A,d\mid u\) 组内支付。还原 (2) 整个 \(\ell\) 和，减去其 \(j=0\) 项，分别取绝对值。
令 \(u=g v,v\ge2,A=g A_0\)。实际 \(x\) 和 \(X\) 都可除以 \(g\)：
\(X/g=x'+v h\)、\(x'=-A_0/\ell\bmod v\) 为单位；相位精确降为模 \(vr\)，且右表不变
（所有 \(s>u\)）。固定 \(v,x'\)，相容 \(\ell\) 至多 \(O(1+P/v)=O(1+g/F)\) 个。
\(j=0\) 项同样降为 \(x'\) 的单位全表：\(\mathbb Z_u^\times\to\mathbb Z_v^\times\) 满射，
每个像有 \(\varphi(u)/\varphi(v)\le g\) 个原像；乘 \(P/u\) 后其权只为 \(O(g/F)\)。
因为 \(v>1\)，\(X/g\) 在模 \(vr\) 的零类决不出现，故用 (3) 的 585 论证，现尺度为 \(NS/g\)。
归一至多
\[
 (1+g/F)\left(g^{-2}+\frac{S}{Ng}\right)
    =g^{-2}+\frac{S}{Ng}+\frac1{F g}+\frac{S}{NF}
    \lesssim A^{-.006765} .
\]
可在整个上界放去其他 \(d\) 条件；合计 \(g,d\mid A\) 只付除数级。
故经过这个合法划分，\(d\ge A^{.017}\) 全部可去，且每个保留组也可扣 \((u,A)\ge A^{.017}\)。
仍须有号估计小 \(d\) 与小公因子的联合和，并须记住精确删了 \(u\mid A\)；不能用未删轴的
逐层谱上界替代，或声称哪一个 \(d=1\) 全层已经解决。
