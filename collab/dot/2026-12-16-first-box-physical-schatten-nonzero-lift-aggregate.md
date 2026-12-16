# 非零提升角：固定行列式的全模数平均二次界

沿 [非零提升的 Fourier 切片](2026-12-16-first-box-physical-schatten-nonzero-lift-slices.md) 和
[中心差的局部导子](2026-12-16-first-box-physical-schatten-centered-levels.md)。
对每个固定 \(0<|d|\lesssim A^\varepsilon S/H_0\)，下文证明投影角表
在**全模数合计**上的 Frobenius 二次界
\[
                         \sum_{c\in\mathcal C}\|F_{d,c}^\circ\|_F^2
                                    \lesssim S^5H^3 .           \tag{1}
\]
包含两帽尺度任意混配、两右素数位次的重叠。证明不在 \(d\) 或每个 \(c\)
取上确界，也不是 \(S_4\) 四次界。其直接线性推论为原物理配对可支付
\(0<|d|\le A^{.06}\) 的小提升差；它**不是**当前八素数迹的角剔除定理。

## 1. 正性扩大与常用形状

如前注，单角两尺度 \(L_p,L_q\in\{H,H_0\}\)，\(L=\max(L_p,L_q)\)、
\(K=LS,\ V_L=S/L\)。按实际 Poisson，
\[
 F_{d,c}(X)=\frac{L_{\min}}S\sum_{p\ne q,\ p,q\nmid c}
      \sum_n W_{p,q,d}(n/K)\,e_c(nX/(pq))\,e_q(nd\bar p).
\]
\(1/(pq)\) 在相位中表示模 \(c\) 逆；\(S/q\) 入帽。选择原频率紧支光滑帽
（或先作任意精度的平滑尾），\(n\) 支持 \(O(K)\ll c\)。
若靠 \(\widehat\phi_p\) 的实尺度较大 \(L_p=L\)，统一 Schwartz 直接成立。
若 \(L_q=L>L_p\)，在第一次 Poisson 的实变量 \(t=Lh_p/c\) 先移
\(t_0=Ld/p\)，得到
\[
                  W_{p,q,d}(n/K)
                        =e(-dn/(pq))\,\widetilde W_{p,q,d}(n/K).
\]
移位后 \(\widetilde W\) 的固定阶 Schwartz 半范数一致（\(|d|\lesssim A^\varepsilon S/H_0\)
的大伸缩按尾控制）；核心是较窄 hat 在 \(t-t_0\)，另一 hat 的中心尺度
\((L_p/p)d\ll A^\varepsilon\)。所以当二次配对写
\(nD'-n'D=ca\)，\(D=pq,D'=p'q'\)，额外相位为
\(e(-d c a/(D D'))\)，只移后来的 \(a\)-Poisson，且 \(n\)-完成长度
仍 \(h\lesssim A^\varepsilon V_L\)，不损 \(H/H_0\) 在这一步。

物理单位投影用 primitive Gauss，然后**正性**扩大到所有非零加性桶
（包括非单位类但不含零），如前注。定义
\[
 E_d(c)=\sum_{b\bmod c,\ b\ne0}
   \left| \sum_{p,q,n:\ n\overline{pq}=b(c)}
           b_{p,q;n}\,e_q(n d\bar p)\right|^2 ,
\]
其中 \(b_{p,q;n}=W_{p,q,d}(n/K)\)，仍须 \(p,q\nmid c\)。
于是 \(\|F_{d,c}^\circ\|_F^2\le c(L_{\min}/S)^2 E_d(c)\)。
该上界只依赖 \(c\)，外层原真素数乘积可以**在此非负层**用
支持 \(c\asymp C\)、覆盖原区间的非负共同光滑权 \(w(c/C)\ge1\)
扩大到所有整数 \(c\)。原共同帽和素数系数已预先固定（允许在合法共同分离
模式中分别工作），固定 \(d\) 的实帽在取 \(t=L h_p/c\) 后不另依赖
\(c\)；剩余 \(c/C\) 依赖只有平滑窗口、比例及已显示的线性剪切，
均可用统一 Schwartz 半范数控制。这是每个 \(d\) 的正性上界，
不是在原 D8 有号迹内把真素数换成整数，也未准许任意 \(c\)-位置权。

## 2. 四异峰：在 \(c,\nu\) 同时 Poisson

取 \(E_d(c)\) 展开的四个右素数互异部分（下面单独处理重叠）。
如[前注](2026-12-16-first-box-physical-schatten-nonzero-lift-slices.md)，
先作 \(n\)-完成再作 \(a\)-完成：\(nD'-n'D=ca\)，
\(A_1=KS^2/c\)，\(a=0\) 因非零桶及 \((D,D')=1\) 根本不可能。
正常 \(h\ne0,-d\) 有 \(M=p q q'\) 与
\(R\equiv h(p),h+d(q),d(q')\)，\(R\) 单位。
于是每个对应项的核心为
\[
  \frac K D \left[
     A_1 \sum_{\nu\equiv c R\bar p'\ (M)}
              \widehat\Omega_h\!\left(A_1(\nu-\eta(c))/M\right)
             - \Omega_h(0)\right],
       \quad \eta(c)=0\ \text{或}\ c d/p'.                       \tag{2}
\]
符号约定从 \(a\) Fourier 可统一反转 \(\nu\)；\(\Omega_h\) 同时相应变换。
\(\eta\) 来自第 1 节的两尺度实相位：\(D D'=M p'\)。
原 Schwartz 包络随 \(h/V_L\) 快衰减，且依赖 \(c/C\) 光滑
（实际 Poisson 帽可选本身不依赖 \(c\)，其余只是比例尺度）。
置 \(T=M/A_1\asymp C S/K\)。

先对 \(c\) 与四右素数互素的条件包含排除。因为 \(C=NS\ll S^2\)，
\(c\asymp C\) 不含两枚 \(S\)-规模素数乘积，只需
\(\varepsilon\in\{1,p,q,p',q'\}\)。令 \(g=(\varepsilon,M)\)、
\(\varepsilon_1=\varepsilon/g,\ M'=M/g\)，
\(c=\varepsilon c_0,\ \nu=g\nu_0\)；后一可行性由原同余强制。
于是
\(\nu_0\equiv c_0\varepsilon_1 R\bar p'\bmod M'\)。
在该二维格 Poisson，零对偶用先对 \(\nu_0\) 积分，给
\(\Omega_h(0)\cdot \varepsilon^{-1}\int w(c/C)\,dc\)
乘 \(K/D\)：平移 \(\eta(c)\) 不改积分，\(A_1\) 与 \(T\) 恰抵消。
与 (2) 中相同 \(\varepsilon\) 的离散 \(c\)-和之差，因 \(C/\varepsilon\gg1\)
再对 \(c\) 作平滑 Poisson 后是任意低阶别名。
这在每个 \(h\) 取消人工零桶，不依赖右素数分布渐近。

非零对偶整数 \((j,k)\) 满足
\[
 p'j+\varepsilon_1 R k\equiv0\bmod M',\quad
 |k|\lesssim A^\varepsilon A_1,\quad
 |j+\zeta\,\varepsilon_1 d k/p'|
         \lesssim A^\varepsilon\,\varepsilon_1 M/C ,
                                                               \tag{3}
\]
\(\zeta=0\) 或 1，取决于是否有实剪切（整体相位翻号时相应换号）。
固定 \(p',k\) 后 \(j\) 在上述长度的区间，**同一个**整数中心不重要。
\(k=0\) 强制 \(j=0\)；\(j=0\) 同理除非无剪切地已剪掉的外尾，
因实际短界（单素数 \(\varepsilon\) 后 \(M'\gg A_1\)）且局部均单位。
精确地只需排除 \((j,k)=(0,0)\)，在 \(j=0\) 分支由 k 的短界同样推出。
每个 Poisson 完成项权
\[
              \lesssim A^{o(1)}\frac{K^2}{c}\frac{CT}{\varepsilon M}
                       \asymp A^{o(1)}\,\frac{KC}{\varepsilon S^2}.
                                                               \tag{4}
\]
这些尺度可在 \(c\asymp C\) 固定共同归一，
剪切后对 \(c\) 导数不再带 \(d/V_L\) 的额外大因子；
余下 Schwartz 导数来自实际帽共同尺度与 \(h/V_L\)。
对 (3) 之外的尾由同一 Schwartz 成本回收。

### 除数计数

先不计 \(h=d\) 这个单频，留给前注逐 \(h\) 固定 \(c\) 的 \(\ll S^2K\)。
不同的系数 \(h,h+d,d\) 之差均非零且 \(\ll A^\varepsilon S/H_0<S\)。
固定 \(p',j,k\)，仍在模 \(M'\) 的每个右素数锁住
\[
                     p'j+\varepsilon_1 t k,\qquad
                            t\in\{h,h+d,d\}
\]
中的相应值。若 \(\varepsilon_1=1\) 且某值零，因 \(0<|t|<p'\)
有 \(p'\mid k\)，写 \(k=p'k_0,\ |k_0|\ll K S/(C) \ll S\)。
至少两个不同系数的活跃素数留在模 \(M'\)（仅删了一枚），
另一个便迫其素数整除 \(k_0\)，矛盾。
若 \(\varepsilon=p'\)，约去 \(p'\) 后第一项为 \(j+t k\)。
若一个为零，另两个不同系数迫两个互异 \(S\) 素数整除 \(k\)，
但 \(0<|k|\ll K S^2/C\ll S^2\)，仍矛盾。
因此除去已付单频，所有活跃的被除数非零；每个右素数均除数级可选。

\(p'\) 至多 \(S\) 个，\(k\) 至多 \(A_1\)，\(j\) 至多 \(\varepsilon_1 M/C\)，
若删掉 \(g>1\) 则该右素数多 \(O(S)\asymp g\) 个可选。
所以总配置至多
\[
        A^{o(1)} S A_1(\varepsilon_1 M/C) g
                \asymp A^{o(1)}\varepsilon K S^6/C^2 .
\]
取消 (4) 中的 \(\varepsilon^{-1}\)，每个正常 \(h\)
至多 \(K^2 S^4/C\)。总 \(O(V_L)\) 个频点合计 \(K S^6/C\)。
\(h=0,-d,d\) 的老固定 \(c\) 估计合计 \(\ll C S^2 K\)，
略小；混合尺度时 \(a\)-完成中心移 \(\nu\) 的区间仍长度 \(O(C/K)\)，
但若把中心连同 \(c,d,p,p'\) 一起粗放到原点，可多 \(H/H_0\)；
此因子小于 \(S^2/C=S/N\)，同样可吸收。
因此四异部分总界
\[
               \lesssim K S^6/C = S^4 K\,(S/N).               \tag{5}
\]
这只用整数 \(c\) 平滑平均和因式稀疏性；不把它写成固定 \(c\) 的界。

## 3. 右素数重叠

若 \(D=D'\)，则 \(n=n'\)（短于 \(c\)），两有序布局由
\(\#D\ll S^2,\#n\ll K\) 逐 \(c\) 给 \(\ll S^2K\)。

若只共享一个素数，设 \(g=(D,D')\sim S\)，
\(B=D/g,B'=D'/g\)。以下保存完整 \(a\)-和作 Poisson；
把 \(n=n'=0\) 的人工零桶扣回，每种单共享布局逐 \(c\) 至多
\(O(S^3)\)，因只有三枚独立右素数且帽有界。
这小于 \(S^2K\)。二者零桶外均按同一下式
\(nB'-n'B=ca\)，
\(A_1'=KS/c\)；先在 \(n\bmod B\) 的进程 Poisson，\(K/B\gg1\)，
只有 \(h=0\) 非小。实移位相位以及下面交叉布局的 \(e(-dn/(pq))\)，
其归一长度至多 \(K |d|/(pq)\lesssim H/H_0\ll H_0\)，对 n 完成
非零 \(h\) 仍超小；给 \(a\) 的实中心最多将宽度范围粗放
\(H/H_0\) 因子。逐 \(c\) 得 \(\lesssim S^2K(H/H_0)\)，
由 (5) 的外尺度余量吸收。具体验证各真位次：
* \(p=p'\)，则扭结相位是 \(e_{q q'}(c a d\bar p)\)。
  完成 \(a\) 后 \(\nu\) 长 \(\asymp C S/K\)，
  \(p\nu-cd\) 非零，固定 \(p,\nu\) 除数级钉 \(q,q'\)。
* \(q=q'\)，相位是 \(e_q(c a d\overline{pp'})\)；
  \(\nu\) 长 \(\asymp C/K\)，固定 \(p,p',\nu\) 钉 \(q\)。
* \(p=q'\)，则 \(n p'-n'q=ca\)，直接互反给
  \[
     e_q(n d\bar p)e_p(-n'd\bar{p'})
       = e(-dn/(p q))\,
         e_p(c a d\overline{q p'})\, e_q(2c a d\overline{p p'}).
  \]
  完成 \(a\) 后 \(\nu\) 长 \(\asymp C S/K\)，p 及 q 分别整除
  \(p'\nu-cd\) 与 \(p'\nu-2cd\)，两者非零（\(p'\nmid cd,2cd\)）。
  固定 \(p',\nu\) 钉这两素数。另一交叉 \(q=p'\) 为共轭换两套角色。
各类包数 \(\lesssim A^{o(1)} S^2 C/K\)（实中心仅有上述保守小伸缩），
完成的权 \( (K/S) A_1'\asymp K^2/c\)，即得断言。
 
## 4. 物理归一及可线性支付的小提升差

乘 (5) 以实际物理外因 \(C(L_{\min}/S)^2\)，并合计所有重叠、有限尺度，
\[
        \sum_{c\in\mathcal C}\|F_{d,c}^\circ\|_F^2
              \lesssim C(H/S)^2(K S^6/C)
              \le S^5 H^3 .
\]
缩小帽的尺度按 \(K\le SH\)；所有领域扩张只在上述非负上界。
在原 [574](../codex/574-removing-repeated-sample-columns.md) 的
已去重复列样本 \(E_c^\circ\)，每个 \(c\) 至多 \(O(PF)=O(N)\) 个
模长 \(\le1\) 的位置，故 \(\sum_c\|E_c^\circ\|_F^2\lesssim C N\)。
真单位去常数与 \(X=A\mathrm{CRT}(x,y)\) 的排列不改变这些归一。
用原 \(\mathcal D=N^2S^3\)，固定 \(d\) 的线性配对平方比至多
\[
                   \frac{S^5H^3 C N}{\mathcal D^2}
                         = H^3/N^2\le A^{-.121895+o(1)}.
\]
所以对 \(0<|d|\le A^{.06}\) 逐 d 三角线性合计仍有
\(A^{-.0009475+o(1)}\) 节省（也可取较稳 \(.059\) 阈）。
这不是可以任意切八素数角的 \(S_4\) 条件；
大 \(d\) 的有符号相容性尚须控制。
 
有限核查 `check_first_box_physical_schatten_nonzero_lift_aggregate.py` 核
两维对偶、四素数掩码、混合剪切及重叠位次、物理归一端点。

