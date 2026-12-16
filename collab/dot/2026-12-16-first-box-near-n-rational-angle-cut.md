# 近 N 真本原非主：低分母有理方向薄带

沿[普通四色张量](2026-12-16-first-box-affine-ordinary-tensor-cleanup.md)及[稀疏素数对估计](2026-12-16-first-box-near-n-sparse-character-cuts.md)。仍用真素数 \(u\)、同一近 \(N\) 非主区 \(A^{.2895}\le G\le A^{.29010}\)。记
\[
 D_0=HS^2/G,\quad A_0=S^3/G,\quad U=D_0A_0,\quad V=S/H,\qquad
 B_{\mathrm{rat}}=(D_0/S)A^{-.017},\quad \eta=S/D_0 .
\]
只在真本原 \((d,a)\)、\(d\ne0\) 层支付角带并集：存在 \((b,v)=1,\ 1\le b\le B_{\mathrm{rat}},\ v\in\mathbb Z\) 使 \(|ba-vd|\le\eta |d|\)。不套入宽双中心峰差或原对偶 \(\kappa\) 形式；带外平衡主项未估。

## 1. 原帽与同积平方

对原 \(y=gd,J=ga\)，该条件严格等价于 \(|bJ-vy|\le\eta|y|\)，只依赖固定本原 \((d,a)\)，与连续 \(g/G\) 无关。因此在 \(g\)-Poisson 前接在原几何上时，原实帽 \(gd,ga,r,Z\)、log 层和 \(\ell\) 模分离不变；不对角掩码求导。使用原先已付图差和共线轴后的普通四色张量。不对可能重叠的带作一次有号和的三角展开：只在 Cauchy 后的正位置平方把角并集的指示留作支撑，再以各带占位之和上界。

取 \(|d|\sim D_b\) 的实际 dyadic 壳。若 \(D_b\lesssim D_0 A^{-.0162}\)，用稀疏稿的薄正矩形付款，归一最坏 \(-.0060225\)，不由带号矩形界随意删子项。否则，对固定 \(b,v\)，作行列式一实剪切 \(a\mapsto a-(v/b)d\)，矩形边 \(O(D_b),O(\eta D_b/b)\)。对任一 \(Q\asymp S^2\) 的真正局部射影类，用 [#567(1)](../codex/567-primitive-directions-at-prime-level.md) 的行列式一椭圆，占位 \(O(1+\eta D_b^2/(bQ))\) 个**原整数本原**方向（正负只付常数），无须剪切后格点为整数。每个 \(b\) 有 \(O(1+b A_0/D_b)=O(b A_0/D_b)\) 个 \(v\)，包括负数、穿零、\(v=0\)（本原时 \(b=1\)）。乘固定 \(Q\) 的原双表完整平方和 \(O(V^2)\)，再合 \(O(S^2)\) 个实际有色 \(Q\)。同积位置能量因此至多
\[
      A^\epsilon V^2[\, S^2(A_0/D_b)B_{\mathrm{rat}}^2+\eta B_{\mathrm{rat}} U\,].
\]
右单位和原分母零值仍按稀疏稿。

## 2. 异积及两个地板项

只在按 \((d,a)\) 固定所得的正平方上将非主特征扩大到完整角色。对于 \(Q\ne Q'\)，非零整数 \(Q-Q'\) 仅允许除数级真 \(u\)，而对真实非共线位置每色的有限幅度和为 \(O(A^\epsilon V)\)。异积总成本为 \(A^\epsilon V^4\) 乘实际位置数。固定 \(d,b,v\)，每带含 \(O(1+\eta|d|/b)\) 个整数 \(a\)，显式保留 \(+1\)；合后位置数 \(\ll A_0 B_{\mathrm{rat}}^2+\eta B_{\mathrm{rat}}U\)。

记 \(d_*=\log_A D_0=h+2\sigma-\log_A G,\ b_*=d_*-\sigma-.017\)。比较全 \(U\)：两预算的面积项 \(\eta B_{\mathrm{rat}}=A^{-.017}\)，同积窄线地板的比值 \(S^2 B_{\mathrm{rat}}^2/(D_bD_0)\) 指数至多 \(-.0178\)，异积整点地板 \(B_{\mathrm{rat}}^2/D_0\) 最坏 \(-.170765\)。同一角落也给 \(\eta D_b/B_{\mathrm{rat}}\) 最小指数 .137565。原两对 Cauchy 归一后，面积对角和异积的最高指数从 \(+.0050775,+.0101775\) 变为 \(-.0119225,-.0068225\)；原 \(S^2\) 项 \(-.468475\) 不限制。连同前付小 \(d\) 壳，整角带严格省幂。

## 3. 真平移接口：零行列式非对角回声消失

删角带只依赖实际实方向，仿射前 \(d=m d_1,a=m a_1\) 不改变它。[双平移平方](2026-12-16-first-box-near-n-shifted-character-gram.md)中，固定实际保留点 \((d_1,a_1)\)，取 \((d_2,a_2)=(d_1+p\Delta r,a_1+p\Delta s)\)、\((\Delta r,\Delta s)\ne(0,0)\)，且 \(|\Delta r|\le B_{\mathrm{rat}}\)。若 \(\Delta r\ne0\)，约 \(\Delta s/\Delta r=v/b\)，则 \(1\le b\le B_{\mathrm{rat}}\)，故
\[
 |a_1d_2-a_2d_1|=p|\Delta r\,a_1-\Delta s\,d_1|>p\eta|d_1|.
\]
\(\Delta r=0\) 时 \(|\Delta s|\ge1>\eta\) 同样成立。若另一右素数 \(q\ne p\) 在两点分母都是单位且两模斜率相等，则 \(q\mid(a_1d_2-a_2d_1)/p\ne0\)，因此固定实际两点只允许除数级个这种 \(q\)。这只排除小非零移位的零判别式回声：不含移位对角、宽移位或不同斜率的局部核，也**没有**估联合带权位移和或六异主项。[检查](check_first_box_near_n_rational_angle_cut.py)包含有限角掩码、平移判别式和相关角点。
