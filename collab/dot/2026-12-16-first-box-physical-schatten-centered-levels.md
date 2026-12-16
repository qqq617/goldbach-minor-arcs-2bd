# 固定非零提升的中心差：合成导子的局部主特征

沿 [固定非零提升切片](2026-12-16-first-box-physical-schatten-nonzero-lift-slices.md)（4f0e9e4b / b83be02c）。
这里在四枚不同右素数的二次矩 Fourier 重组中：
(1) 精确剔除人工零桶；(2) 给部分非本原局部谱在外层 \(c=ur\) 合计后的界。
等尺度的两个帽 \(L_p=L_q=L\in\{H,H_0\}\) 是下文分析子类；
不把混合尺度的相位差错当统一导数界。**不是固定 \(d\) 全能量估计，
也不是八素数或完整原矩形的估计。**

## 1. 零桶和真正中心差

按前注正性，primitive 字符二次矩上界可增到**所有非零加性剩余类**的
桶平方和，允许非单位但不引进零桶。因 \(p q\) 与 \(c\) 互素且
双单元帽的 \(n\) 支持 \(\ll K=LS\ll c,D,D'\)，零桶恰是 \(n=0\)
（若用 Schwartz 尾而非紧支物理帽，先以固定小幂作平滑截断付掉任意低阶尾）。
在四枚不同右素数 \(p,q,p',q'\) 中 \(D=pq,D'=p'q'\) 互素，
\(nD'-n'D=0\) 且上述短支持迫使 \(n=n'=0\)。
故四异项中须**精确限制 \(a\ne0\)**，其中 \(nD'-n'D=ca\)。

前注 (3) 中保留实际帽 \(\Omega_h\)，完整 \(a\)-和的短图换成
\[
 \frac KD
     \left[A_1\sum_{\nu\equiv cR\overline{p'}(M)}
                  \widehat\Omega_h(A_1\nu/M)-\Omega_h(0)\right],
       \qquad A_1=KS^2/c.                                    \tag{1}
\]
这里为正常 \(h\ne0,-d\) 情况，\(M=p q q'\)，
\(R\equiv h\ (p),\ h+d\ (q),\ d\ (q')\)。
有效 \(|d|,|h|\lesssim A^\varepsilon V,\ V=S/L=S^2/K\)，
因此三局部因子均为单位。冻结 \(h=0,-d\) 各可按前注边界处理；
在那两个切片另减的 \((K/D)\Omega_h(0)\) 对每个 \(c\) 绝对合计
\(\ll S^2K\)，不破坏已给预算。
逐 \(h\) 减法是精确的，且合计
\[
  (K/D)\sum_h \Omega_h(0)
     =\sum_{j\in\mathbb Z} W(jD/K)\overline{W'(jD'/K)}
     =W(0)\overline{W'(0)}
\]
（紧支；Schwartz 情形其余 \(j\) 快衰减）。
恰恢复被排除的实际 \(n=n'=0\) 双槽，不是用概率直觉丢去体积项。

写 \(T=M/A_1\asymp CS/K,\ \widehat\Omega_h(\nu/T)\)。
主特征的选择量是
\(\varphi(M)^{-1}\sum_{\nu:(\nu,M)=1}\widehat\Omega_h(\nu/T)\)。
按 \(M\) 的除数包含排除再 Poisson，零模恰
\((T/M)\Omega_h(0)=\Omega_h(0)/A_1\)，与 (1) 消去。
小除数 \(1,p,q,q'\asymp S\) 比 \(T\) 充分短，非零 Poisson 工具项任意
小；其余除数 \(\gg S^2>T\)，原和与连续主项的差 \(O(1)\)。
故主特征剩余为 \(O(1/\varphi(M))\)，乘 (1) 的 \(KA_1/D\)，
合计 \(c\)（\(\lesssim C\)）、四右角色（\(\lesssim S^4\)）、\(h\)（\(\lesssim V\)）
至多 \(O(K^2 S V)=O(S^3 K)\)（并容许小幂）。低于参考预算
\(\mathcal B=S^4 K=C S^3K/N\) 一个 \(S\) 因子。
以上中心差逐四元组带**原实际** \(\Omega_h\)，无随机等分布假设。

## 2. 合法分离与外素数和

在 (1) 非主部分写乘法正交。若支撑的本原导子
\(f=\prod_{v\in I} v\mid M\)，\(\chi_f\) 有 \(j=|I|\) 个活动的右局部
因子。相位（依选择可全取共轭）
\[
            \chi_f(R)=\chi_p(h)\chi_q(h+d)\chi_{q'}(d),
\]
忽略不在 \(I\) 的局部字符（它们在单位上为 1）。
每个固定 \(p,q,q'\) 的 Fourier 权包括 \(1/\varphi(M)\)，
仅有 \(\varphi(f)\) 个以内的特征。我们用的 \(c\) 合计是原真素数
\(\sum_{u\asymp N,\ r\asymp S}^{}\) 的乘积集合；
允许乘固定光滑的 \(c/C\) 权（包括恢复物理 \(c/C\) 因子），
没有任意位置权或 \(b\)-槽筛。

分离理由如下。等尺度 \(L\) 使非零提升式 (1) 的原 \(\Phi_d(t)\)
在 \(d/V,t,p/S,q/S\) 上具有固定阶 Schwartz 包络；
且由该 Poisson 过程可见 \(c\) 只在 \(A_1\)、\(T\)
和显然的轻微 dyadic 缩放中，不作为任意模相位存在。
若各 \(p\) 原帽独立，先在其原共同光滑紧支变量作固定窗 Fourier 级数，
系数 \(a_{p,n}\) 任意依赖素数但对 \(n\) 快衰减。其 Fourier 模式的
固定阶 Schwartz 半范数在 \(n\) 仅多项式；四帽模式逐一估。
\(\widehat\Omega_h(A_1\nu/M)\) 的剩余共同权，在
\(p/S,q/S,p'/S,q'/S,c/C,h/V,d/V,\nu/(CS/K)\) 上光滑，
实无界变量以 Schwartz / dyadic 支处理。
用共同截断分割后张量 Fourier（正轴可取 log-Mellin），
按所需有限导数再取高阶，分离成为绝对可积模式叠加。
\(h\) 的 \(0,-d\) 剔除留作最多两个点；
固定 \(d\) 情况可有任意依 \(p,q,p',q',d\) 的有界槽权（但不能依 h/c），
可入 \(p'\) 系数。下文 \(d\) 平均**不允许**那种 \(d\)-槽权。

每个模式，Dirichlet GRH 的平滑整数/素数估计给：
* \(\sum_c\alpha(c)\bar\chi_f(c)\ll\sqrt C\,A^{o(1)}\)。
  \(c\)-模式分到 \(u,r\) 后，对两个真素数和用 GRH（\(\log\) 权可分部还原）。
  \(\chi_f\) 为非主，且单位筛排除 \(p,q,q'\) 或整除原 \(A\)
  只删有限个或除数级素数。若 \(r=p'\) 落在原范围，单独从完整素数
  和减去：此时少一个 \(\sqrt S\) 因子，而 \(p'\) N/Cauchy 的
  \(\sqrt S\) 可换成平凡 \(S\)，净预算不变；\(u=p'\) 在大尺度
  \(S/N\to\infty\) 不发生，尺度常数也可同样单付。
* \(\sum_{\nu}\) 的特征和 \(\ll\sqrt T\,A^{o(1)}\)，
  谱函数随 dyadic \(\nu\) 的 Schwartz 分割计。相对 \(M/f\) 的单位掩码
  以有限包含排除，\(\nu=e m\) 时尺度 \(T/e\) 不增加，
  非主字符下零项为零。标准 Mellin–GRH 如同提升表证明。
* \(p'\sim S\) 的任意有界系数和，在模 \(f\) 的全部乘法字符正交
  下均方根 \(\ll\sqrt S\)。因 \(f\ge p\wedge q\wedge q'\asymp S\)，
  剩余类桶 \(O(1)\)，并已排除右素数重合。绝不对任意
  \(a_{p',n}\) 直接用素数 GRH。

取前两项一致界，第三项对每个固定 \(p,q,q'\)、固定模式
按模 \(f\) 归一 Cauchy；\(\Omega\) 前因 \((K/D)A_1\asymp K^2/C\)。
把 \(h\) 的特征和估计记 \(J_h\)，得到预算
\[
       \frac{K^2}C\, S^j \sqrt{C S T}\,J_h
                      \asymp K^2 S^j\sqrt V\,J_h .            \tag{2}
\]
这里 \(S^j\) 是 \(O(S^3)\) 个右三元组乘 \(\varphi(f)/\varphi(M)\)。
已将所有 \(c\) 合计，不是固定 \(c\) 的界。物理二次能量还要乘
\(c(L_{\min}/S)^2\)；在上述分离中可先提出 \(C(L_{\min}/S)^2\)，
余 \(c/C\) 模式已许可。

## 3. 局部导子的精确范围

* **仅一枚活动右因子 \(j=1\)：** 用 \(J_h\lesssim V\)，
  (2) 除以 \(\mathcal B=S^4K\) 为 \(\lesssim \sqrt V/S\)。
* **两枚活动且 \(q'\) 活动：** \(h\) 只进入一个非主特征，
  \(\chi_p(h)\) 或 \(\chi_q(h+d)\)。
  平移 \(h+d\) 后仍在相同 \(O(V)\) 尺度（\(|d|\lesssim V\)；
  Schwartz 尾按倍区间），由 GRH 平滑整数和 \(J_h\lesssim\sqrt V\)。
  (2) 恰 \(\lesssim \mathcal B\)。这是每个固定 \(d\) 的 \(c\) 合计界。
* **\(I=\{p,q\}\)：** 固定 \(d\) 时 h 因子为
  \(\chi_p(h)\chi_q(h+d)\)，这里只知平凡 \(J_h\lesssim V\)，比目标多
  \(\sqrt V\)。如果另外按**共同光滑窗口** \(|d|\lesssim V\) 合计，
  在真实二维权里换 \((h,d)\mapsto(h,n=h+d)\)，再作模式分离，
  GRH 分别用于 \(h,n\) 得 \(J_{h,d}\lesssim V\)，
  两条被剔除线 \(h=0,-d\) 及 \(d=0\) 平凡 \(O(V)\) 也能支付。
  得 \(\ll \sqrt V\,\mathcal B\)，相对 \(V\mathcal B\) 少 \(\sqrt V\)。
  这是**带符号 \(d\) 平均**，不推出固定 \(d\) 界或
  \(\|\sum_d F_d\|_F^2\)（后者含跨 \(d,e\) 交叉）。
  不能同时在这一步插入 \(d\bar p\bmod q\) 的小逆切除。
* **全部三枚活动 \(f=M\)：** 仍开。即使假设固定 \(d\) 的
  h 有 \(\sqrt V\) 级真符号界，现有 (2) 仍比 \(\mathcal B\)
  多 \(S\)；共同 \(d,h\) 命中需要真正层平均或更强结构。

所述都是固定非零提升四异部分的 Fourier 导子分层。
重叠右素数、混合帽以及跨提升的合计未在这里支付。
这不改变已发表的八素数剩余目标，只区分该正上界中的部分来源。

有限核查 `check_first_box_physical_schatten_centered_levels.py`
核零桶全 \(h\) 的精确回收、导子分类与预算恒等。

