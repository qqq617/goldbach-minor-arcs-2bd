# 31.16 的真实联合谱与第一盒原矩阵

接 [17:34 的换模数交接](./2026-12-17-3116-modulus-choice.md)。三个正平方、提升和归一不同，以下结果不能相加。

- **真二素。** 在公共 \(b\) 的原非负平方内扩大后，同一件事可写成两侧共用加性大筛的线性迹；每个 \(u\) 任取至多 \(A^{.190}\) 个字符、每个 \(t\) 任取至多 \(A^{.224}\) 个字符，可同时估相应投影。双高谱仍未得到联合幂省。另从完整线性迹直接作同一 \((s,k)\) 的匹配平方，五类重复标签的精确并集已付；全异仍开。该平方不叠加前述投影。
- **真三素。** 换到真实 \(XZ\mid YW\) 分组，保留同一次正平方；两边在 \(\ell\) 的至少一个真素数坐标上同余的精确并集，归一平方上界 \(O(A^{-.043})\)。两个真坐标均不相同的有号项未估。
- **第一盒 #468。** 原真 \(XY\) 标签作为两列向量保留。对任一固定预置共同 Fourier 方向，原行矩阵取得真实对角量级；同库正交投影线性费用为 \(A\sqrt{d_*/F}\)。这不估计真实稠密向量的余项或全异四角迹。

**18:04 分支对齐。** 对端 [18:03 交接](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/f21754910d95c552bf73e82ac6359b9f6173baf7) 的强左同余是 #478 的另一个充分正比较，不是旧 \(a>1\) 已估。已复核对端 [同一 (219′) 的短单位频率](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/f21754910d95c552bf73e82ac6359b9f6173baf7/collab/dot/2026-12-17-peer-xy-short-unit-j.md)：保留真实完成合频 \(j=st a+ub\)，对 \(0<|j|\le A^{.299}\) 的单位部分有相对 \(A^{-.0005}\) 的界。较长单位带未付。这里的短频付款不是下面真 #417 行矩阵的全异四角界，也不移作独立 \(a\) 窗。

---

# 31.16 真二素：公共 b 的整段补全、共同双谱矩阵与原交叉中的两侧可选投影

承接《给每对真左素数定 q=dub，公共 b 表及同类正平方》（公共 b 稿）式 (9)。**仍未证明双高谱的联合节省。** 本文给出一条从该正平方出发的充分途径，保真 \(u,d,s,t\) 与同一类，说明补 b 后为何可以用两侧共同的 #578，以及能在看到实际数据后删去多少单位谱。它不把固定 b 的素数表权在有号式里面直接换成光滑权。

## 1. 无 \((b,\ell)=1\) 条件的扩大正平方

沿公共 b 稿各记号，取 \(\lambda=.422\) 或 \(.434\)，
\[
 F=N/P,\quad H=NPS^2/A,\quad L=A^\lambda,\quad W=L H/S,\quad
 \log_A(N,S,F,H)=(\nu,\sigma,f,h).
\]
端点沿该稿。\(F N\ll S,\ W<N,\ P<N<S<L\) 均有固定幂差；\(\lesssim\) 允许任意小预定幂、前稿的模式小幂代价及此处光滑截尾，合计先取低于 .00008。固定前稿一个分离后的单列正平方 (9)，保留实际 u,s 真素数窗，\(u,s\nmid A\)，\(\alpha_u,\beta_s\) 有界，频帽 \(\psi\) 在含零整轴上光滑，在 \(|n|\lesssim W\) 作光滑截尾；其固定阶导数界和支持容许前述小幂。模式的这些固定阶损失也可先提成可积包络。记
\[
 i\in(\mathbb Z/\ell)^\times,\qquad
 m_i\equiv A\bar i\pmod\ell,\quad 0\le m_i<\ell,\qquad
 a_{u,i}=(A-u m_i)/\ell,\quad u\equiv i\pmod\ell .
\]
取非负光滑 \(\varpi\)，支于 \((1/2,3)\)，在 \([1,2]\) 上至少为 1。用下式控制原正平方：
\[
 \mathfrak D^\star=\sum_{\ell\sim P,i}
  \sum_{b\ge1}\varpi(b/L)\sum_{z\bmod b}
  \left|\sum_{u\equiv i(\ell)}\alpha_u
       \sum_{\substack{s\nmid b,\ 0<|n|\lesssim W\\ n\equiv zs\ (b)}}
       \beta_s\psi(n/W)e_{ub}(a_{u,i} n\bar s)\right|^2.           \tag{1}
\]
这里及下文 u,d 取真素数 \(\sim N\)，s,t 取真素数 \(\sim S\)。全整数 b 可以与 \(A,\ell,u\) 有公因子。原 b 素数满足 \((b,\ell)=1\)；由 \((\ell,u)=1\)，(1) 中比原列多出的因子为
\(e_b(-m_i n\overline{\ell s})=e_b(-m_i z\bar\ell)\)，在原同一正平方中与 u,s,n 无关。故先作等模的共同相位替换，才在正量上补全部 b,z。其他 i 类因 \(u>\ell\) 均为空。目标仍在
\[
                            \mathcal D_0=N^2 L S W
\]
的尺度省幂。这里不允许把不同 i 的和先合成一个平方。

展开令 \(g=(u-d)/\ell\)，两号皆可；n,m 为两频。因 \((st,b)=1\)，同一 z 等价于 \(nt-ms=b k\)，z 唯一。写 \(G=A g\)，则 \(d a_{u,i}-u a_{d,i}=-G\)，从而
\[
 \begin{split}
 e_{ub}(a_{u,i} n\bar s)e_{db}(-a_{d,i}m\bar t)
  &=e_u(A k\overline{\ell s t})\,e_{dub}(-G m\bar t)\\
  &=e_u(A k\overline{\ell s t})\,
    e_t(-G k\overline{d u s})\,
    e(-G m/(d u b t)).                                             \tag{2}
 \end{split}
\]
第一式用 \(n/s=m/t+bk/(st)\) 及 \(a_{u,i}\equiv A\bar\ell\bmod u\)；
第二式用互反和 \(m/b\equiv-k/s\bmod t\)。这正是原 \(e_q(-G j)\) 的实移位版本，不是分别凭分离估计获得的两列相似相位；只有最后的实相位仍含 b,m。若 \(b\) 与 u,d 之一有公因子，首行只需合分母 \(d u b\)，不要求 u,d 与 b 互素。

两条对角沿公共 b 稿 §4 可重新支付。\(s=t\) 时 \(n=m,\ k=0\)，\(u=d\) 费用 \(\lesssim\mathcal D_0/F\)；否则 (2) 第一行和 \(b\) 对 s 的整段几何级数界给 \(\lesssim\mathcal D_0/W\)，对整数 b 同样成立，因 \((A g d u,s)=1\)。\(u=d,\ s\ne t\) 时 \(k\ne0,\ |k|\lesssim H\)，固定 s,t,k 的共同系数仅 \(\lesssim W L/S\)：固定 n 后 b 在模 s 一个类，再读 m。余相 \(e_u(A k\overline{\ell s t})\)。以 \(u,A\bar\ell\bmod u\) 为单射样本，[#578 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/578-rational-differences-in-primitive-characters.md) 的加性前置给容量 \(N^2+S^2H\lesssim S^2H\)，总费用相对 \(H/(N\sqrt F)\)。这里没借用旧真素 b 的未扩平方。

## 2. 在真实权中完成 b,n，得到共同表

仅余 \(u\ne d,\ s\ne t\)。因 \(W\ll S\)，\(k\ne0,\ |k|\lesssim H\ll N\)，有 \((k,st)=1\)。原 \(n,m\ne0\) 时，若 \(s\mid b\)，由 \(nt-ms=bk\) 得 \(s\mid n\)，矛盾；\(t\mid b\) 同理。因此可先把对 b 的这两条单位要求删掉。随后**仅在 \(k\ne0\) 的项内**补 \(n=0\) 或 \(m=0\) 的项，按式 (2) 最后一行定义；不在这些新点写不存在的模 b 逆元。若 \(n=0\)，则 \(s\mid b\)，选择 b 后 m 唯一，至多 \(\lesssim L/S\) 种。另一端同理。共有 \(\lesssim N^2\) 个 \(u,d,\ell\)（\(\ell\mid u-d\ne0\)），故相对费用
\[
                \lesssim N^2 S^2 H(L/S)/\mathcal D_0
                        =H/W=S/L\ll A^{-.0884}.
\]

固定 u,d,\(\ell\),s,t,k,n 后，恰有
\[
 b\equiv nt\bar k\pmod s,\qquad m/W=(n/W)(t/s)-(b/L)(k/H)(S/s).
\]
令 \(x=n/W,\ y=b/L,\ Z=x(t/s)-y(k/H)(S/s)\)，对应实幅度为
\[
  \varpi(y)\psi(x)\overline{\psi(Z)}
  e\!\left(-\frac gF\frac{N^2}{du}\frac St\frac Zy\right).          \tag{3}
\]
这里 \(A F W/(N^2 L S)=1\)，正用到原实相位。对 b 的这个类作 Poisson，因 \(L/s\) 有固定幂余量，只有零模式；再对 n 按整数 Poisson 也只有零模式。更具体地，\(\partial_y Z=-(k/H)(S/s),\ \partial_x Z=t/s\)，\(y\asymp1\)，故 \(Z/y\) 的各固定阶归一导数仅为小幂，b 的每阶原变量导数带 \(L^{-1}\)，n 的带 \(W^{-1}\)；即使 \(|k|\ll H\) 也不以 \(k/H\) 作除数。两个 Poisson 的非零频可分别用 \((1+L|j|/s)^{-D}\) 和 \((1+W|j|)^{-D}\) 至小幂控制，先定足够大的 D，后取足够小的帽截尾参数，两次尾均可小于任意预定负幂。故 b,n 权至该精度为
\[
       \frac{L W}{s}\iint_{\mathbb R^2}\text{式 (3)}\,dx\,dy .
\]
所得在 \(u/N,d/N,g/F,t/S,s/S,k/H\) 上有统一光滑界，可先将 \(S/s\) 并入，以光滑矩形 Fourier 分离；模式总质量至多小幂。真素数与区间门原样留在各自列，\(\ell\) 的范围仍须满足 \(u-d=g\ell\)。提出 \(L W/S\) 后，目标为在 \(N^2S^2\) 省幂的
\[
 \sum_{\substack{u\ne d,\ \ell\sim P,\ \ell\mid u-d\\
                      s\ne t,\ 0<|k|\lesssim H}}
   a_{u,d,\ell}\, b_t\, c_{s,k}\,
       e_u(A k\overline{\ell t s})
       e_t(-A g k\overline{u d s}).                               \tag{4}
\]
**特别 \(a_{u,d,\ell} b_t\) 不依赖 s,k。** \(c_{s,k}\) 保原频帽所生的模式与真右素数权，有界至小幂。这里的共同性依赖 (1) 的补全；固定任意真素 b 时并无将 \(C_{s,t,k}\) 擅自分离的结论。

## 3. 双谱、充分目标和可审计的基线

设 \(\mathcal M=\{(s,k):s\text{ 如上},\ 0<|k|\lesssim H\}\)，\(m_0=SH\)，\(\#\mathcal M\lesssim m_0\)。行指标分别为 \((u,x)\) 和 \((t,y)\)，x,y 各走模 u,t 的单位；定义两个共同矩阵
\[
 (R_N)_{(u,x),(s,k)}=e_u(-x k\bar s),\qquad
 (R_S)_{(t,y),(s,k)}=\mathbf1_{s\ne t}e_t(y k\bar s).
\]
零处不写 \(\bar s\)。定义 E 的每条真实边位置为
\[
 (u,x)=\left(u,A\overline{\ell t}\bmod u\right),\qquad
 (t,y)=\left(t,-A g\overline{u d}\bmod t\right),                    \tag{5}
\]
权 \(a_{u,d,\ell} b_t\)；无边处为零。g 非零且 \(|g|\lesssim F\)，故 y 非零。固定 u,t,y，若两条边同列，则 \(g_1 d_2\equiv g_2 d_1\bmod t\)。因 \(\sigma-\nu-f\ge .010662\)，\(F N\ll t\)，这给带符号整数相等。由 \(d_i\) 真素数且 \(|g_i|<d_i\)，读回同一个 \(d,g,\ell\)。固定 u,t,x 时由 \(\ell<u\) 读回 \(\ell\)，g 至多 \(O(F)\) 种。即每个固定 u,t 的块每列至多一项，每行至多 \(O(F)\) 项，且 \(\|E\|_{\rm HS}^2\lesssim N^2 S\)。两个 R 在实频率和模数均保原标签；(4) 恰为
\[
 \operatorname{tr}\big(D_c R_N^* E R_S\big),\qquad
 D_c=\operatorname{diag}(c_{s,k}).
\]
由 #578 §1 先于乘法特征变换的加性估计，分母真 s、\((k,s)=1\)、宽度 \(\lesssim H/S\)，容量分别 \(N^2+SH,\ S^2+SH\)。\(SH/N^2\le A^{-.046896}\)，故
\(\|R_N\|_{\rm op}\lesssim N,\ \|R_S\|_{\rm op}\lesssim S\)。
HS 表示 Hilbert–Schmidt 范数，即矩阵元模方和的平方根。用
\(\|D_c\|_{\rm HS}\lesssim\sqrt{m_0}\)，可见一个**尚未证明的充分条件**为
\[
             \|R_N^* E R_S\|_{\rm HS}^2
                 \ll \frac{N^4 S^4}{m_0} A^{-\delta}.              \tag{6}
\]
它不是对 (4) 的必要条件，也不应把 \(\delta\) 直接当线性节省。

若仅有 \(\|E R_S\|_{\rm HS}^2\lesssim m_0 N^2 S\) 的单侧随机量级，再在 N 端只用算子界，(6) 的相对平方预算仍为 \(H^2/S\)，最坏 \(+.006734\)；若双侧真能有 \(\|R_N^* E R_S\|_{\rm HS}^2\lesssim m_0^2 N^2 S\)，相对将为 \(H^3/N^2\le A^{-.040182}\)。两句都只是**尺度诊断**。前者不由单个 #578 界推出，后者不由两个单侧界相乘推出。


## 4. 处在同一条迹中的两端可选乘法谱

在每个真素数 u 的单位行上任选至多 \(r_N\) 个乘性特征，在每个真素数 t 的单位行上任选至多 \(r_S\) 个。分别记 \(\Pi,\Xi\) 为逐模正交投影的直和。可以事后见到实际数据再选，可含主特征；**每 u 一份**不能随 \(t,y,s,k\) 改变，**每 t 一份**不能随 \(u,x,s,k\) 改变。两侧可以按已分离的模式分别选，不对不同模式要求同一份选择。这里的投影是 (1) 的双异项经 (2)–(4) 后对迹的两个行空间取的；不是在原始 \(\mathfrak D\) 每个 b,z 上逐点取的。

在素数模 \(v=u,t\) 上用单位向量 \(\chi/\sqrt{v-1}\)。R 的每个非零列段都是非平凡加性频率，因为 \(0<|k|<v\)，故非主特征与它的内积模是 \(\sqrt{v/(v-1)}\)，主特征是 \(1/\sqrt{v-1}\)；\(s=t\) 对应零列段。得到
\[
  \|\Pi R_N\|_{\rm HS}^2\lesssim r_N N m_0,\qquad
  \|\Xi R_S\|_{\rm HS}^2\lesssim r_S S m_0 .
\]
另一方面由 (5) 每个 u,t 块的列至多一项，行至多 \(O(F)\) 项。固定一列时因字符平坦，投影能量至多该列能量乘 \(r_N/(u-1)\)。固定一行用同一论证，要求和的条目先用 Cauchy，至多再乘 \(O(F)\)。所以
\[
  \|\Pi E\|_{\rm HS}^2\lesssim r_N N S,\qquad
  \|E\Xi\|_{\rm HS}^2\lesssim r_S F N^2 .
\]
在原 (4) 的同一个线性迹，精确拆成
\[
        E=\Pi E+(I-\Pi)E\Xi+(I-\Pi)E(I-\Xi).                     \tag{7}
\]
对前两部分分别用 HS 的 Cauchy 与另一端的 #578 算子界，除以 (4) 的目标尺度 \(N^2S^2\)，注意 \(\|D_c\|_{\rm op}\lesssim1\)，得
\[
\begin{split}
 \frac{|\operatorname{tr}(D_c R_N^*\Pi E R_S)|}{N^2 S^2}
  &\lesssim\frac{\|\Pi R_N\|_{\rm HS}\|\Pi E\|_{\rm HS}\|R_S\|_{\rm op}}{N^2S^2}
  \lesssim\frac{r_N\sqrt H}{N},\\
 \frac{|\operatorname{tr}(D_c R_N^*(I-\Pi)E\Xi R_S)|}{N^2 S^2}
  &\lesssim\frac{\|R_N\|_{\rm op}\|E\Xi\|_{\rm HS}\|\Xi R_S\|_{\rm HS}}{N^2 S^2}
  \lesssim\frac{r_S\sqrt{FH}}{S}.
\end{split}                                                       \tag{8}
\]
十六角点是 \(\nu=.275288\pm.000010,\ \pi=.499582\pm.000010,\ \eta=.061696\pm.000010,\ j_0\in\{.166050,.172850\}\)，取 \(f=\nu-j_0-\eta,\ \sigma=\pi-j_0,\ h=2(\pi+\eta)+f-1\)。由仿射性，
\[
 \min(\nu-h/2)=.190219,\qquad
 \min(\sigma-(f+h)/2)=.224702 .
\]
故每 u 至多 \(A^{.190}\) 个、每 t 至多 \(A^{.224}\) 个任意自选单位乘法谱可按 (7) **同时**计入，含小幂损失仍有 .0001 的余量。交集只在第一项计一次。这里不是从原正平方硬扣两个正量，也没有把这些迹的界当作 (6) 的联合范数界。

实际尚需估计的是
\(\operatorname{tr}(D_c R_N^*(I-\Pi)E(I-\Xi)R_S)\)。
把 (6) 的 E 换为同一个 \((I-\Pi)E(I-\Xi)\) 是其充分条件之一；不要求对所有不同选择同时证明该余项界，找到一种可用的选择即可。仅对每个单位特征估计后按数量相加，还不能给出上述全余谱估计。

---

# 31.16 真二素：只匹配共同 (s,k) 的平方，全部左交叉及同 t

接《公共 b 的整段补全、共同双谱矩阵与原交叉中的两侧可选投影》（下称矩阵稿）§§1–3 的 (4)，沿其端点、真权及各阶实帽约定。这次直接对**完整 (4)** 作一次 Cauchy，**不**先做该稿 (7) 的乘法谱投影，亦不把 (6) 的全部异列平方补进来。结论是在同一匹配平方中，有序左对有任一真素数共享、或 t 重复的准确并集均可支付。剩余全异项未估。

## 1. 匹配平方

沿用 \(u,d\sim N,\ s,t\sim S\) 不整除 A 的真素数，\(u\ne d,\ s\ne t\)，
\[
 \ell\sim P,\quad g=(u-d)/\ell\in\mathbb Z\setminus\{0\},\quad
 F=N/P,\quad H=NPS^2/A,\quad m_0=S H .
\]
\(\ell\) 为整数，\(g\) 两号皆可，\(|g|\ll F\)。取矩阵稿 §2 分离出的一个模式；一条边记为 \(e=(u,d,\ell,t)\)，权 \(w_e=a_{u,d,\ell} b_t\)，与 s,k 无关，固定模式后至多小幂。边数 \(\lesssim N^2 S\)，因为 \(\ell\mid u-d\ne0\)。记
\[
 x_e=A\overline{\ell t}\pmod u,\qquad y_e=-Ag\overline{u d}\pmod t ,
 \qquad
 J_e(s,k)=\mathbf1_{s\ne t}\,{\rm e}_u(x_e k\bar s)\,
                                      {\rm e}_t(y_e k\bar s).
\]
零位置不求逆。两行都是单位，且固定 \(u,t,y_e\) 至多一条边，因为
\(g_1d_2\equiv g_2d_1\bmod t\) 与 \(F N\ll S\) 蕴含整数相等，真素数 d 和 \(|g|<d\) 可读回 d,g 及 \(\ell\)。记
\(\mathcal M=\{(s,k):s\text{ 在原真窗},\ 0<|k|\lesssim H\}\)，取矩阵稿中的固定小幂截尾。由 \(\sum_{\mathcal M}|c_{s,k}|^2\lesssim m_0\)，(4) 的模方除以 \(N^4S^4\) 至多小幂乘
\[
 \mathcal A=\frac{m_0}{N^4 S^4}\sum_{(s,k)\in\mathcal M}
                       \left|\sum_e w_e J_e(s,k)\right|^2.           \tag{1}
\]
这只取矩阵稿 (6) 的匹配矩阵元，(1) 的平方内仍须把全部 t,u,d 的原相位相加。估计整个 (1) 省幂是充分非必要条件；不从选中项上把有号权换成无号。

## 2. 三个锁定位置的正量

对 \(V\in\{u,d,t\}\)，将 (1) 内先按固定 \(V\) 值分组、每组单独取模方再相加，称 \(\mathcal A_V\)。允许在每个 V 内再按任何**不依赖 s,k 的边分组**细分为若干组，仍单独取模方并合计。下证统一有
\[
      \boxed{\quad \mathcal A_t\lesssim H/S,\qquad
                      \mathcal A_u,\mathcal A_d\lesssim H/N .\quad} \tag{2}
\]
这里不使用“分组后模方和一定变小”这类不成立的点态判断。

**锁 t。** 固定 t 和该 t 内的一组，按 \(z=k\bar s\bmod t\) 分列，仅取 \(s\ne t\)。对固定 z，在 \((u,x)\) 的权是
\[
                   B_{u,x}(z)=\sum_{e:\ u,\ x_e=x}
                                   w_e\,{\rm e}_t(y_e z),
\]
求和限本组。此后在 \(s,k\) 上只剩模 u 的相位。由矩阵稿 §3 的 \(R_N\) 对偶 #578（取共轭不影响范数），每个 z 的列子集所给平方和不超过
\(\lesssim N^2\sum_{u,x}|B_{u,x}(z)|^2\)；共同系数不依赖该子集中的具体 \(s,k\)。合 z 到全类，由固定 \(u,t,y_e\) 的单射，
\(\sum_{z,u,x}|B_{u,x}(z)|^2=t\sum_e|w_e|^2\)。
各组边的能量相加只算一次。故未归一的费用
\(\lesssim N^2 S\cdot N^2 S\)，乘 (1) 前因子得 \(H/S\)。

**锁 u。** 固定 u 和本组，按 \(z=k\bar s\bmod u\) 分列，把 \(w_e{\rm e}_u(x_e z)\) 合到 \((t,y_e)\) 上。矩阵稿 \(R_S\) 的 \(s=t\) 零门已在矩阵内，故对偶 #578 给 \(S^2\) 乘合后能量。固定 \(u,t,y_e\) 仅一条边，每个 z 的能量即本组的边能量，合 z 至多 \(O(N)\) 倍。故未归一费用 \(\lesssim S^2 N\cdot N^2 S\)，得 \(H/N\)。

**锁 d。** 在实际 \(s\ne t\) 上，从 \(d\equiv-g\ell\bmod u,\ u\equiv g\ell\bmod d\) 和互反得
\[
 \begin{split}
 J_e(s,k)&={\rm e}_{ut}(-Ag k\overline{d s})\\
   &={\rm e}_d(A k\overline{\ell s t})\,
      {\rm e}_s(A g k\overline{u d t})\,
      {\rm e}(-A g k/(u d s t)).                                   \tag{3}
 \end{split}
\]
最后实相位不可先删。因 \(A F H/(N^2 S^2)=1\)，在归一的 \(g/F,k/H,u/N,d/N,s/S,t/S\) 上光滑分离，模式总绝对质量至多任意小幂。对平方根取积分三角即可。每模式仍为边权乘一列 \(s,k\) 的有界权；在取模方后以包络控制后者。这时才在每个 d,s 和本组上把 k 扩到模 ds 的全部类，因原 \(|k|\lesssim H\ll ds\) 为单射。此扩充在两个有限相位上实施，不把实相位当作周期函数。

由 Parseval 固定 d,s 的费用至多 \(ds\) 乘本组满足
\[
       \ell t\equiv\ell't'\pmod d,\qquad
       s\mid g u't'-g' u t                                        \tag{4}
\]
的有序边对数至小幂；两边本来有 \(s\ne t,t'\)，且 d,s 都不整除 A。先固定 d。若第二个分子为零，则 \(t=t'\)，因 \(t,t'\asymp S\) 真素且均大于 \(u,u',|g|,|g'|\)。再由 \(g u'=g'u\) 与两份既约关系得 \(u=u'\)、\(g=g'\)，故 \(\ell=\ell'\)。同边至多 \(O(S)\) 个 s，合计 \(\lesssim N S^2\)。

分子非零时 s 只按除数计。固定 d、第一条边及第二份 \(u',\ell'\) 后，\(t'\) 落在模 d 的一个类，因 \(P<N<S\) 至多 \(O(S/N)\) 个。第一条边至多 \(\lesssim N S\) 种，第二份 \(u',\ell'\) 至多 \(\lesssim N\) 种（\(\ell'\mid u'-d\ne0\)），故这部分合 s 也只 \(\lesssim N S^2\)。多个分组相加时每条有序边对至多出现一次。最终合 d 并乘 ds，未归一费用 \(\lesssim N\cdot NS\cdot NS^2=N^3 S^3\)，得 (2) 的末界。

## 3. 所有交集与未估部分

乘开 (1)，记五个事件
\[
               u=u',\qquad u=d',\qquad d=u',\qquad
               d=d',\qquad t=t' .
\]
因 \(u\ne d,\ u'\ne d'\)，任一非空交集所指定的左匹配必为两侧不同位置的一一部分匹配。t 只与 t 匹配，亦不可能与左真素混同。对给定事件交集，将匹配边的位置按固定顺序记作两份标签列 \(I(e),I'(e')\)，例如双交换时为 \((u,d)\) 与 \((d',u')\)；若再有 t 事件则两份都追加 t。该交集贡献正是
\[
 \frac{m_0}{N^4 S^4}\sum_{s,k}\sum_j
   \left(\sum_{I(e)=j} w_e J_e(s,k)\right)
   \overline{\left(\sum_{I'(e')=j} w_{e'} J_{e'}(s,k)\right)} .       \tag{5}
\]
不强求未指定位置不相等，故 (5) 就是包含排除所需的整交集。Cauchy 的两个因子正是 (2) 各取一个固定位置、再按其余标签分组后的平方根。在 \(u=d'\) 或 \(d=u'\) 时用 \((\mathcal A_u\mathcal A_d)^{1/2}\) 的相应分组版，同时匹配两条左边可选任一条作为首位置。存在左匹配时 (5) 的**模**至多 \(\lesssim H/N\)，只有 t 匹配时至多 \(\lesssim H/S\)。这里估的是每个带符号交集的绝对值，不是每条记录先取模。

对五个事件按 \((-1)^{r+1}\) 合所有含 r 个指定事件的交集，空交集略去，故准确并集亦 \(\lesssim H/N+H/S\)。没有从两个已估并集自动推其交集。矩阵稿十六端点有 \(h-\nu\le-.105160,\ h-\sigma\le-.163404\)，均有固定余量。于是新的未证充分条件为
\[
 \boxed{\quad
 \frac{m_0}{N^4S^4}\Re\sum_{s,k}\!
 \sum_{\substack{u,d,u',d'\ {\rm 两两不同}\\t\ne t'}}
   w_e\overline{w_{e'}}\,
   {\rm e}_{ut}(-A g k\overline{d s})\,
   {\rm e}_{u't'}(A g' k\overline{d' s})
                 \ \lesssim A^{-\delta}\quad(\delta>0).\quad}       \tag{6}
\]
内和含两份全边，\(s\ne t,t'\)，\(g=(u-d)/\ell,\ g'=(u'-d')/\ell'\)，外和完全匹配同一 \((s,k)\)。保留两个方向和所有模式真权。若此式成立，(1) 回到原迹还须开平方；仅 (2) 不给出 (6)。

---

# 31.16 真三素：稠密左列的两枚公共素数坐标和真实碰撞的估计

**结论范围。** 直接在原线性和另取 \(N=XZ,\ M=YW\)，仅在换权后对 \((\ell,c)\) 作一次 Cauchy。下文处理的不是先前 \(XY\) 框的短 Farey 输入或稀疏 Fourier 模板；不假设整列 \(\rho_m\) 在时间或 Fourier 上稀疏。乘开这次完整正平方后，**两边在 \(\ell\) 的任一枚素数坐标上同余**的准确并集可付负幂。剩余为两个坐标都不同的有符号和。仅采用《31.16 的原始格：整数提升后的无尾二素数和三素数》、本支 XY 合列稿 §§1–2 与其所引书面输入（Codex 5cde371d12f8a39f4681a1241292b40035bdb077 #445、#484 等）。\(\lesssim\) 允许任意预定小幂；以下短筛与频率尾的幂均取得充分小。

## 1. 原物理格、两次左筛与所估正平方

指数 \(x,y,z,\pi,\eta\) 为 \((.166098,.275288,.275554,.499582,.061696)\) 各 \(\pm.000010\)，\(w=1-x-y-z\)。用大写 \(X,Y,Z,W\) 表四枚左槽尺度；\(p\sim Y\) 保留**真素数**，\(p\nmid A\)。右边仅取原负号的三真素支 \(b=tP Q_r\)，\(A^{.166050}<t<P<Q_r\)，\(t\sim T\)，\(a=\log_A T\in[.166050,.166531]\)（代表指数），\(\ell=P Q_r\sim L\)，\(e\sim E\) 带 \(\mu(e)\)。固定独立物理区间，\((\ell t e,A)=1\)，不互换 P、\(Q_r\) 的原标签。记
\[
 N=XZ,\quad M=YW,\quad \nu=x+z,\quad l=\pi-a,\quad
 F=N/L,\quad J=M/L,\qquad f=\nu-l,\quad j=1-\nu-l.
\]
\(MN\asymp_{\log}A\)。左 X、Z 两槽的乘积记为 c（大小 \(N\)）。原左补积为 \(m=p w_1\)，\(w_1\sim W\)。

在原 \(D_{be}\) 线性和先把 Z 槽、再把 W 槽按 XY 合列稿 §1 的最小素因子和粗糙截断换成短除数权。具体地，先在原整数上先后把两槽换为 \(P^->z_0\)，再展开两份粗糙权。Z 的合数修正最小素因子指数 \(\le.137782+o(1)\)，用 #484 (2) 第一行。W 的相应上限为 \(.141545+o(1)\) 以内（亦可用 .14156）；\(7\cdot.14156+.0001<2\cdot.499572+.061686/2\)，用其前两行。换第二槽时第一份粗糙权只是其余左槽的有界权；两次都保留 b 和 e 两列分离。顺序、对数权和端带在换权前按 XY 合列稿 §1 网格拆开，必要时对 W 槽取光滑小窗；新增 \((Z W,A)>1\) 的粗糙项用 \(>z_0\) 的公共素因子付尾。两份短除数截在 \(A^\xi\)，由该节 Rankin 与母整数的移位高矩付尾，\(\xi>0\) 任意小。合计的 c 列 \(|\alpha_c|\lesssim1\) 由固定次除数幂和对数幂上界；W 槽的权记为 \(w_*(w_1/W)\sum_{d\mid w_1,\ d\le A^\xi}\lambda_d\)，\(\lambda_d\) 为截断小素数 Möbius 权。各固定阶光滑代价至多对数幂。

沿 XY 合列稿 (2)–(3) 用 \(\ell e\) 为外模、t 为内素数。该稿中项的非主大筛只要合计 c 列及 \(X<N,\ X^4<N L E,\ N>L E\) 有固定幂差，均成立；小导子仍用 Z 已光滑化的整数轴，补积权只有除数重数。末项同用 \(t\nmid m c\) 时的 \(O(1/t^2)\) 和 \(t\mid m c\) 的除数界。因而只需估同一模式下
\[
 \sum_{\ell,c}\delta_\ell\alpha_c S_{\ell,c},\qquad
 S_{\ell,c}=\sum_{\substack{m=p w_1\\ \ell\mid cm-A}}
   \beta_p w_*(w_1/W)\sum_{d\mid w_1}\lambda_d
   \sum_{t,e}\gamma_t\epsilon_e
       \mathbf1_{e\mid Z_c(m)}\big(\mathbf1_{t\mid Z_c(m)}-1/t\big),
 \qquad Z_c(m)=(cm-A)/\ell .                                      \tag{1}
\]
所有单列权至多小幂，\(\epsilon_e\) 只支于平方自由 e；\((e,t\ell)=1\) 由尺度。真支 \(p\nmid A\) 保证 \(Z_c(m)\ne0\)。\((c,\ell)=1\) 必要，\((c,e)>1\) 或 \((d,e)>1\) 的 e 命中为空。若 \(t\mid c\)，真命中也为空，余常数中心合计逐 m 至多 \(\lesssim1/T\)，对每 \(\ell,c\) 费 \(\lesssim J/T\)。只去掉该常数后把新列也记为 S。

**先**对 \(\ell,c\) 用 Cauchy，\(\sum|\delta_\ell\alpha_c|^2\lesssim NL\)，在右侧把 c 扩至 \(c\asymp N,\ (c,\ell)=1\) 的所有整数，\(\ell\) 仍在原真双素表。于是充分目标是
\[
       \mathcal V=\frac1{NL}\sum_{\ell,c}\left|S_{\ell,c}/J\right|^2
                       \lesssim A^{-\delta}\quad(\delta>0).          \tag{2}
\]
该式不保留 \(\alpha_c\)，但**保留**同一 c 上全部 \(p,w_1\) 的权、短 d 和右列。后面所付的是 (2) 乘开后的项；不在 (1) 另按两个素数坐标拆线性支。

## 2. 两种分母和真实 m₀ 相位

令 \(m_0=A\bar c\bmod\ell\) 为标准代表，\(m=m_0+\ell i\)，\(q=t e,\ D=d p,\ J_{\ell,p}=p W/\ell\asymp_{\log}J\)。有 \((q,D)=(\ell,qD)=1\)。先对模 q 的 e 命中和 t 中心做完整加性展开，因 \((c,q)=1\)，频率乘 c 后记 \(0\le h<q,\ t\nmid h\)。被减去的 t 均值恰删掉 \(t\mid h\) 的整轴。对 \(D\mid m\) 的加性频率乘 \(-\ell\) 后记为 \(k\bmod D\)。单个 i 的两相位为
\[
 {\rm e}_q(h Z_c(m_0)\bar c)\,
 {\rm e}_D(-k m_0\bar\ell)\,
                    {\rm e}\big(i(h/q-k/D)\big).
\]
对 i 用实 Fourier 变换取负号的 Poisson，拼成全部整数 k，附加实相位 \({\rm e}((k/D-h/q)m_0/\ell)\)。用两个互反式，实相位恰消。定义真实嵌入
\[
       u\equiv k\bar D-h\bar q\pmod\ell .
\]
因此每条记录对 \(S_{\ell,c}/J\) 的贡献为
\[
  a_\ell(t,e,d,p,h,k)\ {\rm e}_\ell(Au\bar c)\,
              {\rm e}_q(-A h\overline{c\ell}),\qquad
  a_\ell=\frac{J_{\ell,p}}J\,
       \frac{\beta_p\gamma_t\epsilon_e\lambda_d}{qD}\,
           \widehat w_*\big(J_{\ell,p}(k/D-h/q)\big).                \tag{3}
\]
系数和 u 不依赖 c；\(q\) 的单位门 \((c,q)=1\) 仍要保留。等价地整相位为
\({\rm e}_{q\ell}(-A(hD-kq)\overline{cD})\)，这里 \((cD,q\ell)=1\)。取
\(|h/q-k/D|\le A^\xi/J\) 可付任意负幂尾。**两个不同记录的 u 相同是模 \(\ell\) 的断言，不是两个有理差相等。** 尤其同时变化两枚 q 时不能由这条窗宽推出后者。

## 3. 任一公共坐标的完整平方

令 \(B\in\{P,Q_r,\ell\},\ H=\ell/B\)，定义
\[
 U_{\ell,c,B}(b)=\sum_{\substack{\text{(3) 的记录}\\ u\equiv b\ (B)\\(c,q)=1}}
       a_\ell\,{\rm e}_\ell(Au\bar c){\rm e}_q(-A h\overline{c\ell}),
 \qquad
 \mathcal E_B=(NL)^{-1}\sum_{\ell,c}\sum_{b\bmod B}
                                    |U_{\ell,c,B}(b)|^2 .           \tag{4}
\]
\(B,H\) 随 \(\ell\) 依原标签取值，\(H=1\) 时模 1 相位为 1。证明
\[
 \boxed{\qquad
   \mathcal E_B\lesssim \frac{T}{J}
             \left(1+\frac{H_* T E^2}{N}\right),
             \qquad H_*=\max_{\ell} H .\qquad}                     \tag{5}
\]
开平方前在每个 b 提出共同单位因子 \({\rm e}_B(A b\overline{H c})\)。固定 d，先以 Cauchy 分 t，费用 \(\lesssim T\)。再写
\[
        \delta=(h,e),\quad e=\delta v,\quad h=\delta h_1,\qquad
        (h_1,t v)=1,\quad (\delta,v)=1 .
\]
因 e 平方自由，\((c,q)=1\) 分为 \((c,\delta)=1,\ (c,tv)=1\)。对 \(\delta\) 在二范数中三角；固定 \(\delta\) 后可在正平方外放掉 \((c,\delta)=1\) 和 \((c,B)=1\)，仍保留 \((c,Htv)=1\)。余相位为
\[
       {\rm e}_H(Au\overline{B c})\
       {\rm e}_t(-A h_1\overline{\ell v c})\
       {\rm e}_v(-A h_1\overline{\ell t c}).                         \tag{6}
\]
三个分母两两互素，最后两处频率为单位。固定 \(\ell,d,t,\delta,b\)，把相同 \(v,h_1,u\bmod\ell\) 的系数相合，记为 \(B_{v,h_1,u}\)（不含 (6)）。

### 3.1 完整均值和 c 大筛

(6) 视为 c 的周期函数，非单位补零。各加性 Fourier 频率分母整除 \(H t v\)，\(v\le O(E/\delta)\)，故不同频率间距 \(\gg (H t(E/\delta)^2)^{-1}\)。合并**相同**频率后，c 的加性大筛费用是
\(N+Ht(E/\delta)^2\) 乘整表在共同周期上的平方均值。下面说明此均值至多
\[
                 \lesssim\sum_{v,h_1,u}|B_{v,h_1,u}|^2.             \tag{7}
\]
无需逐个 c 超过共同周期。

只在变化的 v 坐标上把函数分成各素数的常数与零均值部分。按正交分量的实际素数积 \(v_0\) 合并，写 \(v=v_0 v_1\)。固定 v 的一条记录，在 \(v_1\) 各素数取均值的乘子是 \(\mu(v_1)/v_1\)，因为 (6) 的模 v 频率为单位且非单位补零。投到 \(v_0\) 的零均值分量是收缩，故可先不投。此时在模 \(Htv_0\) 的单位群把 c 换成 \(\bar c\)，再扩至全部加性类作 Parseval。模 H 的频率和固定 \(u\bmod B\) 共同读回 \(u\bmod\ell\)，模 \(t v_0\) 的频率读回 \(h_1\bmod t v_0\)。这里用 \((A,Htv)=1\)，不要求 u 是单位。每个 \(h_1\bmod tv_0\) 至多有 \(v_1\) 个原像。故固定 \(v_0,v_1\) 的均方至多
\(v_1^{-1}\sum_{h_1,u}|B_{v,h_1,u}|^2\)。合并 \(v_1\) 先以 \(1/v_1\) 为权作 Cauchy，随后对 \(v_0\) 正交合计，各 v 只多除数损失，即得 (7)。未在不同 v 之间假定原相位全正交。

### 3.2 左短窗在读回 \(h_1\) 后的真实单射

固定 v 后记 \(q_1=t v\)。给定 \(h_1,u\bmod\ell\)，若两项对应 \(p,k\) 和 \(p',k'\)，有
\[
 \ell\mid k p'-k'p,\qquad
   |k p'-k'p|\lesssim d Y^2 A^\xi/J <\ell .
\]
最后一步由 \(Y^2/(LJ)=Y/W\) 至多 \(A^{-.007732+o(1)}\)，且 d 短。故**此时**两个 \(k/(dp)\) 是相等的有理数。若 \(p\nmid k\)，真素性读回 p,k 唯一；对每个 \(h_1\) 这类条数至多 \(\lesssim dY^2/J\)，因 \(Y>J\) 有幂差。若 \(p\mid k\)，则 \(k/(dp)=a_0/d\)，每对 \(a_0,h_1\) 最多 Y 个 p，允许相干相加。这样的二元组必须满足
\[
    0<|a_0 q_1-h_1 d|\le d q_1 A^\xi/J.
\]
严格非零因 \(t\mid q_1,\ t\nmid h_1,\ t\nmid d\)。对每个非零差用 \((d,q_1)=1\) 确定 \(h_1\bmod q_1\)，再定 \(a_0\)，故至多 \(\lesssim d q_1/J\) 组。两类合计给
\[
 \sum_{b\bmod B}\sum_{h_1,u:\,u\equiv b(B)}
       |B_{v,h_1,u}|^2
           \lesssim (q dY)^{-2}
              \big(q_1 dY^2/J+Y^2 d q_1/J\big)
           \lesssim (d\delta^2 t v J)^{-1}.                         \tag{8}
\]
不同 b 只是这张表的不相交分组。对 v 调和求和，(7)(8) 与大筛给固定 \(d,t,\delta,\ell\) 的 c、b 总平方
\(\lesssim (N+H_* T E^2)/(d\delta^2 tJ)\)。在其平方根上合 \(\delta\) 只付调和，合 d 付 \(\lesssim A^{\xi/2}\)；统一小幂已计。合 t 并付先前的 T，再合 \(\ell\) 除以 \(NL\) 即 (5)。

## 4. 交集、剩余和端点

乘开 (2)，两条记录的坐标相同事件各为 \(u\equiv u'\bmod P\) 和 \(u\equiv u'\bmod Q_r\)。交集恰是 \(u\equiv u'\bmod\ell\)。所以**在原同一正平方上**有精确等式（略去任意负幂尾）
\[
          \mathcal V=\mathcal E_P+\mathcal E_{Q_r}
                           -\mathcal E_\ell+\Re\mathcal R_{\rm diff}, \tag{9}
\]
其中 \(\mathcal R_{\rm diff}\) 是 (3) 乘其共轭后只取两坐标均不同的和，保留全部相位、帽和 \(1/(NL)\)。没有把投影后的正平方称作原线性槽上可独立删去的一族整数。

角点取 \(10^{-6}\) 为单位，枚举
\(x=166098\pm10,\ y=275288\pm10,\ z=275554\pm10,\ \pi=499582\pm10,\ \eta=61696\pm10,\ a=166050,166531\)。
两枚公共素数均 \(\le A^{\pi-2a+o(1)}\)，不必将 \(a=.166531\) 与该上限当作独立实取值。以各仿射式最大值算：
\[
\begin{array}{c|r}
 y-w & -7732\\
 j-y & -49951\\
 a-j&-58736\\
 a-j+(\pi-2a)+a+2\eta-\nu &-43454\\
 a+2\eta-\nu &-151689
\end{array}
\]
末行只需为负。于是 (9) 前三项可统一保守记 \(O(A^{-.043})\)。从 (2) 回线性需再开平方。新充分目标仅为
\[
                         \Re\mathcal R_{\rm diff}\lesssim A^{-\delta}
                             \qquad(\delta>0\text{ 固定}).
\]
在两坐标均不同的主和上，模 \(\ell\) 的相位是
\({\rm e}_\ell(A(u-u')\bar c)\)，其中 \((u-u',\ell)=1\)，同时伴随两个 q 相位。不能把该处的 \(A\bar c\bmod\ell\) 当作与模 \(q,q'\) 的 c 独立。若尝试直接在 B=1 做 (5)，第二费用指数变成 \(2(\pi+\eta)-1\)，最坏 \(+.122596\)，并非已付。

---

# 真 56 的直接行矩阵及预置 Fourier 子空间的对角尺度

本页不在 (232′) 的有号项上放宽真 XY。先在第 417 篇 (1) 的原一次和中保留两份真向量，得到矩形矩阵，再对这种矩阵在**预置行频率**的能量使用 (234′) 方法。固定同一频率的估计经非负求和可覆盖同一预置库的逐组选择；不免费允许改变整张库。最后给出与该估计不同的全四角判据。$\lesssim$ 含预定小幂；仍用 417、471、531、295 的书面输入。

## 1. 原权的精确位置

沿 531 (1)，采用 $N=XY,\ M\asymp_{\log} A/N,\ R=D_{\rm right},\ B=Ve,\ F=N/B,\ J=M/B,\ H\asymp_{\log}BR^2/M$。有
\[
 B^2FJ\asymp_{\log} A,\qquad R\ll J,\quad F\ll R,\quad
                    N^2R^2\asymp_{\log} A F H.
\]
$\log_A N\in[.40990,.41010],\ \log_A R\in[.199815,.200060],\
 \log_A F\in[.047215,.04776]$。
把右内真素数记为 s，$(s,A)=1$，外 $\ell=Ve\sim B$，实际 $(s,\ell)=1$。$n=XY\sim N,\ m=ZT\sim M$ 记真左标签积。第 531 篇 §3 的整数比较分离以及第 417 篇的独立物理格使一模式中 $\lambda_{\ell,m},\alpha_n,\beta_s$ 各有除数幂、对数幂包络。这里 $\alpha_n$ 为真实表示权；用其小导子均方时仍保第 417 篇原区间及允许的分部求和。原 b 的乘积窗、独立 t 或左槽比较先按原文有限 Fourier/Perron 方法分开；本页不在任意依赖 $(\ell,n,m,s)$ 的权上用结论。实际 $\ell$ 只含与 A 互素且与所有 s 不交的因子，$\beta_s$ 共用。

在原差里加减 $1_{\,\ell\mid nm-A}/s$。短模部分
\[
 \sum_{\ell,m,n}\lambda_{\ell,m}\alpha_n
    \big(1_{\ell\mid nm-A}-1_{(nm,\ell)=1}/\varphi(\ell)\big)
          \sum_s\beta_s/s
\]
由 417 §2 的单位类方差给任意对数精度：对 $\ell\sim B$，每个单位类由 $\lesssim J$ 个 m 取到，Cauchy 外权平方和 $\lesssim BM$，原单位类方差合计 $\ll_K N^2\log^{-K}A$。$(s,\ell)=1$ 时原中心与此中心的差对一对 n,m，合 s 只付 $\lesssim1/(R\varphi(\ell))$，因为 $s\mid n m$ 只有除数个，余项用 $1/(s(s-1))$。这两步都在真权上。

取组 $(\ell,n_0)$，$1\le n_0\le\ell,\ (n_0,\ell)=1,\ m_0$ 为 $A\bar n_0\bmod\ell$ 的标准代表。写
\[
 n_i=n_0+\ell i,\qquad m_k=m_0+\ell k,\qquad
 Q(i,k)=(n_i m_k-A)/\ell .
\]
$i\in I,\ k\in\mathcal K$ 取长度 $\asymp_{\log} F,J$ 的共同连续整数区间，包含全部所需正尺度。取光滑非负 $w(n/N),w_1(m/M)$ 支于正紧段，在真支为 1；适当取更宽的 I 和 $\mathcal K$ 使帽的整支都在其内。设
\[
 D_s(i,k)=1_{s\mid Q(i,k)}-1/s,\quad
 P(i,k)=\sum_s\beta_s D_s(i,k),\quad
 \mathcal B(i,k)=w(n_i/N)w_1(m_k/M)P(i,k).
\]
故所余线性式恰是
\[
             \sum_{\ell,n_0}\sum_{i,k}
                     \alpha_{n_i}\lambda_{\ell,m_k}\mathcal B(i,k).
                                                                  \tag{239'}
\]
若 $s\mid n_i$，由 $\ell Q=n_i m_k-A$ 知 $s\nmid Q$，只剩 $-1/s$；亦可把它从该行删掉，逐项误差 $\lesssim1/R$，下文只在估计列范数时作此删改。

坏组定义为在共同两帽的整个支上存在 $Q(i,k)=0$。每个 $\ell$ 只有除数个坏组，因 $n_i\mid A$ 后即定 $n_0$。在 (239′) 所用的真 n,m 上 $Q\ne0$，因为 $n>1,\ (n,A)=1$；所以 $|P|\lesssim1$。整批坏组对原和的费用 $\lesssim B F J\asymp_{\log} A/B$。不在已扩的零点上引用这个除数界。余下好组可对两列任意作正交投影。

## 2. 单频能量：先正扩大，再删退化

对**同一个** $\theta\in\mathbb R$，断言
\[
 \boxed{\quad
 \sum_{\ell,n_0\ \rm good}\sum_k
       \left|\sum_i {\rm e}(\theta i)\mathcal B(i,k)\right|^2
                              \lesssim A .\quad}                     \tag{240'}
\]
这是一条未归一行向量的能量，右端对应 i 真对角，不是目标总预算 $AF$。先按上节删每行 $s\mid n_i$ 的项，改动的总平方 $\lesssim B^2J(F/R)^2\lesssim A$。再以平方非负把 $\ell$ 扩为所有整数、用共同 $W(\ell/B)$ 光滑大帽；$n_0$ 仍取模 $\ell$ 单位。**在这一步**可把坏组和 $(\ell,A)>1$ 也添入；$m_0$ 仍定义同上。所有 s 不整除 A，哪怕 $s\mid\ell$ 也用同一 $Q$。扩张不在原带符号交叉上进行。

$i=i'$ 的项，$n_i m_k\ne A$ 按除数逐点 $\lesssim1$，共 $\lesssim B^2 F J$；零点每 $\ell$ 只有除数个 $(n,m)$，按 $\lesssim R^2$ 计，$B R^2\ll A$。不同 i 时令 $n=n_i>d=n_{i'}$，$g=i-i'>0$，故 $d=n-g\ell$，相反次序共轭。相同右素数 $u=s$ 不可能双中：若双中则 $s\mid g m$ 且 $g<s$，而 $s\mid m$ 与 $s\mid Q(i,k)$、$s\nmid A$ 矛盾。无零点时合单命中及两个均值的绝对值 $\lesssim1/R$，故总和 $\lesssim AF/R$。含 $n m=A$ 或 $d m=A$ 处同素数交叉最多 $\lesssim1$，合计 $\lesssim B F$。因此同素数全付，不在不同素数上删零点。

## 3. m 完成的模数和真正需要的逆

现在 $u\ne s$，u 对应 n，s 对应 d，**$u\nmid n,\ s\nmid d$ 已在正扩大前逐行删出**。固定 $\ell,n,g,u,s$，$m\equiv A\bar n\bmod\ell$，令
\[
       r=(n m-A)/\ell,\qquad (d m-A)/\ell=r-g m .
\]
m 每加 $\ell$，两整数各加 n,d。故在 $k=(m-m_0)/\ell$ 上两单命中各为模 u、s 的一类，双命中是模 $us$ 的一类，即 m 模 $\ell u s$ 的一类 $m_*$，无需 $(\ell,us)=1$。单中心各项的非零频因 $J/R$ 有幂余量而任意次衰减，四项零频相消。用 $w_1^2$ 作 m 帽，故不同素数的完成项为
\[
 \frac{M}{\ell u s}
   \sum_{h\ne0}\widehat{w_1^2}\!\left(\frac{h M}{\ell u s}\right)
                      {\rm e}_{\ell u s}(h m_*) .                  \tag{241'}
\]
令 $r=u y$ 在双命中处成立，则 $u y\equiv g m_*(s)$。置
\[
          c=n s,\qquad x=n\bar g_s-\ell .
\]
由 $(n,\ell)=1$，$x\equiv-\ell(n)$；又 $g x\equiv d(s)$，故 $(x,c)=1$ 等价于该两道门。此时 $(u,c)=1$ 是 $u\nmid n$ 和 $u\ne s$。直接计算
\[
 u y x=n\bar g_s u y-\ell u y\equiv n m_*-\ell u y=A
                         \pmod{ns},
\qquad
 {\rm e}_{\ell u s}(h m_*)=
 {\rm e}\left(\frac{A h}{n\ell u s}\right)
           {\rm e}_{n s}(A h\overline{u x}).                      \tag{242'}
\]
即使 $s\mid n$ 也成立，因为第一项的差已有整因子 n，再乘模 s 的零差。这一步不需要 $(n,d)=1$，也不需要 $\bar g(n)$。原 $e(\theta i)e(-\theta i')=e(\theta g)$，没有 $n_0$ 依赖。两种次序对称，所以没有 $i<j$ 的投影假设；取差 g 后直接分正负。

## 4. 进程锁的费用

写 $g\sim G\lesssim F$。提出 $H^{-1}$ 后，(241′) 的光滑尺度因子、(242′) 的实相位、$W(\ell/B)$ 和两份 n 帽均在
$n/N,\ell/B,g/G,h/H,u/R,s/R$ 上以小幂费用分离，因
$A H/(N B R^2)\asymp_{\log}1,\ d/N=n/N-(G/F)(g/G)(\ell/B)$。快速衰减帽外先截统一允许的小幂。**先把全部 $n_0$ 合成 n 再分离**，因为 $n_0$ 已无独立权；$m_0$ 的依赖在 (241′) 消失。于是 (242′) 的算术和完全落在 (234′) 中 $D=1,\ v=k=r=t=1$ 的右端，互换 u,s 的名字。具体再在 $\ell$ 上完成，核为
\[
 B\sum_{s\mid c,\ (c,u)=1}\sum_{j\in\mathbb Z,\ h\ne0}
      \frac{S(A h\bar u,j;c)}c\,
       \sum_{g\sim G}\omega_g {\rm e}(\theta g)
                    {\rm e}_s(-j\bar g)
                     \widehat w_2(c/(sN),-j B/c,g/G,h/H).
                                                                  \tag{243'}
\]
$w_2$ 收进所有剩余光滑帽，模式后 $|\omega_g|\lesssim1$。没有 v 截尾或非单位筛误差；$(x,c)=1$ 已精确实现。应用 (235′) 及第 295 篇 (3) 的两列合并（本处 h 列有界，u,s 均不整除 A），包括 $j=0$ 的 (234′) 后一段估计，得 (243′) 合 u,s 后除 $C^2$ 的费用
\[
     \lesssim \frac{G}{F}\frac HN+
          F^{-1/2}\sqrt{V_0(1+\Xi)}
      \lesssim A^{-.0634},\quad
        V_0=R^2/\sqrt A,\quad \Xi=N^2R/A.
\]
末式用 $(-.047215-.09988+.02026)/2=-.0634175$。还原 $1/H$，$C^2/H\asymp_{\log} A F$，故不同素数项严格小于 A。合 §2 即得 (240′)。

## 5. 对真行的结论及尚缺标准

令 $D_I=\#I\asymp_{\log} F$，以 $D_I$ 点正交 Fourier 基标准化。固定 $d_*$ 个预置频率，所有组共用；每组可以事后在该库中再任选子集，或从其张成空间取任意范数平方 $\lesssim F$ 的真行分量 $a$。由 Cauchy 和 (240′) 的正量求和，对好组有
\[
  \sum_{\ell,n_0}\|\mathcal B^{\,T}a\|_2^2
      \lesssim F\sum_{\theta\ {\rm in\ library}} A/D_I
      \lesssim A d_* .
\]
复线性配对用转置，标准基的负频率亦在 (240′) 内。因 $\sum_{\ell,n_0,k}|\lambda_{\ell,m_k}|^2\lesssim B^2J\lesssim A/F$，这些分量回 (239′) 的线性费用为 $\lesssim A\sqrt{d_*/F}$。特别可对真 $\alpha$ 取上述子空间的组内正交投影，完全保留余向量在同一原式。若在多库中按组选择，则这里的 $d_*$ 至少须按并集计，不能将 (240′) 写成对任意逐组最佳频率的同阶估计。$\alpha$ 是否有足够小的正交余项未证。

不依赖库的另一个充分标准是
\[
       \sum_{\ell,n_0\ \rm good}
          \operatorname{tr}((\mathcal B\mathcal B^*)^2)
               \ll B^2 F^2 J^2 A^{-\varepsilon}.               \tag{244'}
\]
确实每组两列外权二范数积 $\lesssim\sqrt{FJ}$，组数 $\lesssim B^2$，由四次 Hölder 得 (239′) $\lesssim (FJ)^{1/2}(B^2)^{3/4}(B^2F^2J^2 A^{-\varepsilon})^{1/4}\lesssim A^{1-\varepsilon/4}$。只要求原组或由非负性扩大的组；i,k 四角**不需要**在真素数支上，因为取矩阵范数时先延拓两真向量为零，再允许矩阵用完整两帽。$i=i'$ 或 $k=k'$ 的贡献相对 $\lesssim F^{-1}+J^{-1}$。其余四角若任意两枚素数相同，同列不双中，同排或对角由第一角 $Q\ne0$ 的除数先定素数，另一个 k 落入至多一个模该素数的类，费用 $\lesssim1/R$；只命中一角及常数积也用除数与 $1/s$。另外两角可按绝对值的除数界。故四枚互异时的真有号相关仍是 (244′) 的主缺口，未被 (240′) 支付。
