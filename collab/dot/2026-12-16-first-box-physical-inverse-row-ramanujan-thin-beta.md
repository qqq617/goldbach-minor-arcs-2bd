# 真倒数行的二维 Ramanujan 换长：原物理零条与对偶薄列

沿 [真行非零 Ramanujan 分支](2026-12-16-first-box-physical-inverse-row-ramanujan-nonzero.md)。
固定原完整 \(j=X/(p'g)\) 的真实有号行目标，
使用同一个共同光滑左包含帽和完整单位行中心。
以下处理内部 Ramanujan 除数 \(d\) 的**共同光滑壳**
\[
        |K|\sim L,\quad g\sim G,\quad d\sim D,\quad n=b/d,\quad K=\eta gdn.
\]
其中 \(L\gtrsim A^{.298},\ G\lesssim A^{.291}\)，
且 \(D\lesssim L/G\)。
先给每个壳上**实物理 \(x=0\)** 项作单独支付，
再完整 Poisson 两轴。由此可去换长后任意不超过
\(A^{.027}\) 个的薄对偶 \(\beta\) 列。
只在高壳 \(D\ge A^{.4575}\) 记录确切整数
\(\ell\alpha=A\eta gn\) 的全 \(\beta\) 支出。
其余稠密 \(\beta\)、非零锁差的有号项未闭合；
不补低壳与该高壳之间的缺口，不涉及 D8。

## 1. 在每个真共同壳支付物理 \(x=0\)

全 \(d\) 下在固定 \(b>1\)、完整单位 \(j\) 上，
之前已用 \(\sum_{d\mid b}\mu(b/d)=0\)
精确扣掉 \(x=0\)。截为一壳时不能再用这个零。
这里可在**同一个正负权展开**中对该壳加回物理
\(x=0\)、再扣它的有号值；下一段给其足够小的上界。

共用真实右帽和 \(B=Q\sum_i\epsilon_i a_i/p_i\)，
同一 \(S/L\) 外系数，固定 \(\eta=\operatorname{sgn}K\)。
令
\[
  s_g=g/G,\quad s_n=n/(L/(GD)),\quad s_d=d/D,\quad
  U=Q/S^4,\quad z=(S^3/L)\sum_i\epsilon_i a_i/p_i .
\]
于是 \(K/L=\eta s_gs_ns_d\)，\(B/(SL)=Uz\)。
在 \(s_g,s_n,s_d\) 的固定正紧支、\(U\asymp1\) 内，
\(w(|Uz|/(s_gs_ns_d))1_{\eta Uz>0}\) 与原
\(|B|/K^2\) 除掉 \(S/L\) 后为统一有界光滑帽：
\(w\) 的支离零，故符号截口不需锐处理。
照前注分离 \(\log U,z\) 的实模式；这回对
\(s_g,s_n,s_d\) 都做 Mellin。
n 壳的单位条件仍是 \((n,Q)=1\)，d 壳是
\((d,Q)=1\)，而 \(g\ll S\) 使 \((g,Q)=1\) 自动。
完整非主左特征系数 \(\ll\sqrt{P/N}\) 后，
三个 Dirichlet 因子准确为
\[
     \frac{L(s_1,\chi)L(s_3,\chi)}{L(s_2,\chi)}
         \prod_{v\mid Q}
       \frac{1-\chi(v)v^{-s_3}}{1-\chi(v)v^{-s_2}} .
\]
按前注同一 GRH 移三线给
\(\sqrt{G}\sqrt{L/(GD)}\sqrt D=\sqrt L\)。
Euler 因子逐右素数展开有限分子和几何分母：
总标签 \(k\ge1\) 附 \(v^{-k(1/2+\varepsilon)}\)
大小（计同样的两种标签来源），与前注 Euler
Bessel 核算完全相同。不能把欧拉因子直接当作
任意依赖 \((v,u,\chi)\) 的黑箱系数。

在 \(x=0\) 的每个右角色，令 \(T\) 为 z 的实 Fourier
变量，单个帽尺度 \(H_i\in\{H,H_0\}\)。
Poisson 其 \(a_i\)：
\[
      \sum_a \phi_{v,i}(a/H_i)
                  e(\epsilon_i a T S^3/(Lv))
        =H_i\sum_{m\in\mathbb Z}
          \widehat\phi_{v,i}\!\left(H_i(m-\epsilon_i TS^3/(Lv))\right).
\]
实际混合帽先完整化（零处抵消），再线性拆两尺度。
\(m\ne0\) 部分以非零整数 \(mv\) 作除数钉，窗宽
\(S/H_i\)，得每色一范数 \(\lesssim S\)、平方和
\(\lesssim SH\)；\(m=0\) 部分在同样两范数分别
有 \(SH_i,S H_i^2\) 预算乘
\((1+|T|H_i S^2/L)^{-B}\)（平方可取平方包络）。
仍选四种独立颜色，跨 \(u,\chi\) 的 pair×pair
Bessel 对于每个零台色只多它的 \(H_i\) 包络：
无标记两色的对角由 \(NH^2/S^2\ll1\)、
\(NH/S^2\ll1\) 或 \(N/S^2\ll1\) 覆盖；
有标记照前注用几何小标签和单色平方。
零个零台时，\(T\) 积分共付 \(S^4\)；
若 \(k\ge1\) 个零台，则选一个零台用其 \(T\) 窗宽
\(L/(H_i S^2)\)，抵掉自己的 \(H_i\)，其它至多
\(H^{k-1}\)。总付 \(\lesssim S^4(1+H^3 L/S^2)\)。
实模式和 Mellin 衰减可统一积分，无混合帽的
\(H/H_0\) 亏损。零台之外极远 Fourier 尾先用
光滑衰减截在多项式范围。

将外 \(S/L\)、左及角色的 \(N\sqrt{P/N}\)、
三 Mellin 的 \(\sqrt L\) 合入，除 \(N^2S^5\)，
该**同壳物理标量**成本至多
\[
    \boxed{\frac{\sqrt P}{N^{3/2}\sqrt L}
                              (1+H^3L/S^2).}                    \tag{1}
\]
第一项在 \(L\gtrsim A^{.298}\) 至多
\(A^{-.45262}\)，第二项用 \(L\lesssim HS^2\)
有最大指数 \(2z+2\sigma+4q-\tfrac72\le-.06953\)。
因此高壳用完整 \(x\) 并**减回这一同壳物理标量**，
不是宣称它逐壳原先为零。

## 2. 真两轴变换及 Gauss 因子

固定实际 \(g,n\)（\(\mu(n)\) 保留），
用 \(\rho\in C_c^\infty(\mathbb R)\) 取
\(\sum_{j\in\mathbb Z}\rho(y+j)=1\)；
例如以一非负紧帽的处处正整数周期和作分母。
将完整 \(x\bmod d\) 写成所有整数 \(x\) 上
乘 \(\rho(x/d)\) 的和，
**仅在加回 (1) 所控标量后**这样做。
\(K=\eta gnd\) 始终随 d，壳的实参数 \(s_d=d/D\)
与 \(gnD/L\asymp1\) 一起保留。
逐角色互反为
\[
  e_d\!\left(x \sum_i\epsilon_i a_i\bar p_i\right)
  =\prod_i e_{p_i}(-\epsilon_i a_i x\bar d)\;
       e\!\left((x/d)\sum_i\epsilon_i a_i/p_i\right).
\]
最后实因子等于 \(e((x/d)zL/S^3)\)；
因 \(L/S^3\lesssim H/S\)，在 \(x/D,d/D,z,\log U\)
上均有共同统一各阶界。实层分离后留下一组
与右标签分离的光滑紧支 \(W(d/D,x/D)\)，
伴随 \(\xi,T\) 快速衰减；右素数局部仍是
\(f_v(y)=\sum_a\phi_v(a/H)e_v(-\epsilon_v a y)\)
并含原实模式权，因实际 \(a=0\) 为零且 \(|a|<v\)，
\(f_v\) 完整均值为零。 \((n,Q)=1\) 作为每色
排除 \(v\mid n\) 的固定表；\((d,Q)=1\) 由
后面的各局部零自然实现。
同一个 \(F_u(\eta gn d/Q)\) 保持其单位零和同权左中心。

明确使用带正号的周期有限 Fourier 和，变换
\(\widehat W\) 取实负号。设
\[
       Z_Q(d,x)=\prod_{v\mid Q}1_{v\nmid d}\,f_v(x\bar d).
\]
完整在 \((d,x)\bmod Q\) 有
\[
 \sum_{d,x\bmod Q}Z_Q(d,x)e_Q(a d+b x)=Q Z_Q(b,-a).
\]
逐 v，令 \(x=d y\)；\(b\ne0\) 时
只有 \(y=-a/b\) 的 \(v\) 主项，\(-1\) 次项由均值
消掉；\(b=0\) 完整为零。
以 \(uQ,Q\) 各自周期 Poisson，出 \(\alpha,\beta\)
时有限右变换得到 \(Q Z_Q(\beta,-\alpha\bar u)\)；
左 \(\chi(d)\) 变换
\(\tau_u(\chi)\bar\chi(\alpha)\chi(Q)\)。
在重新合非主特征以前，公因子是
\[
       \frac{D^2}{uQ}\,
       \widehat W(D\alpha/(uQ),D\beta/Q).
\]
左系数
\(\tau_u(\bar\chi)\chi(-A)\sum_\ell\nu(\ell/P)
 \bar\chi(\ell)/(u-1)\)，还乘原
\(\chi(\eta gn)\bar\chi(Q)\)。
于是 \(\chi(Q)\bar\chi(Q)=1\)，
\(\tau_u(\chi)\tau_u(\bar\chi)=u\chi(-1)\)，
合所有**非主**特征后的准确因子成为
\[
 \boxed{\ \frac{D^2}{Q}\,
     \widehat W(D\alpha/(uQ),D\beta/Q)\,
       Z_Q(\beta,-\alpha\bar u)\,
       \sum_\ell\nu(\ell/P)\,1_{u\nmid\alpha gn}
         \left(1_{\ell\alpha\equiv A\eta gn\ (u)}
                                         -\frac1{u-1}\right).\ }  \tag{2}
\]
另乘未计外 \(S/L\)、模式权和 \(\mu(n)\)。
**两个**真锁和负均值都有 \(D^2/Q\)，
不存在一个支少乘 u 的压缩。非单位 \(\alpha\)
不进入整数斜率：每个留下点 \(u\nmid\alpha\)，
而 \(\beta=0\) 使右表为零，所以
\(-\alpha/(u\beta)\) 不能是整数。

在 \(\widehat W\) 中 \(Q/S^4\) 又出现；
可再在紧 \(\log(Q/S^4)\) 作一层一致分离。
从 \(D^2/S^4\) 提尺度，剩余包络在
\[
          D\alpha/(uS^4),\qquad D\beta/S^4
\]
和新增实模式全快速衰减，且四个素数只多各自
模长为 1 的层级因子。这里始终先分离真正
右层级，再作后述选支；若薄 \(\beta\) 窗依赖
\(u,\ell,g,n,\alpha\)，只对已分离的对偶标签加掩码，
它不进 \(\log Q\) 或实帽。掩码不能依赖未分离
的四右素数组。所有 Fourier 尾可先截足够大的
固定幂，最后仅付原允许任意小幂。

## 3. 真对偶薄 \(\beta\) 与整数锁差零

在经过 (2) 的一壳内，对每
\((\alpha,u,\ell,g,n)\) 允许 \(\beta\) 选窗总质量
至多 \(J_*\)（有界复掩码，或统一 \(\ell^1\) 预算）。
\(\beta\ne0\) 是必然；由上面的真非整数斜率，四个实际
右颜色各有原除数点态
\(\sum_v|Z_v|\lesssim S\)，合 \(\lesssim S^4\)。
原 \(v\mid n\) 排除、右素数禁位及
色模式权都不扩大此预算。

固定 \(\alpha,\ell,g,n\)。若
\(\ell\alpha-A\eta gn\ne0\)，真 u 是该整数
的素因子，只有除数级；而负均值合所有真 u 只付
\(\sum_{u\sim N}(u-1)^{-1}\ll1\)。
精确相等时，对于每个 \(g,n\)，
\(\ell\mid A\eta gn\ne0\) 只给除数级 \(\ell\)，
**每个** \(\ell\) 决定唯一 \(\alpha\)；
随后的真 u 总和 \(\ll N\)。
此处对锁及负均值都用原共同权，
无固定 \(\alpha\) 的假均匀性。
非零差支的有效 \(\alpha\) 总长
\(N S^4/D\gg1\)；实际上 \(\beta\) 的自然长
\(S^4/D\gg1\)，若独列狭窗当然用 \(1+\)窗长，
引入的 Schwartz 倍区间按原包络支付。
\((g,n)\) 标签数 \(\ll L/D\)（活跃壳中各尺度
有固定正下界）。
合 \(\ell\) 权 \(\ll P\)，用 (2) 并除阈值：
\[
       \boxed{\frac{S}{L}\frac{D^2}{S^4}
             \frac L D\frac{N S^4}{D}\,
             P J_* S^4\,(N^2S^5)^{-1}
                           = J_*P/N.}                          \tag{3}
\]
精确相等预算 \(N\) 小于这里的 \(P N S^4/D\)，
故 (3) 确实包括这部分。
\(J_*=A^{.027}\) 相对指数 \(\le-.00034\)。

只在已选**高壳 \(D\ge A^{.4575}\)** 另外记录
精确相等层的全 \(\beta\) 支付：
\((\ell,\alpha,u)\) 预算 \(\lesssim N\)，
完整 \(\beta\) 连尾 \(\lesssim1+S^4/D\lesssim S^4/D\)，
代 (2) 和共同外因得至多 \(NS^5\)，
相对 \(N^{-1}\)。这是 **整数相等层**，
不是整个模同余层；两中心枝均计。
这不声称在低 d 已付窗以外、上述高壳以前
还有新的整个壳界。原稠密 \(\beta\) 的非零
整数锁差仍要求有号估计。

[配套程序](check_first_box_inverse_row_ramanujan_thin_beta.py)核有限双 Fourier 的 CRT 系数与 Gauss
乘积，含 \(\alpha=0,\beta=0\) 及真正单位负枝，
外加全部参数角落；解析 Fourier 和 GRH 仍为书面。

