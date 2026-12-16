# 长代表真倒数行：一色加权平方与双平方的重合支付

沿 [长代表](2026-12-16-first-box-physical-inverse-row-ramanujan-long-rep.md)，
取确定顶壳 \(D\gtrsim A^{.752}\)，固定原 \(g,n\)
和一个 \(k\sim J\lesssim A^{.0035}\)，分离的实模式。
这里给**一道实际左稀行上的加权一色 L2**，
进而付双平方中相同右对及恰共享一枚右素数的
全部项。不是给 #572 任意薄掩码加上密度；
四异的真正加权双平方仍未证。

记
\[
  X_0=\frac{N S^4}{D J},\qquad B_0=\frac{S^4}{D V J},
  \qquad V=S/H,\qquad {\cal V}=N X_0 B_0.
\]
顶壳 \(D\lesssim L\lesssim HS^2\)，故
允许顶部小幂伸缩时 \(X_0\asymp N S V/J\)、
\(B_0\asymp S/J\)；下面保留 \(D\) 的真比例，
不用独立最坏端点重复付这种伸缩。
真实一色表记
\[
 Z_i(u,\alpha,\beta)
    =\sum_{\substack{p\in\mathcal P_i\\p\nmid\beta}}
       \sum_{0<|a|\ll H} b_{p,a}
                  e_p(\epsilon_i a\alpha\overline{u\beta}).
\]
\(b_{p,a}\) 是真共同光滑帽及实际分离的
有界实模式；与这个表的 \(u,\alpha,\beta\) 无关。
固定原 \(g,n,k\) 下的真禁素数只删原列。
使用原路上的短 \(k\) 卷，所有右素数都比 k 大。
\(\alpha,\beta\) 是缩去 k 的本原坐标；
实模式盒可先取共同非负正罩及原 Schwartz 尾，
\(\beta\ne0\)，\(u\nmid \alpha gn k\)。
下面正扩大可以去掉全局 \((\alpha,\beta)=1\)，
但不把每个 p 的非单位表补成活项。

## 1. 主比例与中心

定义真正非负权
\[
 R_u(\alpha)=1_{u\nmid\alpha gn k}
      \sum_{\ell\ne0}\nu(\ell/P)
            1_{\ell k\alpha\equiv A\eta gn\ (u)} ,
\qquad
 F_u(\alpha)=R_u(\alpha)
              -1_{u\nmid\alpha gn k}\frac{P_\nu}{u-1}.
\]
这里 \(P_\nu=\sum_{\ell\ne0}\nu(\ell/P)\)，
原短 \(\ell\) 互异模 u 且均为单位。
目标加权一色总和满足
\[
     \sum_{u,\alpha,\beta}^{\rm true}
           R_u(\alpha)\,|Z_i|^2
         \lesssim {\cal V}\,S H\left(
               \frac PN+\frac{H J^2\sqrt P}{N^{3/2}}\right),    \tag{1}
\]
为避免正规化模糊，以下证明正扩大到原盒的
\(u\)-单位 \(\alpha\)，再在扩大后的矩写两分支：
不能把有号中心本身当作正扩大。
\(\alpha\sim X_0,|\beta|\lesssim B_0\)，含原尾；
\(\beta\) 的正负分开。允许任意足够小的 \(A^\epsilon\)。
第二项无须当作真负补偿项，
只以绝对值计 \(F_u\) 的有号矩贡献。

主比例 \(P_\nu/(u-1)\lesssim P/N\)。
若 \((\alpha,\beta)=1\) 未放宽，直接 #572 L2；
放宽后将 \(c=u|\beta|\)、\(\alpha=x+jc\)
写 \(x\) 为完整模 c 代表。因 \(u\nmid\alpha\)，
真正 \(x\ne0\bmod c\)；\(c\) 标签重数除数级。
在 \(|\beta|\sim B'\) 的倍段取
\(C'=N B'\)、\(O(1+X_0/C')\) 个 j。
互反将 \(Z_i\) 变成真物理逆元和，
附 \(a/v\) 方向的线性帽 \(e((\theta-j)a/v)\)
和 \(x/c\in[0,1]\) 的有界光滑实模式。
实际 #585 的非零类一色矩仍适用：
其 [#573](../codex/573-even-moments-for-integer-denominators.md)
单位和只要求有界联合 \(a,v\) 系数，
而 [#585](../codex/585-mixed-moments-off-the-zero-class.md)
的唯一点态 Poisson 在这个新线性帽上只是把
\(v\mid x-c b\ne0\) 的短 b 窗平移，
长度仍 \(\asymp S/H\)；\(j,\theta\) 多项式范围，
原尾按 Schwartz 留。这就是该 m1 证明的
合法线性相位版本，不假设所有强模式的 a 导数
仍有原大小。每个 j 用 \((C'^2+C'S)SH\)，
合倍段成本 \(\lesssim X_0(N B_0+S)SH\)，
而 \(N B_0\gg S\) 在此顶壳真实成立。
再乘 \(P/N\)，给 (1) 首项。

## 2. 在真实中心下完成 α

展开 \(|Z_i|^2\)。同 p 的两短频模数 p，
\(|a-a'|\ll H\)；不同 p,q 的模数 \(Q=pq\)，
其带号短分子 \(B=a q-a'p\)，
原 p,q 对各自真频率的系数独立；
\(B\ne0\) 且 \((B,Q)=1\)。
原右单位 \(p,q\nmid\beta\) 仍保持，
\(u\) 小于全部右素数，所以 \(u\nmid Q\)。
在每个 ℓ 真行选
\(\alpha_0\equiv A\eta gn/(k\ell)\bmod u\)，
写 \(\alpha=\alpha_0+u m\)。
在 m Poisson 后，整数频率 \(\nu\) 满足
\[
     \nu\beta\equiv B\bmod Q,\qquad
           |\nu|\lesssim A^\epsilon u Q/X_0\lesssim A^\epsilon H J .
\]
原前因 \(X_0/u\) 及公共实 Fourier 权。
\(\beta\ll A^\epsilon B_0\) 和
\((uQ/X_0) B_0\asymp Q/V\)，
\(|B|\ll HS\ll Q\) 迫 **无额外提升**：
\(\nu\beta=B\) 严格为整数等式。
原 Poisson 移位余相位合成
\[
 e_Q(\nu\alpha_0\bar u)e(-\nu\alpha_0/(uQ))
                                  =e_u(-\nu\alpha_0\bar Q).
\]
完整单位行平均以同一相位扣去，\(\nu=0\bmod u\)
时两侧精确相消；同 p 模数原频宽
\(u p/X_0\asymp J/V\ll1\)，全同 p 中心
只剩任意负幂的非零模式尾（\(\nu=0\) 已零）。
当 p,q 互异，真实 \(\nu\ne0\) 且短于
u、p、q；符号不影响任何真门或频率注入。

同一 \(\nu,Q\) 的右系数合所有 \(\beta,a,a'\)；
\(\nu\beta=a q-a'p\) 时，给定原 a，
\(\beta\bmod p\) 由单位 \(\nu\) 唯一确定，
\(|\beta|\lesssim A^\epsilon B_0\) 每类
\(O(1+B_0/S)\) 个代表（另付可控尾）；
随后 \(a'\) 按整数等式唯一。
故系数模长 \(\lesssim H(1+B_0/S)\)。
保留真频宽 \(R_\nu\asymp D J/S^2\)，
有序右 p,q 由 Q 恢复至多两种。其总平方
\(\lesssim S^2 H^2 R_\nu(1+B_0/S)^2\)。
这里给 \(B_0\) 稍宽于 \(S\) 留了明确安全项。

为跨 u 的 CRT 正规化，先在
\(\log(u/N)\) 作共同平滑 Fourier 分离；
\(\widehat W(\nu X_0/(uQ),\beta/B_0)\) 的
各阶模式导数统一快尾。每个实模式使 u 只乘
共同独立权，在右 \(Q,\nu,\beta\) 处带相应
共同系数（不改变上面短窗口或计数）。
\(1/u\) 因子同样提出 \(1/N\) 后并入此模式。
现在对每固定 \(\nu,\eta,g,n,k\)，真实左中心
\(\Psi_{u,\nu}(Q)\) 可从真的右 Q 延拓到整个
模 u 周期，在 \(u\mid Q\) 或 \(u\mid \nu gnk\)
补零。对单位 \(Q\) 作逆置换，完整周期
均值恰零、平均平方 \(\ll P\)；
来自原短 \(\nu(\ell/P)\) 在 inverse \(\ell\)
坐标的简单正交。光滑正宽 Q∼S²，
\(S²/N²\) 为固定正幂，互异 u,u′
的完整联合周期零，由 Poisson 尾任意小；
真正 u、模式系数均可保留。
这样左 Bessel 总二范数 \(\lesssim
S\sqrt{R_\nu N P}\)，与上右范数
\(S H\sqrt{R_\nu}(1+B_0/S)\) 做 Cauchy，
再乘 \(X_0/N\)。相对
\({\cal V}\,SH\) 即
\[
 \frac{D^2 V J^2\sqrt P}{S^5 N^{3/2}}(1+B_0/S)
     \lesssim \frac{H J^2\sqrt P}{N^{3/2}} .
\]
确实以前因中的 \(D^2 V/S^5
  = H(D/(HS^2))^2\)，以及
\(1+B_0/S\ll HS^2/D\)，可统一掉顶壳
剩余固定倍率，不损吸收角落。
最大指数 \(-.1441325\)。
所有只有实际左右合计后的 Cauchy
才用正扩大，没有擅自给右帽加素数 GRH。

## 3. 对两色加权双平方的用法

令两色 p、q 不交，分别展开
\(\sum R_u(\alpha)|Z_1 Z_2|^2\)。
若第一色 p 相同，整块点态为
\(\sum_p|Z_p|^2 |Z_2|^2\)，
由真正 \(u\nmid\alpha\) 的非整斜率点态
\(\sum_p|Z_p|^2\lesssim SH\)；
故用 (1) 便得密度 \(P/N+O(A^{-.14413})\)。
另一色相同同理；恰共享只须把共同双对角作
同一正估计后有限包含排除。
这里工作于**原短非零频率表**；
不把 β 轴零模补出的额外高频误当作原 a 帽。
若需纯 0M 表，长期代表注中的 ≥1 M
可从原目标另行先付，右重叠核仍由真实表处理。
余下两色都不等则四枚右素数全异；
它的 \(\nu\beta=B\) 仍无提升，但
\(\nu\) 长升到 \(HS^2\)，本注不提供
有用的中心估计或整行闭合。

有限脚本核 \(\nu\beta=B\) 的两种相位写法
与八角落归一化，不代替解析 Bessel 步骤。

