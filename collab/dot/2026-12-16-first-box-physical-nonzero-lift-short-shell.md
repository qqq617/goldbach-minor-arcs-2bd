# 非零提升的短壳：保留一条有符号除数腿

这是原物理**线性**配对的小非零提升扩展，不是 Schatten \(S_4\)、
D8 单角剔除、或完整 \(p'\nmid k\) 的界。沿
[固定提升平均](2026-12-16-first-box-physical-schatten-nonzero-lift-aggregate.md) 的记号：
\(C=NS,\ V=S/H,\ \alpha=H_0/H=A^{-.0027}\)；
\(F_{d,c}\) 是一个非零行列式提升的物理角表，\({}^\circ\) 是两个单位
空间的去常数投影。高帽 \(\Phi_v\) 及其合法共同模式保留原系数，
\(G_v=\widehat\Phi_v(-\,\cdot)\)。任意有界共同短壳权
\(\omega_d\)（包含光滑窗和硬截断）支持 \(0<|d|\asymp D,\ 1\le D\le A^{.070}\)。
记 \(L_{D,c}=\sum_d\omega_d F_{d,c}\)。则
\[
 \sum_{c\in\mathcal C}\|L_{D,c}^{\circ}\|_F^2
 \ \lesssim\ S^5 H^3 D^{3/2}+C^2 S H^3 D^2
               +C^2 S H^3 D\,\alpha^{-1}.                    \tag{1}
\]
这里和下文所有 \(A^{o(1)}\) 吸收固定多项式除数损、可任意小
的 Schwartz 截尾幂和有限分离模。这比固定 \(d\) 的二次估计逐 \(d\)
三角强，但右素数单共享的有理碰撞仍只用 \(D^2\)，不能声称 .081。

## 1. 原归一、双对偶与完整包含排除

固定一个合法的原共同模式。原帽及素数系数只依赖右素数，角核在
实变量统一缩放后不另依赖外模 \(c\)；剩余 \(c/C\) 的共同光滑乘子
可并入后面的 \(c\) 权。下文不允许依物理位置的任意新权。
短壳权也可取复值；二角始终取 \(\omega_d\overline{\omega_e}\)。

对真模 \(c=ur\)，两边单位投影杀掉整个常数阵；因此 (1) 的左边
可由 \(\sum_c\sum_{z\bmod c}|L_{D,c}(z)-\operatorname{avg}_{z}L_{D,c}|^2\)
控制。这里只扣四舍五入前的**加性频率零桶**，并没有把物理
\(z=0\) 误作零桶。由非负性，扩大真 \(c\) 到全整数 \(c\)，取共同
非负 \(w(c/C)\) 紧支于正固定区间，在原 \(c\) 窗口上 \(w\ge1\)。
这里先保持 \(p,q\nmid c\)，然后才展开平方。第一 Poisson 是
\[
 F_{d,p,q,c}(z)={H\over q}\sum_n
  W_{p,q,d}\!\left({n\over Hq}\right)e_c(nz\overline{pq})e_q(nd\bar p),
\quad
 W_{p,q,d}(s)=\int G_p(t)\overline{G_q((pt-Hd)/q)}e(-st)\,dt .
\]
由原 \(\Phi_v\) 紧支和 \(G\) 的乘积，\(W\) 紧支于共同固定区间；
\(G\) 可用共同包络
\[
 J_B(t)=(1+|t|)^{-B}+\alpha(1+\alpha|t|)^{-B}.
\]
因此 \(|n|\ll SH\ll c,pq\)，以及 \(|W|\ll1,\ |\partial_s^a W|\ll_a
\alpha^{-a}\)，于所有 \(|d|\asymp D\) 一致。后者直接由 \(t^a\)
的绝对矩，不假定混帽振幅相等。

先取 \(p,q,p',q'\) 四异。令 \(M=p q q'\)，加性桶等式
\(n p'q'-n' p q=ca\)。如[全提升子支](2026-12-16-first-box-physical-nonzero-lift-triple-divisible.md)：
先按 \(n\bmod pq\) 完成，频率 \(h\)，再对 \(a\) 完成；
外因 \(cH^2/(qq')\cdot H/p\cdot HM/c=H^4\)，三局部
\(R_v=\ell_v\), \((\ell_p,\ell_q,\ell_{q'})=(h,h+d,e)\)，模
\(p,q,q'\) 分别是 \(\nu\equiv c\ell_v\bar p'\)。
用
\[
 \Omega_{h,d,e}(\xi)=\int W_{p,q,d}(s)
      \overline{W_{p',q',e}((p'/p)s-\xi)}e(-hHs/p)\,ds .
\]
\(c\) 的右素数互素指示作**全**包含排除 \(\epsilon\mid pqp'q'\)；
即便 \(\epsilon\) 含至少两个素因子时真实离散 \(c\)-和为空，
也使用其独立的恒等 Poisson 式，再精确合并。令
\(g=(\epsilon,M),\ \epsilon_1=\epsilon/g,\ c=\epsilon c_0,\ \nu=g\nu_0\)。
在 \(\nu_0\equiv c_0\epsilon_1R\bar p'\pmod{M/g}\) 上双 Poisson。
对偶整数 \(j,k\) 满足 \(p'j+\epsilon_1 k\ell_v=0\bmod v\) 对 \(v\nmid g\)。
先积分 \(\nu\)，得到 \(\Omega_{h,d,e}(kc/(HM))\) 和 \(c/H\)；
综合 \(dc_0\,d\nu_0\) 与指数 \(M/g\) 的格，剩密度
\(1/(\epsilon M)\)（等价地外因 \(H^3/(\epsilon M)\) 乘 \(c\,dc\)）。
再展开两 W，实 Fourier 配对强制 \(pt=p't'-Hh\)。设
\(x=p'j/\epsilon_1;\ \tau=p't'/S\)，共同实相位
\[
 e\!\left(-{c\over M}\left({x\over p'}+{k t'\over H}\right)\right).
\]
这说明删去 \(g\) 中的素因子只删其局部锁，**没有**改变实帽、
\(k\) 尺度或 \(\tau\) 点。故合全部 \(\epsilon\) 精确给
\[
 B_{p'}(x)=\mathbf1_{p'\mid x}-1/p',\qquad
 B_v(k,x,\ell)=\mathbf1_{v\mid x+k\ell}-1/v\quad(v=p,q,q').
\]
所得四异完整二次对每组素数为
\[
\begin{split}
 {H^3\over M}\sum_{k,x\in\mathbb Z}\int_{\mathbb R}
 &\overline{G_{p'}(t')}\,B_{p'}(x)
    \int c\,w(c/C)e\!\left(-{c\over M}
                         ({x\over p'}+{k t'\over H})\right)dc\\[-2mm]
 &\cdot \sum_{\ell_1,\ell_2,\ell_3\in\mathbb Z}
      \omega_{\ell_2-\ell_1}\,\overline{\omega_{\ell_3}}
 \prod_{i=1}^3 \left[G_{v_i}^{(i)}\!
             \left({S\tau-H\ell_i\over v_i}\right)
                  B_{v_i}(k,x,\ell_i)\right] dt',
                                                               \tag{2}
\end{split}
\]
其中 \((v_1,v_2,v_3)=(p,q,q')\)，第二 \(G\) 取共轭。
\(k\) 尺度 \(Y=HS^2/N\)，\(x\) 的剪切窗口
\(X_0=S^3/N\)，中心 \(-kV\tau\)。
准确地，在展开 \(\Omega\) 前紧支即给 \(|k|\le c_1Y\)，可在该
范围外乘一个对所有组通用的紧截断，故不是在已经展开的 (2) 中
用不受控绝对尾推断 \(k\) 的截止。

**零双格点。** 四异时 \(a=0\) 强制 \(n=n'=0\)（分母互素并且
分子比各分母短）。在每个 \(\epsilon\) 项，双零对偶未剪切前为
\[
 {H^3 C^2\over \epsilon M}\widehat{(t w)}(0)
                              \sum_h\Omega_{h,d,e}(0).
\]
对 \(h\) 反演，因 \(W\) 紧支、非零 \(s\)-栅格在 \(|s|\ge p/H\)，
\(\sum_h\Omega_{h,d,e}(0)=(p/H)W_{p,q,d}(0)
\overline{W_{p',q',e}(0)}\) 精确成立。与原去除零桶的系数一致，
但 \( \epsilon^{-1}\int c w(c/C)dc\) 与
\(\sum_{\epsilon\mid c}c w(c/C)\) 有离散差。
\(\epsilon=1\) 或单素数时 \(C/\epsilon\gg N\)，差由光滑 Poisson
任意低；\(\epsilon\) 多素数时实际离散和为空，总代价
\[
 \lesssim {C^2 H^2\over S^2}D^2
             \sum_{p,q,p',q'\ {\rm distinct}}
                 \sum_{\substack{\epsilon\mid pqp'q'\\\omega_{\rm arith}(\epsilon)\ge2}}
                       {1\over\epsilon}
 \lesssim C^2 H^2 D^2 .                                       \tag{3}
\]
这里 \(\omega_{\rm arith}(\epsilon)\) 是素因子数。因此可从 (2)
扣掉整个 \((k,x)=(0,0)\)；(3) 在 (1) 内。物理 \(z=0\) 没被
二次扣除，不需其贡献有额外估计。

## 2. 非整数斜率的有符号短腿

四角色独立等概染四种颜色后，在同一染色中各角色限在不同色，
再乘 \(4^4\) 取期望，精确维持四异掩码。换 \(\tau=p't'/S\) 后，
对 \(\log(M/S^3),\log(p'/S)\) 作共同光滑紧延拓及 Fourier 分离。
实 \(c\) 积分除 \(M\) 是
\[
 {C^2\over S^3}\,(M/S^3)^{-1}
 \widehat{(t w)}\!\left({S/p'\over M/S^3}{x+kV\tau\over X_0}\right).
\]
所有固定阶对数导数保有任意阶
\((1+|x+kV\tau|/X_0)^{-B}\) 的包络，故 Fourier 模系数可同时
给任意阶积分衰减和这条包络。每个三素数组共同模分入三右色集合。
\(p'\) 留 \(\overline{G_{p'}(S\tau/p')}S/p'\) 和一个模长一
的因子；其 \(\tau\) sup 包络可积。只有此时才能先完成三个
有号素数腿的求和，再使用 \(\sum_{p'}|B_{p'}(x)|\lesssim A^{o(1)}\)
于 \(x\ne0\)：指示部分用非零整数除数界，常数部分
\(\sum 1/p'\ll1\)。不存在对 \(x=0\) 的该主张。

取 \(k\ne0,\ x/k\notin\mathbb Z\)。前两腿配对，固定 \(\ell_1\)
后 \(\ell_2-\ell_1\) 只有 \(O(D)\) 个选择；每个
\(x+k\ell_i\ne0\) 可逐素数用除数界，常项以 \(\sum1/v\ll1\)
相同对待。由
\(\sum_\ell J_B(\tau-\ell/V)\ll V\)，前两腿合计
\(\lesssim VD\)，**第三腿仍带符号**。

固定 \(k,\tau\) 与实模式，第三腿为
\[
 \mathcal B(x)=\sum_{\substack{v\sim S\\v\text{ 第三色}}}
          \ \sum_{\ell\asymp\pm D} b_{v,\ell}
                   \big(\mathbf1_{v\mid x+k\ell}-1/v\big).
\]
\(b_{v,\ell}\) 独立 \(x\)、有界，含原帽、短壳和模因子。
固定 \(v\nmid k\) 各短 \(\ell\) 模 \(v\) 互异，均方模 \(v\)
严格等于
\(v^{-1}\sum_\ell|b_{v,\ell}|^2-v^{-2}|\sum_\ell b_{v,\ell}|^2
\ll D/v\)。若 \(v\mid k\)，均方至多 \(D^2/v\)，
而 \(0<|k|\le c_1Y<S^2\) 只容 \(O(1)\) 个这种素数，
\(D\ll S\)。不同素数的非零加性频率在圆上相距
\(\gg 1/S^2\)；同素数非同频至少 \(1/v\)。对共同的 \(x\)
光滑正包络 \((1+(x+kV\tau)^2/X_0^2)^{-B}\) 作整数 Poisson，
\(X_0/S^2=S/N\ge A^{.00984}\)，所有非等频合计任意小；
频数 \(\ll S^2\) 而系数至多多项式大。故
\[
       \sum_x (1+(x+kV\tau)^2/X_0^2)^{-B}|\mathcal B(x)|^2
                          \lesssim X_0 D.
\]
用整个正二次包络来界非整斜率的子集，Cauchy 得第三腿一范数
\(\lesssim X_0\sqrt D\)，并不把 \(x/k\) 条件放进周期 Parseval。
乘 \(Y\)、前两腿 \(VD\)、共同 \(C^2 H^3/S^3\) 及可积 \(\tau\)
包络，得 \(S^5H^3D^{3/2}\)。

## 3. 轴和整数斜率

可在取绝对后用 Schwartz 任意幂尾限
\(|\tau|\le A^\varepsilon/\alpha\),
\(|\ell_i|\le A^{2\varepsilon} V/\alpha\)，以及
\(|x+kV\tau|\le A^\varepsilon X_0\)；例如在三个 \(\ell_i\)
中截断 \(|\tau-\ell_i/V|\) 后，\(\ell_i\) 的限即成立。
这里 \(\varepsilon>0\) 可任意小；上节主项不为此付 \(\alpha^{-1}\)。
用 \(L_*=2 A^{2\varepsilon}V/\alpha\)，因 \(L_*\ll S\) 下列模内
零指示可按整数等式判定。

* \(k=0,\ x\ne0\)：三个锁都可用非零 \(x\) 的除数界；
  计 \(O(VD^2)\) 个加权 \(\ell\)，积分 \(O(1)\)，得
  \(\lesssim (C^2 H^3/S^3)X_0VD^2=N S^3H^2D^2\)。
* \(k\ne0,\ x=mk,\ |m|\le L_*\)：对 \(v\nmid k\) 只有
  \(\ell=-m\) 的指标部分可活跃。前两腿至多同时有一条取
  \(\ell_i=-m\)，因 \(\ell_2-\ell_1\ne0\)。其余常项的素数和
  \(O(1)\)，合计 \(\lesssim SD+VD\lesssim SD\)。
  若其中某角色 \(v\mid k\)，只有除数级的 \(v\)，其无约束
  \(\ell_i\) 的开销已同常项；第三腿也在这个例外下仅开销
  \(O(D)\)。因此第三腿至多
  \(O(D+S\mathbf1_{|m|\asymp D})\)。
  若 \(m\ne0\)，\(p'\mid mk\) 等价 \(p'\mid k\)，因为
  \(|m|<p'\)。总的 \(p',k\) 权对每个 \(m\ne0\) 是
  \(\ll\sum_{p'} (Y/p'+Y/p')\ll Y\)（\(k=0\) 已除）。
  \(\sum_{|m|\le L_*}(D+S\mathbf1_{|m|\asymp D})\ll SD\)。
  若 \(m=0\)，\(p'\) 权总 \(O(SY)\)，但第三腿只 \(O(D)\)
  （\(\ell_3\ne0\)）。均给
  \(\lesssim (C^2 H^3/S^3) S^2YD^2=N S^3 H^4D^2\)。
* \(k\ne0,\ x=mk,\ |m|>L_*\)：所有 \(m+\ell_i\ne0\)，
  三腿可用 \(k(m+\ell_i)\) 的除数界，合计 \(\lesssim VD^2\)。
  \(|k(m+V\tau)|\le A^\varepsilon X_0\) 在每个 \(k\) 立
  \(\lesssim1+A^\varepsilon X_0/|k|\) 个 \(m\)；
  \(mk\ne0\) 给 \(p'\) 权除数级，故合计
  \(\lesssim Y+X_0\lesssim X_0\)，同第一支。
以上归一于 \(S^5H^3D^{3/2}\) 的额外比率分别至多
\(N\sqrt D/(S^2 H)\) 或 \(N H\sqrt D/S^2\)，均有显著余量。

## 4. 真重叠布局

若同乘积 \(pq=p'q'\)，把两有序布局合并后以
\(|f_{p,q}+f_{q,p}|^2\le2(|f_{p,q}|^2+|f_{q,p}|^2)\)
（每个加性桶）控制这一相同乘积正项。固定有序布局，则 \(n=n'\)；
对 \(d\ne e\)，相位 \(e_q(n(d-e)\bar p)\) 的频率离整数
至少 \(1/q\)，因为 \(0<|d-e|\ll q\)；光滑 \(n\)-Poisson
非零距离 \(\gg H\) 个归一单位，损 \(\alpha^{-a}\) 在任意低尾
完全吸收。去掉 \(n=0\) 改每个 \(d,e\) 仅 \(O(1)\)，
可另留 \(C^2 H^2 D^2\)；相同 \(d\) 原 \(O(SH)\)
逐 \(p,q,d,c\)，给 \(C^2 S H^3 D\)。

只共享一素数，令 \(b=(pq,p'q')\)、\(B=pq/b,B'=p'q'/b\)；
\(nB'-n'B=ca\)，按 \(n\bmod B\) 完成，非零对偶由
\(K/B\asymp H\) 和 \(\alpha\) 的导数界给任意低尾。
有理 \(a=0\) 允许 \(n=B t,n'=B' t,\ |t|\ll H\)，
含非零 \(t\)，绝不能当零桶扣掉。这也正是双零对偶的尺度：
计 \(S^3\) 个素数构型、\(H\) 个有理分子、\(D^2\)
个提升对，乘 \(C^2 H^2/S^2\) 得
\(C^2 S H^3 D^2\)。以下展示其它对偶无更大成本；无需该主项
和原离散有理碰撞恰好相同（两者各可这样控制）。

各只共享布局，在 \(n\) 完成前把分子相位写成
\(e_{M}(caR\bar\pi)\) 乘一个实平滑偏移：
\[
\begin{array}{c|c|c|c|c}
\text{共享}&M&\pi&R\ \text{按两素因子顺序}&
                   \text{额外实相位}\\ \hline
p=p'& q q' &p&(d,e)&1\\
q=q'& p q &p'&(e-d,e)&e(n(d-e)/(pq))\\
p=q'& p q &p'&(e,d+e)&e(-n e/(pq)).
\end{array}
\]
第四种 \(q=p'\) 为最后一种交换两套后共轭。
第二种由 \(e_q(n(d-e)\bar p)=
e_p(-n(d-e)\bar q)e(n(d-e)/(pq))\)、\(n\equiv ca\,\bar p'\pmod p\)
得到；第三种用 \(n' q=n p'-ca\) 在模 \(p\)
消去 \(n'\)，再将 \(e_p(-n e\bar q)\) 互反至模 \(q\)。
这些实偏移归一 \(n\) 频率 \(O(HD/S)\ll1\)，在 \(n\) 完成
仍仅零对偶；\(\Omega\) 固定阶导数以混帽界 \(\alpha^{-a}\)
控制。去 \(n=n'=0\) 原非零桶每 \(d,e,c\) 只改 \(O(S^3)\)
个有界项，物理乘子后更小。

一般 \(d,e\) 不满足 \(d=e\) 或 \(d=-e\)，两系数
\(R_1,R_2\) 非零、互异、绝对值 \(O(D)\ll S\)。
此处只需最初包含排除 \(\epsilon=1\) 或一个右素数，
因为 \(c\asymp C<S^2/O(1)\)。同第 1 节与
[固定提升平均](2026-12-16-first-box-physical-schatten-nonzero-lift-aggregate.md)
作两维 Poisson。每项物理权
\(\lesssim C^2H^3/(S^2\epsilon)\)；
令 \(\epsilon_1=\epsilon/(\epsilon,M)\)，
\(0<|k|\ll H S/N\)（可先保留 \(k=0\) 见下），
\(|j|\lesssim A^\varepsilon \alpha^{-1}\epsilon_1 S/N\)。
相位偏移比混帽窗更小，或已计在消耗 \(\alpha^{-1}\) 的 \(j\) 窗；
此范围来自对 \(c\) 的统一导数
\(O_a(C^{-a}\alpha^{-a})\)，积分 \(c\asymp C\)，\(kC/(HM)=O(1)\)。
两素数锁 \(\pi j+\epsilon_1 R_i k=0\bmod v_i\)，仅在
\(\epsilon\) 去掉一个模内素数时少一锁。
对偶非零而 \(k=0\) 不可能：\(\epsilon_1=1\) 时
\(|j|\ll A^\varepsilon\alpha^{-1} S/N<S\)，至少一活跃锁；
\(\epsilon=\pi\) 时 \(M\mid j\)，而 \(|j|\ll
A^\varepsilon\alpha^{-1}S^2/N<M\)。
\(\epsilon_1=1,\ k\ne0\) 时若某被除数为零，由 \(0<|R_i|<\pi\)
得 \(\pi\mid k\)，不可能（\(|k|\ll HS/N\ll S\)）。
\(\epsilon=\pi\) 时除去 \(\pi\)，若 \(j+R_i k=0\)，另一锁迫
\(v_{i'}\mid k\)（两系数的差绝对在 \(0,S\)），亦不可能。
固定 \(\pi,j,k\) 遂以非零整数除数锁所有活跃素数；
每删一素数多 \(O(S)\) 选择，与 \(1/\epsilon\) 正好抵消，
或 \(\epsilon=\pi\) 的 \(j\) 窗多 \(\epsilon\)、同样抵消。
每 \(d,e\) 普通支 \(\lesssim\alpha^{-1} S^3 H^4\)，
合计 \(\alpha^{-1} S^3H^4D^2\) 在 (1) 内。

例外 \(d=e\) 或 \(d=-e\) 只有 \(O(D)\) 对。若两系数相同且非零，
固定 \(c,\pi\) 和原 \(a\)-Poisson 的 \(\nu\) 后两个右素数同为
\(\pi\nu-c R\ne0\) 的因子（\(\pi\nmid c\), \(0<|R|<\pi\)）。
若一系数为零，先压到单素数模；另一系数非零，钉该素数，
零系数素数额外 \(O(S)\) 个。前者 \(\nu\) 窗
\(\lesssim \alpha^{-1} C/H\)，后者
\(\lesssim \alpha^{-1} C/(HS)\)，均得逐 \(c\) 完成前因之外
\(\lesssim \alpha^{-1}S C/H\) 个配置，权 \(H^4\)；
合计 \(\lesssim C^2 S H^3 D\,\alpha^{-1}\)。
四个布局没有同时两零系数（\(d,e\ne0\)）。
这界与真正同乘积的正对角均已计在 (1)。

## 5. 原线性阈值与限制

真样本去重复列后 \(\sum_c\|E_c^\circ\|_F^2\lesssim CN\)，
原分母 \(\mathcal D=N^2S^3\)。由 (1) 对短壳的线性配对，
平方比至多
\[
 {H^3 D^{3/2}\over N^2}
       +{H^3 D^2\over S^2}
       +{H^3D\over \alpha S^2}.
\]
对 \(D\le A^{.070}\) 三项的最大指数分别为
\(-.016895,\ -.002165,\ -.069465\)。
用 \(O(\log A)\) 个 dyadic 壳切分，最上端可直接截断：上面的证明
只用了共同整数权 \(\omega_d\) 的有界性和支撑，从不在 \(d\) 作光滑
完成或微分。于是原线性 \(0<|d|\le A^{.070}\) 可付一个固定幂。
四异支独立可到 \(A^{.081}\)（\(-.000395\) 平方比），
但单共享有理碰撞的 \(D^2\) 不能由该支消去。
全大提升、单共享有理部分的进一步处理以及 D8 均保持开放。

`check_first_box_nonzero_lift_short_shell.py` 核全包含排除的
复合格锁、整数轴、第三腿精确局部二次、三个单共享相位与端点。

