# 31.16 的高分母余项：零轴、互配与真二素原权

承接 [XW 宽偏移交接](./2026-12-17-3116-xw-circle.md) 和 [原分工与主交接](./2026-12-16-first-box-handoff.md)。以下均是书面估计，不是冻结引理闭合或 Lean 验证。

- **真三素 XW，同一个精确完整分子 \(\delta\) 分解。** 高分母上凡一侧 Poisson 频率为零（包括全部混合）均付，最紧相对四次方指数 −.039536。两侧非零时，保留原 \(e_q(-Aa)\)，把 \(a=a_0+hj\) 中的原 \(j\bmod q\) 变换，配对恰为 \(b\leftrightarrow b-Ah\)。有限权的事后稀疏集与两端低整数带已付；**密集互配主项仍未估完**。宽偏移估计按完整分子逐倍段使用，不把两个不同的圆法平方相加。
- **真二素 31.16，保留真 Y。** 精确分母式上混合零轴为空，双零有严格余量；余项保留 \(gq\mid nut-n'ds\) 和原有符号相位。在另一条原时域方差中，证明实际共用列的可选低秩投影费用 \(RH/P\)，差商频移的高秩主项仍只到临界。单素数逆元切片的局部四次迹单列为补充；它**不能**收回外层 Cauchy 多出的 \(F\)。
- **第一盒真实指定类，不与同行原 J 不同局部斜率混用。** 在同一展开先付不随真实右因子变化的共同分量，节省 \((R/H)^{-1/2}\)；依赖实际右素数的三层相关细分后，非单位、轴及明显不平衡部分可付；均衡三异有符号投影仍差约 .125（平方上界指数）。原 J 各斜率照并行分工，不从本稿移用。

- **并行分支对齐。** 已读取对端 `8e826dd6` 的 #478 低 D 原权近有理管，复算 16 角点的最紧四次比率指数为 −.000283。该近管及留下的稠密顶频属于对端 #478 线，和本稿 31.16 或真实指定类的三坐标不混用，也不重复分工。

---

# 31.16 真三素 XW：高分母的真零列与非零列交叉

沿《31.16 真三素 XW：圆法沿 hq 提升及 W 的一次对偶》（提升稿）§1，在同一物理预处理后用**精确**的除数型 \(\delta\) 符号重做整圆。这不是把不同圆法的正平方相加。记 \(N=XW,\ R=A/L,\ F=N/L,\ NR=AF,\ F A^{-\eta}<h\ll F\)，\(D\asymp N,\ t\sim T\) 及端点同原圆法稿。保留 \((D,h^\infty)\le A^\gamma\) 的限制，虽本稿轴项不需它。每 h 的比较标尺为 A。

**结论。** 在以下完整分子的分解中，两份 Y-Poisson 对偶 n、\(n'\) 的至少一个为零的项，含与非零列的全部混合，在所有分母合计均为 \(\lesssim A^{1-.009}\)。这个估计特别包括 \(q\asymp\sqrt A\) 的稠密带，不以宽偏移的 \(1/V\) 当作窄带增益。剩余仍为两侧皆非零的有符号主项。以下 \(\lesssim\) 允许固定预定小幂及前文物理小参数的固定倍小幂，先留严格余量再取小参数。

## 1. 完整分子的精确展开

置 \(Q_0=\sqrt A\)，取非负 \(w_*\in C_c^\infty((1,2)),\ \int w_*=1\)，令 \(c_*=Q_0/\sum_{r\ge1} w_*(r/Q_0)\asymp1\)。任意整数 b 有
\[
  \mathbf1_{b=0}=\frac{c_*}{Q_0}
   \sum_{r\mid b,\ r>0}\left\{w_*(r/Q_0)-w_*(|b|/(r Q_0))\right\}.
\]
非零时两项按正因子配对，零时第二项为零。展开 \(r\mid b\) 再把分子约分，得
\[
 \mathbf1_{b=0}=\frac{c_*}{A}\sum_{q\ge1}\sum_{a(q)}^* e_q(a b)
                            H_*(q/Q_0,b/A),
\quad H_*(x,y)=\sum_{j\ge1}\frac{w_*(xj)-w_*(|y|/(xj))}{xj}.          \tag{1}
\]
用在 \(b=(D'Y-DY')/h-A\)。这里先有 \(D\equiv D'(h),Y\equiv Y'(h)\)，所以 b 为整数。预处理后 \(|b|/A\le B_0\lesssim A^{O(\eta)}\)。给 \(H_*\) 在 y 上乘光滑帽 \(\Phi(y/B_0)\) 恒为一于所需范围，外支 \(|y|\le2B_0\)，取 \(B_0\ge1\)。则 \(q\ll B_0 Q_0\)。其 y-Fourier 变换 \(\Omega_q(v)\) 满足
\[
            |\Omega_q(v)|\lesssim_C(1+q|v|/Q_0)^{-C}.              \tag{2}
\]
为证 (2)，写 \(H_*(x,y)=x^{-1}(G(x)-G_*(x/|y|))\)，
\(G(\rho)=\rho\sum_{j\ge1}w_*(\rho j)/(\rho j)\)，\(G_*\) 将里面的 \(w_*(z)\) 换为 \(w_*(1/z)\)，在 \(y=0\) 时第二项为零。两函数在零端由 Poisson 有同一常数 \(\int_0^\infty w_*(z)dz/z\) 加任意幂小的余项，各正阶对数导数也任意幂小；在大端均恒为零。因而 \(|y|\ll x\) 上 \(H_*\) 的第 j 阶 y 导数至多 \(O_j(x^{-1-j})\)，\(|y|\gg x\) 时由上述零端估计，第零阶还可界为 \(O_C(x^{-1}(x^C+(x/|y|)^C))\)，正阶由第二函数同样给出多出的 \(|y|^{-j}\) 因子。结合截帽得到第 j 阶导数的 \(L^1\) 范数 \(\ll_j(1+B_0)^{O_j(1)}x^{-j}\)，即 (2)。

在 (1) 中对 y 反演，\(\theta=a/q+v/A\)；\(e(-v)\Omega_q(v)\) 外乘，测度 \(dv/A\)，另保留 \(e_q(-Aa)\)。此时可用圆法稿 (4) 的同一类展开及提升稿 (3)，也即先合 D 的余类 \(d_0\bmod h\)，再把第二个线性频率改为 \(a\lambda\bmod h\)，对 a 取模 hq 的全部单位提升。对于非单位的原 a 代表，提升只需其模 q 为单位；改代表前固定 \(d_0\) 因而只重标频率。权 \(\Omega_q\) **不依 a**。两份 U 的内积仍用 \(R^2/(hT^2)\sum_{d_0,\lambda(h)}\)，提升后另有 \(\varphi(q)/\varphi(hq)\)。

由 (2) 只需 \(q(1+|v|)\lesssim Q_0 A^\tau\)，其余可付任意负幂。于是
\[
 n\equiv a t(D+\lambda q)\pmod{hq},\qquad
 |n|\lesssim q(1+|v|)TN A^\tau/A
                   \le A^{.116670+O(\tau+\eta)+o(1)}<p,t,           \tag{3}
\]
非零 n 自动 \(t\nmid q\)；零 n 仍须保留原非零模 t 频率条件。小参数 \(\tau,\eta\) 充分小。n 零项还因帽的快速衰减可进一步只取 \(1+|v|\lesssim A^\tau\)，故在含零列的任何交叉处均可用
\[
                  |n'|/h\lesssim Z,\qquad Z=qT/R                 \tag{4}
\]
至任意预定小幂。s、r 等两列的不同实帽与共轭次序沿圆法稿 §2，不要求两份实帽相等。

## 2. 零列强制的另一份同余

一侧 n 为零时，提升稿 (3) 给
\[
 t\mid q,\quad D=(q/t)D_1,\quad t\nmid D_1,\quad
 \lambda\equiv-D_1\bar t\bmod h,\qquad d_0\equiv-q\lambda\bmod h.
                                                                    \tag{5}
\]
对 a 为模 hq 单位，这些条件不含 a。固定 q 合全部零列的绝对权 \(\lesssim NT/q\)，因为 t 为 q 的素因子，\(\#D_1\ll NT/q\)，每个 D 的原 p 重数为除数级。固定 \(\lambda\) 至多 \(\lesssim NT/(qh)\) 个，因 \(NT/(qh)\) 有固定正幂余量。

若两份均为零，合 a 后的 Ramanujan 和至多 \((A,q)\)；支集 \(q\ge t\)。以 (5) 的逐类、总数界代回并用 \(\sum_{q\sim Q}(A,q)\lesssim Q\)，每个 q 倍段相对 A 至多
\[
 \lesssim\frac{R^2}{hT^2 A^2}\,Q\,\frac{(NT)^2}{Q^2 h}
                 \lesssim Q^{-1}.
\]

另一份 \(n'\ne0\) 时由 (3)、(5) **严格**有
\[
 D'+\lambda q=h B,\quad n'=h z,\qquad z\equiv a t' B\bmod q .
                                                                    \tag{6}
\]
不要求 \((q,h)=1\)，是把模 hq 的整同余除以 h。取 \(\lambda\) 标准代表。B 在长度 \(L_1=N/h\) 的定倍区间平移上，\(|z|\lesssim Z\) 且 \(z\ne0\)，故 \(q\gtrsim R/T\ge A^{.438702+o(1)}\)，而 \(L_1\le A^{.395248+O(\eta)+o(1)}\)。整个 (6) 的 a 依赖只经模 q，故提升均值还原为 \(\sum_{a(q)}^*\)。

## 3. 混合轴的有符号第四矩

固定 q、\(\lambda\) 及 (5) 的标签，估计
\[
  \sum_{a(q)}^* e_q(-Aa)
       \sum_{B,t',z}\alpha^*_B\beta^*_{t',z}\,
                             \mathbf1_{z\equiv a t' B\ (q)} .       \tag{7}
\]
系数有除数级包络，允许不同 \(\lambda,q\) 用不同系数。这里 \(t'\nmid q,\ 0<|z|<t'\)；实帽确可这样分离：在 \(\widehat w(-zR/(qt')-vD'R/(Ah))\) 的定义积分中，固定实变量后恰分成两份单位相位，积分绝对代价 \(\lesssim1\)。所有 \(D'_h\)、p 标记、\(a_*\) 整除及原支撑放进 B 权。共轭也不改变下述证明。

置 \(d=(B,q)=(z,q),\ q=dq_1,\ B=dB_1,\ z=d z_1,\ Z_1=Z/d\)。固定 d，a 只取 \(a\equiv z_1\overline{t' B_1}\bmod q_1\) 的单位提升。对此类的和按 \(r\mid d\) 容斥，只有 \((r,q_1)=1,\ d/r\mid A\) 的项非零，每项为
\[
    \mu(r)\frac d r\,
    e_{q_1}\left(-\frac{A}{d/r}\,\bar r\,z_1\overline{t' B_1}\right). \tag{8}
\]
确实写 \(a=r a_1\) 后，\(a_1\) 在模 \(q_1\) 的一类内走 \(d/r\) 项。特别其中公共乘子的模 \(q_1\) 公因数至多为 \((A,q)\)，未假定 A 在 q 为单位。

记 \(b\) 为此公共乘子。由 \(B_1\) 的区间长 \(O(L_1/d)\ll q_1\) 及 \((B_1,q_1)=1\)，\(b\bar B_1\bmod q_1\) 的取值重数至多 \((A,q)\)。对 \(B_1\) 作 Hölder，再将四次方和放宽到模 \(q_1\) 的全部值。所需的加性能量为
\[
 \mathcal E=\#\left\{ \frac{z_1}{t_1}+\frac{z_2}{t_2}
             \equiv \frac{z_3}{t_3}+\frac{z_4}{t_4}\pmod{q_1} \right\},
 \qquad 0<|z_i|\lesssim Z_1,\quad (t_i,q_1)=1 .
\]
这里 \(t_i\) 为同一 T 区间的真素数，允许重复。主张
\[
           \mathcal E\lesssim (Z_1 T)^2(1+Z_1 T^3/q_1).             \tag{9}
\]
对一侧的不同 \(t_1,t_2\)，和是既约分数，因 \(0<|z_i|<t_i\)；分子绝对值 \(\lesssim Z_1 T\)，分母 \(\asymp T^2\)。给定一模 \(q_1\) 值，两不同既约分数的实间隔 \(\gg q_1/T^4\)，故最多 \(\lesssim1+Z_1 T^3/q_1\) 种。分母恢复有序素数对至多两种，再按两素数各自取余恢复两个分子（原范围远小于 T）。用最大重数乘总对数。对 \(t_1=t_2\) 的和，非零分子时分母为 t，因 \(Z_1 T\ll q_1\)，相同模值必为相同有理数，至多 \(O(Z_1)\) 个分拆至小幂；零分子总共 \(\lesssim Z_1 T\) 个。故这部分平方和至多 \(\lesssim Z_1^3 T+(Z_1 T)^2\lesssim (Z_1 T)^2\)。两表先用二范数三角，得 (9)。

由正交、Hölder 和 (8)–(9)，(7) 在每 d 上以绝对值计至多
\[
 \lesssim d(L_1/d)^{3/4}
        \{(A,q)(q/d)(Z_1 T)^2(1+Z T^3/q)\}^{1/4}
 \lesssim d^{-1/2}L_1^{3/4}
         ((A,q)q)^{1/4}(Z T)^{1/2}(1+Z T^3/q)^{1/4}.                  \tag{10}
\]
所有 d 都是固定 q 的除数，合计无额外幂损失。这里真正用到原振荡 \(e_q(-Aa)\)，不能在 a 和以前换成非负的绝对和。

## 4. 归一与余项

用 \(\sum_{q\sim Q}(A,q)^{1/4}\lesssim Q\)，以 (5) 总数和 (10) 合计，混合项连同 \(dv/A\) 后相对 A 至多
\[
 \begin{aligned}
  &\lesssim\frac{R^2}{h T^2 A^2}\,NT (N/h)^{3/4}
           Q^{1/4}(Q T^2/R)^{1/2}(1+T^4/R)^{1/4}\\
  &\lesssim \left\{\frac{Q^3 L}{A^2}
                             (1+L T^4/A)\right\}^{1/4}.              \tag{11}
 \end{aligned}
\]
第二行用了 \(N/h\asymp L\) 至 \(A^{O(\eta)}\)。在 \(Q\lesssim\sqrt A\) 时两项的四次方指数至多 \(-.104752\) 和 \(2(.395248)+4(.167492)-1.5=-.039536\)。故开四次方后可取 \(-.009\)；另一侧为零同理。对非零 n 的 t 单位、所有分段截断及 \((A,q)>1\) 已在 (3)–(10) 支付。

在精确 (1) 分解下，若再限于 \(q^2(1+|v|)\le A^{.9398}\)，可用《沿实偏移的 Plancherel，含主导子》在每个 q、v 倍段的证明：此时 \(q(1+|v|)\lesssim A^{.5+O(\eta+\tau)}\)，且 (2) 的外标量独立 a，绝对值可用统一包络。宽偏移的 Plancherel 用在各非负平方，窄偏移均值的分子相消不变。原证明的不交性在这里不必要求，因用的是 (1) 的精确加权和。各 q 的这一区间保持完整分子，故本稿的零轴可用同样估计单独去掉。于是仍需估计的是
\[
 q^2(1+|v|)>A^{.9398},\quad q(1+|v|)\lesssim A^{.5+O(\eta+\tau)},
                \qquad n n'\ne0
\]
上的有符号双列积。没有把混合轴的零列强制条件 \(n'\equiv0\bmod h\) 移入这个双非零主项，也没有宣称真三素支闭合。


---

# 31.16 真三素 XW：双非零主带中的加性 Fourier 互配

沿《高分母的真零列与非零列交叉》（下称轴稿）(1)–(4) 的**同一**完整分子 \(\delta\) 展开。只估计两份 \(n n'\ne0\) 的主带中的部分互配，不改预处理，不把它当整带估计。用 \(N=XW,\ R=A/L,\ F=N/L,\ F A^{-\eta}<h\ll F\)，\(D\asymp N,\ t\sim T\) 真素数，\(D_h=(D,h^\infty)\le A^\gamma\)。允许任意预定小幂损失，先定严格余量，再取全部截断小参数。固定 h 以 A 为比较标尺。

## 1. 在哪里作 Fourier 正交

在轴稿 (1) 上仅取
\[
 q^2(1+|v|)>A^{.9398},\quad q(1+|v|)\lesssim A^{.5+O(\tau+\eta)},
 \qquad q\asymp\mathcal Q,\quad1+|v|\asymp\mathcal V.
\]
实变量 v 是 \(\delta\) 核的实频率，\(\xi=v/A\)。固定正负号和一个倍段；\(\mathcal Q\gtrsim A^{.4398-O(\tau+\eta)}\)。按提升稿 (3)，去掉 \(R/T\) 的一份非零列为
\[
 U_{d_0,\lambda}(a)=
 \sum_{\substack{D\equiv d_0(h),\,t,\ n\ne0\\
                 n\equiv a t(D+\lambda q)\ (hq)}}
  \alpha_D\beta_t^*
      \widehat w\!\left(-\frac{nR}{hqt}-\frac{vD R}{Ah}\right).
                                                                    \tag{1}
\]
其中 \(a\bmod hq\) 为单位，\(d_0,\lambda\bmod h\)。另一份 \(U'\) 可有不同的实帽、复权；共轭位置如原圆法稿 (4)。记
\[
       B=\mathcal Q T\mathcal V N/A,\quad
       L_1=N/h,\quad M=T B/h .
\]
除任意负幂尾外 \(0<|n|\lesssim B A^\tau\le A^{.116670+O(\tau+\eta)}\)，故 \(t\nmid q\)。以下在整数计数里把 \(B\) 的截尾小幂及定倍常数纳入 \(\lesssim\)。

取 \(0\le a_0<h,\ (a_0,h)=1\)，按 \(a=a_0+h j\) 写全体提升。只在 **原来的模 q** 上变换 j，而非对不同模数下约分后的 j 变换。记
\[
  \mathcal F_{d_0,\lambda,a_0}(b)=\frac1q\sum_{j(q)}
    \mathbf1_{(a_0+h j,q)=1}
                  U_{d_0,\lambda}(a_0+h j)e_q(-b j).
\]
非单位位置补零。于是保留 \(e_q(-Aa)\) 后，每个 \(a_0,d_0,\lambda\) 有精确等式
\[
 \sum_{j(q)}^*e_q(-A(a_0+h j)) U(a_0+h j)\overline{U'(a_0+h j)}
   = e_q(-Aa_0)\,q
            \sum_{b(q)}\mathcal F(b)
                           \overline{\mathcal F'(b-Ah)} .           \tag{2}
\]
左星指 \((a_0+h j,q)=1\)，不要求 j 自己为单位。原来 \(\varphi(q)/\varphi(hq)\) 的提升因子和 a₀ 求和，等于 a₀ 概率平均乘 \(\varphi(q)\varphi(h)/\varphi(hq)\le1\)。相对 A 还须乘
\[
                         \frac{R^2}{h T^2 A^2}                     \tag{3}
\]
并合 q、\(d_0,\lambda\)，积 \(e(-v)\Omega_q(v)\,dv\) 和轴稿的有界常数。

**事后稀疏互配。** 对每个 \(q,h,a_0,\mathcal V\)、v 的符号和
\[
                         y_*=a_0(d_0+\lambda q)\bmod h
\]
可看完表后再选 \(\mathcal B\subset\mathbb Z/q\mathbb Z\)，要求同 \(y_*\) 的 \(d_0,\lambda\) 共用，且同倍段内不依个别 v。若一致有
\[
     \sum_{b\in\mathcal B}\{(b,q)(b-Ah,q)\}^{1/4}\le A^{.024},       \tag{4}
\]
则 (2) 限于这些 b 的交叉，连 (3) 及全部合计、实积分在内，相对费用 \(\lesssim A^{-.001}\)。例如两端 gcd 都至多 \(A^{.008}\) 时，每个这样的集合可任取 \(A^{.020}\) 项。不是把两份平方分别删同一个集合，第二份必须按 \(b-Ah\) 配取。第 5 节另付低整数带，含 b 或 \(b-Ah\) 为零的特殊配对。

## 2. 任意 q 与 h 的重叠

置
\[
 l=(D,q)=(n,q),\quad q=l q_1,\quad D=l D_1,\quad n=l n_1,\quad
 S_1=D_1+\lambda q_1,\quad S_1=z_0+h W_0,\quad0\le z_0<h .
\]
有 \((S_1,q_1)=(n_1,q_1)=1\)。在每个 \(d_0,\lambda\) 的平方内分 l 和 \(z_0\)，至多除数级乘 \(A^\gamma\) 个选择：l 为 q 的除数，\(l(z_0-\lambda q_1)\equiv d_0\bmod h\) 限制至多 \((l,h)\le D_h\) 个 \(z_0\)。反向给定 \(\lambda,l,z_0\)，只恢复一个 \(d_0\)，且 \(y_*=a_0 l z_0\bmod h\)。**所以固定 l 和 \(z_0\) 时，(4) 的集合确实可在合 \(\lambda\) 前固定。** 不把不同 \(z_0\) 当作同一集合。

原同余除 l 后，先有 \(n_1\equiv a_0 t z_0\bmod h\)。定义
\[
       \zeta=\frac{n_1\bar t-a_0 z_0}{h}\pmod{q_1},
  \quad \bar t\text{ 取模 }h q_1\text{ 的逆元}.
\]
则
\[
                 j\equiv J_0=(\zeta-a_0 W_0)\bar S_1\pmod{q_1}.
                                                                    \tag{5}
\]
这里没有对 h 模 \(q_1\) 求逆。因 \(a_0+h j\) 在 \(q_1\) 上已是单位，其余单位门只须对 \(r\mid l,\ (r,h q_1)=1\) 容斥。每项多 \(j\equiv-a_0\bar h\bmod r\)。在模 q 合所有提升，须 \((l/r)\mid b\)；写 \(b=(l/r)b_1\)，则除了单位标量和 Möbius 系数，
\[
 \frac1q\sum_{j} e_q(-b j)
       =\frac{l/r}{q}\ e_{q_1}(-b_1\bar r J_0).                     \tag{6}
\]
\(b_1\) 可按任一原 b 的整数代表取。固定 \(q,l,z_0,r,a_0,b\) 后，\(\zeta\) 的系数表独立于 \(\lambda\)。由 (5)，与之配对的频率是
\[
                     b_1\bar r\,\bar S_1\bmod q_1 .
\]
当 \(\lambda\) 和 \(D_1\) 变动，每个频率的重数至多
\[
            \lesssim (b,q)(h,q_1)(1+N/q).                           \tag{7}
\]
确实 \(S_1\equiv D_1\bmod q_1\)，在单位群先取逆，再乘 \(b_1\bar r\) 至多 \((b_1,q_1)\le(b,q)\) 重；每个 \(D_1\bmod q_1\) 在 \(D_1\asymp N/l\) 上至多 \(O(1+N/q)\) 个，固定 \(D_1\) 后 \(D_1+\lambda q_1\equiv z_0(h)\) 至多 \((h,q_1)\) 个 \(\lambda\)。

## 3. 整分母差与跨 q 的加性能量

固定 l、\(a_0,z_0,h,\mathcal Q,\mathcal V\)，在 (5) 的 \(\zeta\) 表上定义 \(\mathcal E(q_1)\) 为
\(\zeta_1+\zeta_2\equiv\zeta_3+\zeta_4\bmod q_1\)
的有序解数。每份原标签为 \(0<|n_1|\lesssim B/l,\ t\sim T,\ n_1\equiv a_0tz_0(h)\)，t 真素数且 \(t\nmid hq_1\)，可保留任意子集。单表标签数 \(\lesssim M_l=M/l\)：设 \(e=(a_0z_0,h)\)，则 \(e\mid n_1\)，每个非零的 \(n_1\) 给 t 模 \(h/e\) 的一类，至多 \(O(T e/h)\) 个。这里 \(T\gg h\)。行表非空时 \(M_l\gtrsim1\)。

由 \(\zeta\) 定义，四项的常数抵消，故其有理差
\[
            n_{11}/t_1+n_{12}/t_2-n_{13}/t_3-n_{14}/t_4             \tag{8}
\]
清分母后严格为 \(h q_1\) 的倍数。写 \(n_{1i}\) 为第 i 个 \(n_1\)。
若 (8) 为零，则解至多 \(\lesssim M_l^2\)。理由同轴稿 (9)：不同 t 的一对和为既约真分母 \(t_1t_2\)，给定有理数只除数级表示；同 t 的非零分子只恢复一枚 t，每个 t 在其同余类中至多 \(O(1+B/(lh))\) 个分子，其平方和费用至多
\(M_l(1+B/(lh))^2\lesssim M_l^2\)，用 \(B/(lh)\lesssim T\)。同 t 零和至多 \(M_l\) 对。若 (8) 非零，清分母是一个有界幂大小的非零整数，因而**固定四个原标签后**仅有除数级个 \(q_1\)。先放宽到整倍段共同的 \(B/l\) 上界，去掉依赖于 \(q_1\) 的筛选，再用这个计数。于是可用统一的分解
\[
 \mathcal E(q_1)\lesssim M_l^2+\mathcal E_*(q_1),\qquad
 \sum_{q_1\asymp\mathcal Q/l}\mathcal E_*(q_1)\lesssim M_l^4 .
                                                                    \tag{9}
\]

## 4. 合计与同一实帽

先说明 v 的次序。若 \(\mathcal V\le A^{.0001}\)，将 (1) 中的 \(\widehat w\) 按定义积分，固定实参数后分成只依 D 及只依 \(n/t\) 的两份相位，外积分绝对代价 \(\lesssim1\)；原 v 积分长度付 \(A^{.0001}\)。若 \(\mathcal V>A^{.0001}\)，按《沿实偏移的 Plancherel，含主导子》式 (2)–(4)，先在每个固定 \(q,h,a_0,d_0,\lambda,b\) 的投影上使用该式。此处 \(v=A\xi\)，所以得到 \(\mathcal V/H_*\) 乘一个概率型 Mellin 平均，\(H_*=\mathcal V NR/(Ah)\gtrsim\mathcal V\)；权可取统一高阶可积包络。投影、(5) 的分组及 Fourier 互配均与 v 无关，选定的 b 集也不随 v 动，故可在 Cauchy 后的非负平方中使用此式。每个 Mellin 频率只留下 D 与 \(n/t\) 上的分列系数和单位外标量，模长有界；(7) 及 (9) 一致适用。这里不对 v 逐点取高频率上确界。

现在固定 gcd 倍段 \((b,q)\asymp G_1,\ (b-Ah,q)\asymp G_2\)，每个集合内至多 K 项。先估第一份平方。固定 \(l,z_0,r,q,a_0,b\)，(6) 中随 \(D_1\) 的相位可保留在其自身权内。对 \(\lambda\) 固定的 \(D_1\) 列作 Hölder，长度 \(\lesssim L_1/l\)，随后合 \(\lambda\) 的平方值用 Cauchy。用 (7) 将**四次方非负和**放宽到模 \(q_1\) 的全部频率，正交和 (9) 给
\[
 \sum_{\lambda(h)}|\mathcal F^{l,z_0,r}(b)|^2
 \lesssim
 \frac{l^2}{q^2}\Big(\frac{L_1}l\Big)^{3/2}
 \big\{h(1+N/q)(h,q_1)(b,q)q_1\mathcal E(q_1)\big\}^{1/2}.           \tag{10}
\]
上标表示单个分组的贡献。短权只须在同一 \(q,a_0,l,z_0,b\) 的 \(\lambda\) 间共用，(5) 给出了这种共用性。外面的 l 幂与 \(q_1^{1/2}\) 正好抵成 \(q^{-3/2}L_1^{3/2}\)。

由 \(\sum_{q_1\sim\mathcal Q/l}(h,q_1)\lesssim\mathcal Q/l\)，(9) 在 \(q_1\) 上用 Cauchy 后给
\[
 \sum_{q_1}\sqrt{(h,q_1)\mathcal E(q_1)}
       \lesssim (\mathcal Q/l) M_l
                        (1+ M_l/\sqrt{\mathcal Q/l}).               \tag{11}
\]
在 (10) 合至多 K 个 b、h 个 \(z_0\)、r 的除数级选择、(2) 的 q 以及 (3) 的归一后，l 上只须 \(\sum_l l^{-2}\)；第二项还多 \(l^{-1/2}\)。用 \(F/h\lesssim A^\eta\)，第一份平方的相对费至多
\[
 \lesssim A^{.0001} K\sqrt{G_1}\,
     \frac{\sqrt{N}\mathcal Q^{3/2}\mathcal V}{A}
     (1+N/\mathcal Q)^{1/2}
     \left(1+\frac{\mathcal Q T^4 \mathcal V^2}{R^2}\right)^{1/2}.   \tag{12}
\]
确实除去 \(K\sqrt{G_1}\)、\(A^{.0001}\) 和两括号前，式 (10) 给
\(R^2\sqrt h\, L_1^{3/2}\mathcal Q^{1/2} M/(T^2 A^2)\)。
其中 (12) 的 \(\mathcal V\) 完全来自 \(M=T B/h\) 中 \(B=\mathcal Q T\mathcal V N/A\) 的长度；宽带已用 \(\mathcal V/H_*\) 付清 v 积分，不再乘一次 \(\mathcal V\)。
第二份改 \(G_1\) 为 \(G_2\)，以 \(b-Ah\) 的同样集合计算；两者作 Cauchy 给 \(K(G_1G_2)^{1/4}\)，由 (4) 至多 \(A^{.024}\)。

写 \(u=\log_A\mathcal Q,\ s=\log_A(\mathcal Q\mathcal V)\le.5\)，外包端点 \(n_0=.449178,\ \theta_0=4(.167492)+2(.395248)-1=.460464\)。去掉 \(A^{.0001}K\sqrt{G_i}\) 后，(12) 的指数至多
\[
           -.5+\tfrac12 n_0+\tfrac12\max(u,n_0)
                          +\tfrac12(\theta_0-u)_+ .                 \tag{13}
\]
这是用 s 的上端后得到的。其在 \(.4398\le u\le.5\) 上的最大值为 \(-.025411\)，在 \(u=.5\)。故合计指数至多 \(-.001311\)，留 \(-.001\) 后再选全部小参数及大筛小幂。这证事后选择版。

## 5. 同一标尺的低整数带，包括两端零项

再给一个不要求 (4) 逐模成立的例子。取 \(B_*=A^{.024}\)；若原 b 或 \(b-Ah\) 在模 q 有绝对值 \(\le B_*\) 的整数代表，则**整组**互配可付，包含两个方向的并集。这一版不允许频率代表任意随 q 变，使用固定整数对 q 作平均。

先取 \(0<|b|\le B_*\) 的一个整数。其配对整数 \(b'=b-Ah\ne0\)，两者与 h 的公因数一样。在 (10) 合 q 时，对 \(z=b,b'\) 都有
\[
 \begin{aligned}
 \sum_{q_1}\sqrt{(h,q_1)(z,l q_1)\mathcal E(q_1)}
 \lesssim \sqrt l\bigg\{
    (\mathcal Q/l) M_l+
          \sqrt{(\mathcal Q/l)(h,z)}\,M_l^2\bigg\}.                   \tag{14}
 \end{aligned}
\]
因 \((z,lq_1)\le l(z,q_1)\)。对 (9) 的第一项用两 gcd 的各自一阶矩，对第二项用 Cauchy 和
\(\sum_{q_1\sim Q'}(h,q_1)(z,q_1)\lesssim Q'(h,z)\)。后式将两个 gcd 写为约数和并对公倍数计数即可；这里 \(z\ne0\)，至多为 A 的固定幂。多出的 \(\sqrt l\) 仍可和。由于
\[
           \sum_{0<|b|\le B_*}\sqrt{(h,b)}\lesssim B_*,
\]
(12) 的两份合计都可用 \(B_*\) 代 \(K\sqrt{G_i}\)，再次得 \(-.001\)。若由 \(b'\) 取小整数，则完全交换两端。两组的重叠也可直接用同一估计，因为在各个平方内只是求非负子和；没有把同一项计入两次。

若 b 为零，\(\mathcal F(0)\) 是条件均值 \(\Pi_h U\) 乘单位密度，故 \(q|\mathcal F(0)|^2\) 至多是相应整条 j 上单位位置的均值平方和。在本稿范围 \(\mathcal Q\gtrsim A^{.4398}\)、\(\mathcal V\lesssim A^{.0602}\)，提升稿 (5) 第一行仍给相对 \(\lesssim1\)：其缺零项用 \(qT/R\gg A^{.001}\)；Euler 误差 (7) 的指数至多
\[
 .055412+.0602+2(.116670-.283030)=-.217108;
\]
n 的素数单位仍成立。另一端 \(z=-Ah\ne0\) 用 (14) 及 \((h,z)=h\)。即 (13) 的最后正部可换为
\((\theta_0+.055412-u)_+/2\)；全范围最大值至多 \(-.012784\)，再加 .0001 仍有固定余量。两份 Cauchy 足够。\(b'=0\) 也一样。这里没有假定 \((A,q)=1\)。

综上可以在同一个 (2) 中先去掉这两条整数带，再在余下部分使用 (4) 的稀疏集合。未付的仍为其余高分母双非零的**稠密**互配；本稿不把对指定加性列成立的估计移植成完整的线性主项界。


---

# 31.16 真二素：保留真 Y 的精确分母式，零轴与双非零斜率

只用《31.16 真二素：首平方直接变成短 Farey 窗的共同逆元列》§1 已付中心后的原权，**不**将 Y 槽替换成自由整数。本稿与该文 §2 后的窗平方是替代关系。沿用《31.16 真三素 XW：高分母的真零列与非零列交叉》式 (1)–(2) 的精确 \(\delta\) 恒等式及其 Fourier 权记号，不依赖三素估计。

## 1. 同类方差与真实标度

在真二素 \(b=p s,\ \ell=p e\sim P\) 中取 \(u\sim N=Y,\ s\sim S\) 都为不整除 A 的真素数。令
\[
 M\asymp_{\log} A/N,\quad F=N/P,\quad R=A/P,\quad H=N P S^2/A.
\]
底 A 指数 \(y,\pi,\eta\) 各自为 \(.275288,.499582,.061696\) 的 \(\pm.000010\)，\(.166050<j_0<.172850\)。从而
\[
 \log_A P=j_0+\eta,\quad \log_A S=\pi-j_0,\quad
 .040722\le\log_A F\le .047562,\quad
 .326722\le\log_A S\le .333542,\quad \log_A(R/S)\ge .438702
\]
均容许 \(o(1)\)。\(m=X Z W\) 只在第一次正平方后扩表；外列权、中心及分离均沿前稿处理。写 \(B(Y)=\sum_s\beta_s(\mathbf1_{s\mid Y}-1/s)\)，此式内 Y 是整变量，与左槽名区分。取非负光滑倍段大权 \(w_1,w_2\) 控制
\[
 \sum_{\ell,m} w_2(\ell/P)w_1(m/M)
 \sum_{\substack{i\bmod\ell\\mi\equiv A\ (\ell)}}
   \left|\sum_{u\equiv i\ (\ell)}\alpha_u B((u m-A)/\ell)\right|^2
 \quad\text{相对 }AF .                                             \tag{1}
\]
原 \((\ell,A)=1\) 上非空类唯一。补其他 \(\ell,m\) 在**逐类**正平方做，不合不同 i。展开令 \(u-d=g\ell,\ Y=(um-A)/\ell,\ Y'=(dm-A)/\ell\)。因 \(u,d>P\) 且不整除 A，必有 \(Y Y'\ne0\)，且 \(|B(Y)|,|B(Y')|\lesssim1\)。逐 g 的绝对量 \(\lesssim A\)，因 u、\(\ell\) 一定，m 只取一类。这里 \(\lesssim\) 允许任意小预定幂。小常数 \(\kappa>0\) 下可去 \(|g|<F A^{-\kappa}\) 及任一 \(|Y|,|Y'|\le 2R A^{-\kappa}\)，后者因 m 的区间缩短。交换两列后只取 \(F A^{-\kappa}\le g\ll F\)。其余精确为
\[
 u>d,\quad u\equiv d\ (g),\quad Y\equiv Y'\ (g),\quad
 dY-uY'=Ag,\quad \ell=(u-d)/g,\quad m=(Y-Y')/g .                    \tag{2}
\]
反向直接代入，无 \((A,g)=1\) 限制。下文以 \(W_g(Y/R,Y'/R)\) 代表 \(w_1((Y-Y')/(gM))\) 及两端光滑截帽，固定阶导数至多 \(A^{O(\kappa)}\)。其二维 Fourier 变换两坐标均用负号；\(w_2\) 原样单列。

## 2. 完整分子和零轴

对整数 \(b_*=(dY-uY')/g-A\) 用上述精确恒等式，外因子
\[
 \frac{c_*}{A}\sum_q\int_{\mathbb R} e(-v)\Omega_q(v)
                     \sum_{a(q)}^* e_q(-A a)\,dv.
\]
相位中保留 \(\theta=a/q+v/A\)。按 \(Y\equiv Y'(g)\) 加性正交，取 a 在模 \(gq\) 的所有单位提升并乘 \(\varphi(q)/\varphi(gq)\)；a 改变 q 的倍数只重标线性频率，因 \(u\equiv d(g)\)。把该频率写成 \(a\lambda\bmod g\)。分别展开 \(B(Y),\overline{B(Y')}\) 的非零频率，再对 \(Y,Y'\) Poisson。除 \(R^2/(gS^2)\) 后逐项有
\[
\begin{aligned}
 &n\equiv a s(d+\lambda q)+b_1gq \pmod{gqs},\quad 0<b_1<s,\\
 &n'\equiv a t(u+\lambda q)+b_2gq \pmod{gqt},\quad 0<b_2<t,\\
 &\mathcal W=\alpha_u\bar\alpha_d\beta_s\bar\beta_t\frac{S^2}{st}
 w_2\!\left(\frac{u-d}{gP}\right)
 \widehat W_g\!\left(-\frac{nR}{gqs}-\frac{vdR}{g A},
                       \frac{n'R}{gqt}+\frac{vuR}{g A}\right).
                                                                    \tag{3}
\end{aligned}
\]
给定其余变量，两 \(b_i\) 唯一。由 \(\Omega_q\) 衰减、实帽 Schwartz 尾，取 \(\kappa\) 比足够小的 \(\tau\) 更小，仅需
\[
 q(1+|v|)\le A^{1/2+O(\tau)},\qquad
 |n|,|n'|\lesssim A^\tau q(1+|v|) S N/A
                 \le A^{.108840+O(\tau)}<u,d,s,t.                  \tag{4}
\]
尾可付任意预定负幂。

若 \(n=0\)，由 \(b_1\ne0\) 及 \(s>g\) 有 \(s\mid q\)，再由第一同余得 \(q/s\mid d\)。但 \(q/s<d\) 且 d 为素数，故
\[
          q=s,\qquad \lambda\equiv-d\bar s\bmod g .
\]
此时 \(b_1\equiv-a(d+\lambda s)/g\bmod s\) 确实非零。第二同余迫使 \(g\mid n'\)，因 \(u\equiv d(g)\)。第一实帽又迫使 \(|v|\le A^{O(\tau)}\)，故
\[
           |n'|/g\lesssim A^{O(\tau)}qS/R<1
\]
由 \(.333542<.438702\)。混合轴因此为空，反向同理。双零则 \(q=s=t\)，\(\lambda\) 唯一且独立于 a。所有单位提升合回 \(c_q(A)\) 的 Ramanujan 和，绝对值为 1。固定 g 相对 A 的贡献至多
\[
      \lesssim A^{O(\tau)}\frac{R^2}{gS^2 A^2}\,S\frac{N^2}{g}
          \lesssim A^{O(\tau+\kappa)} S^{-1}.
\]
此处可保留 s=t，不必先删同素。

## 3. 剩余完整斜率

非零 n 由 (3)–(4) 迫使 \((q,ds)=1\)：若素数 d 或 s 整除 q，则亦整除 n。于是 \((n,q)=1\)。同理 \((q,utn')=1\)。反过来，模 \(gq\) 的同余成立时 \(b_1,b_2\ne0\) 自动成立，因为 \(0<|n|<s,\ 0<|n'|<t\)。且 \(u,d,s,t\) 均为模 \(gq\) 单位。此时 a 模 q 唯一，等于 \(n\overline{ds}\)；任一单位提升下第一同余唯一决定 \(\lambda\bmod g\)。第二同余成立当且仅当
\[
                    gq\mid n u t-n'd s.                             \tag{5}
\]
事实上令 \(X=n\bar s,\ X'=n'\bar t\bmod gq\)。因 \(X\equiv ad\bmod q,\ g\mid u-d\)，有 \(uX-dX'\equiv d(X-X'-a(d-u))\bmod gq\)，故 (5) 与 \(X-X'\equiv a(d-u)\bmod gq\) 等价，未要求 \((g,q)=1\)。提升因子正好消掉。式 (5) 的整数差不为零：若为零，由素数 \(u>|n'|\)、\(u\ne s\) 必有 \(u=d\)，与实窗矛盾。

因而逐 g 的有符号目标，已除以 A，是下式有负幂或按原权有充分负对数：
\[
 \boxed{\displaystyle
 \frac{c_*}{gP^2S^2}\sum_q\int e(-v)\Omega_q(v)
 \sum_{\substack{u>d,\ u\equiv d(g),\ s,t,\ n n'\ne0\\
           (q,udstnn')=1,\quad gq\mid n u t-n'd s}}
          \mathcal W\, e_q(-A n\overline{d s})\,dv .}                \tag{6}
\]
这里各范围为 (3)–(4)，u,d,s,t 均真素数，保持同一帽和相位。也可先合 g 再除 F。置 \(k=(n u t-n'd s)/(gq)\)，有 \(0<|k|\lesssim A^{O(\tau+\kappa)} H(1+|v|)\)；实际由 (3) 两实中心相消还可去掉 \(1+|v|\)，因为
\(n/s+vqd/A,\ n'/t+vqu/A\) 都至多 \(A^{O(\tau)}gq/R\)。这不是已证联合节省。式 (6) 的双非零和仍未过线。

---

# 31.16 真二素：共同外模列的可选秩与同类交叉的精确频移

本稿回到《31.16 真二素：首平方直接变成短 Farey 窗的共同逆元列》式 (1) 的**整张物理列**，保持先前中心支付及原权。它和局部四迹稿是不同的范数。这里可事后为每个真左素数选一张外模投影，低秩块在真正同类方差内可付；对其正交补得到一个临界的二维频移相关，**异左素数的高秩合计尚未估过**。

## 1. 原式及所用标度

取 \(x,y,z,\pi,\eta\) 分别为 \(.166098,.275288,.275554,.499582,.061696\) 各 \(\pm.000010\)，\(w=1-x-y-z,\ .166050<j_0<.172850\)。沿 Farey 原稿依赖的上游书面输入，\(b=p s\)，\(p,s\) 为不整除 A 的两枚真素数，p 的指数 \(j_0\)，u 为 Y 槽中不整除 A 的真素数。原外列 \(\ell=p e\)，\(\ell\sim P,\ u\sim N,\ s\sim S\)，\(M\asymp_{\log}A/N\)。记
\[
 K=M/P,\quad H=S^2/K,\quad F=N/P,\qquad
 \sigma=\pi-j_0,\ f=y-j_0-\eta,\ h=2(\pi+\eta)+f-1 .
\]
外权含 \(\mu(e)\)、原端带、单位和中心，均按 Farey 原稿在第一次平方前分离或在其 §1 支付；不同 \(\ell\) 的表示不在本稿重复计。保留 \((\ell,A)=1\)，正平方后的 \(\ell\) 同一表记为 \(\mathcal L\)，可取整个单位倍段，\(P<N<S\)。记
\[
 m_\ell(u)\equiv A\bar u\bmod\ell,\quad 0\le m_\ell(u)<\ell,\qquad
 Z_\ell(u)=\frac{A-u m_\ell(u)}{\ell}.
\]
各模数中的乘法逆依其所在模数取。定义
\[
 \begin{split}
 \mathcal F&=\{\xi=x/s:\ 0<x<s,\ s\text{ 为上述真大素数}\},\\
 B_u(\ell,\xi)&={\rm e}_s(x Z_\ell(u)\bar u),\\
 v_{u,j}(\ell)&=\sum_{\xi=x/s\in\mathcal F}
       \gamma_s{\rm e}(-j\xi) B_u(\ell,\xi).
 \end{split}                                                        \tag{1}
\]
这里复相位中的 \(\bar u\) 是模 s 的逆。用 \(\ell\) 的单位和 \(\ell<s\)，B 也等于
\({\rm e}_u(-A x\overline{\ell s}){\rm e}(\xi Z_\ell(u)/u)\)；不得丢掉后一实相位后代入本稿。

令 \(\Psi\) 为前稿的非负 Schwartz 帽，\(\widehat\Psi\) 紧支，原实周期伸缩已包括在 K 内；\(\alpha_u,\gamma_s\) 保持原模式，至多固定对数幂。用归一
\[
 \mathfrak V(v)=
  \frac1{N^2K S^2}\sum_{j\in\mathbb Z}\Psi(j/K)
   \sum_{\ell\in\mathcal L}\sum_{i\bmod\ell}
       \left|\sum_{u\equiv i\ (\ell)}\alpha_u v_{u,j}(\ell)\right|^2 .
                                                                    \tag{2}
\]
只有单位 i 类可非空。这正是 Farey 原稿式 (1) 左边再除 \(N^2K\)。现要 (2) 有幂节省或任意负对数。以下 \(\lesssim\) 可损任意小固定幂，用于有固定余量处。

## 2. 对整相位逐 u 事后选投影

对每个 u 任取 \(\mathcal L\) 上正交投影 \(\Pi_u\)，秩至多 R；可根据所有原表选择且各 u 可不同，但**不得随 \(\xi\)、Farey 窗或 j 变化**。记 \(v^\parallel_{u,j}=\Pi_u v_{u,j},\ v^\perp_{u,j}=(1-\Pi_u)v_{u,j}\)。则
\[
                   \mathfrak V(v^\parallel)\lesssim RH/P .          \tag{3}
\]

证明：固定 u，视 \(B_u\) 为 \(\mathcal L\times\mathcal F\) 矩阵。对任意不同的 \(\ell,\ell'\) 有
\[
 |Z_\ell(u)-Z_{\ell'}(u)|\ge A|\ell-\ell'|/(\ell\ell')-u>0 .
\]
事实上 \(A/(P^2N)\) 指数至少 \(1-2(.172850+.061706)-.275298=.255590\)。这个非零整数多项式大小。对 x 作完整正交再扣零频，得
\[
 (B_u B_u^*)_{\ell,\ell'}
  =\sum_s\big(s\mathbf1_{s\mid Z_\ell(u)-Z_{\ell'}(u)}-1\big).
\]
对角 \(\lesssim S^2\)，非对角 \(\lesssim S\)，后者因只有有界枚 \(\sim S\) 的素数能整除上述非零整数。Schur 界与 \(P\ll S\) 给 \(\|B_u B_u^*\|_{\rm op}\lesssim S^2\)，从而
\[
             \sum_\xi\|\Pi_u B_u(\cdot,\xi)\|_2^2
                             \lesssim R S^2 .                        \tag{4}
\]

现在合 j。各 \(\xi\) 在 \(|\xi-\zeta|\ll 1/K\) 只有 \(O(1+H)\) 个邻居；因 \(K\gg S\) 有固定幂余量，两端不绕回。由 j 的 Poisson 和上式，
\[
 \begin{split}
 \sum_j\Psi(j/K)\|\Pi_u v_{u,j}\|_2^2
   &=K\sum_{\xi=x/s,\zeta=y/t}\gamma_s\bar\gamma_t
       \widehat\Psi(K(\xi-\zeta))
       \langle\Pi_u B_u(\cdot,\xi),\Pi_u B_u(\cdot,\zeta)\rangle\\
   &\lesssim K H R S^2 .
 \end{split}
\]
内积第一因子线性；原 \(\gamma_s\) 只在这一步按其包络计，j 调制并未丢掉。每类 u 至多 \(O(F)\) 个，Cauchy 后合 u 得 (3)。按关联端点，
\[
 h-\log_A P=2\pi+y-2 j_0-1+o(1)\le-.057618+o(1).
\]
故 \(R\le A^{.0575}\) 给相对平方费用 \(\lesssim A^{-.000118}\)。实际回 (2) 用
\[
 |\mathfrak V(v)^{1/2}-\mathfrak V(v^\perp)^{1/2}|
                       \le\mathfrak V(v^\parallel)^{1/2}.             \tag{5}
\]
在固定 u 的 \(\ell\) 空间正交，不保证跨 u 同类平方里的交叉为零。

## 3. 余项上的同一二维 Fourier 表

记 \(b_{u,j}(\ell)=\alpha_u v^\perp_{u,j}(\ell)\)，在 \(\mathcal L\) 外补零，尤其 \(b_{u,j}(0)=0\)。由 (1) 逐 s 合 x，
\[
             v_{u,j}(\ell)=\sum_s\gamma_s
                     (s\mathbf1_{s\mid Z_\ell(u)-u j}-1).
\]
该整数永非零，因 \(u\nmid A,\ (u,\ell)=1\)。故 \(|v_{u,j}(\ell)|\ll S(\log(2A))^{O(1)}(1+\log(2+|j|))\)，不须限制 j 硬截点。投影正交补在各 u 的 \(\ell\) 范数上收缩，于是
\[
 \mathfrak D:=\frac1{N^2KS^2}\sum_j\Psi(j/K)
                    \sum_{u,\ell}|b_{u,j}(\ell)|^2\lesssim F^{-1}.
                                                                    \tag{6}
\]
这支付 (2) 的同 u 项。对不同 u,d 取 \(u>d,\ g=(u-d)/\ell\in\mathbb Z_{>0},\ g\ll F\)。在每个 \(G\le g<2G\) 倍段，选同一个整数 \(L_G\asymp P+N/G\)，隐常数取足够大，使 \(gL_G\) 大于 u 表的上端、\(L_G\) 大于 \(\mathcal L\) 上端加上所有 \(|u-d|/g\)。记 \(L=L_G\)，定义
\[
 \widehat b_{u,j}(k)=\frac1L\sum_{\ell\in\mathcal L}
                  b_{u,j}(\ell){\rm e}_L(-k\ell),\quad
 W_{g,j}(k,n)=\sum_u\widehat b_{u,j}(k){\rm e}_{gL}(nu)
          \quad (k\bmod L,\ n\bmod gL).
\]
此处不再拆去实相位、\(\Psi\) 或 \(\gamma_s\)。有逐 g、j 的精确等式
\[
 \begin{split}
 \sum_{\substack{u>d,\ u\equiv d\ (g)}}
   b_{u,j}((u-d)/g)\overline{b_{d,j}((u-d)/g)}
   =\frac1g\sum_{k\bmod L,\ n\bmod gL}
       W_{g,j}(k,n)\overline{W_{g,j}(k-n,n)}.                         \tag{7}
 \end{split}
\]
右侧 \(k-n\) 按模 L 读。确实可先删 \(u>d\)，以 L 周期延拓 b：负差及零差都落在零支。作两次 Fourier 反演，以
\(g^{-1}\sum_{a\bmod g}{\rm e}_g(a(u-d))\)
检查同余，所得频率为 \(n=k-k'+aL\bmod gL\)。对每个 k，\((k',a)\) 恰遍历 n 一次。因而
\[
 \mathfrak V(v^\perp)=\mathfrak D+
  \frac{2}{N^2KS^2}\Re\sum_G\sum_{G\le g<2G}^{g\ll F}
   \frac1g\sum_j\Psi(j/K)
      \sum_{k,n} W_{g,j}(k,n)\overline{W_{g,j}(k-n,n)} .             \tag{8}
\]
正 g 上限只需覆盖所有可能的有序差即可。

例如对每个 G 可先选任意集合 \(B_G\subset\mathbb Z/L_G\mathbb Z\)，使 \(\sum_G\#B_G\le R\)。在每个 u 取 \(\Pi_u\) 为所有 \(({\rm e}_{L_G}(k\ell))_{\ell\in\mathcal L}\)、\(k\in B_G\) 的共同张成空间上的正交投影。这些限制在 \(\mathcal L\) 上的列不必互相正交，维数仍至多 R。此时 (7) 真正只剩 \(k,\ k-n\notin B_G\)。若各 u 用不同集合，仅各自对应的 \(\widehat b_{u,j}(k)\) 为零，不再从 W 中统一删 k。

由 \(gL>\max u\) 和两次 Parseval，
\[
               \frac1g\sum_{k,n}|W_{g,j}(k,n)|^2
                          =\sum_{u,\ell}|b_{u,j}(\ell)|^2.           \tag{9}
\]
故逐 g Cauchy 在 (8) 内的相对费用为 \(O(\mathfrak D)\)，合全部 g 只到 \(F\mathfrak D\lesssim1\)。还需的是 (8) 右侧第二项有负幂（或精确负对数）的**高秩有符号**上界，未把 (9) 的临界账当作收益。

---

# 31.16 真二素：逆元 Fourier 切片的局部四迹，及其回原方差的缺口

这里只得单个真左素数上的局部算子界。证明用有限域的椭圆族完全和；保留真实 Farey 窗及 \(\ell\asymp P\) 的逆元行。**不能据此声称真二素主项已付**，末节明确给回原正平方还须支付的 F。本文不使用两张射影表的任何未证目标。

## 1. 真实切片和结论

沿《31.16 真二素：首平方直接变成短 Farey 窗的共同逆元列》式 (1)。原 \((x,y,z,w;\pi,\eta)=(.166098,.275288,.275554,.283060;.499582,.061696)\)，\(x,y,z,\pi,\eta\) 各 \(\pm.000010,\ w=1-x-y-z\)，\(.166050<j_0<.172850\)。外积 \(\ell=pe\sim P\) 的 p 指数 \(j_0\)，左真素数 \(u\sim N=Y\)，右大真素数 \(s\sim S\) 指数 \(\sigma=\pi-j_0\)，\(u,s\nmid A\)（即都不整除 A）。令
\[
 F=N/P,\quad K=M/P,\quad H=S^2/K,\qquad MN\asymp_{\log} A .
\]
指数 \(f=y-j_0-\eta,\ h=2(\pi+\eta)+f-1,\ \kappa=2\sigma-h\) 分别对应 \(F,H,K\)，伸缩与对数视为 \(o(1)\)。下文 \(\lesssim\) 允许任意小固定幂损失。改用 \(K_*=\lceil K+A/(PN)\rceil\asymp_{\log}K\)，将 \([0,1)\) 均分为 \(K_*\) 个窗 I，置
\[
 \mathcal R_I=\{x/s\in I: s\text{ 如上},\ 1\le x<s\},\qquad
 a(\xi)=x\bar s\bmod u,\ \ \xi=x/s .
\]
每窗 \(\#\mathcal R_I\lesssim H\)，且 \(a(\xi)\) 互异，因为两个不同分数的行列式非零、绝对值 \(\ll S^2/K_*\ll u\)。即使有一个 \(a(\xi)=0\) 也不删。

固定非负实光滑紧支 W，在外倍段上至少 1，正支包含于固定的 \((0,\infty)\) 紧区间。定义
\[
 T_I(\xi,\zeta)=\frac1u\sum_{\ell\in\mathbb Z} W(\ell/P)
        {\rm e}_u(-A\bar\ell(a(\xi)-a(\zeta))),\quad
 \lambda=\frac1u\sum_\ell W(\ell/P)\asymp 1/F .
\]
大 A 时 \(\ell\) 在正支上小于 u，故逆元存在。不同逆元给 Fourier 矩阵中互异行，\(\|T_I\|_{\rm op}\ll1\)。本文证明，对每个这样的 u 一致地
\[
 \boxed{\quad K_*^{-1}\sum_I\|T_I-\lambda\,{\rm Id}\|_{\rm op}
                       \lesssim A^{-.004}.\quad}                      \tag{1}
\]
左右的复共轭约定互换不改变范数。它允许每个窗的输入向量在看到矩阵后选择。

## 2. 四不同顶点的完全和

本节在 \(\mathbb F_u\)，u 为充分大的真素数。定义实数
\[
 {\rm Kl}(v)=u^{-1/2}\sum_{x\ne0}{\rm e}_u(x+v/x).
\]
给四个两两不成比例的非零向量 \(v_i=(a_i,b_i)\)，设 \(a_i\ne0\)，取循环指标 \(i=1,\ldots,4\)，
\(L_i(t)=a_i t+b_i,\quad \Delta_i=a_i b_{i+1}-a_{i+1}b_i\)。
给任意 \(r_i\in\mathbb F_u^\times\) 写
\[
 C_i(t)=\frac{r_i\Delta_i}{L_i(t)L_{i+1}(t)} .
\]
则
\[
 \frac1{u(u-1)}\sum_{t:\prod L_i(t)\ne0}\sum_{z\ne0}
                   \prod_{i=1}^4{\rm Kl}(z C_i(t))
 \ll\begin{cases}
        u^{-1/2},& r_1=-r_2=r_3=-r_4,\\
        u^{-1},  & \text{否则}.
      \end{cases}                                                     \tag{2}
\]
常数绝对。须保留整个 t 和 z 和，不能在两者之间逐 t 取绝对取得第二行。

### 2.1 齐次化，含零和孔点

固定允许的 t，记 \((a,b,c,d)=(C_1,C_2,C_3,C_4)\)，本小节无关向量坐标。以 \(\chi\) 为二次特征，\(\chi(0)=0\)，并写
\[
 D_1(Z)=(Z-a-c)^2-4ac,\qquad D_2(Z)=(Z-b-d)^2-4bd .
\]
令 \(\delta_1=\mathbf1_{a\ne c},\ \delta_2=\mathbf1_{b\ne d}\)，置 \(R=1\) 若两者皆 1，\(R=u-1\) 若皆 0，否则 \(R=0\)。逐 t 精确有
\[
 \sum_{z\ne0}\prod_i{\rm Kl}(z C_i)
   =\sum_Z\chi(D_1(Z)D_2(Z))+R-\delta_1-\delta_2-3/u-u^{-2}.            \tag{3}
\]
确实先补 \(z=0\)，其贡献为 \(u^{-2}\)。展开并正交得 \(u^{-1}\sum {\rm e}_u(\sum x_i)\)，求和在 \(x_i\ne0,\ \sum C_i/x_i=0\)。按共同伸缩取射影类，若 N₀ 为额外满足 \(\sum x_i=0\) 的类数，N₁ 为总类数，该项即 \(N_0-N_1/u\)。换 \(y_i=C_i/x_i\) 得 \(N_1=u^2-3u+3\)，这是四个非零数和零的有序数除以 \(u-1\)。

在 N₀ 内，\(x_1+x_3=0\) 的类数为 R。其余按 \(x_1+x_3=1\) 定标，取 \((x_1,x_2,x_3,x_4)=(X,-Y,1-X,Y-1)\)，要求
\[
 a/X+c/(1-X)=Z=b/Y+d/(1-Y).
\]
\(X\ne0,1\) 的根数恰为 \(1+\chi(D_1(Z))-\mathbf1_{Z=0}\)，包括 \(Z=0\) 时的线性退化；Y 同理。各单二次特征和为 \(-1\)，两项相乘再求和给
\(N_0=R+u-3-\delta_1-\delta_2+\sum_Z\chi(D_1D_2)\)，即 (3)。因四个 \(L_i\) 零点互异，\(a=c\) 只能在有界多个 t 发生（交叉相乘的两个二次式零点不交），故 R 项全 t 总量 \(O(u)\)。

### 2.2 非恒 j 及唯一特殊符号

令
\[
 \lambda_0=\frac{ac}{bd}=\frac{r_1r_3\Delta_1\Delta_3}{r_2r_4\Delta_2\Delta_4},
 \qquad
 B=\frac{(a+c-b-d)^2}{bd}
   =\frac{P_2(t)^2}{r_2r_4\Delta_2\Delta_4\prod L_i(t)},\quad
 P_2=(\prod L_i)(C_1-C_2+C_3-C_4).
\]
\(\lambda_0\ne0\) 恒定，\(\deg P_2\le2\)。因 \(\Delta_i/(L_i L_{i+1})=a_i/L_i-a_{i+1}/L_{i+1}\)，各极点留数给 \(P_2\equiv0\) 当且仅当 \(r_1=-r_2=r_3=-r_4\)。此时 \(\lambda_0\ne 1\)，由
\(\Delta_1\Delta_3-\Delta_2\Delta_4=\det(v_1,v_3)\det(v_2,v_4)\ne0\)。
两个二次式同中心、半径平方不同，故四根互异，逐 t 用四次非平方 Weil 界，连同 R 项即得第一行。

否则 B 不恒定，因分母的四个零点均单重，非零多项式平方不可能等于分母的非零常数倍。在代数闭包中，四根为
\(a+c\pm 2\sqrt{ac},\ b+d\pm2\sqrt{bd}\)。取 \(\sqrt{ac}=\sqrt{\lambda_0}\sqrt{bd}\)，则一种交比为
\[
 \theta=\frac{B-4(\sqrt{\lambda_0}-1)^2}{B-4(\sqrt{\lambda_0}+1)^2}.
\]
这是 B 的非恒定分式线性函数；故
\(j=256(1-\theta+\theta^2)^3/(\theta^2(1-\theta)^2)\) 非恒定。删去 \(\infty,\ L_i=0\) 与四根碰撞处，去掉的几何点数绝对有界（上述有理函数次数有界）。式 (2) 中本来存在而被删去的有限 t 用单次 Weil \(|{\rm Kl}|\le 2\)，每个至多 \(16u\)。

在剩下的开集上，\(W_0^2=D_1(Z)D_2(Z)\) 的光滑射影化给椭圆族：首项 1，有两有理无穷点。各有限域纤维的 Frobenius 迹为 \(-1-\sum_Z\chi(D_1D_2)\)，其在开集的 \(\mathbb F_u\) 点上总和为 \(O(u)\)。为说明后一输入的**统一性**，取 2-adic \(R^1\) 层，秩 2 纯权 1。以 [Bandini–Longhi–Vigni, Theorem 1.4 (Igusa)](https://arxiv.org/pdf/0804.1425) 作用于 \(\mathbb F_u(t)\) 的非等常椭圆曲线，算术像开于行列式受限群，含 \({\rm SL}_2(\mathbb Z_2)\) 的开子群。几何像包含算术像的交换子（常数域商交换），故在 \({\rm SL}_2\) 内 Zariski 稠密；没有不变商。野惯性为 pro-u 群，不能在 \({\rm GL}_2(\mathbb Z_2)\) 有非平凡像，因其模 2 核为 pro-2 且 \(\#{\rm GL}_2(\mathbb F_2)=6,\ u>3\)。故全部 Swan 为零。由 Grothendieck–Ogg–Shafarevich 及 \(H_c^0=H_c^2=0\)，\(\dim H_c^1\) 不超过绝对常数。Grothendieck 迹公式与 Deligne 权界给 \(O(u)\)，无需固定一族后才让 u 趋大。代 (3) 得 (2) 第二行。

## 3. 正四迹及 Farey 取样费

取 \(Q=\lfloor\sqrt{K_*}\rfloor,\ D=A^{.004}\)。按 Q 阶 Farey 相邻分数 \(c/q<c'/q'\) 切开原窗 I；其中 \(q,q'\le Q,\ q+q'>Q,\ cq'-c'q=-1\)。每个间长 \(1/(qq')\ge1/K_*\)，故 I 至多分出两个非空子窗，原列不会落在端点（s 大于 Q）。对正 Gram 矩阵的列拼接，原算子范数不超过两子窗算子范数之和，因拼接后与其伴随相乘等于两个正项之和。

有一端 \(q<Q/D\) 或 \(q'<Q/D\) 的间称为长间。例如固定小 q，另一端 \(q'>Q-q\) 在长 q 的整数段，至多 q 个；每对 \(q,q'\) 至多给一个有向邻间，长间触及原窗个数至多 \(O(1+K_* /(qq'))=O(Q/q)\)。故长间触及的窗总数为 \(O(K_*/D)\)，在原窗上直接用 \(\|T_I\|_{\rm op}\ll1\) 与 \(\lambda\ll1/F\)。

其它间各至多触及 \(O(D)\) 个窗。用 Farey 相邻两列行列式 \(-1\)，将任一内列唯一写作
\[
             (x,s)=a(c,q)+b(c',q'),\qquad a,b\in\mathbb Z_{>0},\quad (a,b)=1 .
\]
两种定向分开：若 \(q'\ge Q/2\)，则 \(a\ll SD/Q,\ b\ll S/Q\)；另一种交换长短。这两张共同整数表各有
\(\Omega\lesssim H D\) 个顶点。它们的不同顶点在模 u 上仍不同射影，因任何行列式绝对值 \(\lesssim H D\ll u\)。各 \(a,b\) 都小于 u。任意两顶点的频差为
\[
 \frac{ac+bc'}{aq+bq'}-\frac{a'c+b'c'}{a'q+b'q'}
        =-\,\frac{\det((a,b),(a',b'))}{(aq+bq')(a'q+b'q')}\pmod u .
\]
对真实 q 行，整张表的分母未必全非零，遇零只排掉相应顶点。置
\(t=q\bar q',\ z=A\overline{q'}^{\,2}\) 于模 u，便有
\(-A(a(\xi)-a(\zeta))=z\Delta/(L L')\)，符号与 §2 一致。

定义对 \(v\ne0\)
\[
 B(v)=u^{-1}\sum_\ell W(\ell/P){\rm e}_u(v\bar\ell)
        +P\widehat W(0)/u^2
     =\frac{P}{u\sqrt u}\sum_{r\not\equiv0\ (u)}
                 \widehat W(rP/u)\,{\rm Kl}(rv) + O_C(A^{-C}) .      \tag{4}
\]
Fourier 约定为负号。此处对 \(\ell\) 模 u Poisson，零模式的 Ramanujan 和为 \(-1\)，已在左边移除，非零模 u 的倍数均在快速衰减尾内。可统一截 \(|r|\le F A^\epsilon\) 仍有任意给定负幂。式 (4) 的 \(r\) 权绝对和（不含前因子）\(\ll F\)。有
\[
       \sup_{v\ne0}|B(v)|\ll u^{-1/2},\qquad
       \sum_{v\ne0}|B(v)|^2\ll P/u\ll1/F .                           \tag{5}
\]
第一条用 Weil，第二条用不同 \(\bar\ell\) 的 Parseval。

把 B 填入共同表的非对角，参数为 \(v=z\Delta/(L L')\)，对角设为零，删 \(L(t)=0\) 的点，所得矩阵记 \(G(t,z)\)。对每个 \(t\in\mathbb F_u,\ z\in\mathbb F_u^\times\)，它都是 Hermitian 矩阵，因 \(B(-v)=\overline{B(v)}\)。实际子窗的 \(T-\lambda{\rm Id}\) 是这种矩阵的主压缩，再减去非对角常数矩阵块，其代价 \(\ll \Omega P/u^2\) 给出算子范数误差。真实 \(q,q'\) 均小于 u，每对 \((t,z)\) 至多从两对 \(q,q'\) 得到。对主压缩的算子范数四次方用
\(\|G\|_{\rm op}^4\le {\rm Tr}(G^4)\)。特别是 **每个样本** 的四迹非负，故可以先放宽到所有 t 与非零 z，包括原来没有的平方类；并不是说其展开项非负。每一方向表只需付随后的完整和
\[
  \frac{D}{K_*}\sum_{t,z\ne0}^{*}{\rm Tr}\,G(t,z)^4,\qquad
  \sum_{t,z\ne0}^{*}:=\sum_{t\in\mathbb F_u}\sum_{z\in\mathbb F_u^\times}.
                                                                        \tag{6}
\]
这里 D 只计一邻间触及的窗数；每个实际窗最多两片的固定常数已略。非对角扣常数的误差可先按窗平均加回。完整化与原四迹平均之间的尺度损失为 \(D u(u-1)/K_*\)，其 \(u^2/K_*\) 部分指数在 \([.053570,.060450]\)，没有当作常数。

四迹中相邻顶点必异。若恰有二或三个不同顶点，则至多 \(O(\Omega^3)\) 个循环。固定 t，对 z 平均，两因子用 (5) 第一条，另外两因子各在 \(\mathbb F_u^\times\) 走遍一次，用 (5) 第二条及 Cauchy，得每循环平均 \(\ll1/(Fu^2)\)。若全异，代入 (4)；四个 \(r_i\) 各非零、截断长度小于 \(u/2\)。式 (2) 的普通情形给切片平均 \(\lesssim u^{-3}\)；交替符号只有一个 r 自由，权绝对和 \(O(F)\) 而非 \(O(F^4)\)，故贡献 \(\lesssim u^{-5/2}F^{-3}\)。删点规则逐循环即 \(\prod L_i(t)\ne0\)，无额外权。综上 (6) 至多
\[
  \lesssim \frac{D u^2}{K}
   \left(\frac{\Omega^3}{F u^2}+\frac{\Omega^4}{u^3}
                             +\frac{\Omega^4}{u^{5/2} F^3}\right)
 \lesssim
   \frac{D^4 H^3}{KF}+\frac{D^5 H^4}{KN}
                   +\frac{D^5 H^4}{K\sqrt N F^3}.                   \tag{7}
\]
未乘 D 幂以前的三个指数上界为
\(-.034074,-.091692,-.096669\)。代 \(D=A^{.004}\) 再开四次根，第一项至多 \(A^{-.0045185}\)，另两项更小。长间付 \(1/D\)，常数块付 \(\lesssim H D/(FN)\)，对角若拼接可再付 \(O(1/F)\)。这就证明 (1)。

## 4. 回真正的同类平方：F 仍在

在 Farey 原稿式 (1) 左侧，可先按上述窗分列：
\[
 \frac1{S^2}\sum_{\ell,i}\sum_{j\in\mathbb Z}\Psi(j/K)
 \left|\sum_I\sum_{\xi=x/s\in\mathcal R_I}
      \gamma_s {\rm e}(-j\xi)
      \sum_{u\equiv i(\ell)}\alpha_u
         {\rm e}_u(-A a(\xi)\bar\ell)\,{\rm e}(\xi Z_u/u)\right|^2 .  \tag{8}
\]
这里 \(m_i=A\bar i\bmod\ell,\ Z_u=(A-u m_i)/\ell\)，单位门与原稿相同。由 \(\widehat\Psi\) 紧支，j 求和后各 I 只与 \(O(1+K_*/K)\) 个相邻窗配对（端点无绕回或按圆周计）。故可用带 \(\Psi\) 的 Cauchy 把最外平方换成各窗平方之和，损对数幂。

若在每窗再对 \(u\equiv i(\ell)\) 用 Cauchy，代价为 \(O(1+N/P)=O(F)\)。固定 u 后，i 由 \(\ell\) 唯一确定。\(\theta_I\) 为窗左端时，将 \({\rm e}(\theta_I Z_u/u)\) 作为模 1 行相位（即绝对值为 1），余 \({\rm e}((\xi-\theta_I)Z_u/u)\) 按 Taylor 分离为行列乘积，系数绝对和有界：\(|Z_u/u|\ll K_*,\ |\xi-\theta_I|\le1/K_*\)。然后在正平方里用 W 扩充所有 \(\ell\)，而不要求原 \(\ell=pe\) 支仍全有记录；\(\ell\) 在 u 中可逆且 \(\alpha_u,\gamma_s\) 预分离。每窗列范数平方 \(\lesssim H\)（对每个 j 都是），由 (1) 与 \(\lambda\ll1/F\)，得到对固定 \(u,j\)
\[
   \sum_{I,\ell}
       \left|\sum_{\xi\in\mathcal R_I}\gamma_s{\rm e}(-j\xi)
        {\rm e}_u(-A a(\xi)\bar\ell)\,{\rm e}(\xi Z_u/u)\right|^2
       \lesssim u S^2 (A^{-.004}+F^{-1}).
\]
再合 \(u,j\) 并恢复所付 F，(8) 得到的只是
\[
        \lesssim F N^2 K (A^{-.004}+F^{-1}).
\]
原目标为 \(N^2K\) 乘任意负对数幂。即使局部算子能降至最优对角尺度 \(1/F\)，这轮 Cauchy 仍只能到临界。因此 (1) 是**局部算子界**，而不是原主项界，甚至不应以这条最后的粗推论替代其它已得的整和界。下一步必须利用不同 u 共同类的有符号结构或另有额外增益。

端值复算（整数以百万分之一为单位）：
~~~js
let rs=[];
for(let i=0;i<32;i++){
 let [x,y,z,p,e]=[166098,275288,275554,499582,61696]
                  .map((v,k)=>v+((i>>k&1)?10:-10));
 for(let j0 of [166050,172850]){
  let s=p-j0,f=y-j0-e,h=2*(p+e)+f-1000000,k=2*s-h;
  rs.push([f,h,k,2*y-k,3*h-k-f,4*h-k-y,4*h-k-y/2-3*f]);
 }
}
console.log(rs[0].map((_,i)=>[Math.min(...rs.map(x=>x[i])),Math.max(...rs.map(x=>x[i]))]));
~~~
输出 [[40722,47562],[163258,170138],[490146,496986],[53570,60450],[-41154,-34074],[-112432,-91692],[-97019,-96669]]。另以 u=5,7,11,13 枚举非零四元组 (a,b,c,d)，数值复验 (3) 左右绝对差均小于 \(2\cdot10^{-14}\)；此有限回验不替代证明。


---

# 第一盒真指定类：同一整数基中的不变分量与真实余相位

接 (150′)–(153′)；本稿 (150′) 的 $n=XY$ 是真左积，$u$ 是 $D$ 段的真右素数，$c=n u$，每个 $c$ 的 $u$ 唯一（左面两枚素数的区间分别与 $D$ 分离）。$s,t$ 为不同的 $D$ 段右素数，$g\sim G\lesssim F$。沿用该稿和 (134′)–(140′) 的光滑帽与小幂记号。本稿证明能消去反变换后**所有对 c 的选择不敏感的模式**，并精确留出真实的相关。不是对指定类作均匀假设。

## 1. 只在原单位残差定类，先放大正量

对每个 $g,c$ 指定 $i_g(c)\in(\mathbb Z/g\mathbb Z)^*$。在真实 $c=n u$ 上取 $i_g(c)=\bar u\bmod g$，其余位置任意，例如 1。于是实际 $d\equiv n(g)$ 就是 $d\equiv i_g(c)c(g)$。对 (150′) 一行，取
\[
 d z-c y=A g,\qquad L=R/H,\qquad |z|\ll C L,\quad |y|\ll N L.
\]
$g$ 小于 $c$ 的各素因子，故 $c$ 在模 g 上可逆；由行列式，$y\equiv i_g(c)z(g)$ 自动成立。只在这一步用到 $i_g(c)$ 对应哪个实际因子。由 $(c,d)=1$，全部提升只差 $(y,z)\mapsto(y+jd,z+jc)$。取积型非负光滑帽 $w_1(d/N),w_2(y/(NL)),w_3(c/C),w_4(z/(CL))$，前、三项支于正紧区间，后两条有符号轴的支撑可选得足够大，使实际行至少有 $\gg L$ 次共同提升，因 $A g\lesssim C N L$。如尺度定义含对数，先把 L 乘固定对数幂，所有后式容许同类伸缩。

整轴 Poisson 后每份检验仍是
\[
  I_s(c,z;m)=1_{s\nmid c}\,(1_{s\mid z+m c}-1/s),\qquad
                   |m|\lesssim L,
\]
外提 H，有实帽 $\widehat\psi(-H(m+z/c)/s)$。这里用
$\sum_m\widehat\psi(-H(m+z/c)/s)=(s/H)\psi(0)+O(A^{-D})$
支付原减项，因 $s/H$ 有固定幂，D 可任意大。检验和对提升的同时整平移不变。于是可在提出 $H^2/L$ 后以已选的非负积帽，把**整个平方**放大到所有整数 $c,d,y,z$，只保留
\[
             dz-cy=Ag,\qquad (d,y)\equiv i_g(c)(c,z)\pmod g .
                                                                  \tag{154'}
\]
不在放宽后的行上反用单位等价。尤其 $c$ 不再要求有 $u$ 因子，但其表 $i_g(c)$ 一直留在 (154′) 中。

每 g 总行权 $\lesssim C N L/g$。给定 $c,d$，$k=(c,d)\mid A g$，提升数 $O(k L)$；每个 $k\le O(N)$ 的允许 $c$ 有 $O(C/k)$ 种，允许 $d$ 有 $O(1+N(k,g)/(kg))$ 种，按除数求和即得。任意 $z+mc=0$ 迫 $c\mid A g$，这样的 c 只有除数个，每 c 行权 $\lesssim N L$。每行至多一个等式标签，其余标签对全部素数按除数计，故全部含等式的行费用相对 $C N R^2$ 至多 $\lesssim G H^2/C$。没有等式时，$m=m'$ 的双标签绝对和 $\lesssim L$，相对费用 $\lesssim1/L$。$m\ne m'$ 且 $s=t$ 时不可能同时命中两份原检验，因 $s\nmid c$ 且 $0<|m-m'|<s$；两份标签的同 s 合计 $\lesssim1/R$，相对 $\lesssim1/R$。因此下节对 $m\ne m',s\ne t$ 的**完整**和作变换，不在其中扣去等式。

## 2. 两个指定类给 $1/g^2$，不是 $1/g$

令 $d=i_g(c)c+g d',\ y=i_g(c)z+g y'$，新行列式恰为 $d' z-c y'=A$。用 $\alpha$ 检测后对 $d',y'$ Poisson，所取整频率分别为 $l_z,-l_c$。和 (134′) 相比没有合 $\nu\bmod g$，两实平移相消，余下
\[
 N^2 H^2\sum_{g\sim G}\frac1{g^2}
 \int_0^1\mathrm e(-A\alpha)\sum_{c,z,l_c,l_z}
     \mathrm e_g\big(i_g(c)(c l_z-z l_c)\big)
     \widehat w_1\!\left(\frac N g(l_z-\alpha z)\right)
     \widehat w_2\!\left(\frac{N L}g(\alpha c-l_c)\right)
                 [\text{其余帽与两份检验}]\,d\alpha .              \tag{155'}
\]
确实提出的量是 $(H^2/L)(N/g)(N L/g)$。在中括号仍有 $w_3,w_4$ 及 $s,t,m,m'$ 全部真实标签和权。**逐 g 用三角不等式**时，(155′) 的积分预算为 $g R L^2$；因为 $\sum_{g\sim G}1/g\lesssim1$ 且 $N^2 H^2 R L^2=C N R^2$。记
\[
 T^2=C N L/g\gtrsim A,\quad U=C/T,\quad W=L U,\qquad U W=g R .
\]

秩零 $c l_z=z l_c$ 时相位为一。照 (134′) 令 $c=r v,z=r w,\ l_c/c=h/r$ 既约，合 h 及实轴 $\alpha-h/r$ 给 $c_r(A)$ 和 $T^{-2}$ 的帽，固定阶导数的积分包络同阶。每 r 的 $(v,w)$ 数 $\lesssim C^2 L/r^2$，$\sum_{r\asymp D}|c_r(A)|\lesssim D$，$C^2 L/T^2=g R$。对 $r>A^{.02}$ 无等式处直接按每个标签的除数上界付 $A^{-.02}$ 的比例。等式 $w+m v=0$ 处每 r 只有 $\lesssim C L/r$ 对，标签合计 $\lesssim R L$，故比例 $\lesssim R/C$，也可对小 r 用同一界。对 $r\le A^{.02}$ 先放开 $s,t\nmid v$，检验为 $1_{s\mid w+m v}-1/s$ 及 t 版。两者积在模 st 上均值为零，因两素数不同，整列 $C/r,CL/r$ 都比 $st$ 大固定幂，故二元 Poisson 后可忽略。补回 $s\mid v$ 的代价按 $\sum_{s\mid v}(1_{s\mid w}+1/s)$ 的均值 $\lesssim1/R$ 支付，另一份若无等式只用除数，有等式用刚才的界，t 侧相同。

## 3. 非零行列式的共同系数界

先陈述可证部分。在 (155′) 的非零秩上，若将 $\mathrm e_g(i_g(c)D_0)$ 换成任意模长 $\le1$ 的 **$D_0=c l_z-z l_c$ 函数** $\Gamma_g(D_0)$，允许按 $g$ 变化，则每 g 的积分
\[
                  \lesssim g R L^{3/2}.                           \tag{156'}
\]
相对节省 $L^{-1/2}\le A^{-.0135775+o(1)}$。可取固定 $i_g$，也可取实际相关在单位群上的常数投影 $\Gamma_g(D_0)=c_g(D_0)/\varphi(g)$，特别是 $g\mid D_0$ 上的整项。但 (156′) 本身不容许对剩余部分保留 $i_g(c)$ 后仍用同一估计。

按 (135′) §1 的整基分解，得到短向量参数 $K\gtrsim1$ 和本原行 $\theta$，有
\[
 c=\theta\cdot v,\qquad z=\theta\cdot w,\qquad D_0=\det(v,w)\ne0,
 \qquad |v_j|\lesssim U_j,\quad |w_j|\lesssim W_j,
 \quad(U_1,U_2)=(U K,U/K),\quad W_j=L U_j .
\]
$K\lesssim W$，$U^2=gH$，$W^2=g R^2/H\lesssim A^{.276}$，$R^4<T^2$ 有固定余量。所有实模式共同分离，$\Gamma_g(D_0)$ 仅依 $v,w$，所以可留在内表。对层 $st$ 上两坐标均零均的表用 (136′)，该段费用至多
$K^{-1}\sqrt{\mathcal E}$，$\mathcal E$ 为逐 $s\ne t$ 的表平方均值之和；单坐标同理。标记
\[
 p=w+m v,\qquad q'=w+m'v .
\]
先两坐标均用 $D_s(\theta,[p])=1_{\theta\perp[p]\bmod s}-1/(s+1)$ 及 t 版，方括号是约去整数坐标 gcd 的方向。若将所有 $(v,w,m,m')$ 按 $[p],[q']$ 合并，取非负包络后所得方向表的能量至多
\[
                E_0\lesssim U^2 W^2 L^3 K^2.               \tag{157'}
\]
说明如下。

* $p_2q'_2\ne0$ 时，取 $d=(p_1,p_2)\asymp d_0,e=(q'_1,q'_2)\asymp e_0$。给定两个方向和 d,e 后，$m-m'$ 是 $\det(p,q')$ 的非零除数，随即确定 v；再有 $\lesssim L$ 个 m，w 随之定。故方向重数 $\lesssim d_0 e_0 L$。反过来先定短行 $v_2,w_2$ 与 m,m′，d,e 分别整除 $p_2,q'_2$。置 $h=(d,e,m-m')$，长行格 $d\mid w_1+m v_1,\ e\mid w_1+m' v_1$ 的指数为 $de/h$。短行也在格内，且有非零行列式时存在两个独立点，故长行数 $\lesssim U_1 W_1 h/(d_0 e_0)$。按 $h\mid m-m'$ 估，$h\mid w_2+m v_2$，短行上的 h 合计
\[
   \lesssim (1+U_2)(W_2+L)\lesssim U W ,
\]
因 $K\ge1,\ U\gg1$。合 $L^2$ 个标签并乘回重数即得 (157′)。
* $p_2=0$ 时 $w_2=-m v_2,\ v_2\ne0,\ q'_2=(m'-m)v_2\ne0$。每个 $[q']$ 和 $e\asymp e_0$，由 $q'_2$ 的除数分解可知重数 $\lesssim e_0 L U_1$。计总数时先定 $m,m',v_1,v_2$，e 为 $q'_2$ 的除数，$q'_1$ 是 e 的倍数，$e\lesssim W_2$，可能 $w_1$ 有 $\lesssim W_1/e_0$ 种。因此该段能量至多 $\lesssim U^3 W K^2 L^3$，另一轴相同。

因 $W^2<R^2$，(113′) 的对偶在 $s,t$ 上的张量积给 $\mathcal E\lesssim E_0$，不需再作 s 与 t 的余类限制。由 (136′) 及 $U W=g R$，这给 (156′) 的主投影。
## 4. 约分与原单位筛

写 $P_s=D_s(\theta,[p]),\,V_s=D_s(\theta,[v])$，在 $s\nmid D_0$ 处，
$I_s=P_s+V_s/s$ 精确成立。因 $|D_0|\lesssim g R<R^2$，两处 $s,t$ 不会同时整除 $D_0$。若 $s\mid D_0$，不可能 v 与 p 同时为零向量模 s，否则 $v_2=w_2=0$。相对于 $P_s+V_s/s$ 的差项分为：
* $v=0\bmod s$：$-P_s-V_s/s$；
* v,p 均非零模 s：$-P_s-1/(s+1)$；
* $p=0\bmod s$：$-P_s-V_s+(s-1)/(s+1)$，此时 $p_2=0$。

以下能量均取非负重数并允许舍去任意标签。记忽略一个方向、仅按另一个方向合并的能量上界为 $E_1$，完全不分类为 $E_2$。有
\[
 E_1\lesssim U^4 L^4 W^2 K^2,\qquad
 E_2\lesssim U^4 W^4 L^4(1+K^2/U^2).
\]
第一式先定 v,m,m′，$w\mapsto q'$ 单射，边长 $W K,W/K$ 内非轴方向按倍数计的能量 $\lesssim W^2$，坐标轴另计 $\lesssim W^2K^2$。$K>U$ 且 $v_2=0$ 时 $q'_2=w_2\ne0$，可免去长轴的 $K^2$，抵消 v 数多出的 $K/U$ 的平方；其余情况 v 数 $\lesssim U^2$。第二式直接计数，$K\lesssim W$。若 $p_2=0$，则即使全不分类，由 $w_2=-m v_2,\ v_2\ne0$，能量也至多 $\lesssim E_1$。

在双坐标零均项中，一份 $1/s$ 或 $1/t$ 的费用用 $E_1/R^2$，两份用 $E_2/R^4$，不带这种因子而出现 $V_s$ 只在 $p_2=0$，此时按 $[v],[q']$ 分类不增大上面轴的能量（因为 $[p]$ 只有一个）。若系数涉及 $s\mid D_0$ 及其退化筛，就先固定 s，对 t 用 (113′) 对偶，对单一 s 用该界的单层版，最后按每份整数标签 $s\mid D_0$ 的除数个数合并能量，不假设筛在变化的 s 上为同一表。$-P_s$ 对 $D_t(\theta,[q'])$ 也是如此，直接用 (157′)。具体地，设 $\mathscr D$ 为所需方向（一或两向），$\lambda$ 遍历对应标签，$b_\lambda\ge0$ 是绝对包络。因为 $D_0(\lambda)\ne0$ 只有除数个 s，
\[
 \sum_s\sum_{\mathscr D}\left(\sum_{\lambda\to\mathscr D,\
                   s\mid D_0(\lambda)} b_\lambda\right)^2
 \lesssim\sum_{\mathscr D}\left(\sum_{\lambda\to\mathscr D}
                          b_\lambda\right)^2 .
\]
展开左边，每对同方向标签的权只出现 $\#\{s:s\mid(D_0(\lambda),D_0(\lambda'))\}\lesssim1$ 次。此理由也可用于下段的单层补回。

若 s 侧为常数，先把 $s\mid D_0$ 依标签合并，对 t 作单坐标大筛。常数 $O(1/R)$ 乘 t 主项用 $E_1/R^2$，无抑制常数乘 t 主项用 $p_2=0$ 的轴能量，乘 t 的 $1/t$ 项分别用 $E_2/R^4,E_1/R^2$。在此步添回的 $t=s$ 要减去：对各个 $s=t$ 单层用 (113′) 对偶并合计，依据仍是 $s\mid D_0$ 的除数重数。确切说，若补回项在该处的合并方向表为 $b_{s,\varrho}$，其投影为 $F_s(\eta)=\sum_{\varrho} b_{s,\varrho} D_s(\eta,\varrho)$，则单层 (113′) 对偶给 $\mathbb E_\eta |F_s|^2\lesssim\sum_\varrho|b_{s,\varrho}|^2$，因方向盒面积 $W^2\ll R^2$ 或 $U^2\ll R^2$，且对偶均值已除 $(s+1)^2$。外层按单坐标 (136′) 给 $K^{-1}(1+R/T)(\sum_s\mathbb E|F_s|^2)^{1/2}$，其中 $1+R/T\ll1$，没有再付一个 $R^{1/2}$。该添回只是单坐标估计的技术操作，不改变前面实际同 s 的处理。

最后
\[
 \frac{E_1/R^2}{U^2W^2L^3K^2}\lesssim \frac{U^2 L}{R^2}=\frac gR,
 \qquad
 \frac{E_2/R^4}{U^2W^2L^3K^2}
     \lesssim \frac{g^2 L}{R^2}(K^{-2}+U^{-2}),
\]
均有固定余量。由此得到 (156′)。

## 5. 尚待估计的真相位

令 $\Phi_g$ 为模 g 的单位群。对非零 $D_0$，(155′) 中分解
\[
 \mathrm e_g(i_g(\theta\cdot v) D_0)
 =\frac{c_g(D_0)}{\varphi(g)}
    +\left(\mathrm e_g(i_g(\theta\cdot v)D_0)
              -\frac1{|\Phi_g|}\sum_{r\in\Phi_g}\mathrm e_g(rD_0)\right).
                                                                  \tag{158'}
\]
圆括号为余项，只在 $g\nmid D_0$ 时可能非零。此式不要求真实 $u$ 在模 g 上均匀分布。可在正平方扩大时先把没有真实分解的 c 按全体单位类均匀平均，因此这些 c 的圆括号可精确取零；在真实 $c=n u$ 处，它就是 $\mathrm e_g(\bar u D_0)-c_g(D_0)/\varphi(g)$。更有用的是如下**整系数非负延拓**。记 $\mathcal U(c)$ 为 $c$ 的 R 段不同右素因子，非真位置也可取 $s$ 区间内全部不除 A 的素数。$R^4$ 比 c 大固定幂，故 $\#\mathcal U(c)\le3$。在拆平方前，取各个 $u\in\mathcal U(c)$ 对应的类一次，再取 $3-\#\mathcal U(c)$ 份单位类均值。在真实 c 包含一次原指定类，其余皆非负。于是 (155′) 的相位恰成
\[
 3\frac{c_g(D_0)}{\varphi(g)}
   +\sum_{u\sim R\ {\rm prime},\,u\mid\theta\cdot v}
          \left(\mathrm e_g(\bar u D_0)-\frac{c_g(D_0)}{\varphi(g)}\right),
                                                                  \tag{159'}
\]
其中 u 取上述候选集，包含全部实际右素数；不带 $1/\#\mathcal U(c)$。同 s、同 m 和秩零的前置费用最多乘 3。

(156′) 只付第一项，不付圆括号。真实 $i_g(\theta\cdot v)$ 依赖外行及整数向量 v，不能将依赖吸入共同方向表。特别是 (157′) 中合并方向后的非负重数上界，不足以在外行任意变化时使用大筛。

---

# 第三真实坐标：同一相位下合 g，余三素数互异的均衡投影

接 (154′)–(159′) 的整系数非负延拓。$g\sim G$ 仍取原一倍段。下文在同一完整双检验的和上估计；不换成逐个 $g,c$ 的余类极大值。只用 (113′)、(136′) 和 (157′) 的计数。$\lesssim$ 允许一致小幂损失。

## 1. 同一相位及真正的 g 均方

此次对全段采用同一
\[
 T^2=C N L/G\asymp_{\log} A F/G,\quad
 U=C/T,\quad W=L U,\quad L=R/H,\qquad
 U W=G R .
\]
在 (155′) 中 $\alpha$、$\mathrm e(-A\alpha)$、约化基及 $K$ 均取同一套。两份 Fourier 帽内仍有 $G/g$，按 $g/G$ 和其余实坐标在共用基上光滑分离，连同 $G^2/g^2$ 收进有界的 g 权；分离前各固定阶导数在这些归一坐标上都有小幂包络。可先取实模式、再在每个模式中合 g，**不允许**各 $g$ 另取不同整基。$D=\det(v,w)=c l_z-z l_c$ 是各个 g 共用的整数，限定 $D\ne0$。在提出 $N^2 H^2/G$ 后预算为
\[
                            G R L^2=U W L^2 .
\]
对 (159′) 的第二项，内核因此为
\[
 \begin{split}
 b_u(D)&=\frac1G\sum_{\substack{g\sim G\\(g,u)=1}} \omega_g
          \left(\mathrm e_g(\bar u D)-\frac{c_g(D)}{\varphi(g)}\right),
                      \quad|\omega_g|\le1,\\
 &\hspace{12mm}\sum_{u\sim R\ {\rm prime}}b_u(D)\,
           1_{u\mid\theta\cdot v}\ I_s(c,z;m) I_t(c,z;m') .
 \end{split}                                                       \tag{160'}
\]
保留 $s\ne t,\ m\ne m'$，原系数和帽略写。$\omega_g$ 可随已分开的实模式改变，不依 u；$u$ 在原式中大于 g。

逐个固定 $0<|D|\lesssim GR$ 有
\[
           |b_u(D)|\lesssim1,\qquad
           \sum_{u\sim R\ {\rm prime}} |b_u(D)|^2
                             \lesssim R/G.                         \tag{161'}
\]
证明先在正平方上扩到全部整数 u，保持 (160′) 的单位掩码。减项用 $\sum_{g\sim G}|c_g(D)|/\varphi(g)\lesssim1$，这是 $|c_g(D)|\le(g,D)$ 和除数界。主项二次展开时，令 $g=d a,\ g'=d a',\ (a,a')=1$，$Q=[g,g']=d a a'$。对一完整周期，单位掩码正是 $(u,Q)=1$；换 $u\mapsto\bar u(Q)$，得均值
\[
     \frac{c_Q(D(a'-a))}Q,\qquad
     \left|\frac{c_Q(D(a'-a))}Q\right|
        \le\frac{(a,D)(a',D)}{a a'} .
\]
最后一步只用 $(a a',a'-a)=1$，包括 $a=a'=1$。对每个 d 按 a 和 $a'$ 的调和除数和估，再合 $d\lesssim G$，绝对均值之和 $\lesssim G$。整段尾部每对不足一周期，总长 $O(G^4)$，$G^3\lesssim R$，除 $G^2$ 后得 (161′)。没有使用素数在余类中的均匀性。

以下以 $\lambda$ 指 $(v,w,m,m')$ 等合并前的标签，$\mathcal A$ 是所保留的一组方向，$E_\mathcal A$ 为按它们合并**非负包络**后的平方和。由 $\ell^2_u$ 的三角不等式，
\[
  \sum_{u,\mathcal A}\left(\sum_{\lambda\to\mathcal A}
               |b_u(D_\lambda)|\right)^2
                     \lesssim (R/G) E_\mathcal A .                \tag{162'}
\]
若只选 $u\mid D_\lambda$，右侧 $R/G$ 换成 1。若另有 $s\mid D_\lambda$，左边还可在平方外加 $\sum_s$ 并在平方内按 s 限定对应标签，因为每份 $D_\lambda\ne0$ 只有除数个 s。以上可同时乘入非负包络，略去不写。

## 2. 常数投影及相同素数

在 (160′) 中 $u\mid v$ 指 u 同时整除 v 两坐标。因 $v\ne0$，这部分的 u 权合计只有小幂，且与 $\theta$ 无关。再对 $u\nmid v$ 写
\[
             1_{u\mid\theta\cdot v}=\frac1{u+1}+D_u(\theta,[v]).
\]
常数项合计有界，也与 $\theta$ 无关。故这两部分都由 (156′) 支付：其证明只要求表在整基外行上共用，允许有界的 $v,w$ 权。若 $u=s$ 或 $u=t$，原来 $1_{u\mid\theta\cdot v} I_s I_t=0$。在上述常数项已合全部 u 的约定下，$u=s,\ u\nmid v$ 的零均项恰须扣
$b_s(D)I_s I_t/(s+1)$，t 对称。这里不能将 $b_s(D)$ 当成共同 s 表；逐个固定 s 用 (156′) 的证明，单一 s 的 (113′) 对偶界不大于原全部 s 的界，含常数的情形按该证明 §4 先固定或按 $t\mid D$ 合并。故每个固定 s 的界至多 $\lesssim U W L^{3/2}$，最后 $\sum_s1/(s+1)\lesssim1$。至此剩下 u,s,t 两两不同、$u\nmid v$ 的部分。

## 3. 三个投影的尺度

仍记 $p=w+m v,\ q'=w+m'v$。下文在 (136′) 的同 K 块上用
\[
       Z=1+R^6/T^2,\qquad B_0=K^2 U^2 W^2 L^4 .
\]
若三坐标均零均，(136′) 原证明对 $u s t$ 给相对预算的平方费用 $\lesssim Z\,\mathcal E/B_0$；其中 $\mathcal E$ 为按三素数合计的表平方均值。同一层最多六种顺序。双坐标或单坐标则以 1 代 Z。使用以下三个方向能量：
\[
 E_{p,q'}\lesssim B_0/L,\qquad
 E_{v,q'}\lesssim B_0,\qquad E_v\lesssim B_0 W^2.                 \tag{163'}
\]
第一项是 (157′)；$p_2=0$ 时只记 $q'$ 一向就有 $\lesssim B_0/L^2$，因 p 只有一个方向。$v_2 p_2 q'_2\ne0$ 时 $K\lesssim U$，故 (157′) 中的短行总权 $(1+U_2)(W_2+L)\lesssim U W/K^2$，该证明给更强的 $B_0/(K^2 L)$。第二项可对 v 和 $q'$ 直接计独立的有理方向能量：两者不平行，故不同时在长横轴上，非长轴的能量分别 $\lesssim U^2,W^2$，出现一个长轴另付 $K^2$。给定 v、$q'$ 还有 $\lesssim L^2$ 个标签。第三项固定 v 后按 w 数 $\lesssim W^2$，因 $K\lesssim W$。

若模数 a,b 是不同的 R 段素数，一列同时取
$D_a(\eta,[v])D_b(\eta',[v])$，则从合并后的有理方向系数到模 $a,b$ 的平方均值，只损
\[
                         \lesssim R^{-2}.                         \tag{164'}
\]
确实非同方向的行列式大小 $\lesssim U^2<R^2$，不可能同时在两处同向；故向两处的映射单射，中心化是两处正交投影，未中心化的点质量是 $1/((a+1)(b+1))$。对 $[p]$ 或 $[q']$ 也成立，因 $W^2<R^2$；三处同方向可同理用 $R^{-3}$。单一固定方向在一处的均方 $\le1/(a+1)$。在一处模数及其方向都变化时依 (113′) 对偶合计，代价为常数。

## 4. 把两个单位筛校正清完

以下所有项都有 $D_u(\theta,[v])$。先用 (157′) 后的三类修正公式。为便于核对，表中 $P_s,V_s$ 同前，$P_t=D_t(\theta,[q'])$，$V_t=D_t(\theta,[v])$。取 $\mathcal E/B_0$ 作为中间量；三个零均因子的行还需乘 Z，只有两个的行不乘。隐去有界数和统一小幂。两侧交换时用同一估计。

1. 不带 $s\mid D$ 等限制时，$V_s/s$ 配 $P_t$ 的中间量 $\lesssim 1/(G R^2)$。先定 u,s，用 (164′) 处理二者的共同 v 方向，合 t 的 $q'$ 用 (113′)，再由 (162′) 及 (163′)，即
$R^{-2}\cdot R^{-2}\cdot R\cdot(R/G)$。$V_s/s$ 配 $V_t/t$ 是三处同向，得 $\lesssim W^2/(G R^4)$。这两行若有限定 $s\mid D$ 的同型项也可使用，s 的合计改按除数即可。

2. $s\mid D$ 时 $t\nmid D$，因 $|D|\lesssim G R<R^2$。先处理 s 侧为 $-P_s$ 的修正或 s 主项限于该支，而 t 侧为 $P_t$。
   * 若 v,p 均非零模 s，$P_s=V_s$。固定 u,s 先用 (164′)，t 用 (113′)，再合 u 和按除数合 s，得 $\lesssim 1/(G R)$。
   * 若 $v=0\bmod s$，必 $v_2=0$，u 侧 v 方向只有长轴。此时 p 和 $q'$ 同向模 s，且都非零；故对 $q'$ 在 s,t 两处用 (164′)，u 侧另有 $R^{-1}$。t 的选择数 $O(R)$，s 按除数，得 $\lesssim 1/(G R)$。这里 $E_{v,q'}$ 仍足，因为 v 的有理方向已固定。
   * 若 $p=0\bmod s$，必 $p_2=0$，$P_s$ 是唯一长轴方向。固定 u,s，t 侧对 $q'$ 先用 (113′)。对每个 $[q']$，u 侧各标签按单个 $D_u(\cdot,[v])$ 的二范数作三角，平方得 $R^{-1}$，s 侧同样 $R^{-1}$。再用 (162′) 及 $p_2=0$ 的能量，故 $\lesssim 1/(G R L^2)$。若此处 s 侧另有 $-V_s$，则同第一小点。

3. 这三个小点中若 t 侧换成 $V_t/t$，第一小点及单独的 $-V_s$ 是三处同向，得 $\lesssim W^2/(G R^3)$。第二小点中 $[v]$ 固定，且 s 侧等于 $q'$ 投影；s 用单层 (113′) 的常数界，u,t 两处对 v 给 $R^{-2}$，合 t 的 R 种和 (162′)，连同 $1/t$ 得 $\lesssim 1/(G R^2)$。第三小点用 s 侧固定长轴、u,t 同向，得 $\lesssim W^2/(G R^3)$。

4. 若 s 侧有常数，则只剩 u,t 两层。$O(1/R)$ 的常数乘 $P_t$ 以 t 上的 (113′) 和 u 单标签三角，按 $[q']$ 的一向能量 $E_1$（(156′) 的 §4），中间量 $\lesssim E_1/(G B_0 R^2)\lesssim1/(G R^2)\cdot U^2$。无抑制常数只在 $p_2=0$，对应 $\lesssim1/(G L^2)$。常数乘 $V_t/t$ 可直接用 u,t 同向和 $E_v$，得 $\lesssim W^2/(G R^2)$。这几项的 s 先按 $s\mid D$ 合，$s\ne u$ 仍在标签中，随后 t 上的 $t=s$ 补回同 (156′) §4 按单层对偶并以 $s\mid D$ 合能量；$t\ne u$ 在固定 u 后只限 t 的支集。没有保留一个随 t 改变的共同表。

上述量均给固定负幂。这里
\[
 \begin{gathered}
 R^{-1}\lesssim A^{-.199815},\quad L^{-1}\lesssim A^{-.027155},
 \quad W^2\lesssim A^{.276},\quad U^2\lesssim A^{.221},\\
 Z\lesssim A^{.20036},\qquad
 Z/(G R)\lesssim 1/R+R^5/(A F)\lesssim A^{-.0469}.
 \end{gathered}
\]
尤其第二步的 $1/(G R)$ 只能在保留 (161′) 后这样支付；若把 1/G 漏掉，$R^5/A$ 不一定有负幂。

## 5. 真实三层主项和支持

现在保留 $D_u(\theta,[v])P_s P_t$，三素数互异，$s,t\nmid D$ 的意思是各自均不整除 D；其余 s,t 支已由 §4 同一估计覆盖。若 $u\mid D$，先定 u，并在按 $s,t$ 用 (113′) 张量积时临时不排除 $s,t\mid D$，事后仍用 §4 扣回。在每个 $[p],[q']$ 上对 u 投影按单标签三角，平方得 $R^{-1}$。由 (162′) 的 $u\mid D$ 版本，总相对平方
\[
                 \lesssim Z/(R L)\lesssim A^{-.0266}.
\]
$u\nmid D$ 的同一做法给
\[
 \lesssim \frac{Z}{G L}\quad\hbox{及在 }v_2 p_2 q'_2\ne0\hbox{ 时 }
              \lesssim\frac{Z}{G L K^2}.                         \tag{165'}
\]
这里固定 u 后，$s,t$ 上的两次对偶使用共同的有理方向表，包含 $D_u$ 的变量只当作额外内积坐标；$u\nmid v$ 和 $u\nmid D$ 都不影响这一步。中心处 $G\asymp F,\ K\asymp1$ 时，(165′) 给相对平方指数 $+.125$，不是负幂。

为避免轴在第二式之外成为另一余项，可以利用轴方向固定。若 $p_2=0$，固定 s，$P_s=1_{s\mid\theta_1}-1/(s+1)$。其余 u,t 两坐标按 (113′) 作外层大筛，先限 $u,t$ 不等于 s。两方向有理表按 (163′) 的轴能量和 u 单标签三角，合 t 用 (113′)，合 u 用 (162′)，表能量 $\lesssim B_0/(G L^2)$。$s\mid\theta_1$ 时用 (136′) 的原整基和其平行四边形；把格变为 $\theta_1=s x_1,\theta_2=x_2$，行面积除 s，u,t 投影作可逆线性换元。如果变换后只有一个独立方向，(113′) 的单方向证明仍给其右式，但还须控制行数，见下段。$V_s$ 型改正先前已处理，不在本步重用。

确切地说，原 (136′) 第一个整数坐标 $\theta_1>0$，给定 $B\gtrsim1$、剪切 k，写 $X=T/(K B)$，则 $\theta_1\lesssim X,\ |\theta_2-k\theta_1|\lesssim X$。$s\mid\theta_1$ 如非空即 $X\gtrsim s$，行数 $\lesssim X^2/s$。在坐标 $(\theta_1/s,\theta_2-k\theta_1)$ 仍为本原，故每个 k 的外费
\[
 T^{-2}(X/\sqrt s)(X/\sqrt s+R^2).
\]
合 $O(B)$ 个 k 和 B 的倍段，至多
$K^{-1}s^{-1}(1+R^2\sqrt s/T)$。常数 $-1/(s+1)$ 所配的行费更小。最后合 s，除预算后平方 $\lesssim(1+R^5/T^2)/(G L^2)$，有固定余量。$q'_2=0$ 同理。若 $v_2=0$，固定 u，对于 $s,t$ 取仅不等于 u 的支集，先同上恢复 $s,t\mid D$ 的部分再扣回。固定 u 的有理方向双表能量 $\lesssim B_0/L$，因 $|b_u(D)|\lesssim1$，其余同上把 $\theta_1$ 限为 u 的倍数和减去常数，合 u 的相对平方 $\lesssim(1+R^5/T^2)/L\lesssim A^{-.0268}$。

于是 $K\ge A^{.064}$ 的部分可付：非轴用 (165′) 第二式，
$Z/(G L K^2)\lesssim A^{-.0020}$，轴用刚才的估计。保留的真实主投影只需
\[
 \boxed{\quad
   K<A^{.064},\quad v_2p_2q'_2\ne0,\quad D\ne0,\quad
   u,s,t\text{ 两两不同},\quad (D,ust)=1,\quad m\ne m'.
 \quad}                                                            \tag{166'}
\]
仍是 (155′) 的原权和外相位，(160′) 的 $b_u(D)$ 和三处投影；未证明 (166′) 的净节省。
