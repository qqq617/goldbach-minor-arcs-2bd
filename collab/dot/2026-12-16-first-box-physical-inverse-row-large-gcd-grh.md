# 真倒数行：光滑左权与双短字符推进大公因子至 .291

沿 [外素数旋转的大公因子式](2026-12-16-first-box-physical-inverse-row-large-gcd-rotation.md)。
在同一真行充分条件中，若用原非负放大处的共同**光滑**
左包含权，则完整四异正支
\(p'\mid X,\ (K,uQ)=1,\ X/K\notin\mathbb Z\)
的 \(g=(|K|,|X|)\gtrsim A^{.291}\) 可付。
用的仍是原项目同一 Dirichlet GRH。
大 \(K\)、小 \(g\) 的实际四异真行，以及 D8，均仍未闭合。

## 1. 光滑左包含权和原先切除兼容

在原非负行平方处，选一个固定非负
\(C_c^\infty\) 函数 \(\nu\)，使 \(\nu(\ell/P)\ge1\) 于
原全部短行，且支撑 \(O(P)<u/2\)，权只依赖
\(\ell/P\)，不依赖 \(u,r\)、右素数或任何频率。
仍排除 \(\ell=0\)，令
\(P_\nu=\sum_{\ell\ne0}\nu(\ell/P)\asymp P\)。
将正的完整行平方用它覆盖后，
才按 [同权左中心](2026-12-16-first-box-physical-inverse-row-centering.md)
减 \(P_\nu/(u-1)\) 的完整单位行平均。
原重叠、真实零条和 \(b\le A^{.022}\) 的整数/小分母支付，
只要求此权有界、短、对相位参数独立：原小分母的
\((u,\ell,\gamma)\) 除数计数仅以 \(\nu(\ell/P)=O(1)\)
处理；其均值校正只换成同一个 \(P_\nu/(u-1)\)，
两进程零模仍相消。用同一个 \(K\) 帽时也同样。
在 [合左行的小 \(K\)](2026-12-16-first-box-physical-inverse-row-tiny-k-aggregated.md)
里只把模 \(u\) 的对角均方换成
\[
     \sum_{\ell\ne0}\nu(\ell/P)^2-\frac{P_\nu^2}{u-1}
                               \ll P ;
\]
它来自完整非零 \(Q\) 正交，周期均值仍为零，且同一
\(Q\) 系数（所有 \(r,B\) 原频率见证）独立于 \(u\)；
CRT 跨 \(u\) 正交及固定 \(K\) 的系数二次未改。
所以 \(K\le A^{.298}\) 仍保持，未使用历史无权
完整逆元区间的 Weil 估计。

\(g\sim G\ge A^{.326}\) 已由外素数旋转注控制；
只须 \(A^{.291}\lesssim G\lesssim A^{.326}\)。
照前注确切化到本原 \(K_0,X_1\)，先固定
\(Z_v(K_0,X_1)\) 再展开人工 \(\delta\mid g\)；
其中整个真外素数负均值已先消去。
因 \(G\gg u\) 为固定幂（最小差 \(.291-.29005>0\)），
\(\delta=1\) 用模 \(u\) 真中心的光滑 \(g\)-Poisson
任意小；\(\delta\) 含至少两素数根本为空。
余单素数 \(\delta=v\) 迫 \(G\gtrsim S\)。
完整 \(j\) 的同一个 \(c_b(B)\) 恒等式允许把该 \(v\)
置入内三角色；在此换位前不在原、人工 \(j\) 上截窗，
\(X_1\) 的两个表示也不宣称逐点同一。
\(g=v s\)，记 \(Z_0=G/S,\ M=vM_1,\ Q=vQ_1\)。
重新选择后所有原 signed \(B\) 和帽仍逐原频率一致。

## 2. 联合分离、不完成错误的整数轴

真左相位在 \(s\) 上是单位中心
\(\mathbf1_{u\nmid s}(e_u(-a s)+1/(u-1))\)，
\(a=A K_0\overline{\ell Q_1}\),
\(Q_1=pq p'\)，其中 \(p,q\) 是剩余两内角色。
\(u\) 真素数且 \(u\nmid A K_0Q_1\)。
\(s\)-Poisson 的 \(\gamma\ne0\)（\(u\nmid\gamma\)）
保留联合权
\[
 \mathbf1_{u\nmid\gamma}\left(
   \mathbf1_{\ell \gamma p q p'\equiv A K_0\ (u)}-
                                      \frac1{u-1}\right).
\]
这里包括排除 \(\gamma\ne0\) 但 \(\gamma\equiv0\pmod u\) 的整数；
不要把基线拆开后单独取绝对。
\(s\) 尺度 \(Z_0\)，\(\gamma\) 尺度
\(\Gamma_u=u/Z_0\asymp N S/G\)，在本区
\(\Gamma_u\) 是固定正幂大于 1：\(Z_0=G/S\gtrsim1,\ Z_0\ll A^{.027}\)，
且 \(u\sim N\)，所以 \(\Gamma_u\gg A^{.262}\)（常数可调）。

如上一注，以 \(\tau=p't'/S\)、
\(s/Z_0\) 和 \(G(X_1+K_0 V\tau)/S^3\) 归一。
在 \(\log(v/S),\log(M_1/S^2),\log(p'/S)\)
上同时作共同光滑紧延拓/Fourier 反演，先分离
所有右比例、剔 \(S^{-1}\) 外尺度，并保留原
\(Z_p,Z_q,Z_v\) 及相位、外 \(G_{p'}\)。
\(\log(M_1/S^2)=\log(p/S)+\log(q/S)\)，所以
两个因素在同一实模式下严格分离，而非按素数绝对。
完成 \(s\) 以前的各阶导数（含模式导数、尺度及剪切）
统一给
\((1+|G(X_1+K_0V\tau)|/S^3)^{-B}\)
包络；完成后仍在归一 \(\gamma/\Gamma_u\) 有任意阶
Schwartz 半范数，实模式参数有任意积分衰减。
这些事实与 [外素数旋转](2026-12-16-first-box-physical-inverse-row-large-gcd-rotation.md)
的同一 arch 定义兼容：因 \(g=v s\)，
\(r g /M=r s/M_1\)，而壳只平滑依赖 \((v/S)(s/Z_0)\)。
允许共同平滑 \(K\) 大窗，其尺度比在活跃支持上有界。
此后可固定 \(u,K_0,X_1,p',\tau\) 和实模式，
留下统一的 \(\gamma\)-Schwartz 帽
\(f(\gamma/\Gamma_u)\)，与两枚内素数 \(p,q\) 及
\(v\) 无关；\(v\) 的原色可在全左求和后保留。

## 3. 双短字符和带中心的 Cauchy

对 \(\ell,\gamma,p,q\) 的联合模 \(u\) 权用完整
乘法正交，扣去的恰是主特征。非主 \(\chi\bmod u\)
中，\(\ell\)-帽与 \(\gamma\)-帽分别有
\[
 \left|\sum_{\ell\ne0}\nu(\ell/P)\chi(\ell)\right|
          \lesssim P^{1/2},\qquad
 \left|\sum_{\gamma\ne0}
           f(\gamma/\Gamma_u)\chi(\gamma)\right|
          \lesssim\Gamma_u^{1/2}.
\]
\(\chi\) 在非单位照常赋零。由同一个 Dirichlet GRH
的 Lindelöf 推论，把正负各自 Mellin 移到
\(\Re s=1/2+\varepsilon\)；帽在零附近无奇点；正、负半轴分别变换，\(f\) 的
所有固定 Schwartz 半范数沿共同对数模快速递减，
所以 Mellin 在移动线上有统一快速虚方向尾。
\(f(\gamma/\Gamma_u)\) 的尾也先用这一 Schwartz
包络，而不塞锐掩码；非单位由 \(\chi=0\) 自行去除。
尺度都是固定幂且
\(P,\Gamma_u>1\)，可吸任意小导子损。
这是**普通整数**的两条平滑和，不要求用 GRH
对任意右素数权做和。（Lindelöf 输入与原
[同整数提升](2026-12-16-first-box-physical-schatten-same-lift.md) §2 相同。）

每个 \(\chi\) 的右 \(p,q\) 模式分别是
\(\sum_p b_p Z_p^\tau(K_0,X_1)\chi(p)\)
和相应的 \(q\) 色，\(b_p\) 有界（共轭照原）。
完整特征 Parseval 后，每色的平方均值
\[
 \frac1{u-1}\sum_{\chi\bmod u}
              \left|\sum_p b_p Z_p\chi(p)\right|^2
        \lesssim (1+S/N)\sum_p |Z_p|^2
        \lesssim S^2 H/N .
\]
真 \(p\asymp S>u\) 残类至多 \(O(1+S/N)\) 个；
非整斜率的完整 Poisson/除数上界
\(\sum_p|Z_p|\lesssim S,\ \max_p|Z_p|\ll H\)。
这是先保留原两色系数、再在特征轴作正二次，
不是对右素数随意用 GRH。结合主特征已消失、
双短帽与该两色 Cauchy，
固定 \(u\) 的 \((\ell,\gamma,p,q)\) 和至多
\(\sqrt{P\Gamma_u}\,S^2 H/N\) 乘可积模式及剪切包络。
\(s\)-Poisson 前因 \(Z_0\)，合真 \(u\)，得到
\[
                    S^2H\sqrt{PN Z_0}.
\]
保留外 \(p'\mid X_1\)，因 \(X_1\ne0\)
只需除数界且 \(\tau\) 外帽统一可积（帽仍为原两尺度）。
簇 \(G\) 的原本原剪切盒面积
\(\mathcal A_G=HS^5/G^2\gg S^2\)。
余下签名 \(v\) 色以 [572 (1)](../codex/572-projective-moments-from-local-projections.md)
 \(m=1\) 及正面积 Cauchy，费用
\(\lesssim \mathcal A_G\sqrt{SH}\)。
结合实 \(r\) 外因 \(S^{-1}\)，相对 \(N^2 S^5\)
为
\[
        \lesssim \frac{H^{5/2} S}{F\sqrt{PN}\,G^{3/2}} .
\]
有单素数支时 \(G\gtrsim S\)，最坏指数至多
\(z+\tfrac32\sigma+3q-\tfrac52\le-.0721725\)。
因此在实际全大公因子 \(g\gtrsim A^{.291}\) 得严格负幂，
其中 \(G<S\) 的新区只剩已消的小 \(\delta=1\) 支。
原余切小 \(b\) 在同一 g-壳用 \(\phi(t)\omega(Lt/(bG))\)
仍付。与 \(|K|\le A^{.298}\) 不再必不交：
这里若需取并，先支付全同权大公因子壳，再从
真实 \(K\) 窄窗扣其交子集；不能自动借“两整块”
的上界扣一个有号交集。对此交集也可在上面的
\(s\) 帽加共同 \(\chi(v s K_0/K_{\rm cut})\)；
支撑非空时 \(G|K_0|/K_{\rm cut}=O(1)\)，
其导数和 Fourier 分离一致，上述证明原样适用。
小 \(g\)、大 \(K\) 的核心仍开放。

`check_first_box_inverse_row_gcd_GRH.py` 核双字符
中心正交、实际归一及严格指数；GRH 推论与
解析上界仍为书面证明。

