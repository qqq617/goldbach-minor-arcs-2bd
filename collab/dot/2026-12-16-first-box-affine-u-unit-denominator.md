# 近 \(N\) 普通仿射短锁可要求 \(u\nmid b\)

使用[普通张量化简](2026-12-16-first-box-affine-ordinary-tensor-cleanup.md)
后的近 \(N\) 非主，仍用真素数 \(u\)、\(u\nmid hA\)、\(s=mt\) 的短加性项、
\(m\lesssim A^{.0212}\)。证明**实际仿射频率的 \(u\mid b\) 片**
有 \(O(A^{-.02734+\epsilon}T_0)\) 上界，故在后续邻带或互反中可在这一层
合法要求 \(b\) 为 \(u\) 的单位。其它 \(b\) 本稿不估；
不是先对一般 \(b\) 取 \(\bar b\bmod u\) 再删掉非单位。

## 1. 固定 \(u\) 的两坐标缩放

\(b=0\) 时右表在无穷远/非本原原点取零，只看 \(b=u d\ne0\)。
\(\xi\) 为 \(u\) 单位。令
\[
 \rho=(u b,\xi)=(d,\xi),\qquad
 d=\rho d_0,\quad \xi=\rho\zeta,\quad (d_0,\zeta)=1 .
\]
特别 \((\rho\zeta,u)=1\)。固定 \(m\asymp M\)，
\(B=SGM\)、\({\cal V}=S^6/(G^2V)\)，取
\[
       R\le \rho<2R,\quad R\ll B/N,\qquad
       |d_0|\ll B/(NR),\quad |\zeta|\ll NBV/R .
\]
Schwartz 远尾可以付任意高次负幂，允许几何尺度有 \(A^\epsilon\) 膨胀。
对固定 \(u\)，右图是 \([u^2d_0:-\zeta]\)，
在每枚 \(p\nmid u\rho\) 上将原有限表拉回
\((d_0,\zeta)\mapsto(u^2d_0,-\zeta)\)。
因 \(p>u\)，该变换在模 \(p\) 是单位对角变换，排列有限斜率，保留均值与平方均值；
在无穷远/原点仍按原定义为零。若 \(p\mid\rho\)，未缩放的
原坐标两个都被 \(p\) 整除，确切为局部原点零值。
因此在四个有号色和聚合**后才取绝对值**，每个删去 \(\rho\) 素因子的颜色
满足 \(|X_i^{(\rho)}(u;d_0,\zeta)|\le |X_i(u;d_0,\zeta)|+O(1)\)。
因为 \(\rho\ll B/N\) 只有 \(O(1)\) 个 \(\asymp S\) 的素因子，
此逐点正包络统一于可变的 \(\rho\)。

这时只在本原 \((d_0,\zeta)\) 的实矩形（面积 \({\cal U}_R=B^2V/R^2\)）
对该包络用 [572](../codex/572-projective-moments-from-local-projections.md)
和四颜色 Hölder。取两边长的行列式一形变即得
\[
    \sum_{d_0,\zeta}\prod_i (|X_i(u;d_0,\zeta)|+O(1))
                      \ll ({\cal U}_R+S^4)V^2 .
\]
固定 \(u\) 的局部函数虽可依赖 \(u\)，该矩估计一致。
这不需要在大矩形先放掉 \(u^2\mid u b\) 再假设能收回密度。

## 2. 真短锁保留到 \((s,\rho)\) 计数

按 \(\log D\) 分离共同帽，每个模态的实 Fourier 标量
\({\cal V}/M^2\)。如[条件邻带](2026-12-16-first-box-affine-conditional-halo-overlap.md)：
\(s=mt\ne0,\ |s|\ll MF A^\epsilon\ll N\)，
对给定 \(s\) 的 \(m\) 为 \(|s|\) 的除数级；
右图及 \(\xi_0\equiv A s/h\bmod u\) 只依赖 \(s\)。
对数模态的剩余权有统一 Schwartz 包络
于 \(b/B,\xi/(NBV),hG/N,s/(MF)\)，除数损失记作 \(A^\epsilon\)。
无需此处的 Möbius 或 \(s\) 消去。

先固定 \(u,h,d_0,\zeta\)。真左锁是
\[
                 h\rho\zeta\equiv A s\pmod u .
\]
给定 \(\rho\) 时，\(s\) 只有一个余类且短于 \(u\)，至多一个；
给定 \(s\) 时，\(\rho\) 在一同余类，壳内有 \(O(1+R/N)\) 个。
所以给包络的 \((s,\rho)\) 数独立右模 \(D\)，至多
\[
                     \ll A^\epsilon\min\{R,MF(1+R/N)\}.
\]
先用这条精确真实余类计数，同时保留上一节统一于 \(\rho\) 的正包络，
才可把矩形位置扩大作正范数。尤其没有把原有号绝对值内任一 \(s\) 或 \(p\)
擅自添加进去。\(s\) 整数非零，且有效窗没有其它 \(u\)-倍数；
若完整 Schwartz 和跨过窗，按原尾估处理。

## 3. 归一

付 \(u\) 长 \(N\)、\(h\) 长 \(N/G\) 和外标量
\(GP/(N S^4)\cdot{\cal V}/M^2\)，再除 \(T_0=N^2S^4V^2\)，
代入 \(PF=N\) 及 \({\cal V}B^2V=S^8 M^2\)。每个 \(M,R\) 的相对预算
\[
       \ll A^\epsilon \min\{R/F,\ M(1+R/N)\}
                                    \left[R^{-2}+\frac{S^4}{B^2V}\right].
\]
\(M\) 的壳数对数级，\(s\) 长中的 \(M\) 已包含，不可再多乘一个 \(M\)。
在 \(R\le A^{.0243}\) 用前项，体积项 \(\le 1/F\)，
完成项最坏 \(-.129515\)。
在 \(R>A^{.0243}\) 用后项，体积的两份最坏
\(-.0274,-.29305\)；完成的两份为 \(-.12608,-.116395\)，
最后一项用 \(R\ll B/N\)。
故全框指数 \(\le-.02734\)，外加任意小的 Schwartz/除数小幂。
原 \(u\nmid b\) 的有号四色主块完全未估。

复验：\(\texttt{python -B -X utf8 collab/dot/check_first_box_affine_u_unit_denominator.py}\)
核模单位拉回、双向余类计数、归一角点。
