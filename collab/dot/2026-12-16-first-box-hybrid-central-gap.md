# near-N 窄混合首色：自适应整周期与中心内真实峰差

承接[同一窄混合首色平方](2026-12-16-first-box-hybrid-first-fourier.md)，固定 \(W_\sharp=V_0 A^{.0005}\)，原真素数 \(u\)、原 \(d,a\) 本原、真七右素数及同帽。可先用自适应整周期付非中心 Fourier 瓣，再在中心保留物理峰差掩码。仍缺小公共分母的六异有号项；没有证明分离区的带符号平均。这里峰差只指其它三加三枚右素数的九对，**不含首色 \(p_0\) 峰等号**。

## 1. 自适应整周期的真实非中心付款

先按真实 \(d\) 正负及共同尺度 \(|d|\sim D_b\) 分开，用原薄 \(d\) 正矩形付 \(D_b\lesssim D_0 A^{-.0162}\)；只花原 dyadic 对数。令 \(U_b=D_bA_0\)。固定 \(u,\chi,p,b\)，令 \(Z_d(a)\) 为原混合行中第 d 项（含原 \(w_p(a/d)e_p(ba/d)\)、真单位和真 \(W\)）。在任一真实 \(d\) 上，写
\[
 \sum_a Z_d(a)=\frac1{|d|}\sum_{0\le j<|d|}\sum_a Z_d(a+j).
\]
先用共同光滑截尾使所有这些 \(a\) 在 \(O(A_0 A^\epsilon)\) 支撑内，原 Schwartz 误差任意幂小。对共同 a 作 Cauchy 后精确 Parseval，足够考虑
\[
 A_0\sum_{u,\chi,p,b}\frac{q_p(b)|L_{u,\chi}|^2}{u-1}
       \int_0^1\left|\sum_d \mathcal D_d(\theta)\widehat Z_d(\theta)\right|^2d\theta,
 \qquad
 \mathcal D_d(\theta)=|d|^{-1}\sum_{j<|d|} e(j\theta),
\]
允许原小幂（Fourier 约定可把两符号同时反转）。若取不保留 \(L\) 的版本，只在这里以统一短 \(\ell\) 预算 \(P\) 并入前一份。

先开放全部局部短帽的频率和 \(w_p\) 卷积，原真单位保证可作逐素数互反。每真 Fourier 原子有 \(\theta=(n+R)/d\) 的形状，\(R\) 是四色短 \(b_i/p_i\) 的有号和，\(|R|\ll A^\epsilon/V\)；本原 \(a\) 门是 \(d\)-周期，只变 \(n\)。平滑 \(a\) 帽加 \(O(A^\epsilon/A_0)\) 尾，因 \(D_b/A_0\ll1/V\)，所以在统一多项式截尾里只需 \(\|d\theta\|\lesssim\delta=A^{O(\epsilon)}/V\)。这里没有加任何硬峰差裁剪。选 \(L_\theta\asymp \delta/D_b\) 的公共中心帽，包含各 \(n=0\) 瓣。其它瓣 \(\kappa=\operatorname{nint}(d\theta)\ne0\) 有 \(|\mathcal D_d(\theta)|\ll\delta/|\kappa|\)。

固定基础 Fourier 变量 \(\eta\)，首色频率移位是 \((s\bar d\bmod p)/p\)，其中 \(s=b+k\) 是原高 b 和物理 w 的卷积。其有效正权 \(\ll H^{-1}\)，\(s=0\) 的真别名由混合稿原空窗付。每一 \(\kappa\) 瓣中，\(d((s\bar d\bmod p)/p)-s/p\) 只有 \(O(1)\) 个可能整数 \(j_0\)（相应固定 \(\eta,\kappa\) 的区间长度有界）。固定 \(j_0\) 要 \(s+p j_0\equiv0\bmod d\)，因此两个原本原向量 \((p,s)\) 的行列式是 d 的倍数。矩形 \(S\times H\) 的最小角差计数如 [#567(1)](../codex/567-primitive-directions-at-prime-level.md)，给 \(O(1+SH/D_b)\) 个方向，任意 d 合法，不将复合 d 假作素数。对宽 \(s\) 的快尾按公共 dyadic 吸收。故每 \(\eta\) 的非中心加权覆盖 \(\ll A^\epsilon H^{-1}(1+SH/D_b)V^{-2}\)，用 \(\sum_{\kappa\ne0}\kappa^{-2}\)。d-Cauchy、加性 Parseval 和原稀疏右对 Gram（第三色点态 \(\ll V\)）给提掉 \(P\) 后非中心平方 \(\ll A^\epsilon U_b^2V^4(1+SH/D_b)/H\)，以原归一最坏 \(-.0662225\)。不从该估计推断硬物理掩码也可塞入局部瓣。

## 2. 中心的正付款顺序

固定中心 \(\theta\) 后，\(\mathcal D_d(\theta)e(-a\theta)\) 是不依首色与右标签的有界公共系数；可重跑混合稿在正平方内的固定 \(J\) 共享付款、真 gcd 与对侧交叉付款。\(U_b^2\) 型预算积分乘 \(A_0 L_\theta\ll A^\epsilon D_0/D_b\) 后不超过原 \(U^2\) 型；\(U_b\) 型保持 \(U\) 型，\(U_b/S\gg S^2\) 仍有固定余量。只在这些 Cauchy 后的正量上使用 \(|L_\chi|^2\ll P\)。用这个同一固定 \(\theta\) 方法，也可重跑完整 t 锁的加主平方：\(U_b+S^4\ll S^4\)，首色 \(a\) 大筛和 \(A_0 L_\theta\) 后给原 \((P^2/N)(U/H)S^4V^4\)（归一 \(-.01695\)）。先付完整正平方与命名画像的该主项，非就余下有号项直接删主特征。

可在中心先付 \(d_1=d_2\) 的实际正块：固定 d 以上面固定 \(\eta\) 每瓣的首色覆盖，中心仅一瓣，得到 \(P\) 提出后 \(\ll A^\epsilon A_0U_bV^6(1+SH/D_b)/H\)，也可对其整数差子集用直接轴计数。相同符号的两本原分数若实差为整数，\(|d_1|=|d_2|\) 从而 \(d_1=d_2\)，不会留在后续。至此中心实际余项可取小公共分母、其它右六枚互异、两分母均与所有七右素数互素。中心物理 lag 核为
\[
 C_{d_1,d_2}(r)
 =A_0\int w_c(\theta/L_\theta)\mathcal D_{d_1}(\theta)
         \overline{\mathcal D_{d_2}(\theta)}e(r\theta)\,d\theta,
 \quad |C_{d_1,d_2}(r)|\ll_M A_0L_\theta(1+|r|L_\theta)^{-M}.
\]
用 \(\theta=L_\theta t\) 的统一导数（\(D_b L_\theta\ll1\)），此是原同核的真实上界，并未把中心当作完全自由位移。

## 3. 窄首色中心中付九对近峰

恰在这个中心物理核内，对其它三加三枚真实峰 \(n_i=a_i-d_i v_i\) 的九对作有限容斥。任一交集在取绝对后保留其中一个条件 \(|\Delta|=|n_1-n_2|\le X\)。真实 \(n_i\ne0\)。固定首侧位置后，以首个 \(p_0\mid a_1-d_1v_{01}\ne0\) 付首斜率 \(W_\sharp\) 及除数级真 p0；其有号 b 核逐点 \(\ll1\)。首侧被选峰帽合 \(v_1\) 为 \(V\)，另一侧 \(n_2=n_1-\Delta\) 给除数级素数，仍有四个未选帽给 \(V^4\)。

若 \(p_0\nmid n_2\)，每个可选首斜率 \(v_{02}\)（至多 \(W_\sharp\)）迫
\(d_2\equiv n_2/(v_{02}-v_2)\pmod {p_0}\)。且 \(r=\Delta+d_1v_1-d_2v_2\)。当 \(v_2\ne0\)，在这个 AP 上
\(\sum_{d_2}|C(r)|\ll A_0(L_\theta+1/(p_0|v_2|))\)。合真两帽为 \(O(A^\epsilon A_0/S)\)，因为 \(V L_\theta\ll A^{O(\epsilon)}/D_b\ll1/S\)。于是除左锁外成本
\[
             A^\epsilon A_0 U_b V^5 W_\sharp^2 X/S.
\]
若 \(p_0\mid n_2\)，则 \(v_{02}=v_2\) 且 \(\Delta\bmod p_0\) 只有 \(O(1)\) 选项（\(X\ll S\)），成本 \(A^\epsilon A_0 U_b V^5W_\sharp\)。如 \(v_2=0\)，\(r\) 固定，首个 AP 含 \(O(D_b/S)\) 点（退化含 \(O(D_b)\) 点），用 \(|C|\ll A_0L_\theta\) 分别再省 \(V^{-1}\)。

在真全 t 锁版本，给定位置、标签、\(t,t'\ne0\) 时，整数 \(Qd_2t'-Q'd_1t\ne0\)：用只属 Q 的一枚真正右素数及 \(F A^\epsilon\ll S\) 的真实短 t。故锁 \(u\) 只有除数级；\(P^2/u\) 乘两条 \(F\) 帽的总成本为 \(O(NA^\epsilon)\)。放入同一个归一，\(X=A^{.254}\) 时正常、退化、两个 \(v_2=0\) 子位最坏 \(-.0063075,-.058640,-.0801325,-.132465\)。不保留全 t 的版本正常可取 \(X=A^{.28}\)，最坏 \(-.007175\)。这是**窄**首色窗的实际中心物理付款，不能套到 \(W_\sharp=S/F\) 或首峰本身。已支付的任一交集只是这些绝对计数的真子集；余下六异分离项仍开。硬峰差可在这个物理式保留，不再声称其变换具有未掩状态的简单因子化形状。[有限检查](check_first_box_hybrid_central_gap.py)核 AP、真全 t 非零锁与相关端点。
