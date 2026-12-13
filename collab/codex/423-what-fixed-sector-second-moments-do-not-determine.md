# 固定扇形的全部二次矩不能单独决定所选区间

## 1. 结论及其限制

以下只证明不同估计之间的逻辑区别。保留实际的 $c,d$、两枚右素数和扇形选法，构造**人工的**命中表。表中**没有**要求 $s\mid b_{c,d}+cj$，也没有使用 $b_{c,d}d\equiv-Ar\bmod c$。所以这个例子不反驳 [415 式 (2)](415-upper-excess-in-short-progressions.md)、[419 式 (2)](419-the-sector-selected-by-the-two-right-primes.md) 或 [422 式 (2)](422-three-frequency-restrictions-in-the-selected-sector.md) 的算术断言。它说明只用固定扇形的二次矩、常数种分解、每个 $s$ 或 $j$ 的命中次数，无法完成这一步。

取 $A=2^n\to\infty$，$L=\log(2A)$。用 [419](419-the-sector-selected-by-the-two-right-primes.md) 的平衡中心，$\gamma=0,\ r=1$，下列尺度取精确实幂，
$$
 \begin{gathered}
 \log_A(S,D,R,F,H,T,C,D_*)=(.23,.31,.0625,.04,.165,.19,.6025,.3725),\\
 N=DS,\quad V=S/H,\quad M=T/H=V/F,\quad P=\lfloor V\rfloor ,
 \qquad\mathcal J=\{0,\ldots,P-1\}.
 \end{gathered}
$$
本篇 $M$ 表示计数尺度。样本为 $c\in[2C,10C],\ d\in[D_*/2,10D_*]$ 的奇数互素对。以 $s\in[S,2S)$ 的素数为列。将素数槽的整数按长 $\lceil T\rceil$ 切成不交区间 $I$，末段可短。以各段最右整数为预先固定的 $s_I$。若有
$$
 \begin{gathered}
   c=c_0v,\qquad d=d_0u,\qquad
   u,v\in[R,2R)\text{ 为不同的素数},\\
   3N\le c_0\le4N,\qquad
                 c_0/s_I-D/(4F)\le d_0\le c_0/s_I-D/(8F),
 \end{gathered}                                                       \tag{1}
$$
称该样本可选 $I$。这些是 419 式 (2) 中的实际外层位置。对 $s\in I$ 还有 $c_0-d_0s=c_0(1-s/s_I)+(c_0/s_I-d_0)s\asymp N/F>0$，符合 413 的正差方向。每个样本只有常数种分解及常数个可选区间。

要构造的表 $X_{s,j}(c,d)\in\{0,1\}$ 对每个样本每行每列至多一次命中，$s\mid c$ 不命中。记
$$
 Y_s=\mathbf1_{s\nmid c}\left(\frac{s}{P}\sum_{j\in\mathcal J}X_{s,j}-1\right),
 \qquad D_{I',J}=\sum_{s\in I',\ j\in J}X_{s,j}-\#J\sum_{s\in I'}\frac1s .
$$
$s$ 只计上述素数，$J\subset\mathcal J$。$Y_s$ 与 [421](421-short-prime-tables-in-a-fixed-sector.md) 的归一化尺度相同。下面证明能同时得到以下三条性质。

**固定扇形。** 对任意 $1\le G\le F$、任意固定斜率 $\lambda$、任意固定 $B\ge0$，扇形
$\mathcal C=\{|d-\lambda c/S|\le L^B D_*/G\}$ 内，对任意 $m\ll T$ 枚素数的表 $\mathcal P$ 及 $|b_s|\le1$，
$$
 \sum_{(c,d)\in\mathcal C}\max_{I'\ \text{整数区间}}
   \left|\sum_{s\in\mathcal P\cap I'} b_sY_s\right|^2
                 \lesssim CD_* m H/G .                              \tag{2}
$$
未取最大值时，把平方展开后仅取相异素数项的有符号合计，其绝对值还可多省 $A^{.05}$。

**网格。** 对 [415 第 4 节](415-upper-excess-in-short-progressions.md) 的网格，$B_6>2$ 固定，$J$ 限于 $\mathcal J$，取 $\delta_0=M L^{-B_7}$，$B_7>B_6$。有
$$
 \begin{aligned}
   &\sum_{I',J\ {\rm grid}}\sum_{c,d} (D_{I',J})_+^2
                             \lesssim CD_* V,\\
   &\sum_{I',J\ {\rm grid}}\sum_{c,d}
                \mathbf1_{D_{I',J}>\delta_0}D_{I',J}^4
            = CD_* M^4 A^{o(1)}
            = CD_* F M^2 A^{.01+o(1)} .                              \tag{3}
 \end{aligned}
$$
若按 415 容许更长的 $j$ 槽，余下位置填 0。对正部上界只须把 $J$ 与 $\mathcal J$ 取交。下界用覆盖 $\mathcal J$ 的最短网格区间，额外中心为 $O(M L^{-B_6})$。

**真实选法。** 仍有
$$
 \begin{aligned}
 &\sum_{c,d}\max_{\text{可选 } I}(D_{I,\mathcal J})_+
                     \gg CD_* M L^{-4},\\
 &\sum_{c,d}\sum_{\text{可选 }I}
             \max_{I'\subset I}\left|\sum_{s\in I'}Y_s\right|^2
                     \gg CD_* T^2 L^{-5} .                           \tag{4}
 \end{aligned}
$$
空最大值取零。故 (2) 即使附带所写的非对角节省以及 (3) 的二次矩，也不蕴含所选区间的固定幂节省。(3) 同时说明 [419 式 (4)](419-the-sector-selected-by-the-two-right-primes.md) 在这个较大的表类中，四阶的 $\kappa=.01$ 等号无法保证任意对数节省。

## 2. 选区间的样本有多少

只需要任意充分大 $Y$ 上 $[Y,2Y)$ 中有 $\asymp Y/\log Y$ 个素数。简要回顾初等证明。记 $\vartheta(y)=\sum_{p\le y}\log p$。由 $\binom{2n}n\le4^n$ 及二进求和有 $\vartheta(y)\le 2y\log 2+O(\log^2(2y))$。反过来 $\binom{2n}n\ge4^n/(2n+1)$，$2n/3<p\le n$ 在该数中不出现，$p\le\sqrt{2n}$ 每个至多贡献 $\log(2n)$。故
$\vartheta(2n)-\vartheta(n)\ge 2n\log2-\vartheta(2n/3)-O(\sqrt n\log(2n))\gg n$。整数端点变化至多动常数项。

称含 $\gg T/L$ 个素数的 $I$ 为好区间，下界常数取得足够小。因为总数 $\gg S/L$，每段至多 $O(T)$ 个素数，好区间至少 $\gg F/L$ 个。对每个好 $I$ 及每对 $u,v$，满足 (1) 的奇数互素行至少 $\gg ND/F$。确实设 $B_0=D/(8F)$。先有 $(N/2+O(1))(B_0/2+O(1))$ 个奇数对。每枚奇素数 $p$ 整除 $c_0,d_0$ 的对数至多
$(N/(2p)+1)(B_0/(2p)+1)$，只须合计 $p\ll D$。主项用 $\sum_{m\ge3}m^{-2}<1/2$，误差 $O((N+B_0)L+D)=o(NB_0)$。再删 $u\mid c_0$ 或 $v\mid d_0$ 只损 $o(NB_0)$。所得 $c,d$ 均在原样本内。

$u,v$ 的选择数 $\gg R^2/L^2$。反过来给定 $c,d$，$u\mid d,\ v\mid c$ 只有常数种。同一分解在 (1) 中只允许 $s_I$ 落在长 $O(T)$ 的区间，仍只有常数种。故至少有
$$
                  \gg CD_* L^{-3}                                   \tag{5}
$$
个不同样本能选好区间。在每个这种样本中指定一个可选的好区间，称为该样本的活动区间。其余样本没有活动区间。

固定 $c$。把 $d$ 槽切成长度介于 $W$ 和 $2W$ 的连续小段，其中 $W=D_* A^{-.10}$，允许实端点。每段内与 $2c$ 互素的整数个数 $n_0\gg W A^{-o(1)}$，由容斥的 $W\varphi(2c)/(2c)$ 下界减 $O(\tau(2c))$ 即得。对每个 $I$，在一段中的活动样本数至多
$$
             O\!\left((1+R/F)(1+W/R)\right)\ll W/F .                \tag{6}
$$
因为 $v\mid c$ 只有常数种，$d=u(c/(v s_I)+O(D/F))$ 将 $u$ 限在长 $O(R/F+RW/D_*)=O(R/F)$ 的区间，每个 $u$ 对应至多 $1+2W/R$ 个倍数。这里用了 $W\gg R\gg F$。令 $a_I$ 为该段中活动区间为 $I$ 的样本比例。由 (6) 有 $a_I\lesssim 1/F$。

## 3. 使每一小段内的二次交叉项均值为零

各 $(c,d)$ 独立，在每个样本的各个 $I$ 也独立。先确定哪些 $s$ 命中，最后再分配给 $j$。只对 $s\nmid c$ 作试验。对一个 $I$，记这些素数的个数为 $n_1$。固定 $c$ 后 $n_1$ 不随 $d$ 而变。作第一轮选择，记指标为 $B_s$，$Z_s=HB_s-1$。

* 在活动区间，各列独立，概率为 $2/H$。所以 $\mathbb E Z_s=1$，$\mathbb E Z_s Z_{t'}=1$ 对 $s\ne t'$ 成立。
* 对非活动区间，第一种选择为各列独立、概率 $1/H$。第二种选择为等概率抽取恰 $K$ 列，$K$ 在 $n_1/H$ 的上、下取整间随机化，使 $\mathbb E K=n_1/H$。两种都有 $\mathbb E Z_s=0$。

$n_1\ge2$ 时，第二种选择对不同列给
$$
 \mathbb E Z_s Z_{t'}=-b,\qquad
 b=\frac{n_1(H-1)-H^2\omega(1-\omega)}{n_1(n_1-1)},
                     \qquad \omega=\{n_1/H\}.                      \tag{7}
$$
由 $\sum Z_s=HK-n_1$ 的二次矩即得。$n_1\le H$ 时 $b=1$，$n_1\ge H$ 时 $b\ge H/(2n_1)$，使用 $H\ge4$。因此 $b\gg H/T$，而 $a_I\lesssim 1/F=o(H/T)$，幂余量为 $.015$。在非活动区间以概率
$$
                    \frac{a_I}{(1-a_I)b}
$$
用第二种，余下概率用第一种。$n_1\le1$ 时只用第一种。于是同一小段内对不同两列，$\mathbb E Z_s Z_{t'}$ 的和为零。两列若来自不同 $I$，因为同一行至多一个活动区间，乘积期望逐行为零。

最后把已选的每列独立地按概率 $HP/s\le1$ 保留，记总命中指标为 $X_s$。此时 $Y_s=(s/P)X_s-1$ 在给定第一轮后期望为 $Z_s$，两列之积的条件期望也是 $Z_s Z_{t'}$。规定 $s\mid c$ 时 $X_s=Y_s=0$。由此在每个小段内
$$
   \sum_d\mathbb E Y_sY_{t'}=0\quad(s\ne t'),\qquad
   \sum_d|\mathbb E Y_sY_{t'}|\ll W/F\quad(s\ne t'),\qquad
                    \mathbb E Y_s^2\ll H .                          \tag{8}
$$
第二式由两种符号各自的绝对和等于活动数或零得到。

## 4. 同时检验全部固定扇形

对每个固定 $c$，扇形只切开至多两个小段。由 (8)，当 $s\ne t'$ 时
$$
       \left|\sum_{(c,d)\in\mathcal C}\mathbb E Y_sY_{t'}\right|
                 \ll C W/F=A^{.835}.                                \tag{9}
$$
下面证明存在一份同时满足这些估计的表。对每对列（含相同列），$Y_sY_{t'}$ 在不同样本上独立，模长 $O(H^2)$，至多 $O(CD_*)$ 项。因而实和与期望的偏差超过 $A^{.84}$ 的概率至多
$$
            2\exp(-c_1 A^{1.68}/(CD_* H^4))
                       =2\exp(-c_1 A^{.045})
$$
其中 $c_1>0$ 为绝对常数。直接证明是将每项减去期望，取 $|\xi|H^2$ 充分小，则每项的指数矩由 Taylor 界至多 $\exp(O(\xi^2H^4))$。取 $\xi$ 为充分小常数乘 $A^{.84}/(CD_* H^4)$，正负各用一次 Markov 即得。

所有形如 $|d-\lambda c/S|\le b$ 的扇形在这些有限样本上只有 $A^{O(1)}$ 种取法。确实在 $(\lambda,b)$ 平面每个样本给两条直线，加入第 $j$ 条至多被前面直线切成 $j$ 段，连同边和顶点合计仍是二次量级。素数对也是多项式个。所以概率趋于 1 时，上述偏差界对所有列对与扇形同时成立。以下只取这样的试验结果。

扇形中至多 $O(CD_* L^B/G)$ 个样本。相同列由 (8) 的末项和偏差界可用 $\lesssim CD_* H/G$。不同列按 (9) 及偏差界逐对合计至多
$$
               \ll m^2 A^{.84} \ll (CD_* m H/G) A^{-.07}
$$
因为 $.19+.84=1.03$，而 $.975+.165-.04=1.10$。这对任意表和复权都成立。对任意子区间取最大值照 [421 第 5 节](421-short-prime-tables-in-a-fixed-sector.md) 用二分树，只损对数幂，得 (2)。

## 5. 分配 $j$ 与矩形的比较量

有概率趋于 1 的另一件事是，每个样本中每个区间 $I$ 的任一子区间 $I'$，命中数与
$$
     (1+\mathbf1_{I\ {\rm 活动}})
                \sum_{s\in I',\ s\nmid c} P/s
$$
之差为 $O(L\sqrt M)$。这里 $M=A^{.025}$。给出统一的初等检验。对独立试验的计数 $Z$，用 $\mathbb E e^{t Z}\le\exp(\mu(e^t-1))$，$\mu=\mathbb E Z$。对第 3 节的等数抽取，先固定 $K$。候选列被选中后的成功概率记为 $p_s$，窗外置零。指数矩是 $1+(e^t-1)p_s$ 的所有 $K$ 元乘积的均值，至多为算术平均的 $K$ 次方。因为对一对因子取平均，在总和固定时只增加二者的乘积，其余项不变，迭代到全部相等即可。于是同样可用前述指数矩界，$\mu$ 改成 $K\sum p_s/n_1$，与原比较量之差至多 1。空表直接略去。上述均值均为 $O(M)$。取 $t=\pm c_2 L/\sqrt M$，由 $e^t-1-t=O(t^2)$ 给出 $O(\exp(-c_3 L^2))$ 的例外概率，足够同时覆盖所有区间和样本。

把每行的命中数相加，所得上界
$$
       2P\sum_{S\le s<2S,\ s\ {\rm prime}}1/s+O(FL\sqrt M)=o(P)
$$
小于 $P$。这里 $F\sqrt M/V=1/\sqrt M$。若一份试验有任一行超过 $P$，可放弃整份试验。其余情形，对每行把命中的素数等概率单射到 $\mathcal J$，从而每个 $j$ 也至多一次命中。对所有长至多 $2\lceil T\rceil$ 的 $I'$ 和所有 $J$，计数与该 $I'$ 内命中数乘 $\#J/P$ 之差仍为 $O(L\sqrt M)$。这是同一个等数抽取估计，因为 $I'$ 至多切到常数个原段，命中数 $O(M)$。再用一次并集界即可与 (2) 同时成立。

对固定样本，$s\mid c$ 的删项至多使比较量差 $O(1/H)$。所以对所有这些 $I',J$，
$$
     D_{I',J}=
          \#J\sum_{s\in I'\cap I_{\rm 活动}}\frac1s
                               +O(L\sqrt M).                        \tag{10}
$$
没有活动区间时主项为零。活动区间是好的，故 $I'=I_{\rm 活动},\ J=\mathcal J$ 时下界为 $\gg M/L$。由 (5) 得 (4) 第一行。该上偏差至多
$\sum_{s\in I_{\rm 活动}}(P/s)Y_s$，因为 $s\mid c$ 的中心未从 $D$ 删除。$P/s$ 为正且递减、至多 $1/H$，分部求和得到该段上最大子区间和至少 $\gg T/L$。结合 (5) 即得 (4) 第二行。

## 6. 四阶门槛

固定样本时，网格中 $I'$ 接触活动区间的矩形只有 $L^{O(1)}$ 个，其余矩形至多 $F L^{O(1)}$ 个。由 (10)，二次矩每行至多 $\lesssim M^2+F M\lesssim V$，四次矩每行至多 $\lesssim M^4+F M^2\lesssim M^4$。反过来，有活动区间时，将该段及 $\mathcal J$ 向外扩成网格矩形，损失 $O(M L^{-B_6})$，仍有 $\gg M/L$ 的上偏差，严格大于 $\delta_0$。合计 (5) 给出四次矩的 $CD_* M^4 L^{-7}$ 下界。$M^2/F=A^{.01}$，故 (3) 成立。

本例的异常全来自 (1) 选出的行。均匀位置的二次矩可以有很大的非对角余量，活动区间内依然可集中出现规模 $M/L$ 的上偏差。要排除这种情形，必须再利用真实命中的算术信息，或得到如 [419 式 (4)](419-the-sector-selected-by-the-two-right-primes.md) 严格低于临界指数的矩界。

## 7. 局部复验

运行 `python -B -X utf8 collab/codex/check_423.py`。[程序](check_423.py) 用有理数枚举 11,098 个等数抽取子集，核对 70 组协方差、210 组混合、560 组独立保留以及 1,290 组无放回分配的指数矩。[SectorCountermodel.lean](SectorCountermodel.lean) 的 8 条局部定理在锁定 Lean 4.36.0 下通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。检查的是 (7)、混合概率、条件均值和幂次，未形式化整个存在性证明。
