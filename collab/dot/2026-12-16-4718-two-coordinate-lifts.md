# 47.18 双坐标真内帽：本原化后短提升带付款

独立于[单坐标真 Q 的互素 Gram](2026-12-16-4718-true-q-coprime-gram.md)中各 \(m\) 近区：现在在**第一次正 Cauchy 之前**保留原来两个内帽 \(a,b\) 的区间；不追加旧单坐标 Gram 的任何 \(m\) 或角度掩码。采用其 §1 已付款的真样本本原化、原共同模式及同样的 \(C,N,S,H\) 规格。结论只支付新对偶的 \(|j|\le \mathcal K A^{-\alpha}\)（固定 \(\alpha>.003989\)）；典型 \(j\asymp\mathcal K\) 未解决。

## 1. 正平方保留两个内帽

真实内分母 \(s=vp,t=wp'\) 的四枚素数互异，\(s,t\asymp S\)。只使用原合法的有界重数分配；可在非负平方中补至各 dyadic 素数槽的完整有序分配。令 \(Q=st\)。真样本 \(X=Ag\bar d\bmod c,\ d=u-\ell g,\ c=ur\) 的单位本原表为
\[
 F_c(z)=N^{-1/2}\sum_X\omega_c(X)\mathcal P_c(Xz),\qquad
 \mathcal P_c(x)=\prod_{P\mid c}\left(e_P(\overline{c/P}\,x)+1/(P-1)\right)
\]
在单位 \(x\) 上成立，非单位斜率（含任一无穷远）补零。依原真样本单射、各局部中心投影收缩，\(\sum_cE_c(F_c)\ll_* C\)。本篇不改变或剪裁 \(\omega_c\)。

取同一偶、非负 \(\psi\in C_c^\infty(\mathbb R)\)，在统一短帽内大于等于 1。取 \(\mathcal H=H A^{\epsilon_1}\) 先容纳两份原 Schwartz 尾，\(\mathcal K=S/\mathcal H,\ Y=S\mathcal H\)。从原展开的 \(|a|,|b|\ll\mathcal H\) 作 Cauchy：
\[
 \mathscr E_2=\sum_{s,t}^*\ \sum_{\substack{a,b\in\mathbb Z\\(a,p)=(b,p')=1}}
 \psi(a/\mathcal H)\psi(b/\mathcal H)
 \left|\sum_c F_c(a/s-b/t)\right|^2,\qquad
 |W_{\rm prim}|^2\ll_*N(SH)^2\mathscr E_2.                       \tag{1}
\]
因短素数单位筛排除 \(a=0,b=0\)，而 \(\mathcal H\ll V\)，同一支撑上自动 \((a,s)=(b,t)=1\)，故 (1) 的角度 \(a/s-b/t=\kappa/Q\) 有 \((\kappa,Q)=1\)。请注意负号只在第二份 \(b/t\)；\(\psi\) 为偶，稍后的 Fourier lifts 可选同一符号。每个固定有序 \(s,t\)，映射 \((a,b)\mapsto\kappa=at-bs\) 在这两个短窗内单射：相同差让 \(s\mid a-a'\)，而 \(|a-a'|\ll\mathcal H\ll S\)。给定 \(Q\) 的原四槽分配至多固定常数种。不任意加入 \(s,t\) 共享素因子的对。

外模共享项在同一 (1) 内由[共模投影稿 §2](2026-12-16-4718-shear-projective-shared.md)的分组平方控制：固定标记除数后，(1) 的正方向权由形状 \((S^2,Y)\) 的本原角度大帽逐项控制。有限外槽容斥后的绝对模组范数和为 \(\ll_* C(S^2Y+C^2/R)\)。下面的互素外模 \((c,c')=1\) 仍使用完整真 \(F_c,F_{c'}\)。

## 2. 每个精确提升的角度再投影

固定互素 \(c,c'\)、真实 \(X,X'\)，令 \(n=cc'\)、\(B=Xc'-X'c\bmod n\)。若 \((Q,n)>1\)，本真表项为零（对应局部斜率为无穷远或者有约掉、但原 \((\kappa,Q)=1\) 确保分母的每个素因子未约）。余下 \((Q,n)=1\)。对 \(x\bmod n\) 的单位本原表
\[
 \mathcal P_n(Bx)=\sum_{\nu\bmod n}^{*}D_B(\nu)e_n(\nu x),\qquad
 D_B(\nu)=\prod_{P\mid n}\big(1_{\nu\equiv B(P)}-1/(P-1)\big),      \tag{2}
\]
非单位 \(x\) 上左侧补零；右侧逐局部中心亦给零。式 (2) 可直接将每一局部上的两个项相加；这里已把第二 \(c'\) 的共轭号收进 \(B\)。

约定 \(\widehat f(\xi)=\int f(x)e(-\xi x)\,dx\)。固定 \(\nu\) 后，只在第一份坐标上作 \(p\)-单位筛，再逐项 Poisson：
\[
 \sum_{(a,p)=1}\psi(a/\mathcal H)e_n(\nu a/s)
 =\mathcal H \sum_{\substack{m\equiv\nu\ (n)\\v\mid m}}
  (1_{p\mid m}-1/p)\widehat\psi\!\left(\frac{\mathcal Hm}{ns}\right).       \tag{3}
\]
未筛的格给 \(s\mid m\)；\(p\mid a\) 格给 \(v\mid m\) 和系数 \(1/p\)。通常正相位的 Poisson 先给 \(m\equiv-\nu\)，这里整体 \(m\mapsto-m\) 用偶帽改成上式。对 \(b\) 的负相位仍得 (3) 的同余号（等效以整个 \(b\mapsto-b\)）。于是第二份写成 \(m'=m+j n\)，原记录的提升 \(j\) 是有符号整数，且 \(m,m'\) 都是 n 的单位。没有再额外筛 \(v\mid a\) 或 \(w\mid b\)：支撑与短单位已保证；这正是两长分母在本对偶中**逐份活跃**的原因。

令 \(L_{s,t}\) 是任一满足 \(L_{s,t}\equiv0\bmod s,\ L_{s,t}\equiv1\bmod t\) 的整数。对固定 \(j\) 开两条短中心差。若 \(\beta\mid pp'\) 是当前取背景的短素数积，令 \(A_s\) 是 \(v\) 与第一槽被激活短素数的积，\(A_t\) 同理，\(A_0=A_sA_t=Q/\beta\)。系数 \(\mu(\beta)/\beta\)，约束 \(A_s\mid m,A_t\mid m+jn\) 正是 \(m=A_0 k-jn L_{s,t}\)。定义
\[
 W_{s,t;j}(x)=\widehat\psi(\mathcal H x/s)\widehat\psi(\mathcal H(x+j)/t).
\]
由 (2) 的反演和此 progression 的 Poisson，
\[
 \sum_{\substack{m\equiv-jnL_{s,t}\ (A_0)\\(m,n)=1}}
       W_{s,t;j}(m/n)D_B(m)
 =\frac1{A_0}\sum_{h\in\mathbb Z}
       \widehat W_{s,t;j}(h/A_0)e(-j L_{s,t}h/A_0)
       \mathcal P_n(Bh/A_0).                                    \tag{4}
\]
例如插入 \(D_B(m)=n^{-1}\sum_{\nu}\mathcal P_n(B\nu)e_n(-m\nu)\)（所有类反演，非单位 \(m\) 为零）。Poisson 的 \(\hat W\) 频率为 \(\nu+nh_1/A_0=h/A_0\)，而提升相位 \(e(-jL_{s,t}n h_1/A_0)=e(-jL_{s,t}h/A_0)\)。整数重组 \(\nu=\overline{A_0}h\bmod n\) 唯一。

与短背景系数相乘，\(1/A_0\) 化为 \(\mu(\beta)/Q\)。设 \(\eta=\beta h\)。由于**同一个** \(L_{s,t}\) 适于所有变短的内分母，(4) 的 \(\widehat W\)、提升相位与物理表都以 \(\eta/Q\) 为自变量，且不再依赖选中的 \(\beta\)。于是短背景容斥在**每个 \(j\)** 精确合并成 \((\eta,pp')=1\)。把真 \(X,X'\) 收回 \(F_c,F_{c'}\)，互素项为
\[
 \sum_{s,t}^*\sum_{j\in\mathbb Z}
   \sum_{\substack{\eta\in\mathbb Z\\(\eta,pp')=1}}
      \frac{\mathcal H^2}{Q}\widehat W_{s,t;j}(\eta/Q)
       e(-jL_{s,t}\eta/Q)\,
       \mathscr A_{\rm cop}^{(Q)}\!\left(F;\eta/Q\right),               \tag{5}
\]
此处 \(\mathscr A_{\rm cop}^{(Q)}(F;z)=\sum_{(c,c')=1,\ (cc',Q)=1}F_c(z)\overline{F_{c'}(z)}\)。在 \((\eta,Q)=1\) 尚未恢复前必须保留这条相对**原 Q** 的外单位门，不可将非本原角度先约分从而插入新模数对。等式 (5) 的每个系数（包括提升相位）独立于 \(c,c'\)、外真样本和其权。

### 逐角度相消：先得全提升等式，再加本原门

令 \(f_s(\lambda)=(s/\mathcal H)\psi(s\lambda/\mathcal H)\)，另定义 \(f_t\)。在 \(\xi=\eta/Q\)，
\[
 \widehat W_{s,t;j}(\xi)=\int f_s(\lambda)f_t(\xi-\lambda)e(j(\xi-\lambda))\,d\lambda ,
 \quad
 \sum_{j\in\mathbb Z}\widehat W_{s,t;j}(\xi)e(-jL_{s,t}\xi)
 =\sum_{r\in\mathbb Z} f_s((1-L_{s,t})\xi-r)f_t(L_{s,t}\xi+r).     \tag{6}
\]
由 Poisson 或光滑周期化评估得最后一步，绝对收敛。右侧第一参数乘 \(s\) 后为整数 \(a_0\) 并有 \(a_0t\equiv\eta\bmod s\)；第二参数乘 \(t\) 后为整数 \(b_0\) 并有 \(b_0 s\equiv\eta\bmod t\)。两者有界于 \(\ll\mathcal H\)，且 \(\eta=a_0t+b_0s\)（原 \(b=-b_0\)）。若 \(v\mid\eta\)，则 \(v\mid a_0\)，短支强制 \(a_0=0\)，接着 \(p\mid\eta\)，与 (5) 的门矛盾。\(w\mid\eta\) 同理。由此 (5) 的**整个提升和**在这些非本原角度逐一为零，独立于任何外表项；可在 (5) 的每一 \(j\) 引入 \((\eta,Q)=1\)，保留全文等式。这一步之后 \(F_c(\eta/Q)\) 自带原 Q 的外单位门（本原方向不能约掉分母的素数），可将 \(\mathscr A_{\rm cop}^{(Q)}\) 改记为不显写该门的 \(\mathscr A_{\rm cop}\)。没有说某个非本原角度在单独 \(j\) 消失，也没有把新 \(j\) 切片等同于未本原化物理切片。

## 3. 短提升带及所剩边界

由双卷积，\(\widehat W_{s,t;j}(\eta/Q)\) 支持 \(|\eta|\ll Y\)。由两帽快速衰减和 \(|x|+|x+j|\ge |j|\)，它的绝对值一致 \(\ll_B\mathcal K(1+|j|/\mathcal K)^{-B}\)。因此归一系数绝对值 \(\ll \mathcal K^{-1}\)（任意原帽模式损耗另合计），与外真样本无关。

逐方向用
\[
 |\mathscr A_{\rm cop}(F;z)|\le
  \left|\sum_cF_c(z)\right|^2+
    \sum_{b>1}|\mu(b)|\left|\sum_{c:b\mid c}F_c(z)\right|^2
\]
（这里 \(b\) 为外模标记，与 \(\beta\) 不同）。在**固定同一原本原角度集**上，全正平方由 #570 为
\(\ll_* (S^2Y+C^2)\sum_cE_c(F_c)\ll_* C^3\)；共享标记部分用 #569 逐标，\(\ll_* C(S^2Y+C^2/R)\)。已用 \(\max\log_A(S^3H/C^2)=-.008839\)，取足够小 \(\epsilon_1\)。逐 \(j\) 因而绝对付款至多 \(\ll_* C^3/\mathcal K\)，无需逐 \(c,c'\) 去绝对值或仿造独立外表。

固定 \(\alpha>.003989\)，取 \(J=\mathcal K A^{-\alpha}\)（例如 \(\alpha=.01\)）。本原化 (5) 的 \(|j|\le J\) 总绝对量 \(\ll_* C^3(1+J)/\mathcal K\)。在独立 32 角点 \(\min\log_A(S/H)=.172445\)，对给定例值可吸收尾与模损；\(\max(2h-\sigma)=.003989\)。由 (1)，相对 \(N^2S^3\) 的平方预算指数为 \(\max\mathfrak m-\alpha+o(1)\le-.006011+o(1)\)（例 \(\alpha=.01\)，平方根后尚余 .0030055）。一般可取固定 \(.003989<\alpha<.172445\)；更短带由先付款的带包含。结论含 \(j=0\) 以及 \(|m'-m|=|j|n\) 的严格整数远差。\(j\gg\mathcal K A^\varepsilon\) 的尾同一范数可压任意幂。典型非零提升 \(|j|\asymp\mathcal K\) 有符号总体尚缺，不由本短带结论支付。见[有限 Fourier、CRT 和端点审计](check_4718_two_coordinate_lifts.py)。
