# 47.18：按右局部加性频率删去自选稀带

只处理已完成第一次方差、右表四枚真素数互异之后的 47.18（字串 \(34\)）平方样本的带符号配对。以下使用 [578 §1](../codex/578-rational-differences-in-primitive-characters.md) 的**加性**大筛证明、经典 Weil 界和 Deligne 的三变量超 Kloosterman 界（SGA \(4\frac12\)，*Applications de la formule des traces aux sommes trigonométriques*, §7）。未声称关闭物理格或完成 Lean 形式化。

## 1. 模型、指标与结论

左短素数 \(u\asymp N=A^y\)，右第二份 \(r=V'P'\asymp S=A^\sigma\)，两枚右真素数 \(P'<V'\)；单位条件 \((A,ur)=1\)。公共左行标签 \(l\asymp L=A^\ell\) 可按前稿放宽成非负固定 Schwartz 帽 \(\Phi(l/L)\)，保留 \(l\ne0,\ |l|<u/2\)。尾可用 \(L\ll N A^{-\epsilon_0}\) 支付任意幂。令 \(F=N/L,\ H=A^{h+o(1)}\)。\(g\) 在一个共用的 \(1\le g\ll F\) 表中，可含与 \(u,l\) 无关的有界权 \(\gamma_{r,\omega}(g)\)。先前对 \(g\) 的共用区间裁切允许保留。这里不声称可在 \(g\) 上强加依赖 \(u,l\) 的任意权。

右表一项为 \(\zeta=(s,t,a,a')\)：\(s,t\asymp S\) 各有一个小素因子和一个大素因子，四枚素数互异，\(0<|a|,|a'|\ll H<\frac14\min(s,t)\)，\((a,s)=(a',t)=1\)。记
\[
 Q=st,\quad \kappa=at-a's,\quad (\kappa,Q)=1,\quad
 0<|\kappa|\ll HS .
\]
保留 \((Q,r)=1\)，而 \((Q,u)=1\) 由原质因子窗口分离。可在任一固定 \((r,\omega)\) 组内取任意复表权 \(b_{r,\omega}(\zeta)\)，绝对值 \(\le1\)，不依赖 \(u,l,g\)。来自区间模式的对数幂可提出。对每个 \(r\)，任选 \(\Omega_r\subset(\mathbb Z/r)^\times\)，允许依赖固定目标 \(A\) 及 \(r\)，选定后不随 \(u,l,g\) 或该组内的标签、谱位置改变。定义 \(M_\Omega=\sum_r|\Omega_r|,\ J_\Omega=M_\Omega/S\)；\(J_\Omega\) 不是对数精度参数。

令 \(c=ur,\ x=A g/(u-lg)\bmod c\)，按实际单位条件补零。考虑完整行配对中满足
\(\omega=\kappa/Q\bmod r\in\Omega_r\) 的子和 \(W(\Omega)\)。可保留原稿 \((\kappa,u)=1\) 筛选。则
\[
 \boxed{\quad
 \frac{|W(\Omega)|}{N^2 S^3}
 \ \lesssim\
 J_\Omega\left(\frac{H}{S^{3/2}}
                 +\frac{H^{3/2}}{N\sqrt S}
                 +\frac{F H^2}{N^2\sqrt S}\right).\quad} \tag{1}
\]
\(\lesssim\) 容许任意预定的小固定幂及上游固定对数幂；下列端点严格余量支付这些损失。前两项是未筛 \((\kappa,u)\) 的界，末项是筛选所需的交集补偿。结论是**带符号**的删项界，不把被删部分按正质量取绝对值。

## 2. CRT 后对差商做二维补全

对固定 \((r,\omega)\) 以 \(0\le\omega<r\) 记代表。CRT 给精确分解
\[
 \mathrm e_{ur}(\kappa x/Q)
 =\mathrm e_u(-A\bar r\,\bar l\,\kappa/Q)\,
   \mathrm e_r(\omega A\bar u\,g/(u-lg)).
 \tag{2}
\]
其中 \(x\bmod u=-A/l\bmod u\)，\(x\bmod r=A g/(u-lg)\bmod r\)，并且 \(g<F\,O(1)<P'\)。令 \(G_{r,\omega}(u,l)\) 为第二因子按 \(g\) 的和，\((u(u-lg),r)>1\) 时对应项为零。

取固定非负光滑 \(\Psi(u/N)\) 在指定 \(u\) 窗上至少为 1。由非负性可将 \(u\) 从真素数放宽为整数，保留模 \(r\) 单位条件，再对乘上 \(|\Phi(l/L)|^2\) 的 \(|G|^2\) 展开。对角为 \(O(NLF)\)。固定 \(g_1\ne g_2\)，定义 \(d_i=l-u/g_i\bmod r\)。变换 \((u,l)\mapsto(d_1,d_2)\) 行列式为单位（\(g_i,\,|g_1-g_2|<P'\)），且 \(u\) 为单位恰等价于 \(d_1-d_2\) 为单位。非对角相位化简为
\[
 \omega A\bar u\Big(-\frac1{d_1}+\frac1{d_2}\Big)
        =\frac{\omega A(g_2^{-1}-g_1^{-1})}{d_1d_2}\pmod r .
\]
补全 \(u,l\) 后的两个加性频率仍是 \(d_i\) 的线性项。模任一 \(p\mid r\) 的完整和（CRT 将系数同乘另一素因子的逆）为
\[
 \sum_{\substack{d_1,d_2\in\mathbb F_p^\times\\d_1\ne d_2}}
       \mathrm e_p(\lambda/(d_1d_2)+j_1d_1+j_2d_2),\qquad \lambda\ne0 .
\]
不删对角时，\(j_1j_2\ne0\) 的值，经 \(x=j_1d_1,\,y=j_2d_2\)，是
\(\sum_{x,y\ne0}e_p(x+y+\lambda j_1j_2/(xy))\)，Deligne 界 \(3p\)。若一个频率为零，先合计该变量得 \(-1\)，余和不超过 \(p\)。删对角另付 \(p\)。故原完整和至多 \(16r\)。

光滑补全给 \(NL/r^2\) 倍，两个 Fourier 绝对和分别 \(O(1+r/N), O(1+r/L)\)。由于 \(N,L\ll r\)，每个非对角完整化之后只付 \(O(r)\)；负 \(l\)、删 \(l=0\)、或原 \(|l|<u/2\) 均在非负平方放宽时可加回。于是
\[
 \sum_{u,l}|\Phi(l/L)|^2 |G_{r,\omega}(u,l)|^2
           \ll NLF+F^2 r\ll N^2,
 \tag{3}
\]
最后用 \(NLF=N^2,\ F^2r/(NLF)\ll S/L^2\)。此步对每个单位 \(\omega\) 一致，允许所选频率集合完全非平滑。

## 3. 窄有理带上的移心大筛

固定 \(r,\omega\) 后令
\[
 k=(\kappa-\omega Q)/r,\quad (k,Q)=1,\qquad
 k/Q=-\omega/r+O(H/S^2).
 \tag{4}
\]
因此 (2) 的 \(u\) 因子可提出公因子 \(\mathrm e_u(-A\bar l\,\omega\bar r)\)，标签内只剩 \(\mathrm e_u(-A\bar l\,k/Q)\)。标签 \((Q,k)\) 至多四重：两小、两大素因子决定分组的至多四种有序选择；固定 \(s,t\) 后由 \(a\bmod s,\,a'\bmod t\) 恢复两频率。合并系数后的平方和至多固定倍于标签数。所有分母只含四枚互异素因子。

需要 [578 §1] 加性估计的如下移心形式。若 \((k,v)=1\)、\(1\le v\le Q_0\)，并且 \(|k/v-\alpha|\le1/B\)，则右侧仍为
\[
  \ll_\epsilon Q_0^\epsilon(C_0^2+Q_0^2/B)
                         \sum_{v,k}|b_{v,k}|^2
\]
（本应用每个 \(v\) 至多四枚互异素因子），对实数 \(\alpha\) 一致。实证是照该节选 \(Y=x+jc,\ 0\le j<B\)，用互反
\(e_c(kx/v)=e_v(-kY/c)e((k/v)Y/c)\)。在对整个表取模方之前先去掉**与标签无关**的单位因子 \(e(\alpha Y/c)\)，再用 \(Y/(cB)\) 上的固定光滑帽反演剩下的实指数 \(e((k/v-\alpha)B\cdot Y/(cB))\)。频率因子 \(|(k/v-\alpha)B|\le1\)，所以全部所用导数、可积 Fourier 包络与 \(\alpha\) 无关，即使 \(\alpha\) 靠近 \(-1\)。每个 \(k\bmod v\) 重数仍 \(O(1)\)，模 \(v\) 的本原分量及投影大筛不变。最后除以代表数。该论证不是在模 \(c\) 的式子里减去一个任意实数。

这里 \(C_0\asymp N,\ Q_0\asymp S^2,\ B\asymp S^2/H\)。每个 \(u\) 的 \(0<|l|<u/2\) 经 \(l\mapsto-A/l\) 入互异单位类。故若 \(U_{r,\omega}(u,l)\) 是未筛 \(u\mid\kappa\) 的上述标签和，
\[
 \sum_{u,l}|U_{r,\omega}(u,l)|^2
       \ \lesssim\ (N^2+S^2H)\,\#\{\zeta\text{ 在 }(r,\omega)\text{ 组}\}.
 \tag{5}
\]
这是因同余缩窄真实比值窗口而得到的一整个 \(S\) 因子，不能只用未移心的全表体积 \(S^3H\)。

直接数组内标签也是一致的。固定 \(t,a,a'\)，同余为
\((a'+\omega t)s\equiv at\pmod r\)。因为 \((t,r)=1\)、\(|a|\ll H\ll V'\)，右端的公因子只有 \(1\) 或 \(P'\)。若为 1，每组只有 \(O(1)\) 个 \(s\)；若为 \(P'\)，先有 \(O(H/P')\) 个 \(a\)，对每个 \(t\) 有 \(O(H/P')\) 个 \(a'\)，有解时 \(s\) 至多 \(O(P')\) 个，因 \(\gcd(a'+\omega t,r)=P'\)。用 \(H\gg P'\) 吸收端点。因此每组
\[
          \#\{\zeta\}\ll S H^2 . \tag{6}
\]
不把 \(r\) 的选择与分母标签当作独立，也不假定各频率组等分布。

对同一组 \((u,l)\) 取 (3)、(5) 乘积 Cauchy，再对 \(r,\omega\) 合计，或直接对四个指标一起 Cauchy。由 (6) 得未筛版本
\[
 |W_{\rm all}(\Omega)|\lesssim M_\Omega\,N\sqrt{(N^2+S^2H)\,S H^2}.
 \tag{7}
\]
除以 \(N^2S^3\) 即 (1) 的首两项。

## 4. 与先前单位筛的交集

\(\omega\) 为单位保证 \(r\) 的两枚素因子均不除 \(\kappa\)。如适用前稿的全本原 \((\kappa,ur)=1\)，只须从 (7) 减去 \(u\mid\kappa\) 项，不可把依赖 \(u\) 的筛选硬塞入 (5)。

在该交集，(2) 的 \(u\) 因子恒为 1。对固定 \(r,\omega,u,g\) 的带帽 \(l\) 和完成到模 \(r\)，这是 \(\mathrm e_r(-\omega A\bar u/(l-u/g))\) 的普通逆元和。Weil 界及 CRT 给完整加性扭曲 \(O(\sqrt r)\)，包括加性指标为零的情形。帽提出 \(L/r\) 倍，Fourier 绝对和 \(O(1+r/L)\)；去掉 \(l=0\) 至多加 1，\(|l|\ge u/2\) 为任意幂尾。因此单个 \(g\) 付 \(O(\sqrt r)\)。每个 \(\kappa\ne0\) 只有除数级个 \(u\mid\kappa\)。故
\[
 |W_{u\mid\kappa}(\Omega)|
       \lesssim F\sqrt S\,S H^2 M_\Omega,
\]
即 (1) 的第三项。右表内的其它先前剔除（互异质因子、频率在本表自己的单位条件、固定 \(\kappa\) 窗等）可直接作为 (5) 中的零系数；本论证不要求在原来的负频带或窗口选择之后重排正性。

## 5. 47.18 的严格数值

写 \(\ell=d+c_j,\ q_*=\pi+\eta,\ \sigma=q_*-\ell,\ f=y-\ell,\ h=y+\sigma+q_*-1\)。在先前的 \(\pm101\cdot10^{-6}\) 放宽框，取保守的独立区间 \(d\in[.211499,.215501],\ c_j\in[0,.001965]\)。对各仿射式看角点，得到
\[
 \begin{array}{c|c}
 \max(\sigma-2\ell)&-.074119\\
 \max(3h-2y)&-.005052\\
 \max(h-\sigma)+.002&-.170445\\
 \max(f+2h-2y)+.002&-.123808
 \end{array}
\]
因而若 \(J_\Omega\le\sqrt S\,A^{.002}\)，(1) 三项分别给固定节省，最小的明确指数余量是 \(.002526-.002=.000526\)。未声称覆盖全部 \(r\) 个单位频率：一般全集的 \(J_\Omega\asymp S\)，此法的第二项仍有绝对值损失。可按每个 \(r\) 的组能量选择最重的至多 \(\sqrt S A^{.002}\) 个局部频率并剔除，但对剩下的组尚需真正的带符号平均。

数值复验由同目录脚本检查 CRT、变量变换、完整化的局部代数、分数恢复和角点。有限检查不代替上述 Deligne 或投影大筛输入。

