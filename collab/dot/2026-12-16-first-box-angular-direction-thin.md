# 角窗高方向：短边矩形的非主特征估计

承 [带中心的 angular-cardinal 对偶](2026-12-16-first-box-angular-cardinal-direction-cut.md)。只在那一个精确中心图上支付以下高方向双 dyad：
\[
 |a|\asymp A_*,\quad d\asymp D_*,\quad
 X=\max(A_*,D_*),\quad Y=\min(A_*,D_*),\quad
 G=S^3/X,\qquad
 Y\le S\sqrt{NG/P}\,A^{-.0115}.
\]
\((a,d)=1,\ d>0\) 保留原样。这不是对旧 \(g\) 壳的重新命名；\(G\) 只标记约分方向盒的有效尺度。只考虑 \(1-\Omega\) 支持，故 \(G\ll N\)；按 sinc/平滑尾截真方向 \(|a|,d\ll S^3 A^\epsilon\) 后可令 \(G\gtrsim A^{-\epsilon}\)。下列矩形界逐固定 dyad 成立，任何依赖 \((a,d)\) 而与右素数无关的有界位置帽都可一起保留。这里只支付薄的一翼（两种长短边次序都适用），没有估平衡高方向。

## 1. 两个等价角窗写法及符号

取 \(D=\prod_i p_i\) 为四色右素数积，\(q=(u,d), v=u/q\)。中心图的精确核是
\[
 \sum_{\ell}\nu(\ell/P)\sum_h \widehat F_{a,d,D}(-h/u)
 \left[\mathbf1_{\ell D h\equiv A d\ (u)}
     -\frac{\mathbf1_{(u,h)=q}}{\varphi(v)}\right],\qquad
 F_{a,d,D}(g)=\int t\omega(t)e(-gaSt/D)\kappa_{\rm c}(-gdSt/D)\,dt .
\]
短 \(\ell\) 仍须 \((\ell,u)=1\)。\(v=1\) 整体零；否则 \(h=0\) 不出现。原四右帽的 \(p\nmid Ad\)、真 \(d>0\)、本原与位置门都留着。令 \(\hat\kappa_{\rm c}\) 支在 \(|s|\le M/2\)，M 固定且可足够大。先解 \(s\) 得
\[
 \widehat F_{a,d,D}(-h/u)=\frac{D}{Sd}
     \int \omega(t)\widehat\kappa_{\rm c}
        \!\left(-\frac a d+\frac{Dh}{uStd}\right)dt.
\]
若 \(d\gtrsim_M|a|\)，因 \(D\asymp S^4,u\asymp N\) 与 \(t\) 的原紧正支撑，这正是 \(G\) 乘依赖 \((a/X,d/X,u/N)\) 的光滑帽，归一变量 \(hG/N\)、\(\log(D/S^4)\)。若 \(|a|>M d\)，在完整 \(\hat\kappa_{\rm c}\) 积分中反解 \(t\)，精确为
\[
 \frac{D}{S|a|}\int
   \widehat\kappa_{\rm c}(s)\frac{t_s\omega(t_s)}{|1+ds/a|}\,ds,
 \qquad t_s=\frac{Dh}{uS(a+d s)}.
\]
于是同样有统一归一导数；此式非零须 \(h\) 与 \(a\) 同号。两种归一帽在 \(hG/N\) 上均有固定紧支撑，所用任意预定有限阶导数都统一（先选大的固定 M）。第一式不另强加 \(h\) 符号。在紧 log \(D/S^4\) 区间乘固定延拓并 Fourier 分离；第 \(\xi\) 模的 \(hG/N\) 导数及大小均 \(\ll_{j,B}(1+|\xi|)^{-B}\)，右第 \(p\) 色只添模长 1 的 \(p\) 对数相位。**先做这一次共同水平分离，再对 \(\ell,h\) 求和，再做右乘积 Cauchy**。角窗不是被任意包成脱离右层的正符号，也没有把 \(h\) 的真符号改掉。

## 2. 两条真短和与复合模数

在 \(v>1\) 的真中心核，把 \(h=q h'\)，除 \(q\) 后在 \(\mathbb Z_v^\times\) 上作非主特征展开
\[
 \frac{1}{\varphi(v)}\sum_{\chi\ne\chi_0}
   \chi(\ell h'D)\overline{\chi(A d/q)} .
\]
按 Dirichlet 特征惯例非单位 \(h'\) 取 0；\(q\mid d\) 保留，\(h'\ne0\)。固定 Fourier 模和 \(u,q,a,d,\chi\) 后，两条短和不含右标签：
1. \(\ell\) 长 \(P\)，保留 \((\ell,u)=1\)，即原非主 \(\chi\) 诱导至模 \(u\)。非主性由单位投影满射保持。转回本原特征，额外 Euler 互素门按 \(b\) 除数拆分，Dirichlet GRH 光滑和 \(\ll A^\epsilon\sqrt{P/b}\)，合计 \(\ll A^\epsilon\sqrt P\)。
2. \(h'\) 支持 \(|h'|\ll N/(qG)=H_*\)，实际权 \(\mathcal W_{u,a,d,\xi}(h'/H_*)\)。若 \(H_*\) 小于固定支撑常数的倒数则空，否则 \(H_*=O(1)\) 用有限整数数目。长时按真正负两半作非零整数 dyad；小 dyad 上归一导数不恶化，非主 GRH 同样可先诱导回本原、除额外 Euler 门。各 dyad 平方根合计 \(\ll A^\epsilon\sqrt{H_*}(1+|\xi|)^{-B}\)，不需要假设离 \(h'=0\) 有一个正比例距离。

含前面的 \(G\)，左包络 \(\ll A^\epsilon\sqrt{PNG/q}(1+|\xi|)^{-B}\)。长度 \(q,v\) 及其排除和 arch 标量只依赖 \(u,a,d\) 与已固定模式，不依赖右素数；\(\chi(D)\) 则完整分到四个实际右颜色（不改 \(\chi\) 的正负号或依位置重新定义右权）。

## 3. 两对稀疏字符的闭框预算

记 \(U=A_*D_*=XY\)。右表短尾先截到固定幂高度任意精度。所有真峰 \(a-dw\ne0\)：\(d>1\) 由本原性；若 \(d=1\)，高方向及 \(1-\Omega\) 迫 \(|a|\gtrsim S^3/N\gg V_0 A^\epsilon\)，所以公共短窗不含 \(w=a\)。定位置每枚右色因此逐短 \(w\) 用非零除数锁给 \(\sum_p|B_p|\ll A^\epsilon V,\ \sum_p|B_p|^2\ll A^\epsilon V\)（窄、宽两帽的 amplitude × width 都为 \(V\)）。固定 \(\xi\) 的水平分离只添有界右素数乘子。定一对颜色，\(Q=p_i p_j\) 唯一恢复该二枚素数，故配对系数 \(b_Q(a,d)\) 有 \(\sum_Q |b_Q|\ll V^2,\ \sum_Q|b_Q|^2\ll V^2\)，均可吸收小幂。

固定 \(q\) 作两对正 Cauchy，随后才把非主平方放至全体 \(\chi\bmod v\)。实际 \(u=qv\) 唯一，\(v\asymp N/q\)，且 \((Q,v)=1\)。完全正交中相同 \(Q\) 付至多 \(O(N/q)\) 个 \(v\)，不同 \(Q,Q'\) 只有非零整数 \(Q-Q'\) 的除数级个 \(v\)。保留 \(q\mid d\) 后，非空 \(d\)-dyad 上位置数 \(\ll U/q\)（若 \(q>D_*\) 只有常数倍边界或空），两个正平方各
\[
  \ll A^\epsilon (U/q)\big((N/q)V^2+V^4\big).
\]
不另乘变动右候选数，也不使用系数依赖 \(u\) 的假正交。乘共同左包络后，\(q\) 总和可由 \(\sum q^{-5/2},\sum q^{-3/2}\) 直接吸收。恢复归一 \(T_0=N^2S^4V^2\)，有
\[
 \frac{|\mathcal B|}{T_0}
 \lesssim A^\epsilon \sqrt{PG/N}\,\frac{XY}{S^4}
             (1+V^2/N)
 = A^\epsilon\,\frac{Y\sqrt P}{S\sqrt{NG}}\,(1+V^2/N).
\]
这里没有额外的射影地板项。闭框 \(z=\log_A N,\ \sigma=\log_A S,\ q_*=\log_A(PS)\) 下 \(V^2/N\) 指数 \(2-3z-2q_*\le .005350\)。给定阈值的归一指数最多 \(-.0115+.005350=-.006150\)，留足固定小幂。两种实际方向翼均付；当短边不够短时，上式不给余项的符号/幂估计。旧 balanced near-N 图的有号空白仍保留。

[有限核查](check_first_box_angular_direction_thin.py)已独立复跑：192 个角窗换元与符号、19,950 个精确商模掩码、111 个稀疏除数类及闭框角点。它不检验 GRH 或整体解析估计，未形式化为 Lean。
