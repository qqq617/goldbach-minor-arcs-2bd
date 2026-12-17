# 第一盒原 J：平方传输的稀疏右频谱

接 [原 J](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049)、[原 J 真实短 \(\nu\) 完成](2026-12-16-first-box-native-j-restricted-nu-diagonal.md)。以下仍为 \(U=Y,l=D,p=P_0,b=e\) 真支，\(p\sim R,b\sim B,c=ur,\ u\sim N,r\sim V_b=S/B,\ C_0=NV_b,\ F=N/P_l,\ J=C_0/P_l,\ V=S/R,\ \mathscr D=V^3H/B\)。沿同一第一方差及 b-lift，真实 \((A,ur)=1\)，共同 \(\beta\) 独立于 \(p,c,\nu\)，\(\|\beta\|_2^2\ll_* V^2H^2\)。直接截取原有号 W 的右频率；不附会旧对偶 \(t=0\) 或另选 Cauchy 得到的物理 \(l=l'\)。

## 1. 原 \(\nu\) 和的平方传输窄谱

这个结论直接切有号 \(W_{\rm off}\)，未进入任何一个已发表的 Gram 遮罩。取每个真 \(r\) 一个 \(T_r\subseteq\mathbb F_r^\times\)，与 u、各 \(\beta\) 行及 g 无关；允许随 r 任意选择。令 \(M=\max_r|T_r|\)。保留
\[
 v=\nu\bmod r,\qquad v/u^2=v_0\in T_r .
\]
这是精确掩码，不是对旧对偶平移 t 的限制。检查 \(m=Ak/(pQ)\) 的 CRT：在模 r 因子中令 Kloosterman 逆元变量 \(x=\bar u y\)，得
\[
 S_r(m\bar u,-v\bar u)=S_r(m,-v/u^2)=S_r(m,-v_0).
\]
故固定 \(r,v_0,p\) 后乘进 \(\beta\) 的 r-因子严格独立于 u。真 \((Q,r)=1\) 可先并入这张固定权表，\((Q,u)=1\) 仍是 #578 真列筛。不要移动其它 CRT 相位。用原光滑帽一致地在 \(\nu=v+rn\) 上取 Schwartz 包络，\(n\) 长 \(F\)；若完成至模 u，归一包络在每个 u 类有一致 \(O(1)\) 的质量（\(F\ll u\)）。各实模式剩余的 \(w=w_{\xi,u}\) 在 \(\hat w\) 上一致快衰，\(w_g(g/G)\) 是已分开的共同 g 模式，值不依赖 u。最终 \(\beta\)、p 帽仍共用。

Cauchy 的第一个因子可真正用格上的二次择频。固定 \(r,v_0\ne0\)，将 u 的正平方以一个真实非负光滑帽放为所有整数：
\[
 \sum_{u\sim N\ {\rm prime}} |G_r(u^2v_0)|^2
 \le \sum_{u\in\mathbb Z}\omega(u/N)|G_r(u^2v_0)|^2
 \ll_* NG+\sqrt r\,G^2\ll NG .
\]
对角 \(g=g'\) 给 \(NG\)；非对角系数 \(v_0(\bar g-\bar g')\ne0\)，因真短 g 均为非零互异 r 类。模 r 完整二次 Gauss 和模方 r，平滑 Poisson 后 \( (N/r)\sqrt r(1+r/N)\ll\sqrt r\)；这里 \(N<r\)，且实际 \(\sqrt r G/N\ll A^{-.049}\)。这次整数扩大只在第一个正平方，不更换第二因子中的真 u。含 n 后第一个平方至多 \(O_*(C_0 M F G)\)；相比原 \(C_0JF\)，比值 \(\ll M/V_b\)。

第二正因子固定 \(r,v_0,p\)，只在 p 用 Cauchy，连 p 合计至多 \(R^2\)。因 \(\nu=v+rn\)，模 u 的第二变量是 \(-n-v\bar r\)；在正 n 平方内完成模 u、Parseval 出 \(u\) 倍，\(v\bar r\) 的平移完全消失。第一变量中的 \(A/(pr)\) 在完整单位 \(x_u\) 中是固定置换。对固定 \(r,v_0,p\) 用 #578 变换前加性界于模 u 尺度 N、仍用原窄 \(|k/Q|\)；由 \(v_0\ne0\) 有统一 \(|S_r(m,-v_0)|^2\le4r\)，包括 \(r\mid k\) 时的 Ramanujan 和。于是第二平方
\[
  \mathcal E_T \ll_* N V_b^2 M R^2(N^2+\mathscr D)\|\beta\|_2^2 .
\]
相对原 \(\mathcal E_*=C_0^3R\|\beta\|_2^2\) 和第一因子合起来，W **平方**的比值至多
\[
 \frac{M^2 R(N^2+\mathscr D)}{N^2 V_b^2}.
\]
无须给当前 p 表套 GRH；允许 \(M\le A^{.0115}\) 时归一 W 指数最坏 −.0006375。大部分 v₀ 都未被切掉。

## 2. 单独的 \(v_0=0\) 原右轴

此时 \(v=0\)，外 \(G_r(0)\ll G\) 不套前节 Gauss。第一正因子原相比至多 \(F/V_b\)。若 \(r\nmid k\)，r 因子常为 −1，第二正因子变为
\[
 \ll_* N V_b R^2(N^2+\mathscr D)\|\beta\|_2^2 .
\]
若 \(r\mid k\)，r 因子为 \(r-1\)，先固定 r，令 \(k=r k_1\)。完成 u 次相位后第一频率的 r 恰被约去，实际 \(k_1/Q\) 的实孔径缩小 r 倍、\((k_1,Q)=1\)。用 #578 的形状 \(N^2+\mathscr D/V_b\)。因为 \(k\ne0\)，\(\sum_r\|\beta_{r\mid k}\|_2^2\ll_*\|\beta\|_2^2\)；此处不再付 r 的完整标签数。第二平方至多
\[
 \ll_* NV_b^2R^2(N^2+\mathscr D/V_b)\|\beta\|_2^2 .
\]
两组在原有号 W 线性拆开，不借掩码嵌套。相对原归一 W，两组各最坏 −.1321125。这里删的是原 \(\nu\bmod r=0\) 轴，**不是**对偶 t=0、不是全体非单位输入平方。对同一 \(\nu\) 帽、同一真拓扑中的余项 \(v/u^2\notin T_r\cup\{0\}\) 尚无主体有号估计。

复验 `check_first_box_native_j_transport_aperture.py` 仅做有限平方传输、Gauss 计数、闭框算术和归一核对。
