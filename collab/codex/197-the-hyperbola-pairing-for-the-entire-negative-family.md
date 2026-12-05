# 负号族的全部右商都能把左除数配到平方根

固定原偶数 \(A\)，保留 Dirichlet GRH 以及 [188 的方程、端点与互素条件](188-divisor-tests-on-either-rough-complement.md)。用 \({\cal B}_+,{\cal B}_-\) 分别对 \(e\in{\cal D}_+,{\cal D}_-\) 取正的外部符号，故 \({\cal B}={\cal B}_+-{\cal B}_-\)。仍取 \(L=\log(2A),\ell=\log L\)，以及 189–190 的 \(k,y,D_v,D_t\)。写 \(P(s)={\bf1}_{s\ {\rm prime}}\)，\(T_v=C_y M_{D_v},\ T_t=C_y M_{D_t}\)。在中央区间定义
\[
   X(v)=C_y(v){\bf1}_{v\ {\rm squarefree},\ \Omega(v)\ {\rm odd},\
                         P^+(v)<\sqrt v}\,M_{\sqrt v}(v).
\]
对每个 \(J,K>0\) 预留 189 的筛精度，得到
\[
 \begin{split}
  {\cal B}_\pm(P,P)&={\cal B}_\pm(T_v,T_t)+O_{J,K}(A\ell^{-J}),\\
  {\cal B}_-(T_v,T_t)&={\cal B}_-(X,T_t)+O_{J,K}(A\ell^{-J}).     \tag{1}
 \end{split}
\]
特别是第二行涵盖 \(t\) 的全部非零行。令 \(T_1(t)=T_t(t){\bf1}_{\exists w\mid t,\ w\ {\rm prime},\ A^{.005}<w\le A^{.025}}\)，\(T_0=T_t-T_1\)。则原次弧系数还等于
\[
  {\cal B}_+(T_v,T_0)+{\cal B}_+(X,T_1)-{\cal B}_-(X,T_t)
                    +O_{J,K}(A\ell^{-J}).                          \tag{2}
\]
在这三个整数和中，仍可出现双素因子左商的只有第一项。原来被重新表达的行本身可以有主尺度的质量。

## 单独一个符号的单位中心

为了对一个符号应用色散估计，需要计算其单位中心。先证对任意固定 \(0<\theta_0<\theta_1<1\)，有常数 \(c>0\)，使得在 \(A^{\theta_0}\le D\le A^{\theta_1}\)、整数 \(1\le H_0\le A^3\) 上一致有
\[
 \left|\sum_{\substack{d\le D,\ P^-(d)>y\\(d,H_0)=1}}
                \frac{\mu(d)}{\varphi(d)}\right|
       \ll \exp(-c k\log k)+L^{O(1)}/y.                             \tag{3}
\]
先用 \(1/d\) 并放开互素。在 Dirichlet 卷积下有
\(\mu(d){\bf1}_{P^-(d)>y}=(\mu*{\bf1}_{P^+\le y})(d)\)，对 1 采用通常的空积约定。在 RH 下 \(\sum_{n\le z}\mu(n)/n\ll z^{-1/4}\)（由 Mertens 和 \(O_\epsilon(z^{1/2+\epsilon})\) 部分求和以及 \(1/\zeta(1)=0\) 的极限得出）。故所求和至多
\[
        D^{-1/4}\sum_{\substack{b\le D\\P^+(b)\le y}} b^{-3/4}.
\]
\(b\le\sqrt D\) 的部分为 \(O(D^{-1/8})\)。对其余二进段 \(x/2<b\le x,\ \sqrt D\le x\le D\)，置 \(\alpha=(\log k)/(2\log y)\)，令 \(g(n)=\prod_{p\le y}p^{\alpha v_p(n)}\)。\(g*\mu\) 非负，按除数的倍数计数得
\[
 \sum_{n\le x}g(n)\le x\prod_{p\le y}\frac{1-1/p}{1-p^{-1+\alpha}}
     \le x\exp(O(\sqrt k\log k)).
\]
后一式用 \(\alpha<1/4,\ p^\alpha-1\le\sqrt k\,\alpha\log p\) 和 \(\sum_{p\le y}(\log p)/p\ll\log y\)。在所数的光滑整数上 \(g(b)=b^\alpha\ge(x/2)^\alpha\)。由于 \(\log x/\log y\gg_{\theta_0} k\)，该段至多 \(x\exp(-c k\log k)\) 个。以权 \((x/D)^{1/4}\) 作几何求和即得 (3) 的首项。对于粗糙 \(d\) 有 \(d/\varphi(d)=1+O(k/y)\)。删去与 \(H_0\) 有公因子的项，用 \(\sum_{d\le D,\ p\mid d}1/d\ll L/p\) 对 \(p\mid H_0,\ p>y\) 求和即可。

将 189 的偶数阶分带上筛写为 \(U_y(v)=\sum_{j\mid v}\lambda_j\)。对偶数 \(2\le B\le A^3\) 有
\[
   0\le \sum_{(j,B)=1}\frac{\lambda_j}{\varphi(j)}
                 \ll \frac{\ell^{C}}{\log y}.                      \tag{4}
\]
每带是独立筛概率 \(1/(p-1)\) 的偶数阶 Bonferroni 多项式，只取 \(p\nmid B\)。素数 2 被排除。每带概率和有绝对上界，该带真实密度有绝对正下界。和真实乘积相比，每带的相对误差为 \(O(C_1^{k+1}/(k+1)!)\)。按 189 选择 \(k\) 后，所有带的误差因子乘积有界。真实乘积至多
\((\log y)^{-1}O(\prod_{p\mid B,\,p>2}(1+1/(p-2)))\ll\ell^C/\log y\)。
同样，以 \(1/p\) 为概率且包括 2，得 \(\sum_j\lambda_j/j\ll 1/\log y\)。展开 \(U_y\) 数其倍数可知 \(\sum_{t\le x}\rho_y(t)\ll x/\log y\) 对 \(x\gg A^{.49}\) 成立，取整误差 \(O(A^{.0001})\)。[189 的分带与取整预算](189-raising-the-least-prime-factors-of-both-composites.md)

以 \(M_{D,y}\) 表示 (3) 相应的粗糙除数多项式。在左商上检验 \(U_y M_{D,y}\) 时，固定 \(a,m=bet\)，单位中心的除数因子为
\[
  \sum_{j,d}
  \frac{\lambda_j\mu(d){\bf1}_{(ajd,Am)=1}}
       {\varphi(ajd)},\qquad P^-(d)>y,\quad d\le D .
\]
右列另有 \((m,A)=1\)。由于 \(j\) 只含 \(\le y\) 的素数，且 \(a>y\)，只需处理 \(a\mid d\) 的交叉项。用 \(\varphi(ajd)\ge\varphi(a)\varphi(j)\varphi(d)\) 和粗糙倍数的倒数和界，即可连同绝对标签以 \(L^{O(1)}/(a\varphi(a))\) 支付它们。其余项精确分解成 \(1/\varphi(a)\)、(4) 及 (3)，并保留 \((a,Am)=1\)。因此在每个允许的 \(D\) 上，单位中心合计至多
\[
 \ll \frac{A L^2\ell^{C+o(1)}}{(\log y)^2}
        \exp(-c k\log k)+O(A L^{O(1)}/y)
 \ll_{J,K} A\ell^{-J}.                                             \tag{5}
\]
其中 \(\sum_a1/\varphi(a)\ll1\)，\(|T_t|\le \rho_y\exp(O(k))\)。固定 \(b,e\) 后对 \(t\) 用上段粗糙数界，再用 \(\sum_b(\log b)/b\ll L,\ \sum_{e\in{\cal D}_\pm}1/e\ll1\) 并计入 \(\log v\)。最后 \(L/\log y=50000k\)。若按 \(a,n=A-m\) 分格给 \(D\) 不同的值，应在重合计单位中心时固定 \(a,m\)，每一对仅落到一个格，故 (5) 仅付一次。

## 还原两侧的素数与负族的短变量

先在 \(D=D_v\) 取左检验，右列为 \(T_t\)。188 的 (C.2) 进程偏差对两族分别成立，左标签 \(D_v A^{.0001}\le A^{.4445}\)。加 (5)，并用 189 (4) 把 \(U_y\) 换回 \(\rho_y\)，得到
\({\cal B}_\pm(T_v+P,T_t)\ll_{J,K}A\ell^{-J}\)。这里 \(T_v+P=\rho_y M_{D_v}\) 在中央区间逐项成立。

再在右商取 \(D_t\)，左列为 \(P\)。右标签 \(D_t A^{.0001}\le A^{.0011}\)，仍用 188 的右侧进程偏差。此时 \(b\) 和 \(e\) 的所有素因子都大于右标签，且 \((b,e)=1\)。固定 \(n=av,b,e\) 后单位中心恰含 \(1/\varphi(be)\)、(4) 和 (3) 的乘积，并带相应互素指标。这里 \(\sum_{a,v\ {\rm prime},\,av\asymp A}\log v\ll A,\ \sum_b(\log b)/\varphi(b)\ll L\)，而 \(\sum_{e\in{\cal D}_\pm}1/\varphi(e)\ll1\)。中心合计也为 \(O_{J,K}(A\ell^{-J})\)。189 的误差可用 \(P(v)\le\rho_y(v)\) 支付，故 \({\cal B}_\pm(P,T_t+P)\ll_{J,K}A\ell^{-J}\)。相减即得 (1) 第一行。

负族总有 \(e=rs,\ \gamma<\log r/\log e\le2/5\)。因为 \(.058\gamma>.005,\ .059(2/5)<.025\)，指定的小素数 \(r\) 恰在 194 可用的短列区间内。展开左标签后，取 Fouvry (C.1) 的短列 \(r\)、长列 \(bst\)，模数的两因子取左标签和 \(a\)。保留全部 \(t\) 权。\(rs\) 的比例边界使用 187 的网格与原行除数矩，误差可达 \(O_B(AL^{-B})\)，单位中心在分格计算完进程偏差后按原条件重组。194 式 (4) 的两个指数上界 \(.998,3.9935\) 均适用。短列的 GRH 分布、共同中央区间及 \(4MU>A\) 与 194 相同。因此对左总标签直到 \(A^{.4645}\)，负族的进程偏差仍有任意固定对数节省。正族若限定右权 \(T_1\)，则可直接用 194 的最小标记素因子，单族的单位中心则用 (5)。[194 的色散预算及原大平移](194-pairing-complementary-divisors-in-the-four-factor-sum.md) · [Fouvry 主定理，第 619 页](https://numdam.org/item/10.24033/asens.1547.pdf#page=4)

对负族全部 \(t\) 以及正族 \(T_1\)，分别按 194 的 \(a,n\) 网格，将左截点由 \(D_v\) 移到 \(\sqrt v\)。所需 \(D\) 介于两个固定正幂之间，总标签小于 \(A^{.4645}\)。归还上筛的误差及开闭端点的误差照 194 合计一次。删去粗糙商中的平方因子，再在平方自由的合数上按 \(d\leftrightarrow v/d\) 配对，得到左权 \(X\)。于是 (1) 第二行以及 \({\cal B}_+(T_v,T_1)={\cal B}_+(X,T_1)+O_{J,K}(A\ell^{-J})\) 均成立。对 (1) 第一行作差，用 191 的小主弧界，即得 (2)。

式 (2) 比较的是完整的整数系数。特别是 190 末节的负号双半素数示例与同一负号族的其他左商合计后，可全用奇数枚左素因子的权表达。只取该双半素数示例的质量不由此给出 \(o(A)\) 上界。
