# 第一盒角窗对偶：整条公因子和的较大光滑方向裁剪

接 [完整左等差列](2026-12-16-first-box-integer-ur-progression.md) 的原正性比较，并复用 [活跃槽分解](2026-12-16-first-box-integer-r-three-active.md)、[对称双 Poisson](2026-12-16-first-box-symmetric-separated-dual.md)。
这里另选角窗，支付 **较大的光滑约分方向盒** \(|a|,d\lesssim S^3/N\)。不是对旧 \(\kappa_*/K'\) 式逐项扩大已付范围，也不是第一盒或高方向有号四槽的结论。

置 \(K=HS^2,\ V=S/H,\ C=NS,\ E_4=N^2S^4H^2,\ T_0=N^2S^4V^2\)。始终在原非负四次和上先选定整数 \(u,r\) 外放及正的 \(\rho(u/N),\omega(r/S),\nu(\ell/P)\)；保留 \((A,u)=(\ell,u)=1\)、四个互异右素数 \(p_i>u,\ p_i\nmid A\)。定四色以保证互异。令 \(D=\prod_i p_i,\ n=D\sum_i\varepsilon_i a_i/p_i\)，\(r\mid n\) 时 \(k=n/r\)。原有号整列的权为 \(r\omega(r/S)e_u(-Ak\overline{\ell D})\)。

## 1. 先在有号原短整数上换帽

取足够大的**固定偶整数** \(M\)，置
\[
 \kappa_{\rm c}(t)=\left(\frac{\sin\pi t}{\pi t}\right)^M,\qquad \kappa_{\rm c}(0)=1 .
\]
其 Fourier 变换是 \(\mathbf1_{[-1/2,1/2]}\) 的 \(M\) 次卷积，支在 \([-M/2,M/2]\)，正且有有限阶 \(C^{M-2}\) 正则性。不能把它当新的外层正比较。只在有号原式里以完整 \(rk\equiv n\bmod D\) 和权 \(\kappa_{\rm c}(rk/D)\) 替换真 \(rk=n\)：
* 真点 \(rk/D=n/D=O(V^{-1})\)。偶 Taylor 到任意固定阶。每个 \(t^{2j}\) 的原四次项精确乘 \(V^{-2j}(\sum_i\varepsilon_i(a_i/H)(S/p_i))^{2j}\)，按多项式展开，仍为四张定权短频表。在原 \(\ell\) 短纤维撤回 \(h\bmod r\) 的整列正交，然后仅在正 Hölder 四次范数中放至单位 \(u\) 坐标全体；每个 \(X\) 的真短 \(\ell\) 权为 \(O(1)\)。故 #585 给有限 Taylor 项合计 \(O((1+S/N)V^{-2} E_4)\)，余项选固定阶后用多项式标签总数给任意指定的小幂。若在原短频帽用 Schwartz 尾，先统一截在 \(H A^\epsilon\)，再留足指数余量。
* 别名 \(rk=n+jD,\ j\ne0\) 给 \(|\kappa_{\rm c}(j+n/D)|\ll_M V^{-M}(1+|j|)^{-M}\)。直接绝对求和且 \(M\) 取得足够大，给任意指定的小幂。有限阶、别名及下面远尾的精度都预先固定；不声称单个 \(M\) 具有任意阶 Schwartz 衰减。

局部中心仍写 \(\Psi_p=m_p\mathbf1_{z\ne0}+f_p\)。固定活跃积 \(U\)，未活跃 Möbius 项 \(a_*\mid D/U\)，置 \(B=D/(Ua_*)\)。[原公式 (1)](2026-12-16-first-box-integer-r-three-active.md) 的尺度精确换成 \(D/r\)：
\[
 \frac{D}{ra_*}\sum_{\ell B y\equiv-A\ (u)}
 \widehat\kappa_{\rm c}(-B y/(ur))
 \prod_{p\mid U}\widehat f_p(yB\overline{ur}\bmod p).
\]
证明是 \(k=a_*m\)，局部加法频率 \(z\equiv r\nu_p\bar B\bmod p\)，左频率 \(\alpha\equiv-Aa_*\overline{\ell D}\bmod u\)，整数 Poisson 取 \(y\equiv uz+U\alpha\bmod uU\)；只在各右素数上取 \(\overline{ur}\)。四活跃 \(a_*=1,\ U=D\)，没有 \((u,r)=1\) 假设。原 \(r\) 权乘 \(D/r\) 变 \(D\)。

对 \(j=0,1,2\) 个活跃及 \(i=\omega(a_*)\)，窗口 \(Y\asymp NS^{i+j-3}\)。两条既有非零除数锁不变：\(u\mid \ell B y+A\)（例外零仅当 \(B=1,\ i+j=4\)，此时 \(PY\gg N\)，直接付该轴），活跃 \(p\mid urv_p-yB\ne0\)。若 \(Y\) 短于 1，没有伪零频；\(k=0\) 在非活跃 Möbius 掩码内精确抵消。原 \(S^2\) 的 \(r\) 位置含权、\(D/(ra_*)\) 与 \(Y\) 抵消，仍得 \(NP S^2 H^4 V^j\)，相对 \(F^{-1}V^{j-2}\)。

三活跃统一 \(Z=By,\ \ell Z\equiv-A(u)\)。未活跃素数或者由 \(a_*=p_0\) 的 \(1/p_0\) 付权，或者 \(B=p_0\mid Z\) 只付除数级；\(D/S^4\) 为逐素数的有界乘积。角窗 \(|Z|\ll_M ur\)，每物理剩余类仅 \(O_M(1)\) 个代表。正常化单色 \(U_i\) 二次/四次和由 #585 分别不超过 \(C^2V\) 与 \((1+S/N)C^2V^2\)：互反的实因子在有界 \(Z/(ur)\) 上统一分离，窗外无贡献。用 \(2,4,4\) Hölder 后乘 \(S^4(H/S)^4\)，相对仍为 \(\sqrt{(1+S/N)/V}\)。乘性基线在非零 \(Z\) 只为逐位置 \(O(A^\epsilon)\)，含至少一基线同理。原低 \(H_0\) 帽在原 R 的三角不等式单付，不在已展开的四次项里删。放宽峰图内 \(p_i\mid r\) 的新增真项须 \(p_i\mid Z\)，与 \(\ell Z\equiv-A(u)\) 配对，每 \(u,r,\ell,p_i\mid r\) 只有 \(O_M(1)\) 个 \(Z\)，各 \(Z-urv\ne0\)。其相对 \(S/(F H^2)\)。

## 2. 精确角窗双 Poisson 与带符号的整条公因子

四活跃去基线后，归一各色右峰 \(B_p(v)\) 如对称稿，\(\sum_v B_p(v)=0\)（高通短帽在零为零）。先保留完整 \(v\) 和，在每个锁 \(\mathbf1_{p\mid Z-urv}\) 减 \(1/p\)，整和不改变。令
\[
 W(r,Z)=\omega(r/S)\widehat\kappa_{\rm c}(-Z/(ur)).
\]
对称双 Poisson 的系数 \(1/(uD)\) 乘原 \(D\) 后是 \(1/u\)，条件 \(J\equiv yv_i\bmod p_i\)，相位 \(e_u(Ay\overline{\ell D})\)。在 \(\widehat W(J/D,-y/(uD))\) 中先取 \(Z=ur\,s\)、再 \(r=St\)，得到
\[
 \frac1u\widehat W(J/D,-y/(uD))
 =S^2 {\cal A}_D(J,y),\qquad
 {\cal A}_D(J,y)=\int t\,\omega(t)e(-JSt/D)\kappa_{\rm c}(-ySt/D)\,dt .
\]
因此外公因子仍是 \(S^2(H/S)^4\)。若 \(p\mid y\)，则 \(p\nmid J\) 时本槽空，\(p\mid J\) 时本槽完整均值为零。故只留 \((y,D)=1\)，**不**要求 \(J\) 单位，不删零或近斜率；\(J=0\) 合法。对 \(y\ne0\) 唯一写
\[
  (J,y)=(ga,gd),\quad d>0,\quad (a,d)=1,\quad
  g=\operatorname{sgn}(y)\gcd(|J|,|y|)\in\mathbb Z\setminus\{0\}.
\]
\(J=0\) 对应 \(a=0,d=1\)。双 Poisson 原本包含 \(y\) 两符号；这里不是从单半轴补另一半。真单位门是 \((gd,D)=1\)，右值 \(v_i=a/d\bmod p_i\) 不含 \(g\)。

在此精确式乘 \(0\le\Omega(aN/S^3,dN/S^3)\le1\) 的独立光滑帽，支在 \(|a|\le c_a S^3/N,\ d\le c_d S^3/N\)，半盒内为 1。若 \(u\le C_NN,\ D\ge c_DS^4,\ \omega(t)\) 支在 \(0<t\le C_r\)，可取 \(c_a=c_D/(8 C_N C_r)\)、\(c_d=c_D/(4 M C_N C_r)\)。固定其余标签，作为实 \(g\) 函数，
\[
 {\cal A}_D(ga,gd)
 =\int\!\!\int t\omega(t)\widehat\kappa_{\rm c}(s)
   e(-g S t(a+d s)/D)\,ds\,dt
\]
的 Fourier 支撑宽 \(\le C_rS(|a|+Md/2)/D\le 1/(4C_N N)\)。人工放宽到**所有带符号整数** \(g\)，无任何单侧或 dyadic \(g\) 帽，整数 Poisson 给 \(u\nmid d\) 时相位 \(A d\overline{\ell D}/u\) 的整个和为零。需要实际付 \(g=0\)、\(u\mid d\) 和恢复右 \(p\mid g\)；从未在后者真非单位处对 \(g\) 求逆。以下才对恢复项分 \(G\) 壳。由有界 \(s\)-支撑和 \(t\omega\) 的快衰减，\(|a|\gg M d\) 时对 \(t\) 用平滑 Fourier 尾；否则用 \(gd\) 的 sinc 衰减。可截 \(|a|+d\ll S^3 A^\epsilon/G\) 且 \(|g|\ll S^3 A^\epsilon\)（\(d\ge1\)），固定 M 足够大后远尾给所需任意精度。非空非零坐标才用尺度长替代 \(1+\)尺度；空盒不添点。

## 3. 恢复：右标记始终先保留有号色

工具：对本原 \(d>1,\ |a|,d\ll L\)，完整的归一右色 \(U_i(a/d)\) 有
\[
 \sum |U_i(a/d)|^4\lesssim L(L+S^2)V^2.
\]
这里允许任意有界的逐右素数乘子。证：\(d\sim Y\) 写 \(a=x+j d,\ 0<x<d\) 单位，\(O(1+L/Y)\) 个整数 \(j\)，只在正范数中扩大。互反把 \(e_p(-b a\bar d)\) 化成 \(e_d(b x\bar p)e(-bj/p)e(-b(x/d)/p)\)。最后一项在 \(x/d\in[0,1]\) 上乘固定光滑帽并作 Fourier 分离；频率系数对 \(b/H_i\) 的有限阶导数一致快衰减，因为 \(H_i/p\ll1\)，共同外相位在模长中消失。**不**把可能很大的 \(j\) 当有统一导数的光滑帽。固定 \(j\) 后保留 \(e(-bj/p)\) 为明确线性移峰：#585 的 #573 前缀允许这类任意有界系数；唯一需短帽光滑的点态步，把 \(e_d\) 互反回右素数并按整数 \(b\) 作 Poisson，若原峰为 \(v\equiv a\bar d\pmod p\)，记 \(w=v-j\)，真锁为 \(p\mid x-dw\ne0\)，而峰窗移到 \(w=-j+O(S/H_i)\)，宽度不变。给每个 \(v\) 付除数级个素数、再合衰减，去 \(b=0\) 同样只付 \(O(S)\)。所有 \(j,v\) 在固定幂整数高度；远尾用原平滑帽。
具体小 \(d\) 交叉：未归一化的单帽若 \(Y\ge S H_i\)，直接用 #573 四次，滤波地板 \(S^3H_i\le YS^2\)；若 \(1\le Y<S H_i\)，用 #573 二次乘上述 \(O(S^2 A^\epsilon)\) 点态平方，除以 \((S H_i)^2\) 后为 \(O(Y^2S/H_i+S^2)\le O(YS^2)\)。因而统一四次为 \((Y^2+YS^2)(S H_i)^2\)，没有另设 \(Y>H_0\) 的假门。可对 \(H_0\) 和 \(H\) 分别选上述交叉，再统一除以 \(H^4\) 并合两帽。按 \(d\) 倍壳乘 \(O(1+L/Y)\) lifts 合计成所述矩形式。\(d=1\) 不许以这条正界掩去，见下独立分支。

* **\(d>1,\ g=0\) 与 \(u\mid d\)**。前者 \(L=S^3/N\)，原 \(u,\ell\) 粗 \(NP\)；后者非零 \(d\) 先用 \(u\mid d\) 付除数级，\(\ell=P,\ g=G,\ L=\min(S^3/N,S^3/G)\)。用四个上述右范数（\(g\)-单位门此处等价各色去 \(p\mid g\)，可固定 \(g\) 后用），原量分别 \(\lesssim NP(L^2+LS^2)V^2\) 与 \(\lesssim PG(L^2+LS^2)V^2\)，相对均 \(\lesssim PS^2/N^3+PS/N^2\)。
* **\(d>1\)，恰一容斥标记 \(p_i\)**。在该标记项写 \(g=p_i m,\ D=p_iD_*\)。两份实坐标和模 \(u\) 相位均**精确消去** \(p_i\)：变 \({\cal A}_{D_*}(ma,md)e_u(Amd\overline{\ell D_*})\)。这不是要求没有其他标记的子集，而是单标记容斥项；按 \(|m|\) 分壳，\(G=S|m|\) 及 \(O(G/S)\) 个 \(m\)，不引入 \(p_i\) 依赖的 \(g\)-帽。统一尾/紧 \(\log(D_*/S^3)\) Fourier 分离后，除剩余三色的逐素数相位，系数独立全部右标签。标记色留完整有号 \(U_i\)。
  
  固定 \(u,m,q=(u,md)\) 的实际位置，\(v=u/q\)。\(v=1\) 权至多 \(P\)。否则 \(e_v(x)=\varphi(v)^{-1}\sum_{\chi\bmod v}\tau_v(\bar\chi)\chi(x)\)，\(x=A(md/q)\overline{\ell D_*}\) 真单位。升格 \(\bar\chi\) 至模 \(u\) 正好保留原 \((\ell,u)=1\)，非主仍非主（单位群投影满射）。从其本原特征去额外不互素的素因子，Möbius 拆分 \(\ell=bj\)，GRH 光滑短和给 \(A^\epsilon\sqrt{P}\sum_{b\mid u}b^{-1/2}\lesssim A^\epsilon\sqrt P\)，无非零 \(\ell\) 的小窗直接空；主特征 Gauss 为 \(\mu(v)\)，权至多 \(P\)。正交 \(\sum_\chi|\tau_v(\bar\chi)|^2=\varphi(v)^2\)，合计左包络 \(\lesssim A^\epsilon\sqrt{NP}\)。固定 \(u,m,q,\chi\) 及模态后，\(\bar\chi(D_*)\) 分到三枚未标记右素数，\(\chi(Amd/q)\)、位置盒、\(u\) 单位及 \(q\) 指示不依赖右标签，只在正四次范数内放掉。真右 \(p\nmid A d\) 保留。四色 Hölder 上界原量
  \[
    N\sqrt{NP}\,(G/S)\,L(L+S^2)V^2,\qquad L=S^3/G\ll S^2 .
  \]
  \((G/S)LS^2=S^4\)，相对 \(\lesssim\sqrt{P/N}\)，不是把标记的 \(\ell^1\) 绝对权先抽出。
* **\(d>1\)，至少两标记**。容斥中任取两个实际整除条件，\(G\gtrsim S^2\)。其余整除可忽略；每个真非零 \(a-dv\) 用除数界。原量 \(\lesssim NP(G/S^2)(S^3/G)^2V^4\)，相对 \((P/N)V^2/G\le1/(FH^2)\)。不假设最多两标记。
* **\(d=1\) 先另算，不拿 \(a-v=0\) 做除数界**。在公共短峰窗 \(|a|\lesssim V_0 A^\epsilon\) 内，\(g=0\) 总量 \(NP S^4 V\)（真窄/宽两帽幅合计 \(V\)）。每个单标记的完整 \(m\) 双边和也精确 Fourier 零：此时 \({\cal A}_{D_*}(ma,m)\) 宽 \(\ll (|a|+M)/S^2\ll1/u\)，相位 \(A\overline{\ell D_*}/u\) 非整数；去 \(m=0\) 只多上一项同尺度。≥2 标记积 \(R\gtrsim S^2\)，非零 \(g\in R\mathbb Z\) 的绝对 arch 和 \(\ll D/(S(|a|+1)R)\ll S/(|a|+1)\)，由上述衰减积分，窗口短于 \(R\) 仍成立；谐和 \(a\) 合计原量 \(\lesssim NP S^5\) 吸小幂。相对分别 \(1/(F V)\)、\(S/(F V^2)\)。在公共短窗外截真帽尾后全部 \(a-v\ne0\)；\(g=0\) 原量 \(NP(S^3/N)V^4\)，标记容斥以首个标记绝对计每壳 \(NP(G/S)(S^3/G)V^4\)，相对 \(PV^2/(N^2S)\)、\(V^2/(FS^2)\)。

原闭框角点按 \(z=\log_A N,\sigma=\log_A S,q_*=\log_A(PS)\)；Taylor、\(p\mid r\) relaxation、≤2 活跃、3 活跃、两方向轴上界、单标记、≥2 标记、\(d=1\) 短窗≥2 的最大指数依次为
\(-.284765,-.032030,-.027340,-.0686575,-.007165,-.017400,-.013670,-.331920,-.022450\)。
\(d=1\) 短窗 g0/单标记为 \(-.174890\)，大窗 g0 为 \(-.321980\)。
只支付这个角窗版本的光滑方向 \(\Omega\)。互补仍是原短逆元权下的高方向真四槽有号平均，未解决。有限检查在文末。

## 4. 可选：先居中，再作角窗换边

给 \(L(u)=\sum_{(\ell,u)=1}\nu(\ell/P)\)。在原 \(u\) 纤维，把每一 \(\nu(\ell/P)\) 的实际单位点 \(x_0=-A\bar\ell\bmod u\) 换成
\[
 \nu(\ell/P)\left(\mathbf1_{x=x_0}-\frac{\mathbf1_{(x,u)=1}}{\varphi(u)}\right)
\]
后再作短整数 \(k\) 分解。所减真单位均值是同形全单位 \(u\) 坐标的第四矩，乘 \(L(u)/\varphi(u)\lesssim P A^\epsilon/N\)；#585 给相对 \(\lesssim (1+S/N)P/N\)（已知最大 \(-.0174\)）。没有再扣加性零频。

角窗 Taylor 的每个分离项在中心支同被单位全表的正 Hölder 控制；原误差 \(O((1+S/N)V^{-2}E_4)\) 不恶化，有限 Taylor/别名尾同理。第一次 Poisson 的物理 \(Z\) 权变成
\[
  \sum_{(\ell,u)=1}\nu(\ell/P)\mathbf1_{\ell Z\equiv-A(u)}
       -L(u)\frac{\mathbf1_{(Z,u)=1}}{\varphi(u)}.
\]
对 ≤2 活跃及 \(p\mid r\) 延拓，减项可用一个完整单位 \(\ell\) 代表盒（统一 \(|\ell|\ll N\)）乘 \(O(P A^\epsilon/N)\)。旧计数先固定 \(\ell\) 后做两条真除数锁，故只是 \(P\) 变 \(N\cdot(P/N)\)，连 \(B=1\) 的旧非零高度处理仍合法。每个给定 \(u,r,\ell,p\mid r\) 仍只有 \(O_M(1)\) 个角窗 \(Z\)。对 3 活跃及基线，取绝对后的短掩码逐 \(Z\) 仍 \(O(1)\)，负支的单位门保证 \(Z\ne0\)，且角窗同样仅 \(O_M(1)\) 枚实际代表；旧 \(2,4,4\) 及点态正常化不变。不先把有号减项当成新的正性选择，也不再另扣一个均值。

对称双 Poisson 对单位纤维的相位为 \(e_u(-x y\bar D)\)；平均 \(x\in\mathbb Z_u^\times\) 给 \(c_u(y)/\varphi(u)\)，不要求 \(y\) 为模 \(u\) 单位。角窗完整右 \(v_i\) 的投影仍只选择 \((y,D)=1\)，允许 \(J=0\)。用 \(y=gd,\ J=ga,\ d>0,\ g\in\mathbb Z\setminus\{0\}\) 的精确表示，则整个左核是
\[
 e_u(A g d\overline{\ell D})-\frac{c_u(gd)}{\varphi(u)}.
\]
于是人工 \(g=0\) **逐项为零**，且 \(u\mid d\) 的所有 \(g\) **逐项为零**。这不是用符号估计抑制假原点：是真同权减项的恒等式。

### 恢复标记及真正剩余

放宽到全带符号 \(g\) 后恢复 \(p\mid g\) 的方法与原角窗相同。单标记 \(g=p_i m,\ D=p_iD_*\)，除已有两坐标与左相位的抵消外，\(c_u(p_i m d)=c_u(md)\)。定 \(q=(u,md),v=u/q\)，完整单位平均正好是 \(e_v(A(md/q)\overline{\ell D_*})\) 的主乘法项，因此单标记复合 Gauss 展开中只留非主；即使不利用这点，原 \(\sqrt{NP}\) 包络也不增。\(v=1\) 核零。≥2 标记原非零高度绝对预算只增常数 2。\(d=1\) 公共短整数区的单标记全 \(m\) 各个单位相位都零，单位平均也零，且 \(m=0\) 已中心掉；≥2 标记谐和界不变。\(d=1\) 大窗原绝对非单位恢复亦不变。恢复可在全部方向做，不依赖 \(\Omega\)。

令 \(F_{a,d,D}(g)={\cal A}_D(ga,gd)\)，Fourier 取负号。对固定 \((a,d)\) 先整条 \(g\) 作 Poisson，再按完整单位平均；以 \(q=(u,d),v=u/q\)：
\[
 \sum_{h\in\mathbb Z}\widehat F_{a,d,D}(-h/u)\left[
      \mathbf1_{\ell D h\equiv A d\ (u)}
       -\frac{\mathbf1_{(u,h)=q}}{\varphi(v)}
 \right].
\]
符号说明：\(\sum_g F(g)e_u(gAd\overline{\ell D})=\sum_{h\equiv Ad\overline{\ell D}(u)}\widehat F(-h/u)\)，这里刻意用 \(-h/u\)。因为模 \(u\) 的单位向模 \(v\) 的单位投影满射，平均 \(h=d\,x\bmod u\) 的每个可达值有 \(\varphi(u)/\varphi(v)\) 个原像，正给第二项。若要展成角色，除 \(q\) 后在 \(U_v\) 里只含非主角色。显式角窗权为
\[
 \widehat F_{a,d,D}(-h/u)=\frac{D}{Sd}\int
     \omega(t)\,\widehat\kappa_{\rm c}
        \left(-\frac ad+\frac{D h}{uS t d}\right)\,dt\ \ge 0 .
\]
其支撑 \(|h|/u\le C_r S(|a|+Md/2)/D\)。故在旧 \(\Omega\) 里，非零 \(h\) 没有支撑，\(h=0\) 亦因 \(q<u\) 两指示皆零；整个 Ω 在支付非单位恢复后付掉。外部 \(g=0\) 与 \(u\mid d\) 不再产生支出。为全图等式可先按 \(g\ne0\) 的 sinc/平滑尾截 \(|a|,d\le A^{C_1}\)，逐有限方向作全 \(g\) 等式再整体去尾；不要把截后很大的绝对 \(h\) 和当作已估。**真正剩余**是在 \(1-\Omega\) 下、此带非主核和正实角窗、右有号四槽的共同 \(h,D,u,\ell,a,d\) 平均。正的是外角窗，不是中心核，也没有证明该高方向余式。


[有限检查](check_first_box_angular_cardinal_direction_cut.py)已复跑：46,170 个 k-CRT 模式，940 个本原投影（含 56 个合法零 J），6,720 个有号方向／单标记约分，984 个 sinc 别名，269 个 Gauss 展开，3,840 个商模满射及 59,237 个精确中心后的剩余类。有限脚本只核公式与角点，不替代正文的解析估计；未形式化为 Lean。
