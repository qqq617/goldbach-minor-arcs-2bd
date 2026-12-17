# 31.16 真二素顶段：将未付范围缩到双高导子

承接 [上一批的精确分母式和有符号归约](./2026-12-17-3116-high-denominator.md)；本文继续保留真实 Y 与右真素数，不更换自由变量，不是冻结引理的完整证明。

- **真二素主项的新估计。** 在同一个完整分子 \(\delta\) 分解中，若 \(.499997\le\log_A Q\le.500001,\ |v|\le A^{.000002}\)，则一侧的剩余导子 \(k\le A^{.397}\) 的所有配对均可支付，相对逐 \(g\) 的平方比较量有 \(A^{-.002}\) 的余量。这里 \(k=\mathfrak c/(\mathfrak c,l)\)，不是原模数 \(q\)。先给 .220 基础估计，再给 .397 强化；两份不叠乘。该窄带的双高配对和其他偏移带仍未证明。
- **第一盒的另一真实坐标。** 行列式 \(A\) 的双向整数恢复和共同剪切保持原单位及光滑帽，其中第三坐标的常数分量有 \(\sqrt{F/R}\) 的节省。三投影真实相关仍开；假设逐层给到 \(\sqrt A\) 的算子界也不能自动闭合。本稿不改同行原 J 分工。
- **真三素 XW 保留的上游输入。** 双 W 完成后的四标记有严格同层能量界，含 \(q,h\) 的真实单位门；若仍逐层应用现有谱界，预算超额约 .164–.167。它不是跨层净节省，也不是对此前已选 Fourier 子集直接套用的界。

- **并行分工。** 已查看对端 `1922f32e` 的原 J 右局部中心化：完整 \(\gamma\) 取减均值后才进同类正平方，并未把未中心化的右零轴或不同 \(\gamma\) 的有符号项算作已付。它与本稿第一盒的行列式 \(A\) 比较不同；不重复对端原 J。

---

# 31.16 真二素：顶段窄移位，同一分母带内的低导子与全列配对

承接《31.16 真二素：保留真 Y 的精确分母式，零轴与双非零斜率》（下称前稿）式 (3)–(6)。仍用真素数 \(u,d\sim N,\ s,t\sim S\)，不换自由数，不删 \(g,q,A\) 的公因子。本稿支付的是**真双非零的一个频谱分块**，不是双非零整和。

## 1. 结论和原权分离

沿前稿全部参数。固定 \(F A^{-\kappa}\le g\ll F\)，在
\[
 q\asymp Q,\quad .499997\le\rho=\log_A Q\le .500001,\qquad
 |v|\le A^{.000002}
\]
内以原权计，可再限制任意 \(q,v\) 子集（不依赖单位分子）。记
\[
 C=NS,\quad \nu=\log_A N,\quad \sigma=\log_A S,\quad f=\log_A F,\qquad
 B=A^b,\quad b=\nu+\sigma-.499990 .
\]
在前稿 (3) 的单位提升及模 g 分类中，令
\[
 d_0\equiv d\equiv u\pmod g,\quad
 E=(d_0+\lambda q,g),\quad l=g/E,\quad
 \mathfrak c=\operatorname{cond}\chi,\quad k_0=(\mathfrak c,l),\quad k=\mathfrak c/k_0.
\]
这里 \(\chi\) 是模 \(ql\) 的单位群特征，\(k\mid q\)。**低**指 \(k\le A^{.220}\)（含等号），非仅主特征；高指严格大于。把两列在乘 \(e_q(-Aa)\) **之前**各自投影为低、高两部，保持原有符号配对。则低低、低高、高低三项相对前稿逐 g 的 A 基准，各为
\[
                         O(A^{-.002}).                              \tag{1}
\]
余下高高仍是原有符号和，未证节省；尤其不同导子的两列间并非正交。

以下 \(\lesssim\) 允许任意小预定幂，先取前稿 \(\tau,\kappa\) 充分小。截两非零频在 \(\ll B\)，乘光滑 \(\gamma(n/B)\)，\(\gamma=1\) 于 \([-1,1]\)。因
\[
 \frac{BR}{g q S}= A^{.500010-\rho}\frac Fg,\qquad
 |v|\,\frac{dR}{g A}\ll A^{.000002}\frac Fg,
\]
帽尾可取任意预定负幂。先将 \(W_g\) 在两个实变量作紧盒 Fourier 分离，各端保留在零点附近恒零的光滑外截断；\(w_2((u-d)/(gP))\) 在 \(u/N,d/N\) 亦作 Fourier 分离。这些成本是 \(A^{O(\kappa)}\)，可先截到任意充分小固定幂的模式，尾由高阶分部逐项付掉。\(u>d\) 由该 \(w_2\) 的正半轴支撑恢复，不在后面的单列另加双变量门。于是逐列只需处理
\[
 \gamma(z)\widehat w\!\left(-\frac{zBR}{g q s}-\frac{vdR}{gA}\right),
 \qquad z=n/B ,
\]
及反号版本，其中 \(w(0)=0\)。在 \(d/N,s/S,q/Q\) 作有紧截断的 Fourier 分离，每变量至多两阶导数，连同 z 的一阶至多七阶，每阶成本可取 \(A^{.000016}\)。因此除去可积包络及每列 \(A^{.00012}\) 后，得到共同紧支光滑系数 \(b_1(z)\)，满足
\[
 \|b_1\|_\infty+\int|b_1'|\ll1,\qquad \int b_1(z)\,dz=O_D(A^{-D})       \tag{2}
\]
对任意预定 D；后一式因去掉 \(\gamma\) 后全实轴积分正比 \(w(0)\)，截断尾连同上述偏导均可任意衰减。另一列同样。这里各模式固定后，\(\alpha_d,\beta_s\) 可吸收 \(S/s\) 和各自的实模式，仍有界至任意小幂，**不依赖 q 或其后分解**；q 模式和 \(\Omega_q(v)\) 在配对外按共同包络使用。总分离成本连同 v 长度可压在 \(A^{.0003}\) 内。原初等帽与频率尾可取到超过所有有限计数的负幂，故在投影后亦无影响。

## 2. 两个同类列和精确归一

\(d_0\) 为单位，\((E,q)=1\)。令 \(n=E m\)，则前稿第一非零频的条件等价于
\[
 0<|m|\ll B/E,\qquad (m d s,q l)=1,\qquad
 a\equiv m\overline{d s z_0}\pmod{q l},\qquad
 z_0=\frac{1+\lambda q\bar d_0}{E}\pmod{q l}.                       \tag{3}
\]
其中 \(\bar d_0\) 先取模 g 的逆，除 E 前 \(d(1+\lambda q\bar d_0)\equiv d+\lambda q\pmod{gq}\)。故 \(z_0\) 为单位且 \(z_0^{-1}\equiv E\bmod q\)，同类的 u 适用同一 \(E,z_0\)。原非零小频条件因 \(0<|n|<s\) 自动成立；\((q,d s)=1\) 源于前稿真素数及 \(|n|<d,s\)，不是额外假设。固定 \(d_0,E\) 的 \(\lambda\bmod g\) 至多 l 种。

令 U 为按 (3) 求和、系数 \(\alpha_d\beta_s b_1(E m/B)\) 的函数，\(d\equiv d_0(g)\)；令 \(U'\) 为 \(u,t,n'\) 的相应函数，按原式放置共轭（两列表可不同）。写 \(D_\pm U(a)=e_q(\pm A a)U(a)\)。则需估 \(\langle D_-U,U'\rangle\)，内积线性于第一列，外部标量按绝对值不超过 1 处理。对固定 E，其 Cauchy 平方范数为
\[
 \mathcal N(U)=\frac1{gP^2S^2}
 \sum_{q\asymp Q}\frac{\varphi(q)}{\varphi(q l)}
 \sum_{d_0,\lambda}\sum_{a(q l)}^*|U(a)|^2 .                       \tag{4}
\]
因原模 \(gq\) 上单位提升均匀，降到 \(ql\) 正好是此系数；\(d_0,\lambda\) 只取给出该 E 的类。对 \(k\asymp K\) 的任意子带令 \(\Pi_K\) 为乘法 Fourier 投影。以非归一系数 \(\sum_a U(a)\bar\chi(a)\) 计算，去单位常数 \(\chi(z_0)\) 后，系数是
\[
 \sum_{\substack{d\equiv d_0(g),s,m\\(d s m,q l)=1}}
   \alpha_d\beta_s b_1(E m/B)\chi(d s)\bar\chi(m)
   \begin{cases}1,&U,\\ e_q(\pm A E m\overline{d s}),& D_\pm U .
   \end{cases}                                                      \tag{5}
\]
Parseval 后 (4) 至多是 (5) 模方对 \(q,d_0,\chi\) 的和乘
\[
 \lesssim \frac{1}{gP^2S^2Q l}\lesssim\frac E{C^2 Q}.
\]
这已计入全部 \(\lambda\)，后式只用 \(F/g\le A^\kappa\)。没有再损一份 g。外层 E 与后文 \(k_0\) 都只按 \(g\) 的除数枚举。

## 3. 未移位范数和低低条件均值

置 \(q=k j,\ J=Q/K\)。有
\[
 \mathcal N(\Pi_K U)\lesssim M(K),\qquad
 M(K)=\begin{cases}
 1,&K\le A^{.130},\\
 g K B/C+B^2/K,& K>A^{.130}.
 \end{cases}                                                       \tag{6}
\]
可在特征平方和每个 \(q,k\) 上额乘 \((A l,j)\)，仍同界。事实上固定 \(k_0\mid l,j\)，把 \(\chi\) 换成模 \(k_0 k\) 的本原特征，另限 \(d,s,m\) 皆与 \(j l/k_0\) 互素。类 \(d_0\) 模方合计等于在 d 列乘 \(\psi(d)\) 后对 \(\psi\bmod g\) 作**概率平均**。未移位三列分离，在模方中共轭 m 列后合为共同的乘法多项式，长 \(\ll CB/E\)，系数平方和 \(\lesssim CB/E\)（正负 m 可分，除数界）。本原乘法大筛容量
\(k_0 K^2+CB/E\)：由 Gauss 和转到分母 \(k_0 k\) 的既约加性分数，异分数间距 \(\gg1/(k_0 K^2)\)，跨 k 用同一系数。再用
\[
               \sum_{j\asymp J}(A l,j)\lesssim J
\]
（按 \(A l\) 的除数计），得到 \(k_0 K B/C+B^2/(E K)\)。小 K 时 m 列由本原非主特征的 Pólya–Vinogradov 界、(2) 与互素容斥至多 \(\lesssim\sqrt{k_0 K}\)；主特征时按容斥后的每一等差格用 (2) 和一阶求和比较，去 m=0 亦仅 \(O(1)\)，故同界。d 列各类平方和 \(\lesssim N^2/g\)，仅 s 列用上述大筛，得到
\[
           \lesssim (E k_0/g)(1+k_0 K^2/S)\lesssim1
\]
因 \(k_0\le l=g/E,\ g A^{.260}<S\)。

低低配对不能省去 \(e_q(-Aa)\)。固定 \(k,k'\mid q\)，两投影列都仅依赖
\(a\bmod L,\ L=l[k,k']\)。置 \(J_0=q/[k,k']\)。给定单位 \(a_0\bmod L\)，在 \(a=a_0+L z,\ z\bmod J_0\) 上作单位条件均值。容斥除数 \(\delta\mid J_0\) 只取 \((\delta,L)=1\)，沿一类 z 的相位和仅当 \(J_0/\delta\mid A l\) 非零，且至多 \(J_0/\delta\)。提升数 \(\varphi(q l)/\varphi(L)\gtrsim J_0\)。故条件均值绝对值
\[
 \lesssim \frac{(A l,J_0)}{J_0}
 \le \frac{k'(A l,j)}j,\qquad\text{亦}\ \le\frac{k(A l,j')}{j'},
 \quad j'=q/k'.
\]
取几何平均，按 \(k,k'\) 的逐 q 除数重数及 Cauchy，用加权 (6)，该配对至多
\[
                      \lesssim \frac{K K'}{Q}\sqrt{M(K)M(K')}.       \tag{7}
\]
未假设 \((Ag,q)=1\)，单位纤维允许任意幂次重叠。

## 4. 移位后的投影：合并同一 j 的所有 k

对 \(K\le A^{.220}\) 有
\[
 \boxed{\mathcal N(\Pi_K D_\pm U)\lesssim D(K):=
 \frac{K B}{S E}+
 \left(\frac{B^2 Q}{N S^2 g E K}+\frac{S B^3}{N Q g^2 E}\right)^{1/2}.}  \tag{8}
\]
在 (5) 的每个模方对 d 作 Cauchy，成本 \(N/g\)，合 \(d_0\) 后 d 遍历原真素数。固定 k 先在非负平方上扩大字符至模 \(lk\) 的全部特征，原变量仍为 \(l q\) 单位。正交给因子 \(\varphi(lk)\le l k\) 和一类
\[
 m\equiv r s\bmod lk,\qquad r\in(\mathbb Z/l k)^*,\qquad
 \nu_1=(m-rs)/(l k)\in\mathbb Z.
\]
对实取定代表 r 除出 \(e_q(\pm A E r\bar d)\) 后，剩
\[
                       e_j(\pm A g\,\bar d\,\nu_1\bar s).
\]
这是因 \(El=g,\ q=k j\)，用原逆元约到模 j；**不需** \((j,lk)=1\)。d,s 大于 \(l\) 的全部素因子及 k；\((d s,q)=1\) 仅须 \((d s,j)=1\)。于是正平方可取消 \(q=k j\) 的带端门及 \(q,E\) 关系，统一扩大为 \(j\asymp J,\ k\asymp K\)。对 \((m,j)=1\) 作容斥和除数级 Cauchy，固定 \(\delta\mid j\) 后保留 \(\delta\mid m\)。结合 (5) 的前因子，
\[
 \mathcal N(\Pi_K D_\pm U)
 \lesssim \frac{K}{N S^2 Q}
   \sum_{j\asymp J}\sum_{\delta\mid j}
   \sum_{\substack{d\sim N\\(d,j)=1}}
       W_{j,\delta}(\pm A g\bar d),                                 \tag{9}
\]
\[
 W_{j,\delta}(x)=
 \sum_{k\asymp K}\sum_{r(l k)}^*
 \left|\sum_{\substack{s,m:\ m\equiv rs(l k)\\
               \delta\mid m,\ 0<|m|\ll B/E,\ s\nmid j}}
          \beta_s b_1(E m/B)e_j(x\nu_1\bar s)\right|^2 .
\]
这里 \(m\) 与 \(l k\) 互素已由 r 保证。固定 \(j,\delta\) 的同项至多 \(\lesssim K S B/(E\delta)\)，代回 (9) 给 (8) 第一项。

异项先在同一 \(j,\delta\) 内合并 k 和 r。令另一标签为 \(t,m'\)。若 \(s\ne t\)，则
\[
        z=\frac{m t-m's}{l k}\ne0,\qquad (z,st)=1,\qquad
        e_j(x z\overline{st})
\]
是差相位；非零和互素由真素数及 \(0<|m|,|m'|<s,t\) 得到。若 \(s=t,\ m\ne m'\)，分数用 \(z'=(m-m')/(lk)\) 与 s，亦为非零既约。两类分数绝对值均
\(\ll B/(g K S)\)。除分母与 j 的互素门外，合并后的表只依赖 \(\delta\)，不依赖 j,d。下一节证明其系数平方和
\[
                           \lesssim S^2(B/(E\delta))^2/l .            \tag{10}
\]

设 \(a_*=(Ag,j),\ j'=j/a_*\)。因 \(s,t\nmid Ag\)，原分母与 j 的互素条件正是与 \(j'\) 互素。对应单位斜率 \(x'=\pm(Ag/a_*)\bar d\bmod j'\)，每个 \(x'\) 至多 \(O(1+N a_*/J)\) 个 d。对固定 \(\delta,a_*\) 按 j,d Cauchy，第一项计数 \(\ll (J/a_*)N\)，另一项用上述重数后补全 \(j'\ll J\) 与全部单位 \(x'\)。由 \(J\gg N\)，计数和重数的乘积 \(\ll JN\)。用 #578 §1 在乘法变换**之前**的加性有理数大筛，分母至多 \(O(S^2)\)，至多两枚素因子，宽 \(O(B/(g K S))\)，故容量
\[
                             J^2+S^3 B/(g K).
\]
代入 (10) 得 (9) 未乘前因子时的异项至多
\[
       \lesssim \sqrt{JN}\sqrt{J^2+S^3 B/(g K)}\,\frac{S B}{E\delta\sqrt l}.
\]
对 \(\delta\ll B/E\) 调和求和，\(a_*\mid Ag\) 按除数求和，乘 (9) 前因子、用 \(l=g/E,\ J=Q/K\)，即 (8) 第二项。此处扩大的是已合并 k,r 后的模方，不把异项自身当成非负。

## 5. 同一有理频率的能量

先看 \(s\ne t\)。给定 \(st,z\)，有序素数对至多两种，可固定次序。两条记录 \(m_i,m_i',k_i\) 满足
\[
 m_i t-m_i's=l k_i z,\qquad
 m_1 k_2\equiv m_2 k_1\pmod s,\qquad
 m'_1 k_2\equiv m'_2 k_1\pmod t.
\]
因 \(KB\ll A^{-.004692} S\)，两个同余都是整数等号。令 \(a=(k_1,k_2)\asymp T,\ k_i=a p_i,\ (p_1,p_2)=1\)。则
\[
 m_i=p_i m_*,\quad m'_i=p_i m'_*,\quad
 \delta\mid(m_*,m'_*),\quad
 0<|m_*|,|m'_*|\ll BT/(E K),\quad (m_*,l)=1 .
\]
固定 \(s,m_*,m'_*\)，由 \(l\mid m_*t-m'_*s\) 可取的 t 至多 \(O(S/l)\)。取定后 \(a\mid (m_*t-m'_*s)/l\ne0\) 只有除数多种。每个 r 由原 \(m_i,s,k_i\) 唯一确定，总数
\[
          \lesssim (K/T)^2\big(B T/(E\delta K)\big)^2 S^2/l
                    =S^2(B/(E\delta))^2/l .
\]
非空时两个非零倍数的上界本就至少为 \(\delta\)，故无额外格余项。

\(s=t\) 时，非空迫 \((\delta,l)=1\) 且 \(B/(E\delta)\gg l\)，因为 \(m\ne m'\) 同时同余模 l 且被 \(\delta\) 整除。先计 s 和该对数，再用 \(k\mid (m-m')/l\ne0\)，记录数 \(\lesssim S(B/(E\delta))^2/l\)。固定 \(s,z'\) 至多 \(O(KB/(E\delta))\) 条记录，由 \(KB<S\) 得 (10)。以上证明同时保留正负 m 和端点，未要求频率标签独立随机。

## 6. 同帽配对、临界端点与余项

固定两列模式、E 和同一 \(q,v\) 带。逐 \(q,d_0,\lambda\) 以同一正交投影计算
\[
 \langle D_- U,\Pi_K U'\rangle
       =\langle\Pi_K D_- U,\Pi_K U'\rangle,
 \qquad
 \langle D_-\Pi_K U,U'\rangle
       =\langle\Pi_K U,\Pi_K D_+ U'\rangle .
\]
故两项均由 (6)(8) 界为 \(\lesssim\sqrt{D(K)M(K)}\)。逐低带合并，按 (7) 扣低低一次，即得全配对减去高高；低高、高低分别亦如此。这里没有把逐个高导子估计相加，也没有给 \(D_\pm\) 以额外平滑假设。

下表指数取 \(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0=.166050,.172850,\ \rho=.499997,.500001\) 的全部 32 个端点。置 \(c=\nu+\sigma,\ b=c-.499990,\ f=\nu-j_0-\eta,\ \sigma=\pi-j_0,\ \xi=.220\)。忽略可任小的 \(\kappa\) 及对数，\(E\ge1\)，对 \(\log_A K\in[0,\xi]\) 按每项单调性取界：

|量|指数上式|最大值|
|---|---|---:|
|小 K 大筛附加项|\(f+.260-\sigma\)|−.025960|
|移位同项，亦即碰撞门|\(\xi+b-\sigma\)|−.004692|
|同项乘 \(B^2/K\)|\(3b-\sigma\)|−.006992|
|同项乘 \(gKB/C\)|\(f+2\xi+2b-c-\sigma\)|−.237120|
|移位异项根内第一项|\(2b+\rho-\nu-2\sigma-f\)|−.265423|
|移位异项根内第二项|\(\sigma+3b-\nu-\rho-2f\)|−.210287|
|大 K 的 \(M(K)\)|\(\max(f+\xi+b-c,2b-.130)\)|+.087700|
|低低 (7)|\(2\max(\xi,f+2\xi+b-c,2b)-\rho\)|−.059997|

小 \(K\le A^{.130}\) 取 \(M=1\) 时，移位同项要用 \(.130+b-\sigma\le-.094692\)。大 K 的异项乘 \(M\) 至多 \(A^{-.210287/2+.087700}\)。因此 \(D M\) 的最坏指数为 \(-.006992\)，开根为 \(-.003496\)。\(J/N\) 的指数至少 \(.499997-.220-.275298=.004699\)，其用途仅是 (9) 后的取样。\(E,k_0,a_*\) 的除数合计、\(\delta\) 的调和代价、K 倍段数与帽费用均在 (1) 余量内。证明只用上述窄 v 带；两边均 \(k>A^{.220}\) 的原高高及其他带仍未支付。

---

# 31.16 真二素：同一顶段窄移位，频谱分界由 .220 提至 .397

续《31.16 真二素：顶段窄移位，同一分母带内的低导子与全列配对》（下称前稿），沿用其中 (1)–(10) 和所有变量。真实范围仍是
\[
 .499997\le\rho\le .500001,\qquad |v|\le A^{.000002},
\]
可限任意 \(q,v\) 子集。原低导子之外另分两个不交区间。记四个乘法投影为
\[
  L:\ k\le A^{.220},\qquad
  I:\ A^{.220}<k\le A^{.273},\qquad
  T:\ A^{.273}<k\le A^{.397},\qquad
  H_*:\ k>A^{.397}.
\]
本稿证明原配对与 \(H_*\) 对 \(H_*\) 之差，仍相对逐 g 的 A 基准为 \(O(A^{-.002})\)。保持有符号的原移位；未估 \(H_*\) 对 \(H_*\)。以下按每带 \(k\asymp K,\ \xi=\log_A K\) 写，跨端点即切断，定倍数均许 \(o(1)\)。

## 1. 两个未移位界真正取小

前稿 (6) 的两个证明本身均不限 K。在固定 \(E,k_0\) 时分别得到
\[
 (E k_0/g)(1+k_0K^2/S),\qquad k_0K B/C+B^2/(E K).
\]
两者都允许在每个特征平方上乘 \((A l,q/k)\)，因为固定 j 的共同大筛后才求和 j。用 \(E k_0\le g,\ k_0\le g,\ E\ge1\)，再作除数级合计，故
\[
 \mathcal N(\Pi_K U)\lesssim
             \min\{1+gK^2/S,\ gK B/C+B^2/K\}.                       \tag{11}
\]
置 \(c=\nu+\sigma\)。对全部 \(\xi\le\rho\)，右侧指数至多
\[
 \max\left(0,\ f+\rho+b-c,\ \frac{4b+f-\sigma}{3}\right)
 \le .049807 .
\]
确实第一上式的增长项 \(f+2\xi-\sigma\) 与第二上式的下降项 \(2b-\xi\) 的较小值最多是二者交点高度，第二上式的增长项 \(f+\xi+b-c\) 单独用 \(\xi\le\rho\) 即可。32 个角点给出 \(f+\rho+b-c\le.047573,\ (4b+f-\sigma)/3\le.049806\overline6\)。因此全部未移位范数平方（或任一特征子集的范数平方）至多 \(\lesssim A^{.049807}\)。在 T 内，第二界的两个指数分别至多 \(-.055428,-.055300\)。由 \(D_\pm\) 是单位乘子，任一边属于 T、另一边取任意未移位投影再配原相位，绝对值
\[
                    \lesssim A^{(.049807-.055300)/2}.               \tag{12}
\]
这里投影两端都在乘 \(D_\pm\) 之前选定，不假设乘后还在同一子空间。

## 2. 区间 I 内合并同一 j 的移位能量

保持前稿 (9) 的原次序。因为 \(\xi\le.273<\nu,\sigma\)，仍有 \(k<d,s\)，故去掉随 k 的带端限制后，仍只须 \((d s,j)=1\)。\(J=Q/K\) 允许小于 N。合 k,r 的频率表满足
\[
          \text{系数平方和}\ \lesssim
                (1+B)\,\frac{S^2}{l}\left(\frac{B}{E\delta}\right)^2 . \tag{13}
\]
同 s 的异项要求 \(0<|m-m'|\ll B/E\) 且 \(l k\mid m-m'\)，因 \(k>A^{.220}> A^{.108850}\ge B\)（定倍数不影响）而为空。真正同项仍是前稿 (8) 的第一项。

对 \(s\ne t\)，先计记录。非空时 \((\delta,l)=1\)。固定 \(s,m,m'\)，有 \((m,l)=1\)，故
\(l\mid m t-m's\) 给 t 模 l 的一类，至多 \(O(S/l)\) 种。再由 \(k\mid(m t-m's)/l\ne0\) 恢复除数级 k，r 由 \(m,s\) 唯一给出。故共 \(\lesssim S^2(B/(E\delta))^2/l\) 条。给定合并后的 \(st,z=(m t-m's)/(l k)\)，首先选至多两种有序素数对。固定 m 后由
\[
                 k\equiv m t\,\overline{l z}\pmod s
\]
恢复唯一 k，因为 \((l z,s)=1\) 且 \(k<s\)。再由等式恢复 \(m'\)。所以重数至多 \(O(1+B/(E\delta))\)，给 (13)。这里没有用已失效的 \(KB<S\)。

固定 \(\delta,a_*=(Ag,j)\) 作前稿 (9) 后的 Cauchy，j,d 计数与每单位斜率的 d 重数相乘至多
\[
          \ll (J/a_*)N(1+N a_*/J)\le JN(1+N/J).
\]
\(a_*\ll J\) 对非空段成立。#578 §1 的加性前置容量仍为 \(J^2+S^3 B/(g K)\)。故 (8) 在 I 上改为
\[
 \mathcal N(\Pi_K D_\pm U)\lesssim \frac{K B}{S E}
 +\left((1+B)(1+N/J)
       \left[\frac{B^2Q}{N S^2 g E K}+\frac{S B^3}{N Q g^2 E}\right]\right)^{1/2}.   \tag{14}
\]
两个附加代价均在根内。32 个角点按 \(0\le\max(0,\nu+\xi-\rho)\le.048301\) 和 \(b\le.108850\)，第一根内项指数至多 \(-.265423-.220+.108850+.048301=-.328272\)，第二项至多 \(-.210287+.108850+.048301=-.053136\)。I 上 (11) 可用 \(M(K)\lesssim A^{2b-\xi}\)，因为 \(f+2\xi-b-c<0\)。同项与 M 的乘积指数仍至多
\[
                   3b-\sigma\le-.006992,
\]
异项与 M 的乘积指数至多 \(-.053136/2-.002300\)。照前稿 §6 用同一 \(q,v\) 带的 Cauchy，I 对全列、全列对 I 均 \(\lesssim A^{-.003496}\)（未计实模式费用）。

## 3. 跨分带的扣项

写 \(\mathcal B(X,Y)=\langle D_- X U,Y U'\rangle\)，X,Y 均是投影，1 指全列。取 \(P_*=L+I+T\)，则精确有
\[
 \mathcal B(1,1)-\mathcal B(H_*,H_*)=
       \mathcal B(P_*,1)+\mathcal B(1,P_*)-\mathcal B(P_*,P_*).        \tag{15}
\]
前两项由前稿、(12)、(14) 分别付。最后一项中带 T 的任一配对用 (12)，L 对 L 用前稿 (7)。对 I 对 I，取前稿 (7) 与普通 Cauchy 的较小值，指数
\[
     2b-(\xi+\xi')/2+\min(0,\xi+\xi'-\rho)
             \le 2b-\rho/2\le-.0322985 .
\]
对 I 对 L，式 (7) 仍适用，I 上用 \(2b-\xi\)，L 上用 \(\max(0,2b-\xi')\) 界相应平方指数（小 K 用 1，大 K 在该段 \(f+\xi'+b-c<0\)）。所得上界指数至多
\[
 \xi/2+\xi'+b-\rho+\tfrac12\max(0,2b-\xi')
 \ \le\ .273/2+.220+.108850-.499997=-.034647 .
\]
反向同样。用前稿 §1 的两列模式和 v 积分费用至多 \(A^{.0003}\)，最弱 (12) 的指数 \(-.0027465\) 足够保留 \(-.002\)。此证明只在同一带内合并全部有符号配对，未把不同的正平方相减当成正量。


---

# 第一盒真指定类：固定行列式 A 的两行恢复与三处投影

沿第 531 篇 (1)、(150′) 的真 56，不放大。$n,d$ 为 $XY$ 的两份积，$u,s,t$ 为 $D$ 段素数；$g\sim G\lesssim F$ 且 $n-d=l g,\ l\sim B$。取
\[
 N=XY,\ M=A/N,\ B=Ve,\ R=D,\ F=N/B,\ C=NR,\ 
 H=BR^2/M,\ L=R/H,\ J=M/B=RL,\ Z=NJ=A/B .
\]
变量名 $Y_0$ 是整数，不是 $Y$ 槽。沿用 (150′) 的共同光滑帽、整轴 Poisson、代表点尺度及 $\lesssim$ 约定，允许对数伸缩。回到 (150′) **放宽 d 以前**：保留 $l\sim B$，不要求证明放宽后的每一行。仍只需证明这个正平方 $\ll C N R^2 A^{-\epsilon}$。下述新归约独立于 (155′)–(166′)。

## 1. 双向整数恢复

在原单位残差上，$\ell=-l,\ d=n+g\ell,\ c=nu$；有 $(n,\ell)=1,\ (Ag,c)=(d,c)=1$，$s\nmid c$ 当且仅当 $s\ne u$，同样适用于 t。取
\[
 d z-c y=A g.
\]
因 $(n,g)=1$，有 $u y\equiv z\bmod g$。故 $Y_0=(uy-z)/g$ 为整数，且
\[
 \mathcal M=\begin{pmatrix}\ell&Y_0\\ n&z\end{pmatrix},
 \qquad \det\mathcal M=\ell z-nY_0=A,\qquad u\mid z+gY_0.
                                                                  \tag{167'}
\]
反过来由 (167′) 得 $y=(z+gY_0)/u$，代入即得 $d z-c y=A g$，特别 $z\equiv A g\bar d\bmod c$。固定 $\ell,n$，行列式 A 的第二列间恰差 $(r\ell,r n)^T$，$r\in\mathbb Z$；u 条件为
\[
             z+gY_0+r(n+g\ell)\equiv0\pmod u,                   \tag{168'}
\]
恰选一个 r 类。选中类的下一次提升恰是 $(y,z)\mapsto(y+d,z+c)$。

固定 $\ell,n$，先在所有行列式 A 的第二列中以 $|Y_0|\ll M,\ |z|\ll Z$ 的非负光滑帽取样。这样的提升有 $\gg J$ 个：先取 $0\le z<n$，则 $|Y_0|\ll M$，随后平移 $|r|\ll J$。**对每个这样的代表**，(151′) 的整轴 Poisson 和减项合并后，每个 $s\ne u$ 给
\[
 H \sum_{r:\ (168')} 
 \widehat\psi\left(-\frac{H(z+n r)}{s n u}\right)
 \left(1_{s\mid z+n r}-\frac1s\right)+O(A^{-D})
\]
（任意固定 D）。这里 $r$ 轴整个和在原提升之间不变，故可在取正平方以后提 $H^2/J$；$|r|\lesssim J$，实际命中的 r 只有 $\lesssim L$ 个。将 $1/s$ 换成 $1/(s+1)$，每行除 H 后的总误差 $\lesssim L/R$，原行数 $\lesssim C N$，对误差平方足够。以下写
$P_p(a)=1_{p\mid a}-1/(p+1)$，所有右素数都与 A 互素。

至此把整个正量放大到所有 $\ell,n,Y_0,z$ 在上述帽与行列式 A 内，不再要求原单位；$\ell$ 在负紧段、n 在正紧段，s 仍只排除 u。即使 $u\mid n+g\ell$，(168′) 也无解，因为 $u\mid z+gY_0$ 将推出 $u\mid A$。故 (168′) 内两次 r 仍恰差 $u k$，$|k|\lesssim L$。每 g 的实矩阵总数 $\lesssim A$：若 $a=(n,\ell)\mid A$ 则第一列 $\ll NB/a^2$ 种，每列 $\ll a J$ 次提升。扩张前的充分预算为
\[
 \frac{C N R^2 J}{H^2}=A F J L,\qquad C N=A F/L .                  \tag{169'}
\]

## 2. 同一剪切后没有独立的 J 个位置

令 $r'=r+u k$，换元 $\mathcal M\mapsto\mathcal M\bigl(\begin{smallmatrix}1&r\\0&1\end{smallmatrix}\bigr)$，新第二列仍记作 $(Y_0,z)^T$。于是 (168′) 为 $u\mid z+gY_0$，两份帽为
\[
 \widehat\psi\left(-\frac{H z}{s n u}\right)
 \overline{\widehat\psi\left(-\frac{H (z+n u k)}{t n u}\right)} .
\]
r 只在原代表的实权 $w((Y_0-r\ell)/M,(z-rn)/Z)$ 内；$J^{-1}\sum_r w$ 是归一变量的共同光滑权（截尾到略大实框，固定阶导数至多小幂），不再有 r 相位。因此不能拿右侧 $J$ 个共同平移作彼此独立的谱向量。剩下预算是 $A F L$，须在原分离实模式下估
\[
 \sum_{\det\mathcal M=A}\ \sum_{\substack{g\sim G,\ u,\ |k|\lesssim L\\s,t\ne u}}
 W\,\beta_s\bar\beta_t\,
 1_{u\mid z+gY_0}\,P_s(z)P_t(z+n u k) .                         \tag{170'}
\]
$W$ 在 $\ell/B,Y_0/M,n/N,z/Z,g/G,u/R,k/L,s/R,t/R$ 上有统一光滑控制；截尾与尺度对数因子按小幂处理。矩阵和与离散标签的分离可取 Fourier 模式总费用 $\lesssim1$，但不能将 $k$ 或 $g$ 的筛独立于其实际标签随意重排。

$z+gY_0=0$ 时 $-(n+g\ell)Y_0=A$，每 g 只有 $\lesssim B$ 个这样矩阵。$z=0$ 或 $z+nuk=0$ 强迫 $n\mid A$，全部这样的矩阵每 g 至多 $\lesssim B J=M$。粗计前一族费用 $\lesssim G B R^3 L$，后一族中去掉前族后 u 仅有除数个，费用 $\lesssim G M R^2 L$；后者在中心只省 $.01$，但全框仍有 $R^2/N\le A^{-.00978}$。其余行固定 $\mathcal M,g$ 只有除数个 u，固定 k 对 s 或 t 的绝对和各 $\lesssim1$。故 $k=0$ 费用 $\lesssim A G$；$k\ne0,s=t$ 时不可能同中，因 $s$ 不整除 $uk$，否则 $s\mid n,z$ 与 $s\nmid A$ 矛盾，费用 $\lesssim A G L/R$。这些都保留两份原帽。去掉 $k=0$ 及 $s=t$ 后，恢复两个等式族，按完整矩阵继续。

## 3. u 坐标的常数分量可付

将 (170′) 的 u 指示写成 $P_u(z+gY_0)+1/(u+1)$。常数项中先固定 $a=(n,z)\mid A$，用本原行 $\theta=(n/a,z/a)$，其尺度 $N/a,Z/a$。给定 $\theta$，第一行的可能数 $\lesssim 1+a/F$，因 $(\ell,Y_0)$ 的平移步长为 $(n/a,z/a)$。吸收矩阵实权后得到的行权平方和 $\lesssim A$：$a\le F$ 时用矩阵总数，$a>F$ 时用 $(1+a/F)^2 NZ/a^2\lesssim A$。右素数都不整除 a。

固定不同素数 $s,t$，第一投影在 s 处固定，第二投影在 t 处由 $m=u k\bmod t$ 决定。$k\ne0$ 时一个整数 m 在 $|m|\lesssim J$ 内按除数计，每个标签有 $\lesssim1/R$ 权，故同类权至多 $\lesssim L/R$，全部权至多 $\lesssim L$，平方和至多 $\lesssim L^2/R$。t 的减均值正交投影不增平方范数。合 g 用三角后，模 $st$ 的本原表（计入两种次序）的均方能量总和
$\lesssim G^2 L^2/R$，已在这里合 $s,t$。由 (113′) 和 Cauchy，常数段费用
\[
 \lesssim A^{1/2}(N Z+R^4)^{1/2}\, G L/\sqrt R
 \lesssim A G L\sqrt{F/R},\qquad N Z=A F .                      \tag{171'}
\]
这是独立于 (156′) 的真同帽付款。

## 4. 剩余是何种矩阵系数

在 $q=ust$ 三枚不同素数，$V_q=\bigotimes_{p\mid q}\ell^2_0(\mathbb P^1(\mathbb F_p))$ 用计数范数，$E_p(v)$ 是射影点的单位点质量减去均匀向量。$\rho_q(\mathcal M)$ 表示模 q 的射影置换。则
\[
 \begin{split}
 &P_u(z+gY_0)P_s(z)P_t(z+nuk)\\
 &=\left\langle \rho_q(\mathcal M)
      (E_u(0,1)\otimes E_s(0,1)\otimes E_t(uk,1)),\
        E_u(1,-g)\otimes E_s(1,0)\otimes E_t(1,0)\right\rangle .
 \end{split}                                                       \tag{172'}
\]
固定 u,s,t、分离实模式后，左标签向量范数 $\lesssim\sqrt G$，右标签向量范数 $\lesssim\sqrt L$，由 $G,L\ll R$ 及两端不同标签对应不同点。矩阵算子是对所有 $\det\mathcal M=A$ 按**同一权** $W_0(\ell/B,Y_0/M,n/N,z/Z)$ 合 $\rho_q(\mathcal M)$。若有 $\sqrt A$ 的全算子界，按每层先估绝对值仍只给
\[
 R^3\sqrt{A G L}/(A F L)\lesssim R^3/\sqrt{A F L},
\]
中心指数 $+.0625$。这只是比较尺度，不主张已有这样的算子定理；即便在某个 Hecke 展开中仅付 $A^{7/64}$ 的逐点特征值损失，额外损失也在这**之上**，不能把消掉该损失理解为达到预算。原矩阵的实形状为
$\mathcal M/\sqrt A=a_{1/F}\,\Omega\,a_{1/J}$，$a_y=\mathrm{diag}(\sqrt y,1/\sqrt y)$，$\Omega$ 在固定紧部或对数伸缩内。统一谱估计还需控制两端真实的非紧伸缩。这里只留 (170′) 中三投影的符号相关为未付。

---

# 31.16 真三素 XW：双 W 完成后的四标记共用能量

沿用《高分母的真零列与非零列交叉》及《双非零主带中的加性 Fourier 互配》式 (1)。本稿回到**未切 b** 的双非零全列，先合两份余类；不把删去 b 子集后的核当成本稿的完整核。这里证明同层能量，仍需跨层的有符号抵消。以下 \(\lesssim\) 可损任意小幂及前文截断参数的固定倍小幂。若不作特别说明，不要求 \((q,h)=1\)，也不要求 \(n_i,k_i\) 为 h 或 q 的单位。

## 1. 两列的长度

沿用 \(N=XW,\ F=N/L,\ R=A/L,\ F A^{-\eta}<h\ll F\)。分 \(q\asymp Q,\ 1+|v|\asymp V\)，在
\(q^2(1+|v|)>A^{.9398},\ q(1+|v|)\lesssim\sqrt A\) 上置
\[
 Z=XT,\qquad B=QVTN/A,\qquad K=Q V h/W,\qquad
 \delta=(QV)^2/A,\qquad KB=h Z\delta .                         \tag{1}
\]
允许原物理格对数尺度。\(p_i\sim X,\ t_i\sim T\) 均为真素数，不除 A。下文重点是
\((p_1t_1,p_2t_2)=1\)，不要求 \(p_i\ne t_i\)；其余重合另计，不作删除。由 \(QV\gtrsim A^{.4699}\) 及 \(QV\lesssim A^{.5}\)，在原六轴外框
\((x,y,z,\pi,\eta_{\rm right})=(.166098,.275288,.275554,.499582,.061696)\pm.000010\)，
\(.166050\le\log_A T\le.167492,\ w=1-x-y-z\) 上有
\[
 \begin{array}{c|rrrrrr}
       & B/h & B/(h^2\delta)&K/(hB)&\min(X,T)/B & Z/K & Z/(B h)\\ \hline
 \log_A\text{ 下界}&.0296&.005846&.100240&.049418&.061258&.1600
 \end{array}                                                      \tag{2}
\]
至小幂。用后五项时取 \(QV=\sqrt A,\ h=F\) 即给下界（第三项与二者无关）。例如 \(K/(hB)=A/(W T N)\)，而 \(B/(h^2\delta)=T N/(h^2 Q V)\)。第一项也可直接用 \(\nu+\sigma-.5301-f=q_{\rm right}-.5301\)，其中 \(q_{\rm right}=\pi+\eta_{\rm right}\)。

## 2. 保留 h 上的单位门后再作 Poisson

两列用顺序 \(G\overline{G'}\)，每列 D 是哑变量。先合 \(d_0\)，写
\(z_i=n_i\bar t_i\bmod hq\)，\(0<|n_i|\lesssim B\)。因 \(|n_i|<p_i,t_i\)，两标记均不除 q，亦不除 h。置 \(\lambda_0=a\lambda\bmod h\)，于是原条件等价于
\[
 z_1\equiv z_2\pmod h,\qquad
                   a D_i\equiv z_i-\lambda_0 q\pmod{hq} .          \tag{3}
\]
确实 (3) 自动有 \(D_1\equiv D_2(h)\)，恢复唯一 \(d_0\)。

固定小 \(a_{*,i}\le A^\epsilon\) 的整除及 \(f_i=(D_i,h^\infty)\le A^\gamma\)。若 \(a_{*,i}\) 的 h 素数部分不除 \(f_i\) 则为空；否则 \(D_i=p_i c_i w_i,\ c_i=[a_{*,i},f_i],\ (w_i,h)=1\)。设
\[
 g_i=(c_i,hq),\quad H_i=hq/g_i,\quad v_i=p_i c_i/g_i,\quad
 r_i=v_i t_i .
\]
则 \((v_i,H_i)=1\)，要求 \(g_i\mid z_i-\lambda_0 q\)；这在 \(\lambda_0\) 上若相容，合为模
\(m=[g_1/(g_1,q),g_2/(g_2,q)]\mid h\) 的一类 \(\lambda_*\)。
写 \(H=h/m,\ \lambda_0=\lambda_*+m j,\ j\bmod H\)，有 \(H\mid H_i\)。在该类上
\[
 w_i\equiv\bar a\,\bar v_i (z_i-\lambda_0q)/g_i \pmod{H_i}.
\]
对 \(s\mid h,\ s\nmid H_i\) 的素数，\((w_i,s)=1\) 用容斥，所得除数乘入 \(c_i\) 并重记 \(w_i,v_i,r_i\)；该除数至多 \(g_i\)，且 \(g_i,H_i\) 不变。余下每个 \(s\mid h,\ s\mid H_i\) 要求
\(s\nmid (z_i-\lambda_0 q)/g_i\)。关于 j 这或为整条允许、整条排除，或排除一类模 s；后一情形必有 \(s\mid H\)，因 \(q m/g_i=H_i/H\)。故两份门合在一起可按容斥写成 \(\lesssim1\) 个类 \(j\equiv j_0(e)\)，每个 \(e\mid\operatorname{rad}(H)\)。以上不借用小因子与 hq 互素。

对 \(w_i\) 作光滑 Poisson，第二列共轭。每列先提出 \(W/(c_i H_i)\)，对偶 \(k_i\) 取正负整数含零；原帽的归一实积分中有 \(e(-k_i W x/(c_i H_i))\)，及
\(\widehat w_i(-n_i R/(hqt_i)-v p_i W xR/(Ah))\)，其中 \(x=c_iw_i/W\asymp1\)。由帽定义和分部，\(|k_i|\lesssim K\) 足够，因 \(c_i/g_i\) 和 \(F/h\) 都为小幂；实权模长 \(\lesssim1\)，宽带亦可在 x 积分按快速衰减取 \(\lesssim1/V\)。只按实际大帽截尾。

合 j 的频率是 \(-\bar a(k_1\bar v_1-k_2\bar v_2)\bmod H\)，故得到
\[
 M=H/e,\quad k_1\bar v_1\equiv k_2\bar v_2\pmod M,\qquad
 M\,S(-Ah,\Delta;hq),\quad
 \Delta=\sum_{i=1}^2(-1)^{i-1} k_i\bar v_i(z_i-\lambda_e q),         \tag{4}
\]
其中 \(\lambda_e=\lambda_*+m j_0\)，逆元取模 \(H_i\)，乘以 \(g_i\) 的倍数后 (4) 在模 hq 唯一。这里已合 \(a\bmod hq\) 的全部单位，尚乘 \(\varphi(q)/\varphi(hq)\)，因此外面 M 所带的权至多 \(\lesssim M/h\)。定义真正整数
\[
               d=k_1 n_1 r_2-k_2 n_2 r_1 .                         \tag{5}
\]
有 \(M\mid\Delta,d\)，且 \(r_1r_2(\Delta/M)\equiv d/M\bmod q\)：除 M 前，额外的 \(-\lambda_e q(k_1t_1r_2-k_2t_2r_1)\) 本来是 qM 的倍数。故可降到模 \(hq/M\)，但若 \(M<h\) 或 \((r_1r_2,q)>1\)，**不宣称**给定 d 后模 \(hq/M\) 的频率唯一。下节只给由 d 合并的非负包络；对保留这些附加标签的细分能量同样成立。

## 3. 同层能量

固定所有四标记、小因子、M。在 (3)(4) 两个整关系
\[
 n_2\equiv n_1 t_2\bar t_1\pmod h,\qquad
 k_2\equiv k_1 v_2\bar v_1\pmod M
\]
下，令 \(b_d\) 为 (5) 的标签数，允许取任意子集或共同有界权的非负包络。则
\[
      \boxed{\displaystyle
       \sum_d b_d^2\lesssim\frac{K^2 B^2}{h M}
                             = Z^2\delta^2\,h/M .}                  \tag{6}
\]
因而 (4) 的 M 权和 (6) 的平方根合并至多损常数；这里还**没有**估计带 Kloosterman 核的层间和。

先单列 \(k_1 k_2=0\)。若 \(k_1=0,\ k_2\ne0\)，则 \(M\mid k_2\)，给定 \(k_2 n_2\) 只有除数级分解，\(n_1\) 有 \(\lesssim B/h\) 种，能量至多 \((K/M)B(B/h)^2\)。反向相同。两者都零的能量至多 \((B^2/h)^2\)，皆小于 (6)。以下 k 都非零。若两标签给同一 d，记第二份为加波浪号，有
\[
 k_i n_i-\tilde k_i\tilde n_i=b\,r_i/(r_1,r_2),\qquad
                     |b|\lesssim KB/Z=h\delta.                     \tag{7}
\]
因四标记跨列互素，\((r_1,r_2)\) 至多小幂。\(b=0\) 时先取 \(k_i,n_i\) 两列原标签，总数 \(\lesssim KB(K/M)(B/h)\)，另外两对均只需除数重数。

设 \(b\ne0,\ \max(|n_i|,|\tilde n_i|)\asymp B_i,\ e_i=(n_i,\tilde n_i)\)。则 \(B_i\gtrsim |b|Z/K\)，且 \(e_i\mid b r_i/(r_1,r_2)\)。因标记均大于 B，\(e_i\lesssim |b|\)，每个仅除数级选择；并且 \((e_1,h)=(e_2,h)=a_0\)，因为同余的乘子为单位。这包括 \(h\mid n_i,\tilde n_i\) 的极端。先计第一对 \(n_1,\tilde n_1\)，至多 \((B_1/e_1)^2\) 种。另一对各在模 h 的一类又是 \(e_2\) 的倍数，至多
\(\lesssim(B_2 a_0/(h e_2))^2\) 种；确实 \(B_2/(h e_2)\gtrsim Z/(K h)=B/(h^2\delta)\) 有固定幂余量。给定这些整数，第一对 \(k_1,\tilde k_1\) 是 (7) 直线上的格点，步长最大坐标 \(\asymp B_1/e_1\)，至多 \(\lesssim K e_1/B_1\) 种。第二对 \(k_2,\tilde k_2\) 各有模 M 单类，两解之差是 M 乘同类直线的整数方向；步长最大坐标至少 \(M B_2/e_2\) 的定倍，故至多 \(\lesssim K e_2/(M B_2)\) 种，由 (2) 可略掉常数 1。相乘得
\[
 \lesssim \frac{K^2 B_1 B_2}{M h^2}
                  \frac{a_0^2}{e_1 e_2}
       \le O\!\left(\frac{K^2 B^2}{M h^2}\right)
\]
至小幂。合 \(|b|\lesssim h\delta\) 及各倍段得 (6)；非零 b 部分还可另乘 \(\delta\)。

## 4. 窄带的单层诊断，不作删格

在 \(Q\asymp\sqrt A,\ V\asymp1,\ c_i=g_i=1\) 的 \(M=h\) 项，(4) 降为
\(S(-A,(d/h)\overline{r_1 r_2};q)\) 连同精确提升重数 \(\varphi(hq)/\varphi(q)\)，与原提升权抵消。式 (1) 实频 q 和两 W 帽均可作定阶光滑分离；在 q 的固定倍段上，\(\Omega_q(v)\) 也有此性质。以相对 A 的标尺，提出
\[
      \frac{R^2}{h T^2 A^2}\cdot\frac{W^2}{hQ^2}
                    \asymp_{\log}\frac{1}{Z^2 Q^2}
\]
后，仍须在同 q 下把四标记和中的相位一起估计。这里只作单层对比：\(|d/h|\lesssim Z^2\)，非零时 Codex #295 (3) 取层 \(r_1r_2\asymp Z^2\)、固定指标 A，(6) 给单层系数范数 \(\lesssim Z\)，原核须乘回 \(Q Z\)，故逐层上界 \(Q Z^2\)。小 d 的 Bessel 损失需另核；即便只看 \(|d/h|\asymp Z^2\) 的中心倍段，按 \(Z^2\) 种四标记合计也只得
\[
           Z^2/Q,\qquad .164276\le\log_A(Z^2/Q)\le.167200
\]
的正缺额。若 q 另带非光滑筛，不能直接引用该文。该诊断不是原项下界，也不把 (6) 当成跨层节省。
