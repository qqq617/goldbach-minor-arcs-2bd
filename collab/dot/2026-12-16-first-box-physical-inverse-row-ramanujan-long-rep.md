# 真行长代表的 Ramanujan 换长及顶部低 k 归约

沿 [完整 j 的非零 Ramanujan](2026-12-16-first-box-physical-inverse-row-ramanujan-nonzero.md)
和 [旧双 Poisson、同壳物理 x=0](2026-12-16-first-box-physical-inverse-row-ramanujan-thin-beta.md)。
保留全部原 \(j=X/(p'g)\)、真实同权左中心、
共同光滑 \(K\sim L,g\sim G,d\sim D\) 壳及原
\(b>1\)。\(n=b/d,\ K=\eta gdn\)。
此处用**新的**长代表窗给同一完整 \(x\bmod d\)
选不同实代表；不是给旧短代表的对偶和再加一块
掩码。旧图上的各削去不自动传到这张图，或反之。

在新图上：
* 对 \(D\gtrsim A^{.752}\)，全四色不取 β 零模
  也可付每个对偶 \(k\gtrsim A^{.0035}\) 的整壳。
* 对 \(D\gtrsim A^{.686}\)，至少一个
  [射影 β 零模](2026-12-16-first-box-physical-inverse-row-dual-beta-means.md)
  的四项展开类可付，不要求 \(k\) 大。
* 顶部实际未付的是极低对偶 k 的稠密 β、全四
  色非零模式。在 \(D\asymp H S^2,\ k\asymp1\)
  处下述整体正界仅剩 \(H^2/S\) 之缺口；
  非真正带中心的 ℓ 稀疏密度并未被证明已传到
  四色联合矩。不是 D8 结论。

## 1. 完整原 x 的准确长代表

仍先加/减前注已付的**同壳物理 \(x=0\bmod d\)**。
就是原 Ramanujan \(b=|K|/g\) 后的 x 完整模 d，
并非可任意补点的非零 x 剩余。
写 \(W=S/H=V\)，取固定非负
\(w_0\in C_c^\infty(\mathbb R)\)，\(\int w_0>0\)。
在大 \(A\) 的实际 \(W\to\infty\) 上置
\[
       E_W(t)=\sum_{j\in\mathbb Z} w_0((t+j)/W),\qquad
       \rho_W(t)=w_0(t/W)/E_W(t).
\]
\(E_W\) 为正的 1-周期函数，且
\(\sum_j \rho_W(t+j)=1\) **严格成立**，
所以原完整 x 模 d 恰可换为所有整数 x
乘 \(\rho_W(x/d)\)。
由 Poisson
\[
 E_W(t)=W\sum_{h\in\mathbb Z}\widehat w_0(W h)e(ht).
\]
在 \(z=t/W\) 上逐阶微分，
\(E_W(Wz)/W=\int w_0+O_B(W^{-B})\)
同时具有各固定阶 \(O_B(W^{-B})\) 的非常数尾，
任取 B；因微分仅添 \((Wh)^m\)。
故 \(W\rho_W(t)\) 看作 \(t/W\) 的函数
是有统一各阶界的固定紧支帽。
在 \(s=d/D\) 处于固定正紧支，实坐标
\(y=x/(D W)\) 时 \(t/W=y/s\)，同样统一。
这个分母不把任何额外的 \(W\) 亏损塞进
实 Fourier 模。原 \(K,g,b\) 的共同平滑窗
均已在原侧保持。

用真实右模 \(Q=\prod_i p_i\) 和不同角色符号
\(\epsilon_i\)，记
\(\zeta=(S^3/L)\sum_i\epsilon_i a_i/p_i\)。
完整 j 返回的第四短帽及 \(r=B/K\) 实变换
保持 \(|K|\lesssim HS^2\)、\(|B|\asymp S L\)。
原实权如前注在 \(\log(Q/S^4),\zeta,d/D\)
的固定有界区；互反余相位这次为
\[
         e\!\left((y/s)\,W L\zeta/S^3\right).
\]
因 \(W L/S^3\lesssim1\)，对 \(s,y,\zeta,\log(Q/S^4)\)
的共同有限/任意固定阶导数没有幂损。
故仍可分离 \(\zeta,\log(Q/S^4)\) 的实模式，
右每色系数与 \(u,d,x\) 无关，只加对应 bounded
实相位和对数因子。不能把原完整 j 的 K 短支撑
误当作任意 j 切后的支撑。

物理两轴尺度 \(D,D W\)，权额外 \(1/W\)，
故在 \(uQ,Q\) 周期的 Poisson 前因仍是
\(D^2/(uQ)\)，并非 \(D^2 W/(uQ)\)。
前注的真有限 Gauss 乘积不改：
右 \(Q Z_Q(\beta,-\alpha\bar u)\) 与左
\(\tau(\chi)\bar\chi(\alpha)\chi(Q)\)，
跟原 \(\bar\chi(Q)\) 及同权左系数合并，
仍给精确
\[
   \frac{D^2}{Q}
      \widehat W_\ast\!\left(\frac{D\alpha}{uQ},
                                 \frac{D W\beta}{Q}\right)
      Z_Q(\beta,-\alpha\bar u)\,
      1_{u\nmid\alpha gn}
       \sum_\ell\nu(\ell/P)
          \left(1_{\ell\alpha\equiv A\eta gn\ (u)}
                                         -\frac1{u-1}\right).
\]
另乘原外 \(S/L\)、\(\mu(n)\) 和实模式。
余 \(\widehat W_\ast\) 在两共同比例下
任意阶 Schwartz；把 \(Q/S^4\) 的实层再分离，
两个轴尺度现在是
\[
             X=N S^4/D,\qquad B_*=S^4/(D W).
\]
旧 β 轴长 \(S^4/D\) 被短了 W 倍，α 不变。
因实际粗零 \(\beta=0\) 由完整右表为零，
\(\alpha=0\) 由真 u 单位为零，
下文的分支不在这些原点增添有号项。

## 2. 对偶 k 壳的真实左同余联合计数

令 \(k=(|\alpha|,|\beta|)\sim J\)，
\(\alpha=k\alpha_0,\ \beta=k\beta_0\)；
\((|\alpha_0|,|\beta_0|)=1\)，
\(u\nmid\alpha_0gn\) 才非零。
在真实盒上 \(c=u|\beta_0|>0\)，
\((c,\alpha_0)=1\)，\(\beta_0\) 符号分开。
α、β 两约分尺度
\[
         X_0=X/J,\qquad B_0=B_*/J,\qquad
         \mathcal V=N X_0 B_0
                     =\frac{N^2 S^8}{D^2 W J^2}.
\]
非零 \(\beta_0\) 和实快速尾允许
\(J\lesssim A^\epsilon B_*\)；极近边界保留
\(1+B_0\) 与 \(N(1+B_0)W\) 盒，最多任意小幂损，
绝不加入 \(\beta_0=0\)。
联合实模式可以固定后先把其系数包在与 \(k/J\)
一致的 \((\alpha_0/X_0,\beta_0/B_0)\) 快尾之下；
右色模式不因此依赖 k、u 或这两坐标。

固定真实 \(u,\alpha_0,g,n\)。
在整条正锁 \(\ell k\equiv A\eta gn\,\bar\alpha_0(u)\)
上，普通非零整数 \(\ell k\) 绝对值 \(\ll P J\)。
其余类为单位，因此只有
\(O(1+PJ/N)\) 个整数乘积，
每个乘积只给除数级 \((\ell,k)\)，
双符号和原有界左帽俱可留。
负均值整条的绝对量也只 \(\ll PJ/N\)；
非单位 k 在正锁原自动零，负支原门也可保留。
所以完整 k 壳同权合取**绝对上界**时可用
\[
                      1+PJ/N                                      \tag{1}
\]
的共同左质量；不是逐 k 用 \(P\)，也不把
任意 \(\ell\)-依赖 k 的新权放进右体积。
这一步不要求 k＞u 或用任何字符平方根。
对 \(J\ll S\) 右部完全与 k 同质独立；
一般 k 只删每色 \(v\mid k\) 的除数级几个列，
每列 \(\ll H\)，故在原横向有号和之后
\(|Z_i^{(k)}|\le |Z_i|+A^\epsilon H\)。
这个统一的 k-自由 majorant 可以和 (1)
同用；不能把原右素数逐个绝对求和。
对非整数斜率 \(-\alpha_0/(u\beta_0)\)
（\(u\nmid\alpha_0\) 强制），另外仍有
\(|Z_i|+A^\epsilon H\lesssim S\)。

原 \(g,n\) 盒数 \(\ll L/D\)，原外因
\((S/L)(D^2/S^4)\)。
对 \((c,\alpha_0)\) 的实际本原方向，
\(c=u|\beta_0|\) 的分解重数为除数级。
用 [#572 原本原矩](2026-12-16-first-box-physical-inverse-row-ramanujan-dual-gcd-projective.md)
的行列式 1 形变，长宽 \(X_0,N B_0\) 的
矩形以 \(\mathcal V\) 作面积，
一色 L2/L4 分别
\(\mathcal V\,SH(1+S^2/\mathcal V)\) 和
\(\mathcal V\,(SH)^2(1+S^4/\mathcal V)\)
作总二/四次上界，\(O(H)\) 点态添项不劣。
这是原真实本原 support 上的正矩用法。

## 3. 两个整壳界及顶部范围

四个 L4 给，除以 \(N^2S^5\)，
\[
 \boxed{\left(\frac{S H^3}{D J^2}
                 +\frac{D H^2}{N^2 S^2}\right)
                               (1+PJ/N).}                      \tag{2}
\]
两色 L2、另两色保留 \(S\) 点态得到
\[
 \boxed{\left(\frac{S^2 H^2}{D J^2}
                 +\frac{D H}{N^2 S^3}\right)
                               (1+PJ/N).}                      \tag{3}
\]
原归一的一致写法是
\(\frac1{D W J^2}\) 乘四表的平均预算
及 (1)；因子 \(J\) **未**重复乘回。
尾和有限四色/符号依旧任意小幂。

在 \(D\gtrsim A^{.752}\)、
\(A^{.0035}\lesssim J\lesssim A^{.149}\)
用 (2)。四个相对最大指数分别至多
\[
           -.000610,\quad -.024845,\quad -.121895,\quad -.000630.
\]
其中首项由 \(\sigma+3h-.752-.007\)；
末项由 \(D\lesssim HS^2,J\lesssim A^{.149}\) 给
\(2\sigma+4q-3+.149\)。
在剩下 \(J\gtrsim A^{.149}\) 改用 (3)；
\(J\lesssim A^\epsilon S^4/(D W)\lesssim A^{.30129+\epsilon}\)。
四项至多 \(-.14416,-.022895,-.574815,-.302265\)，
均是原角落共同参数（用简单上界相加亦可）。
故顶部 D 的长图内全部 \(k\gtrsim A^{.0035}\)
可付，不是旧短图同名截点。
在 \(D\asymp HS^2,J\asymp1\)，(2) 主项
为 \(H^2/S\le A^{.005285}\)，还没有得到所需
负幂；(1) 此时只给常数，不能误换成 P/N。

## 4. 一枚以上射影 β 零模的真实支

用 [旧图至少两个零模](2026-12-16-first-box-physical-inverse-row-dual-beta-means.md)
的恰当本原分解 \(M_v\) 与余项，
两者的 infinity 取值不变，原门仍先剔 \(v\mid n\)、
\(v\mid k\) 再在四色中分解。
原 \(k\)-条件非零表的遗漏 v 同样可以上界为
一色有号和 \(+O(H)\)。每个 M 色的真非零
\(\alpha_0\) 点态合值 \(\lesssim H\)；
其余三色选 L2,L4,L4（额外 M 可当普通本原色，
不丢），矩矩形仍是 \(\mathcal V\)。
这次甚至只需逐 k 左 sup \(\ll1\)（单位
\(\alpha_0\) 决定唯一短 \(\ell\)），不需要 (1)。
恢复 \(O(J)\) 个 k 后成本
\[
 \frac{S^{3/2}H^{5/2}}{D W J}
                 (1+S/\sqrt{\mathcal V})(1+S^2/\sqrt{\mathcal V}).
\]
首项为 \(S^{1/2}H^{7/2}/(D J)\)，
在 \(D\gtrsim A^{.686}\) 最坏
\(.684665-.686=-.001335\)。
第二、第三展开项分别至多 \(H^3/(N S)\)、
\(H^{7/2}/(N^2\sqrt S)\)，由 \(DJ\lesssim S^4/W\)，最大指数精确为
\(-.13203,-.19562\)。
因此在新图中 1/2/3/4 M 的有限布置均付，
不再要求旧图的两枚 M；**0 M 的四异稠密小 k 不付**。
没有把这些新代表里的 β 轴投影逐点等同旧代表，
也没有推断原始任意 x/j 掩码或 D8。

## 5. 联合 \(D,J\) 的无针与有针整壳窗口

同一个长代表证明也允许在原固定 \(K\sim L\) 壳选择 \(W=S^3/L\ge V\)（容许尺度常数），因为 \(\zeta\) 已经是原无量纲实模，此时 \(WL/S^3=1\)。归一、物理同壳 \(x=0\) 付款、\(\rho_W\) 分母导数、有限 Gauss 与 \(k\)-共同左质量均不变；只把 \(\beta_0\) 帽换为 \(S^4/(DWJ)\)。记 \(M=L/D\)。四 \(L^4\) 与两 \(L^2\) 分别给
\[
 \left(\frac{H^2 M}{S J^2}+\frac{D H^2}{N^2 S^2}\right)(1+PJ/N),
 \qquad
 \left(\frac{H M}{J^2}+\frac{D H}{N^2 S^3}\right)(1+PJ/N).
\]
同前仍只在原非零 \(\beta_0\) 的有效帽内取 \(J\lesssim S M\)，极尾另付；若 \(k\) 含一枚右素数，统一把对应列的绝对遗漏 \(O(A^\epsilon H)\) 加入有号色表后的上界，不假装右单位条件独立于 \(k\)。

若 \(D J\le A^{.902}\)，四 \(L^4\) 的两地板项分别至多 \(A^{-.121895}\)、\(A^{-.00034}\)。两主要项在
\[
             J\ge A^{.003}\sqrt M,\qquad J\ge A^{-.0215} M
\]
时分别最多 \(-.000715,-.00095\) 指数。若 \(DJ\ge A^{.902}\)，则两 \(L^2\) 式已经足够：主要混合项 \(HL P/(NDJ)\) 的指数至多 \(-.023895\)，不带 \(P J/N\) 的主要项用 \(D\le L\le HS^2\) 也至多 \(-.145055\)；地板同上相应更小。这个联合壳补充不把当 \(M,J\asymp1\) 的顶部缺口换成已证结论：那里全四色仍只有 \(H^2/S\) 的粗界，需真正的联合密度或消号。
