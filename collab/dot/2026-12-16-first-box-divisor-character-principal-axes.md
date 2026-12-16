# 四右除数谱：乘性补全后至多两枚本原局部分量可支付

仅估 [短差商中心 Gram](2026-12-16-first-box-short-ell-prime-mask-centered.md) 的同一真素数 \(r\) 版本的一组**额外谱轴**；不解决全四右有号和。四枚不同右素数 \(s_1,\dots,s_4\asymp S\) 按四种互不相交颜色取样，\(D\asymp S^2 H\) 是短除数尺度（可吸收任意小幂频尾）。\(u\asymp N, r\asymp S\) 为原真素数，\(s_i\nmid ur\)，保留固定非负光滑或统一全段的 \(r\) 权。\(u<S\) 有固定幂余量。记 \(U_u=(\mathbb Z/u)^\times\)，所有乘性特征在非单位上为零。右系数使用同一位置无关的光滑帽；符号或共轭照常进入帽。

## 1. 精确除数补全

先在该 Gram 可选的一致完整 \(y\bmod r\) 版中工作，原右零轴可由前稿支付。令 \(m=\prod_i s_i,\ n=m\sum_i a_i/s_i\)，\(a_i\ne0\) 带符号，\(|a_i|\ll H\)（尾任意小）。不同右素数给 \((n,m)=1,\ n\ne0\)。对非主 \(\chi\bmod u\) 的谱，完全补全 \(y\) 后，去掉外面共同 Gauss 和，精确到同一不影响模方的总体相位，剩余
\[
 {\cal B}_u(\chi)=\sum_{\mathbf s,r} r\omega(r/S)\bar\chi(m)
      \sum_{\mathbf a} c_{\mathbf a} \,1_{r\mid n}\chi(n/r).
\]
这也由 \(\sum_{x\in U_u}\bar\chi(x)e_u(\xi x)=\tau(\bar\chi)\chi(\xi)\) 得到，故中心能量为 \(\sum_u [u/(u-1)]\sum_{\chi\ne1}|{\cal B}_u(\chi)|^2\)。选择固定光滑 \(w(v/D)\) 使它为 1 于所有实际 \(v=n/r\)，并使整个支撑上 \(|rv|+|n|<m\)。于是 \(rv=n\) 与 \(rv\equiv n\bmod m\) 完全等价，无新真项。
以 \(A_i(\eta_i)=\sum_{a_i\ne0}\psi_{s_i}(a_i/H)\overline{\eta_i(a_i)}\)，对 \(rv\equiv n\bmod m\) 作乘性正交，得到
\[
 \sum_{\mathbf s,r} r\omega(r/S)\bar\chi(m)\frac{1}{\varphi(m)}
 \sum_{\eta\bmod m}\eta(r)
  \left(\sum_{v}w(v/D)(\eta\chi)(v)\right)
  \prod_{i=1}^4 \overline{\eta_i(m/s_i)}\,A_i(\eta_i).
 \tag{1}
\]
每个 \(\sum_\eta\) 都取该组右素数的积 \(m\)。

固定局部**非主**指标集 \(I_A\) 大小 \(k\)，写 \(m_A=\prod_{i\in I_A}s_i,\ m_I=m/m_A\)，\(\eta_A\) 是原始模 \(m_A\) 的积特征，空积模 1。对 \(v\) 的 \(m_I\) 单位条件用 \(d\mid m_I\) 容斥，并对 \(v/d\) 作模 \(u m_A\) 的 Poisson。以 \(\theta=\chi\eta_A\)，主原始 Gauss 和是
\(\tau(\theta)=\tau(\chi)\tau(\eta_A)\chi(m_A)\eta_A(u)\)；
\(h\) 频为 \(\bar\theta(h)\widehat w(hD/(d u m_A))\)，外因子 \((D/d)/(u m_A)\)。置
\[
         L=\frac{N S^2}{H}=N S V,\qquad
         b=h(m_I/d)\quad (b\ne0,\ u\nmid b).
\]
有效 \(|b|\ll L A^\epsilon\)，且 Fourier 连续帽恰为 \(\widehat w(bD/(u m))\)。进一步 \(\tau(\eta_A)=\prod_{p\mid m_A}\tau(\eta_p)\eta_p(m_A/p)\)，它与 \(\overline{\eta_p(m/p)}\) 的局部相位消成 \(\overline{\eta_p(m_I)}\)。所以第 \(p\) 轴合成
\[
 \frac1{p-1}\sum_{\eta_p\ne1}\tau(\eta_p)\eta_p(ur)\overline{\eta_p(b)} A_p(\eta_p)
   = W_p(b\overline{ur}),\qquad
 W_p(z)=\mathbf1_{p\nmid z}\sum_{a\ne0}\psi_p(a/H)
                         \left(e_p(a z)+\frac1{p-1}\right).
 \tag{2}
\]
右式的 \(+1/(p-1)\) 是剔除主特征的确切补项（主 Gauss 和 \(-1\)）。此外 Poisson 补 \(a=0\) 时还有 \(-\psi_p(0)\)，都留在 \(O(1)\) 的基线里。这里局部相位的参数**不含其他活跃素数**。只要 \(p\nmid ur\)，基线和短峰给
\[
 |W_p(b\overline{ur})|\lesssim
      1+H\,\mathbf1_{\exists\,c_p:\ |c_p|\ll V A^\epsilon,\ b\equiv u r c_p\pmod p}
 \tag{3}
\]
加任意小的 Schwartz 尾。条件 \(u\nmid b\) 来自实际非主 \(\chi\)，不能用含原点的零类界替代，但以下上界对非负计数可多包含。

合计 \(\mathbf s_I,d\) 进 \(b\) 系数。给定剩余积 \(m_I/d\) 必为 \(b\) 的除数，故其素数选择、分配至多除数级；对任一移入 \(d\) 的槽，Poisson 外权 \(1/d\) 汇总 \(\sum_{p\asymp S}1/p\lesssim1\)。每个未激活槽的主系数 \(|A_p(1)/(p-1)|\lesssim H/S\)。右 \(r\nmid m_I\) 掩码保留在系数，按绝对上界时才可忽略它。可得统一系数 \(|\beta_b|\lesssim (H/S)^{4-k}\)（允许极小固定幂），即
\[
 {\cal B}_{u,k}(\chi)=\frac{D\,\tau(\chi)}{u}
  \sum_{\mathbf s_A,r}\frac{r\omega(r/S)}{m_A}
  \sum_{b\ne0}\beta_{u,r,\mathbf s_A}(b)\bar\chi(b)\prod_{p\mid m_A}W_p(b\overline{ur}).
 \tag{4}
\]
在此 \(\beta_b\) 不依赖 \(\chi\)，因为 \(\bar\chi(m)\chi(m_A)\chi(d)\bar\chi(h)=\bar\chi(b)\) 已全部提出。右 hat 仍可对每 \(s\) 不同，不需对素数作 GRH 短和。对 \(k=0\) 使用同一公式，\(m_A=1\)。

## 2. 至多两枚活跃素数的二次估计

对 \((\mathbf s_A,r)\) 作 Cauchy 后，再扩大到全部 \(\chi\bmod u\) 的非负二次和，乘性正交给 \(b\equiv b'\pmod u\) 和因子 \(\varphi(u)\ll u\)。先前 (4) 只对 \(\chi\ne1\) 成立；所扩大的是右边同一公式的模平方，不能把 (4) 解释为主特征恒等式。每对令 \(b-b'=u q,\ |q|\ll S V A^\epsilon\)。对 (3) 的基线/主峰展开作有限 Cauchy，故每个非负块的 \(b,b'\) 上具有**同一个**主峰子集 \(J\subseteq I_A\)，\(j=|J|\)，并付 \(H^{2j}\)。对每 \(p_i\in J\)，存在两短 \(c_i,c_i'\)，其差 \(h_i\) 长 \(O(V A^\epsilon)\) 且
\[
               q\equiv r h_i\pmod {p_i}.
\]
固定 \((r,\mathbf s_A,q,\mathbf h)\)，因为 \(r,p_i\) 互素且短区间不足一个 \(p_i\) 周期，\(h_i\) 由这些参数唯一；对原 \(c_i\) 至多 \(O(V A^\epsilon)\) 种。CRT 使第一 \(b\) 候选数 \(\lesssim (L/S^j)V^j\)，此处 \(L\gg S^2\) 足供 \(j\le2\)。

* \(j=0\)：\((\mathbf s_A,r,q)\) 至多 \(\lesssim S^{k+2}V\)。
* \(j=1\)：固定一个短 \(h_1\)，\(q\) 的同余类在 \(S V\) 窗至多 \(O(V)\) 倍，合计 \(\lesssim S^{k+1}V^2\)。
* \(j=2\)（此处 \(k=2\)）：若 \(r\nmid q\)，真素数 \(r\) 使 \((r,q)\) 本原；在两个 \(p_i\) 处 \(r\) 单位，\([r:q]\) 正是指定的有限直线 \([1:h_i]\)，包括 \(h_i=0\)。允许符号 \(q\) 并按 \(r>0\) 取一个有向代表。以行列式为 1 的形变 \(\mathrm{diag}(\sqrt V,1/\sqrt V)\) 覆盖长宽 \(S,S V\)，[567(1)](../codex/567-primitive-directions-at-prime-level.md) 的相邻角距离给每对 \(h_1,h_2\) 至多 \(O(1+S^2V/(p_1p_2))=O(V)\) 个本原方向。故总量 \(\lesssim S^2 V^3\)。若 \(q=r d_0\)（包括 \(q=0\)），\(|d_0|\lesssim V\)，短 \(h_i\) 只能等于 \(d_0\)，直接付 \(\lesssim S^3V\)，其相对前项为 \(H^2/S\)，**不能声称这部分有额外除数节省**。

乘第一 \(b\) 的候选数及 \(H^{2j}\) 后，所有 \(j\le k\le2\) 项均 \(\lesssim L S^{k+2}V(1+H^2/S)\)。由 (4) 的共同外权 \(D/(\sqrt u\,S^k)\)、Cauchy 的 \(S^{k+1}\) 行、\(r^2\lesssim S^2\)、\(\chi\) 正交的 \(u\)、以及 \(\beta_b\) 的平方权 \((H/S)^{2(4-k)}\)，最终
\[
\begin{split}
 \sum_{u,\chi\ne1}|{\cal B}_{u,k}(\chi)|^2
 &\lesssim N\,D^2 S^{3-k}\left(H/S\right)^{2(4-k)}
            L S^{k+2} V(1+H^2/S) \\
 &=N^2 S^{2k+4}H^{8-2k}(1+H^2/S),\qquad 0\le k\le2.
\end{split}
\]
对于 \(k\le2\)，除 \(N^2S^8H^4\) 为 \((H/S)^{4-2k}(1+H^2/S)\)，小于当前 \(A^{.015}\) 能量预算；乘短 \(\ell\) 的直接中心 Cauchy 后仍有固定负幂。将 \({\cal B}_{u,k}\) 视为同一 \((u,\chi)\) 空间的正交或三角可分项，不需对不同 \(k\) 宣称额外正交。无论 \(k=3\) 还是 \(k=4\)，\(L/S^j\gg1\) 及 \(V\) 个本原方向均不再同时成立，本稿**不给**其界，也没有关闭第一盒。

[有限复验](check_first_box_divisor_character_axes.py)核对 CRT/Gauss 相位、主特征补项及整倍数例外；不证明三、四活跃轴的解析估计。
