# 短壳的第二条中心腿：原线性小提升到 .121

沿 [真正分母短壳](2026-12-16-first-box-physical-nonzero-lift-primitive-shell.md)
的原线性论证，只改变四异非整数斜率的估计。
令 \(D\le A^{.121}\)，记 \(Y=HS^2/N,\ X_0=S^3/N\)，
\(\alpha=H_0/H=A^{-.0027}\)。用 §1 原线性支付约分后一素数
的谱、§2 精确 \((\epsilon,t)\) Poisson 得真正分母表，
其 \(k\) 是四右素数单位且 \(k\ne0\)。仍用任意有界共同壳权
\(\omega_d\)，支持 \(0<|d|\asymp D\)，允许上端硬截。
不是未约分表的更强二次估计、不涉及 D8。

## 有号两短腿的 Cauchy

重复 [中心除数腿 §2](2026-12-16-first-box-physical-nonzero-lift-short-shell.md)
的同一四色、同一 \(\tau=p't'/S\) 和两个结构参数的光滑对数分离。
每共同 Fourier 模中，右素数的全部额外相位可分别归入各色，
Arch 权有任意阶剪切包络
\(w_*(x+kV\tau)\), 其中
\(w_*(y)=(1+y^2/X_0^2)^{-B}\)；实模积分有可积衰减，
且 \(p'\) 剩真实帽 \(G_{p'}(S\tau/p')S/p'\) 的一致
可积 \(\tau\) 包络。固定 \(\tau,k,\ell_1\) 和实模。
外腿 \(\sum_{p'}|B_{p'}(x)|\lesssim A^{o(1)}\) 只用在
\(x\ne0\)；真正 \(p'\nmid k\) 只是再删去素数。
原第一腿取有界点态除数界
\[
 \left|\sum_{\substack{p\text{ 第一色}\\p\nmid k}}
 G_p((S\tau-H\ell_1)/p)\,b_p
      \bigl(\mathbf1_{p\mid x+k\ell_1}-1/p\bigr)\right|
       \lesssim J_B(\tau-\ell_1/V)
\quad (x/k\notin\mathbb Z)
\]
（此处和下文容许 \(A^{o(1)}\)）；这里 \(b_p\) 仅为该模式的共同权。
**不**在第一步把整个 \(d\) 壳与这条点态腿相乘。
第二腿和第三腿各自保留符号：
\[
\begin{split}
 V_2(x;\ell_1)&=
   \sum_{\substack{q\text{ 第二色}\\q\nmid k}}\sum_{\ell}
       \omega_{\ell-\ell_1}\,b_{q,\ell}\,
              (\mathbf1_{q\mid x+k\ell}-1/q),\\
 V_3(x)&=
   \sum_{\substack{q'\text{ 第三色}\\q'\nmid k}}\sum_e
       \overline{\omega_e}\,b'_{q',e}\,
              (\mathbf1_{q'\mid x+ke}-1/q').
\end{split}
\]
\(b_{q,\ell}\) 与 \(b'_{q',e}\) 包含真 G 帽、相位及共轭，不依赖
\(x\)，模长 \(\ll1\)。即使 \(\ell_1\) 很大，第二腿的相对支撑
也在长度 \(O(D)\ll q\) 的区间，且 \(\ell\) 在模 \(q\) 互异；
并无绝对 \(\ell\) 大小对中心性的要求。
对每个真素数，均值严格为零，每周期均方严格等于
\[
 {1\over q}\sum_\ell|\omega_{\ell-\ell_1}b_{q,\ell}|^2
   -{1\over q^2}\left|\sum_\ell\omega_{\ell-\ell_1}b_{q,\ell}\right|^2
   \ \ll D/q .
\]
（第三腿同理。）不等非零 Fourier 频率相距 \(\gg S^{-2}\)；
对共同的正 \(x\) 包络 \(w_*\) 整数 Poisson，
\(X_0/S^2=S/N\ge A^{.00984}\)，非等频平方和任意小。
所以每条腿都有 \(\sum_x w_*(x+kV\tau)|V_i|^2\lesssim X_0D\)。
由 Cauchy，先在同一 \(x\) 窗对两腿得一范数乘积
\(\lesssim X_0D\)，再合第一腿
\(\sum_{\ell_1} J_B(\tau-\ell_1/V)\lesssim V\)。
非整斜率子集只放大到整个**非负**的二次包络，未塞进周期正交。
合 \(Y\)、可积实变量，得
\[
 (C^2H^3/S^3)\,Y\,X_0\,V\,D=S^5H^3D.                        \tag{1}
\]
这一步不必改变规格为 \(S^5H^3D^{3/2}\) 的旧分析中任何
精确的中心门、对数模或整数斜率。实际上未约分时，额外
\(v\mid k\) 只引进第三或第二腿一个变异素数
\(O(D^2/v)\ll D\) 的平方均值，但未约分的一共享有理主项
仍会堵住 .121。

## 所有其他尺度比较

再沿真正分母短壳原式逐项比较：
\(HD/S\le A^{-.02645}\)（用 \(H_0\) 时更小）、\(D/S\ll1,\ |k|<S^2\)，原三族整数斜率
有界 \(\lesssim NS^3(H^2+H^4)D^2\)，相对 (1) 最大
\(NH D/S^2\)；真正表 \(k=0\) 完全消去。原三异单谱混合
比较 §4 的成本
\(\lesssim\alpha^{-1}(S^4H^3+NS^3H^4+NS^3H^2)D^2
+C^2H^2D^2\)，最大相对比率由
\(\alpha^{-1}D/S,\ \alpha^{-1}NH D/S^2\) 控制。
这里 \(HD/S\ll1\)，原 W 的滑移及 \(\gamma\) 归一导数
依然成立。普通共享非有理支
\(\lesssim\alpha^{-1} S^3H^4D^2\) 也被 (1) 控制；
例外共享仍是 \(\alpha^{-1}C^2 SH^3D\)，同分母正对角和
去其倍数分别 \(\lesssim C^2SH^3D,\ C^2H^3D^2\)。
有理 \(a=0\) 完全由约分条件排除，故没有
\(C^2SH^3D^2\) 的原表误差。数值端点下
\(\alpha^{-1}D/S\le A^{-.17619}\)、
\(\alpha^{-1}NH D/S^2\le A^{-.03359}\)。
于是
\[
 \sum_c\|(L_{D,c}^{\rm pr})^\circ\|_F^2
   \lesssim S^5H^3D+\alpha^{-1}C^2SH^3D+C^2H^3D^2 .
\]
对真 \(E^\circ\) Cauchy 后平方归一比率依次不超过
\(A^{-.000895+o(1)},A^{-.018465+o(1)},A^{-.20035+o(1)}\)。
原线性约分谱 §1 的三个比率指数不超过
\(-.02512875,-.1739,-.163765\)。故 \(O(\log A)\)
个 dyadic 短壳后原 \(0<|d|\le A^{.121}\) 确实节省固定幂。
选任意足够小的共同 \(A^\varepsilon\) 尾伸缩（例如先取 \(\varepsilon<10^{-5}\)，再取足够高的 Schwartz 阶）；本节四异主项直接用正 Schwartz 包络，没有 \(\alpha^{-1}\) 或额外 \(A^\varepsilon\) 的固定损。频距的 \(S/N\) 和原混帽的 \(H_0\) 均为固定正幂，所有尾可任意低。余窗 \(A^{.121}<|d|\lesssim A^{o(1)}S/H_0\)、
原八素数 D8 都没付。

`check_first_box_nonzero_lift_two_short_legs.py` 检验短壳平移下
精确周期二次（含共轭相位），及各端点。

