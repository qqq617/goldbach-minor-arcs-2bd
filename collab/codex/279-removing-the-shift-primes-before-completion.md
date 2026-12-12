# 补全前消去平移的素因子

## 1. 右侧替换的扩大范围

下文用 [274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md) 和 [moments/001](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 的谱四阶矩。保持 [270](270-the-common-modulus-and-the-right-prime.md) 的全部记号、取整和三个闭窗，唯有截断改为
\[
        F_+=\lfloor A^{.135}\rfloor,\qquad
        C_{F_+}(b)=M_{F_+}(b)
         \mathbf1_{\substack{b\ {\rm composite,\ squarefree}\\
                         P^-(b)>z,\ P^+(b)<b/F_+}} .
\]
对任意 \(|g(v)|\le L^C\tau(v)^C\)，每个充分大的偶数 \(A\) 和固定 \(J>0\)，
\[
        \boxed{\mathcal S(g,\mathcal P)+\mathcal S(g,C_{F_+})
                       \ll_{C,J} A L^{-J}.}                           \tag{1}
\]
这里 \(\mathcal P\) 是真素数指标，\(a,b,e\) 的指数窗为 \([.199,.201],[.479,.481],[.059,.061]\)，右权中对全部 \(e\mid c\) 用 \(\mu(e)\)。仍允许限制 \(a,b\) 到子区间。

270 的原截断 .115 允许 \(\log_A l\le .176+o(1)\)。为达到 (1)，要把该上界改成 .196，同时保留 \(l\) 比左素数短的余量。若对 270 式 (6) 直接把两个互素条件展开为 \(w_i\mid A\)，所得谱层含 \(w_1w_2\)，不能使用要求层与平移互素的四阶矩。这里在真实计数上先逐次约去同一素数，再对剩下的格点做 Poisson。

## 2. 需扩大的方差

只须在 270 式 (4) 证明下列范围的同一结论。\(a\sim N\) 为不整除 \(A\) 的子区间素数，\(\alpha_a\) 为其指标，\(l\sim P,\ k\sim K,\ m\sim M,\ MN\asymp_{\log} A\)，
\[
 \begin{split}
    .199\le\nu=\log_A N\le.201,\quad
    .059\le\pi=\log_A P\le.196,\qquad
    .344\le\log_A K\le.481,\quad .538\le\log_A(PK)\le.542,\\
 V=\sum_{l\sim P,\ (l,A)=1}\sum_m\psi(m/M)
 \left|\sum_{a,k:\,(k,A)=1}\alpha_a w(k/K)
     \left(\mathbf1_{am\equiv A\bmod lk}-
         \frac{\mathbf1_{(am,lk)=1}}{\varphi(lk)}\right)\right|^2
                      \ll_B \frac{MN^2}{P}L^{-B} .                    \tag{2}
 \end{split}
\]
这里 \(B\) 任意固定，忽略端点一致的 \(o(1)\)，光滑权如 270。

沿 270 式 (4)–(6) 取 \(\delta=(k_1,k_2),\ j=l\delta,\ k_i=\delta u_i\)。先选充分小的固定 \(\xi>0\)，特别取 \(\xi<.001\)。因为 \(P A^\xi/N\ll A^{-.002+o(1)}\)、\(PK/M\ll A^{-.257+o(1)}\)，完整周期、混合项、双中心、大 \(\delta>A^\xi\) 及 \(a_1=a_2\) 的论证仍成立。余下
\[
   a_1-a_2=j f\ne0,\quad (j,A)=1,\quad
   (a_2u_1,a_1u_2)=1,\qquad (u_1u_2,A)=1 .                           \tag{3}
\]
真实计数减均值用格点
\[
  a_i m\equiv A\bmod j u_i\quad(i=1,2),\qquad
           \text{均值为 }\frac{M}{j u_1u_2}\int\psi .                 \tag{4}
\]
\(a_i>j\) 且 \(a_1\ne a_2\)，故 (3) 的合并单位条件包含每个自身模数的单位条件。

## 3. 约去素因子时交替排除另一列

设当前平移为 \(A'\mid A\)，尺度为 \(M',K_1,K_2\)，权取 \(\psi(m/M'),w(u_i/K_i)\)，仍保持 \((a_2u_1,a_1u_2)=1\)。对 \(p\mid A'\)，有 \(p\nmid j a_1a_2\)。在要求 \(p\mid u_1\) 的部分，用
\[
  u_1=p u'_1,\qquad m=p m',\qquad
 (A',M',K_1,K_2)\longmapsto (A'/p,M'/p,K_1/p,K_2).                   \tag{5}
\]
第一条同余强迫 \(p\mid m\)，第二条可约去 \(p\)，因 \(p\nmid ju_2\)。变换后保持合并单位条件，并**额外要求** \(p\nmid u_2\)。反向也成立。均值同步变换，因为 \(M'/(j p u'_1 u_2)=(M'/p)/(j u'_1 u_2)\)。对称地可从第二列约去 \(p\)。

因此，对每个 \(p\mid A\) 都有以下展开。

1. 先从无 \(p\) 限制的两列减去 \(p\mid u_1\) 与 \(p\mid u_2\) 两项。二者不交，因为 \((u_1,u_2)=1\)。
2. 对被减项施行 (5) 或其对称式。若新的 \(A'\) 还被 \(p\) 整除，把另一列上的 \(p\nmid u_i\) 写成 \(1-\mathbf1_{p\mid u_i}\)。后一项再约去 \(p\)，条件换到对面。第一项就此结束对 \(p\) 的处理。
3. 若 \(p\nmid A'\)，保留最后的单列排除条件，稍后才容斥。这时即使 \(p\) 进入谱层也与新平移互素。

不同素数的这些运算不改变彼此的整除条件。每个 \(p\) 产生至多 \(1+2v_p(A)\) 个末项，总数至多 \(\tau(A)^2\)。每个末项有
\[
 Z=Z_1 Z_2\mid A,\quad A'=A/Z,\quad M'=M/Z,\quad
                 K_i=K/(\delta Z_i).
\]
\(Z_i\) 记录从第 \(i\) 列实际约去的乘积。末项只要求 \(p\nmid u_i\) 于某些 \(p\mid Z,\ p\nmid A'\)。允许 \((Z_1,Z_2)>1\)。

若 \(Z>A^\xi\)，合计真项和均值分别至多
\[
         A^{o(1)}\frac{M}{Z}\left(\frac{N^2}{P}+N\right)              \tag{6}
\]
对每组变换标签成立，已包含所有 \(\delta\)。确实 \(a_i\nmid A'\)，故 \(a_i m-A'\ne0\)。先取 \(m,a_1\)，按除数取 \(l,\delta,u_1\)，取 \(a_2\equiv a_1\bmod j\)，最后按除数取 \(u_2\)。这里 \(\delta\) 从同一组原缩放 \(Z_1,Z_2\) 中一起计数。均值按 \(\sum_{u_i\asymp K_i}1/u_i\ll1\)、\(O(N^2/(P\delta)+N)\) 个素数对及 \(M'/(l\delta)\) 求和。所有标签合计有固定幂节省。

## 4. 两次补全

以下 \(Z\le A^\xi\)。对末项中的单列排除条件作容斥，置 \(u_1=w_1 d,\ u_2=w_2 c\)，有 \(w_1w_2\mid Z,\ (w_1w_2,A')=1\)。记
\[
 r=a_2w_1,\quad s=a_1w_2,\quad D=K/(\delta Z_1 w_1),\quad
 C'=K/(\delta Z_2 w_2).
\]
只保留 \((rd,sc)=1\)，特别是 \((r,s)=(A',rs)=1\)。对缩放后的 (4) 用 270 式 (6)，相位为
\[
 {\rm e}\!\left(\frac{A'h}{a_1j u_1u_2}\right)
       {\rm e}\!\left(\frac{A' f h\,\overline{rd}}{s c}\right).
\]
置 \(H_0=PK^2/M,\ H=A^\xi H_0/\delta,\ Y_0=8NH/(P\delta)\)。因为
\(j u_1u_2\asymp PK^2/(\delta Z)\)，可截至 \(0<|h|\le H\)，且 \(|fh|\ll Y_0\)。有 \(H_0\ge A^{.079-o(1)}\)（由 \(PK\ge A^{.538-o(1)},K\ge A^{.344-o(1)},M\le A^{.801+o(1)}\)），\(Y_0\ll A^\xi N^2 K^2/A\) 乘对数幂。下文用 \(\lesssim\) 省去 \(A^{O(\xi)+\varepsilon}\)，其中常数绝对，\(\varepsilon\) 可任意小。

提出 \(M/(PK^2)\)，在 \(c/C',d/D\) 上做 270 式 (7) 之前的 Fourier 分离。总价 \(\lesssim1\)，因为归一化前因子为 \(O(\delta)\)，实相位与 Fourier 自变量最多 \(A^\xi L^{O(1)}\)。可取两频率均 \(\le A^{4\xi}\)，光滑帽支撑固定，任意固定有限阶导数均 \(\lesssim1\)。余项用足够高阶分部积分。分离后取 \(y=|fh|\asymp Y\ll Y_0\)，固定符号，合并系数为 \(b_{y,r,s}\)。给定 \(r,s,y\) 后只须按除数取 \(f,h\)，再用 \(a_1-a_2=l\delta f\) 确定 \(l\)。反过来给定 \(a_1,l,y\) 及此分解，\(a_2\) 无选择。故
\[
       \sum_{r,s}\sum_{y\asymp Y}|b_{y,r,s}|^2
           \lesssim NP Y\lesssim N^2 H_0 (Y/Y_0).                   \tag{7}
\]

对 \(d\) 补全，此时待求的是
\[
 \sum_{r,s,y} b_{y,r,s}
 \sum_{(c,r)=1} W(c/C')\frac{D}{s c}
      \sum_{j'\in\mathbb Z}\widehat W_1(j'D/(sc))\,
                             S(A'y\bar r,j';sc).                     \tag{8}
\]
合并了固定符号，负号时取共轭并相应改变 \(j'\) 的符号。\(W,W_1\) 为上一步光滑帽乘单列相位。零频用 \((A'y,sc)\le s(A'y,c)\) 及 \(\sum_{c\asymp C'}(A'y,c)/c\le A^{o(1)}\)，相对 (2) 右边去掉对数的目标至多 \(\lesssim H_0/K=PK/M\)。非零频按 \(|j'|\asymp J_0\) 分块，置 \(J_* = N w_2 C'/D\)，由快速衰减保留 \(J_0\ll A^{6\xi}J_*\)。

## 5. 谱大筛与结论

用 [274 式 (3)](274-the-third-and-fifth-orders-after-the-fourth-moment.md)，层 \(q_*=rs\)，固定指标 \(A'\) 仍为 \(A^{1+O(\xi)}\)。有
\[
 \begin{gathered}
     q_*\asymp N^2 w_1w_2,\qquad J_*\asymp N Z_1w_1/Z_2,\qquad
     J_0^2/q_*\lesssim1,\qquad Y_0/q_*\ll1,\\
    X=\frac{4\pi\sqrt{A'YJ_0}}{s\sqrt r\,C'},\qquad
    X^2\asymp_{\log} A^\xi (Y/Y_0)(J_0/J_*) .
 \end{gathered}
\]
最后一式来自 \(rs C'D\asymp N^2K^2/(\delta^2 Z)\)。同 274 式 (6) 下方的分离，用 \(j'/J_0,y/Y,X/x\) 这三个归一化变量将 (8) 的权放入谱界。所需导数阶数固定，故多项式损失仍为 \(A^{O(\xi)}\)。具体地对 \(W_1\) 上的 Fourier 频率 \(\le A^{4\xi}\)，当 \(|j'|/J_*>A^{6\xi}\) 直接用固定光滑帽的 Fourier 尾，截断内再取有限阶导数。谱界外乘 \(D\sqrt r\lesssim K\sqrt N\)。用 (7)、\(2\vartheta<1\) 吸收 \(X^{-2\vartheta}\) 在小 \(Y,J_0\) 处的损失，对 \(O(N^2)\) 个 \(r,s\) 位置作 Cauchy，得到
\[
  |{\rm (8)}_{\ne0}|^2\lesssim
       A^\vartheta(1+\sqrt A/N^2)^{1/2}
        (K^2N)\,N\,N^2\,(N^2H_0),\qquad \vartheta=7/64.
\]
乘回 \(M/(PK^2)\)，并支付 \(\delta\le A^\xi\)、所有变换标签和分离损失，非零项的平方比值满足
\[
 \frac{|V_*|^2}{(MN^2/P)^2}
       \lesssim A^\vartheta(1+\sqrt A/N^2)^{1/2}\frac{N^2 H_0}{K^2}
       \lesssim A^{-1+\vartheta}(1+\sqrt A/N^2)^{1/2}N^3P .           \tag{9}
\]
最坏指数（未计可任意小的幂损失）为
\[
   -1+7/64+1/4+2(.201)+.196=-.042625 .
\]
取 \(\xi,\varepsilon\) 足够小。这里 (6) 和大 \(\delta\) 的 \(A^{-\xi+o(1)}\) 节省发生在分离之前，不乘后面的 \(A^{O(\xi)}\)。合计即得 (2)。

应用时照 270 式 (9)–(10) 展开 \(d_0\mid b,\ d_0\le F_+\) 及引入小素数容斥的 \(\sigma\le A^{o(1)}\)。\(s_0=[d_0,\sigma]\le A^{.135+o(1)},\ l=e s_0,\ b=s_0 k\)。于是 \(\pi\le .196+o(1)\)，\(K\ge A^{.479-.135-o(1)}\)，正是 (2) 的新范围。分格与光滑端带的计数不变。按 (2) 把真同余换成单位中心，恢复 \(e\) 窗后由 270 式 (10) 处理中心。合数 \(b\) 上，\(P^+(b)\ge b/F_+\) 时有 \(1<b/P^+(b)\le F_+<P^+(b)\)，故 \(M_{F_+}(b)=0\)。非平方自由的粗糙 \(b\) 仍可按大素数平方整除 \(A-av\) 删去。这证明 (1)，且新余项必有 \(P^+(b)<A^{.346}\)。

## 6. 复核

[复算程序](check_279.py) 用 `python -B collab/codex/check_279.py` 执行，对 49 组小整数的精确计数和有理均值分别比较。展开共 2,041 个标签，含 874 个 \((Z_1,Z_2)>1\) 且计数非零的标签。另有 8 个尺度角点。 [Lean 局部引理](ShiftPrimeRemoval.lean) 在锁定的 Lean 4.36.0 下编译通过，9 条引理包括 (5) 的双向同余、均值重标度和 (9) 的指数计算。公理输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。解析部分及所用谱界为书面论证。
