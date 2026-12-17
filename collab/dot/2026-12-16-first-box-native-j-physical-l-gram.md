# 第一盒原 J：先合并 \(\nu_r+r n\) 的物理 l 二次量

续 [原 J 短 \(\nu\) 完成](2026-12-16-first-box-native-j-restricted-nu-diagonal.md) 的同一正性扩大和共同 b-lift 表。仍是真 \(U=Y,l=D,\ p=P_0,\ b=e,\ c=ur,\ C_0=NV_b,\ F=N/P_l,\ J=C_0/P_l,\ V=S/R\)；固定初始模式和小公共因子，均正常付对数/小幂。**另选 Cauchy 的顺序。** 以下确实支付这张新平方的物理 \(l=l'\) 和任意稀疏物理差组；不能把上一份 \(\nu\)-Gram 的同 u、同模板、非单位或旧对偶 \(t=0\) 掩码移来叠用。

在 J 原正放大后补满 b 个 lift，先分出原零差，余下共同 \(\beta(Q,k)\) 与 \(u,r,\ell,g,p\) 无依赖，各表权与 #578 对齐。真实 \(p\sim R\) 用原正比较中可选的同一非负光滑素数帽。真实 \(\ell=l_{\rm phys}\sim P_l\) 只在原位置正性时放成整数；\(d=u-l_{\rm phys}g>0\) 的实罩和 \(g\sim G\lesssim F\) 仍保。对 g 的**归一实变量**展开 Fourier 以前，l 帽和 \(d\) 罩都在 \((l_{\rm phys}/P_l,g/G,u/N)\) 中统一光滑。拆出每个 g 模式后，剩余 \(w=w_{\xi,u}\) 仍是**确切**紧支的 \(l_{\rm phys}/P_l\) 帽；对 \(w\) 作 Fourier 得的 \(\hat w\) 不能改作任意仅有 \(\nu/J\) 带宽的权再用下文。各模式右表、p 帽、原外 \(B\) 标量保持不变。

## 1. 在 Cauchy 之前对 n 合并

用 \(K_c(\nu)=\sum_{p,Q,k}\beta_{Q,k}w_p S_c(m,-\nu)\)，\(m=Ak\overline{pQ}\bmod c\)，以及完成 l 后的 \(G_r(\nu)=\sum_g w_g(g/G)e_r(\nu\bar g)\)。现按**真** \(\nu=v+rn,\ 0\le v<r\) 重排，\(J_c=c/P_l,\ F_c=u/P_l\)。固定 \(x_u\bmod u\) 用整数 Poisson 得
\[
 \sum_{n\in\mathbb Z} \widehat w((n+v/r)/F_c)e_u(-n x_u)
 =F_c\sum_{\substack{l\in\mathbb Z\\l\equiv x_u\ (u)}}
            w(-l/P_l)e(vl/(ur)).
\]
因此 l 是原实罩的正负号翻转，不是添入任意整数类；\(u\nmid l\) 按原 x 单位。此时 \(G_r(v+rn)=G_r(v)\) **严格**成立，无需近似。CRT 的 u 相位 \(e_u(-v\bar r l)\) 与新实相位合成 \(e_r(v\bar u l)\)。写 r Kloosterman 变量 \(x_r=y+l\)，须 \(r\nmid y+l\)，于是
\[
 \sum_n\widehat w((v+rn)/J_c)K_c(v+rn)
       =F_c\sum_{y\bmod r}e_r(-v\bar u y)X_c(y)
\]
且
\[
 X_c(y)=\sum_l X_{c,l}(y),\qquad
 X_{c,l}(y)=w(-l/P_l)\mathbf1_{u\nmid l,\ r\nmid y+l}
       \sum_{p,Q,k}\beta_{Q,k}w_p
             e_u(m\bar r/l)e_r(m\bar u/(y+l)).
\]
尚未取逐项绝对值；在外 \((Q,c)=1\) 的真实条件保留，所有逆元仅在真实局部单位出现。原 \(B/J_c\) 乘 \(F_c\) 为 \(B/r\)。故零差以外的 W 正比较中有号项为
\[
   \sum_c \frac B r
    \sum_{v\bmod r}G_r(v)\sum_{y\bmod r}e_r(-v\bar u y)X_c(y).
\]
直接完成 v 会取 \(y=u\bar g\)，也校验符号。现在改**先**在 v 和 c 用 Cauchy，再完整 v-Parseval；\(\sum_{v\bmod r}|G_r(v)|^2\ll rG\)（\(g<r\)，互异逆），X Fourier 的平方恰为 \(r\sum_y|X_c(y)|^2\)。因为 r 在真实固定倍壳，得
\[
       |W_{\rm off}|\ll_* B\sqrt{C_0 F}\,\mathcal E_l^{1/2},
       \qquad \mathcal E_l=\sum_{c,y}|X_c(y)|^2 .
\]
在 J 原目标 \(C_0 N R B V^2\) 单位，\(\mathcal E_l\) 的临界量是 \(C_0^2 P_l R\|\beta\|_2^2\)，因真 \(\|\beta\|_2^2\ll_* V^2H^2\)、\(F P_l=N\) 而给第一容量 \(H\sqrt{R/(BS)}\)。小幂外希望任取 \(\delta>.00813\) 的平方节省。

## 2. 真实物理对角与稀疏差

固定 c，\((l,y)\) 的真单位样本注入完整 CRT 单位 x：令 \(x\equiv l^{-1}\pmod u,\ x\equiv(l+y)^{-1}\pmod r\)。给定 x 先由 u 模恢复唯一 l（帽的固定倍长度 \(O(P_l)<u\)），再恢复唯一 y。按常规 CRT，\(e_c(mx)\) 的两局部相位已各自带 \(\bar r,\bar u\)；A 留在 m（原真样本 \((A,c)=1\)）。因而
\[
 \sum_{c,l,y}|X_{c,l}(y)|^2
 \ll_* \sum_{c,x}^* \Big|\sum_p w_p\,\mathcal L_c(Ax/p)\Big|^2
 \ll_* C_0^2R\|\beta\|_2^2 .
\]
第二界原样用 [全单位 p 卷积及两非单位分表](2026-12-16-first-box-native-j-input-axes.md) 的**完整** Parseval：已有 \(C_0^3 R\|\beta\|_2^2\) 的完整 \(\nu\) 能量，每 c 除 \(\asymp C_0\) 即得。这里不用把旧 \(\nu\)-平方的任何有号掩码带入。帽归一界、CRT 中有界模数倍和共同模式正常合计。

新平方物理 \(t=l'-l=0\) 就是上式，和旧 \(\nu\) Poisson 的零位移没有等价删项。更一般，若真差组 \(T\) 每 c 有 \(\le K_T\) 个 t，不需相邻，允许独立有界 t 权，使用精确零补后的
\[
 |X_{c,l}(y)\overline X_{c,l+t}(y)|\le
  \tfrac12(|X_{c,l}(y)|^2+|X_{c,l+t}(y)|^2)
\]
后以平移 l 双向计数，得到 \(\ll_* K_T C_0^2 R\|\beta\|_2^2\)。故 \(K_T\le P_l A^{-\delta},\ \delta>.00813\) 真正付这一组 W 预算；完整物理对角远在其内。若 t 权还依赖 l 或 y，只要对各 c 的 t 并集满足这同一个基数界，也适用。不能将其乘给另一份 Cauchy 的稀疏性。

余下最小待证的有号 \(\beta\) 双线性核在同一帽上为 \(A_u(t;m,m') C_r(t;m\bar u,m'\bar u)\)，其中
\[
 A_u(t;m,m')=\!\!\sum_{\substack{l\\u\nmid l(l+t)}}\!\!
       w(-l/P_l)\overline{w(-(l+t)/P_l)}\,
       e_u(\bar r(m/l-m'/(l+t))),
\]
r 的 \(C_r\) 是 y 完成后的两个有理极点。\(0<|t|\ll P_l<\min(u,r)\)。逐固定 \(m,m'\) 的 Weil 不能代替 \(\beta\) 聚合；尚未支付稠密差。

随附 `check_first_box_native_j_physical_l_gram.py`，可直接 `python3` 运行。它检查有限 CRT/相位路由和有界差矩阵，不检验 Poisson 的解析误差。原相关闭框 64 角核算：未截第一容量最坏 +.0038925，稀疏差取 \(K_T\le P_l A^{-.0083}\) 的 W 指数最坏 −.0002575，物理对角最坏 −.096015；平方量严格阈值 .007785。正文仍采用更保守的可选阈值 .00813。