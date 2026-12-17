# #478 含权二首项的重 Petersson：精确原同余与大公因子付款

续 [同一真全纯顶谱重展开](2026-12-17-478-native-holo-repetersson-large-geometry.md) 与 [小几何非首项](2026-12-17-478-native-holo-repetersson-small-geometry.md)。保留同一强左物理比较、四真不同右素数 \(r,r',s,t\) 与 A 互素、原 \(g\sim G\ll S\)、\(0<|h|\ll_*R<S\)。旧源、原 k/m 右单位的有界恢复和 p-local 中心项都仍在原谱，未改其真权。这里只把其中已重展开的原全纯几何项（含权二小 \(\mathcal X\) 的真正 \(x/2\)）里，任一
\[
 (B,g)\ge A^\tau\quad\text{或}\quad (A,B)\ge A^\tau,\qquad \tau>0\text{ 固定}
\]
的联合条件付掉；\(B=C/r\) 指新 Petersson 的真实几何量，不是另一原物理模数。剩余两个 gcd 都小的通常过渡，以及权二首项的小几何，仍未估。无原 #478 全局结论。

## 1. 从原两条整数 Poisson 类保留最后一个整除

记 \(p=rs,\ Q_1=r's,\ P_o=rr',\ C=rB,\ t\mid B,\ (C,Q_1)=1\)，原负 k 反射只由 \(\epsilon=\pm1\) 表示。再取 \(u=\overline{P_o}\bmod g,\ H_h=\bar h\bmod p,\ D_1=(P_o u-1)/g\)，均为可指定的整数代表。原泊松标签为
\[
  \lambda\equiv g A\bar Q_1 x+\epsilon C u\pmod {Cg},
  \qquad
  \mu\equiv s\bar x+B H_h\pmod {Cs},\qquad x\bmod C\text{ 单位}.
\tag{1}
\]
由模 g 可定义 \(b=(B-\epsilon r'\lambda)/g\)。由模 B 可定义 \(J=(r'\lambda\mu-Ag)/B\)，原证明得 \(r\mid Jh-r'\lambda,\ s\mid h\mu-B\)。更完整地，第一式乘 \(r'\)、按整数除 g 得
\[
 b+B D_1\equiv-\epsilon A\bar s x \pmod C.
\]
第二式模 C 给 \(\mu-B H_h\equiv s\bar x\)。相乘后模 B 即有 \(b\mu\equiv-\epsilon A\bmod B\)；**不需要** \((B,g)=1\) 或 \(B\) 在模 r 上为单位。现在
\[
 \epsilon b\mu=-A-(B/g)(J-\epsilon\mu)
\]
作为有理式整等。因 \(B\mid (b\mu+\epsilon A)\)，其精确给
\[
 J=\epsilon\mu+g j_0,\qquad j_0\in\mathbb Z,\qquad
 bJ=-A-\epsilon r'\lambda j_0,\qquad \epsilon b\mu=-A-B j_0 .
\tag{2}
\]
第二个原类还给 \((\mu,B)=1\)，于是 \((b,B)=(A,B)\)。由 \(B=\epsilon r'\lambda+g b\) 及 \(r'\nmid b\)（(2) 和 \(r'\nmid A\)），
\[
 (\lambda,b)=(A,B).
\tag{3}
\]
原旧稿用 \(d_0=(B,g)\)、\(g'=g/d_0,\ \lambda'=\lambda/d_0,\ B'=B/d_0\)，只写 \(J=\epsilon\mu+g' j\) 作为必要条件。新等式要求 \(j=d_0 j_0\)，是真额外缩短，不是新假设。真正 \(t\mid B\) 还给 \((t,b)=1\)：否则 \(t\mid\lambda\)，(2) 模 t 矛盾。

**精确反向。** 保留 \(t\mid B,\ (C,Q_1)=1\)、两真 prime carriers、\((\mu,B)=1\)、(2) 及 \(B=\epsilon r'\lambda+g b\)。定义 \(\bar x=\bar s(\mu-B H_h)\bmod C\)。它在 B 上单位；若 r 整除 \(\mu-BH_h\)，则 \(\mu h=B\bmod r\)，结合 \(Jh=r'\lambda\bmod r\) 给 \(b+\epsilon h j_0\equiv0\bmod r\)。乘 J 与 (2) 矛盾（\(r\nmid A\)），故 x 在整个 C 上单位，即便 r 的高次幂整除 B。第二条 (1) 在 C 上按定义成立，在 s 上按真 carrier 成立，因 \((C,s)=1\) 完成。第一条 (1) 整除 g 之后等价于
\((b+B D_1)(\mu-BH_h)\equiv-\epsilon A\bmod C\)。用 (2) 从左加右除**整数 B**后，只需
\[
 -\epsilon j_0 + D_1\mu-(b+B D_1)H_h\equiv0\bmod r.
\]
\(D_1=-\bar g\bmod r\)，乘 gh 遂正是原 r-carrier 的等价式。故新图与原 (1) 精确双向，而不是丢弃主 primitive 条件。若 \((A,B)=1\)，\((\mu,B)=1\) 由 (2) 本身已强制。

还可把这三整除写同一合数上的一条式：取 \(\tau_s=0(r),1(s)\)，令 \(U=r'\lambda+\epsilon g b\tau_s,\ V=\epsilon j_0+b H_h\)。则
\[
 UV\equiv-A\bmod |b|rs.
\]
这里 \((UV+A)/b=-J+r'\lambda H_h+\epsilon g\tau_s(\epsilon j_0+b H_h)\) 模 r、s 逐一消失，**无需** \((b,rs)=1\)；书写无意在合数模里面除 b。该式可用于后续真正签名 CRT 变换；单独写成大模 Kloosterman 不能推出通常小 gcd 增益。

## 2. 相同几何权的高 gcd 绝对估计

先按原小几何注保留有限 \(C\le A^{B_0}\)，远尾用普通 Weil/原小 Bessel。大几何 \(\mathcal X\ge A^\omega\) 已全付，任意固定小 \(\omega>0\) 可取；以下只用 \(0<\mathcal X\le A^\omega\)。在 \(\mathcal X\le1\)，真实完整权二或更高权 Bessel（或单独权二首项）归一导数 \(\ll_*\mathcal X\)，积分 \(\ll_*KY\mathcal X\)。Fourier 长度为 \(L_\lambda/\mathcal X,\ L_\mu/\mathcal X\)（到任意小幂扩窗，原无限尾先用 Fourier 衰减）。由 B dyad 和恒等
\(L_\lambda L_\mu=Ag/r'\)，\(|J|\ll_*L_\mu (GS^2/K)/\mathcal X\)，故
\[
 L_1\ll_*\frac{L_\lambda}{d_0\mathcal X}\frac K{GS^2},
 \qquad
 L_2\ll_*\frac{L_\mu}{G\mathcal X}\max(1,GS^2/K).
\tag{4}
\]
这里 \(L_1\) 是固定 b 后 \(\lambda'\) 的真区间，利用 \(B'=\epsilon r'\lambda'+g'b\) 与正 B 区间宽 \(C/S\)，\(L_2\) 是 **\(j_0\)** 的区间（已用 (2)），不是旧 j。面积 \(\ll_* A/(S\,d_0\mathcal X^2)\)。若 \(1\le\mathcal X\le A^\omega\)，原整数阶 \(J_\ell\) 容易用整圆积分 \(|J_\ell|\le1\) 及归一有限阶 \(O_j((1+\mathcal X)^j)\)，先把 Fourier 帽截在 \(O_*(L_\lambda),O_*(L_\mu)\)，不宣称 stationary。此时 \(C\) 变短，\(J\) 的上界改成 \(O_*(L_\mu\mathcal X GS^2/K)\)，所以 \(L_1\) 同 (4)，\(L_2\) 把 \(\mathcal X^{-1}\) 改 \(\mathcal X\)。面积 \(\ll_*A/(S d_0)\)。这两段中都没有频率同号要求；精确 carrier 和 r,s,t 恢复仍如旧（h 短，两个线性载体无零）。\(|b|\lesssim B_*\max(1,\mathcal X^{-1})\) 逐实际 b dyad，\(B_*=\sqrt{AY/K}\)，不加 \(|b|\) 的下界。

模 \(|b|\) 的真约束变为 \(\epsilon r'd_0\lambda' j_0\equiv-A\)。固定 \(a_1=(d_0,b)\)（则 \(a_1\mid A\)），模 \(b_1=b/a_1\) 约 \(d_0/a_1\) 的单位。再取 \(\delta_1=(\lambda',b_1)= (A,B)/a_1\) 由 (3) 和 \((d_0/a_1,b_1)=1\)；\(\delta_2=(A/(a_1\delta_1),|b_1|/\delta_1)\)。两抽取如原使余层 \(q=|b|/(a_1\delta_1\delta_2)\) 真单位，分子可含 \(\overline{d_0/a_1}\) 但对每个 b 的区间双曲估一致。该估主项至多
\(O_*[a_1 (L_1+\delta_1)(L_2+\delta_2)/|b|]\)，误差 \(O_*(\sqrt q)\)。当实际 \(b\) dyad \(|b|\asymp B_b\) 合计，因 \(a_1\delta_1\delta_2\mid b\)，真实主项上包
\[
 O_*\left(\frac{L_1 L_2}{\delta_1\delta_2}
         +L_1+L_2+1+(B_b/(a_1\delta_1\delta_2))^{3/2}\right).
\]
这里没有遗漏 \(a_1\) 增因：其 \(b\) 密度完整抵消。所有 \(d_0\mid g,\ a_1\mid d_0,\delta_1,\delta_2\mid A\) 标签仅除数级成本；固定非空真整数窗口的 +1 项已如原 exact corners，小几何至多长 \(\mathcal X^{-1}\)、过渡至多另长 \(A^\omega\)（本处可取 \(\omega\le .002\)，仍远小于原严格线性预算）。

若 \(d_0\ge A^\tau\)，主面积直接省 \(1/d_0\)。若 \((A,B)\ge A^\tau\)，分 \(d_0\ge A^{\tau/2}\) 或 \(d_0<A^{\tau/2}\)；后者 \(a_1\le d_0\) 使 \(\delta_1\ge A^{\tau/2}\)。两个分支主面积都至少 \(A^{-\tau/2}\)；并集可取不相交优先标记，因为绝对。单个原柜同真实首项的有限罩没引入未知相位。 
   
## 3. 归一与严格范围

乘原 Cauchy/Petersson 外因子照大、小几何稿：小 \(\mathcal X\) 的积分乘 \(1/(\sqrt{Q_1}C)\) 为 \(\sqrt{KY/A}\mathcal X^2\)，过渡是 \(\sqrt{KY/A}\mathcal X\)。原 \(g\) 的 \(1/g\) 和、\(O(S)\) 个真 \(r'\)、\(O_*(R)\) 个真 h、其余 prime 常数重数不变。大/小几何同一实际 \(E_{\rm err}=.008301\) 严格 \(B_*^{3/2}\) 余量；左右原 normalization 仍精确总消为 \(zK/(FS^2)\ll_*1\)。所以两个共同 gcd 主域的小 \(\mathcal X\) 归一 \(\ll_*A^{-\tau/2}+A^{-.008301}\mathcal X^{1/2}\)，过渡 \(\ll_*\mathcal X(A^{-\tau/2}+A^{-.008301})\)。取 \(\omega=\min(\tau/8,.001)\)，与已付大几何连起来，各给固定幂余量，允许取略小于 \(\omega\) 的最终指数。有限 C dyad 和 \(*\) 小幂先取比严格余量小；不混用不同正 W。低 gcd 通常过渡和权二首项小端仍真开放。
