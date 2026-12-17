# 第一盒原 J：完成 Gram 的同左素数局部余类

接 [J 短 \(\nu\) 完成 Gram](2026-12-16-first-box-native-j-restricted-nu-diagonal.md) 与 [同行原 J](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4982-L5049)。沿真 \(U=Y,l=D,p=P_0\) 第一标记、\(b=e\) 第二标记与真 \(c=ur\)，符号、帽、\(R=P_0,\ V=S/R,\ C_0=NS/B,\ F=N/P_l,\ J=C_0/P_l\) 不变。这次在已完成的 \(\nu\) Gram 只付
\[
        \frac{k}{pQ}\equiv\frac{k'}{p'Q'}\pmod u ;
\]
允许 \(p\ne p'\)、不同 \((Q,k),(Q',k')\)。一定先付这个**完整正组**，再对 \(t=0\) 和已付同模板交集分别核预算。余下不同 u 局部斜率、附带全部真实 r 相位，仍未付。

要求 J 外 p 在正性扩大时取固定非负紧支光滑素数帽 \(w(p/R)\)（原权有界在此前已放掉），因此 p 保持真素数、与 \((Q,k)\) 共同表独立；不对不平滑任意 p 权用 GRH。按相同正比较，原 \(p\mid b\) 排除在补满 b lifts 后可放（只在模 \(ur\) 求逆）；不由此删真右 \((Q,ur)=1\)。下述所有 \(\beta_{Q,k}\) 沿共同实模式，与 \(u,r,p,\nu\) 无关，允许统一小幂和除数模式尾。

## 1. 模 u 各组与模 r 完成

对每 \(u,r\)，按 \(\lambda=k/(pQ)\bmod u\) 重排，CRT 把该组写成
\[
 E_{\lambda;u,r}=\sum_\nu \eta(\nu/J)
       |S_u(A\lambda\bar r,-\nu\bar r)|^2
       \left|\sum_{\substack{p,Q,k\\k/(pQ)=\lambda\ (u)}}
        w(p/R)\beta_{Q,k}S_r(Ak\overline{pQu},-\nu\bar u)\right|^2 .
\]
仍用 #J 归一：若 \(\mathcal E\) 相对 \(\mathcal E_*:=C_0^3 R\|\beta\|_2^2\) 省 \(X\)，相对原第一容量在 W 侧省 \(\sqrt X\)。真 \(\|\beta\|_2^2\ll_*V^2H^2\)。外 \(G_r(\nu)\) 不在这个新正组内（上一层 Cauchy 已付 \(C_0JF\)）。

\(\lambda\ne0\) 时 Weil 给第一个平方 \(O(u)\)，\(J\gtrsim r\) 后只在剩余正项补满 r 周期，Parseval 得上界
\[
       \ll N J\sum_{z\bmod r}^{*}
               \left|\sum_p w(p/R) F_{u,r}(\lambda p,z/p)\right|^2 ,
 \qquad
 F_{u,r}(\gamma,z)=
  \sum_{\substack{(Q,ur)=1\\k/Q=\gamma\ (u)}}
           \beta_{Q,k}e_r(k\overline{uQ}\,z).
\]
公共单位 A 已由 z 变量吸收。固定 \(\gamma\) 时，设 \(k_1=(k-\gamma Q)/u\)（\(\gamma\) 取整数代表）。乘公共相位 \(e_r(-\gamma\bar u z)\) 后，频率是 \(k_1/Q\)，实窗口中心 \(-\gamma/u\)、长 \(\ll H/(B V u)\)。#578 加性模板仍适用：互反后把这一公共实中心相位取出（在绝对值外），用真实长代表；\((k_1,Q)=1\)、每个短窗同 Q 的残基重数不变。逐固定 u 和 \(\gamma\) 使用，系数才可带其依赖，之后按 \(\gamma\) 的真实划分加平方能量：
\[
     \sum_{r,\gamma,z}^{*}|F_{u,r}(\gamma,z)|^2
         \ll_*(V_b^2+V^3H/(B u))\|\beta\|_2^2 .
\]
这里 \(\gamma\ne0\) 的和无大主坐标；真 \((Q,u)=1\) 与给 \((Q,r)=1\) 的单位门同 #578。

## 2. p 是乘法群卷积：必须分联合主分量

在 \((\mathbb F_u^\times,\mathbb F_r^\times)\) 上对 \((\gamma,z)\) 作乘法 Fourier。映射 \((\lambda,z)\mapsto(\lambda p,z/p)\) 的乘子是 \(\sum_p w(p/R)\chi_u(p)\overline{\chi_r(p)}\)。因 u,r 不同真素数，除联合主以外均是模 ur 的非主特征。在项目 Dirichlet GRH 下，光滑素数和 \(\ll_* \sqrt R\)（标准平滑显式公式，去素数幂同阶）；此处实际保真素数 p 权，不拿平凡 p-Cauchy 冒充该因子。带上一节 #578，非主在 \(\mathcal E/\mathcal E_*\) 的相对界为
\[
                P_l^{-1}+\frac{B S H}{N P_l R^3}.
\]

联合主的 F 成本是
\[
  \frac{\big|\sum_{u\nmid k}\beta_{Q,k}\,c_r(k)\big|^2}
                    {(u-1)(r-1)}
\]
（右列单位筛保留）。拆 \(c_r(k)=r\,1_{r\mid k}-1\)。所有真实非零标签 \(O_*(V^2H^2)\)：b 由非零分子整除，除数级。固定 r 且 \(r\mid k\) 时，还必有 \(r\mid a_1 w-a_2 v\)，真右数字 \(0<|a_i|\ll H<r\)；固定两个数字和一个 v，另一个 w 被钉模 r，最多 \(O(1+V/r)\) 个。真实 (v,w) 分解与 b 均除数级，故这组有 \(\ll_* V^2H^2/r\) 个标签（\(r\asymp V_b\lesssim V\)）。用 Cauchy 逐 r，并在 \(\sum_r\) 留 \(r\mid k\ne0\) 的除数级选择，\(\sum_{u\sim N}1/u=O(1)\)，得到联合主平均在所有 u,r 上至多 \(\ll_* V^2H^2\|\beta\|_2^2\)。乘 p 主最多 \(R^2\) 及前面的 \(NJ\)，在 \(\mathcal E/\mathcal E_*\) 归一为
\[
                   \frac{B^2H^2}{N P_l R}.
\]
没有给联合主假用 \(\sqrt R\)。

## 3. \(\lambda=0\) 与交集

\(\lambda=0\) 是 \(u\mid k\)，不使用 \(|S_u(0,\nu)|\ll\sqrt u\)。含 \(u\mid\nu\) 的贡献直接用 \(u^2\)，在 \(\nu=u j\) 上补满一个 r 周期（\(J/u<r\)）；\(u\nmid\nu\) 的 factor 方为 1、成本更低。p 平凡 Cauchy 付 \(R^2\)；右频移就是 \(k/u\) 的真实短分子。#578 同模板且 \(\sum_u\|\beta_{u\mid k}\|_2^2\ll_*\|\beta\|_2^2\)（非零 k 的素数除数），所以相对成本至多上面第一条非主括号乘 \(R/F\)，形状项简化为 \(B S H/(N^2 R^2)\)。

这里已付整个 **正**碰撞组 E。Poisson 后其 \(t=0\) 部分同样正：完整 \(\nu\bmod ur\) 时每个 u-组分的完整 local u Parseval 为 \(u(u-1)\)，乘 \(J/c\) 后，上一节 \(NJ\) 模板照用，\(\lambda=0\) 成本只会更小。在此前同 \((Q,k)\) 对角的交集，若 \(u\nmid k\)，同 \(\lambda\) 强迫 \(p=p'\)（短 p 小于 u）；若 \(u\mid k\)，同模板 p 全组保留。两者都用原同模板正平方（及其完整 \(t=0\) 能量）上界。因此对四个交集线性加减再取绝上界，单独的 **非零 t 且不同 \((Q,k)\)** 交集也付。不要把全局 \(t=0\) 的一侧上界自动下放到任意掩码。

在真 56 闭框，各新平方因子均严格小于 \(A^{-.024}\)（见附算例；低模式常数项更小），取平方根后抵消 J 第一容量的 \(+.004065\) 有固定余量。其余 \(k/(pQ)\not\equiv k'/(p'Q')\ (u)\) 不在此预算。

[有限复验](check_first_box_native_j_u_collision.py) 核算路由、联合主分量、交集及端点；未形式化。