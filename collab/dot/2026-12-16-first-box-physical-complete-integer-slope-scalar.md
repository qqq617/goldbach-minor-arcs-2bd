# 完整提升的整数斜率：与真正物理零点作单侧比较

沿 [中心除数腿](2026-12-16-first-box-physical-nonzero-lift-short-shell.md) 与
[真正分母短壳](2026-12-16-first-box-physical-nonzero-lift-primitive-shell.md) 的精确双格。
这里必须取**两套提升 \(d,e\) 全部整数**，并且只处理四右素数互异的
完整物理二次展开。物理 \(z=0\) 能从投影的非负上界中扣除。
本注支付双格的整数斜率与这一真正物理扣除之差；
并不是短壳、整个完整二次界、D8 或原冻结目标的闭合。

## 1. 正帽与正外权

在原 [534](../codex/534-the-unique-short-direction-in-the-first-box.md)
的绝对和 \(\mathcal R_G\) 层，可把每套有界复帽拆成四个非负实光滑
帽的实虚差。例如取共同非负紧支包络 \(\kappa\ge|\psi_p|\)，用
\(\kappa\pm\Re\psi_p,\ \kappa\pm\Im\psi_p\)，各系数绝对值 \(1/2\)。
同样作已付低帽及 \(\rho\in[0,1]\) 的高帽，因而工作在
\(0\le\Phi_p(a/H)\) 且 \(\Phi_p(0)=0\) 的一套允许帽中。
这不是在有号二次展开中把复系数改成绝对值。以下主符号比较
在合法的原实帽中逐四元组施行，**在任何对数 Fourier 分离之前**；
任意复模不能照搬该比较。

对真 \(c=ur\)，原单位投影 Frobenius 由
\(\sum_{z\bmod c,\ z\ne0}|U_c(z)|^2\) 控制；用相同两素数互素掩码
及正权扩大到整数 \(c>0\)。这一步扣的正是**物理** \(z=0\)，
与加性频率零桶不同。换用外权
\[
        w(s)=s^{-3}e^{-1/s}\mathbf1_{s>0},
             \qquad \int_{\mathbb R} w(s)\,ds=1 .
\]
可乘一个固定常数使其在真 \(c/C\) 区间上 \(\ge1\)，下文省略
这个共同乘数。\(w\) 在零处平坦，远端 \(w(s)\ll s^{-3}\)，
\(w\) 和 \(s w(s)\) 的各阶导数可积。原扩大和仍绝对收敛，因为
全物理平方和逐 \(c\) 至多固定多项式乘 \(c\)。
双格 Poisson 也可用等式中的此全权：\(\nu\) 的有效长度 \(O(c/H)\)，
\(w(c/C)\hat\Omega(-H\nu/c)\) 及足够阶导数在二维可积，
原格绝对可和，可由 Schwartz 截近及积分分部传递。
既没有把 \(C\) 偷换成较宽短窗，也不能说两个右素数整除 \(c\)
的原离散项都为空；本注始终保留它们的完整包含排除。

## 2. 真正分母、外素数基线和整数斜率

固定 \(p,q,p',q'\) 互异，记 \(M=pq q'\), \(Q=M p'\)。
在完整 \(d,e\) 中原角等于 \(T_p\overline{T_q}\)，其分子
\(a_p q-a_q p\) 自动真正以 \(pq\) 为分母（两原频率非零、短于
素数）。所以可用 [真正分母双格](2026-12-16-first-box-physical-nonzero-lift-primitive-shell.md)
§2 的 \((\epsilon,t)\) 精确全包含排除（\(Q\) 与 \(c\) 互素时
由原分子条件等价于 \(a\) 与 \(Q\) 互素）。此式不依赖
\(n<c\)：此处用完整物理平方减物理零点，不在加性频率零桶作改动。

完整三条 \(\ell=(h,h+d,e)\) 的中心门逐一 Poisson；
\(K\) 只留 \((K,Q)=1\)，三个 \(H^{-1}\) 吸尽 \(H^3\)。
外素数尚留 \(\mathbf1_{p'\mid X}-1/p'\)。
其**完整** \(-1/p'\) 分支精确为零（不能逐 \(K\)
或其他有号子集宣称为零）。按 \((\epsilon,t)\) 先还原该分支，
它是所有 \(p'\mid\epsilon\) 的原和。此时 \(p'\mid c\)
且 \(n p' q'-n' p q=ca\)，迫 \(n'=p't\)（此处 \(t\)
是新分子而非包含排除索引）。对该分子第二提升的完整
\(e\)-和，在 \(\overline{W'_e(p't/(Hq'))}\,
e_{q'}(-t e)\) 写 W 的实积分，作 \(e\)-Poisson。
唯一剩余原 \(q'\) 频率为 \(-t\)（因短支持，其他
\(t+jq'\) 别名出帽），产生
\((q'/H)\Phi_{q'}(-t/H)e(-p't v/(Hq'))\)；
后相位恰抵 \(\overline W'\) 的 \(e(p't v/(Hq'))\)。
积分余 \(\int\overline{G_{p'}(v)}\,dv=\Phi_{p'}(0)=0\)。
这不依赖 \(a\) 的分子包含排除如何选，或 \(c\) 的平滑权。

以下只剩真正的 \(p'\mid X\) 支。取整数斜率 \(X=mK\)，
因 \(p'\nmid K\)，\(p'\mid m\)。按旧三腿完全 Poisson 式
\(Z_v^\tau(K,X)=\sum_{a_v}\Phi_v(a_v/H)
 e_v(a_vX\bar K)e(a_v p't'/(H v))\)，其中 \(q\) 取共轭。
平移 \(\widetilde t'=t'+Hm/p'\)，三腿与
\(e(-c(X/p'+K t'/H)/M)\) 中 \(m\) 同时消失。
由 \(m\in p'\mathbb Z\)，完整 \(m\)-和只作用于
\(\sum_j \overline{G_{p'}(\widetilde t'-Hj)}\)，Poisson 为
\(H^{-1}\sum_{a'}\Phi_{p'}(a'/H)e(-a'\widetilde t'/H)\)。
令
\[
 {\bf a}=(a_p,a_q,a_{q'},a'),\quad
 b({\bf a})=Q\left(a_p/p-a_q/q+a_{q'}/q'-a'/p'\right).
\]
每项 \(b\ne0\)（事实上 \(b\) 与 \(Q\) 互素，模各右素数只剩
其一个短非零频率）。令 \(F({\bf a})=\prod_v\Phi_v(a_v/H)\ge0\)。
对固定非零 \(K\)，先在 \(c\) 写
\(c w(c/C)\) 的 ordinary Fourier 变换，再对 \(\widetilde t'\)
反演，恰在 \(c=b/K\) 取值，因子 \(H M/|K|\)。
与原 \(1/(M H)\) 配合，留 \((b/K)/|K|\)。
因此真正整数斜率的全贡献正好是
\[
   \sum_{\bf a} F({\bf a})
       \sum_{\substack{K\ne0,\ (K,Q)=1\\K b>0}}
             \frac{|b|}{K^2}\,w\!\left(\frac{|b|}{C|K|}\right).
                                                                  \tag{1}
\]
为了避免 Fourier 反演前的不当条件收敛，可先限制 \(|K|\)
在任意有限范围，作完整 \(m\)-Poisson 和 Fourier 反演后再放开。
对固定 \({\bf a}\) 最终求和有 \(\exp(-C|K|/|b|)\) 尾；
原二维 Poisson 各支也绝对可和。\(K=0\) 已由真正分母掩码杀掉，
不是 \(m=0\) 的处理；\(X=0,K\ne0\) 恰为整数斜率的一部分。

## 3. 单侧 Riemann 界及总误差

设 \(\lambda=|b|/C>0\)。显式等比级数给
\[
 R(\lambda)=\lambda^{-2}\sum_{k\ge1} k e^{-k/\lambda}
         =[\,2\lambda\sinh(1/(2\lambda))\,]^{-2}\le1,\qquad
 0\le 1-R(\lambda)\ll \min(1,\lambda^{-2}).
\]
故 (1) 每 \(b\) 的内和为
\(C\sum_{\epsilon\mid Q}\mu(\epsilon)\epsilon^{-1}
  R(\lambda/\epsilon)\)。另一方面真正物理零点的同一频率权为
\[
 \sum_{(c,Q)=1}w(c/C)\,F({\bf a})
     =\left(C\frac{\varphi(Q)}Q+O_B(A^{-B})+O(C/S^2)\right)
                  F({\bf a}).
\]
\(\epsilon=1\) 或单素数时 \(C/\epsilon\gg N\)，整数 Poisson
用 \(w\) 的任意阶可积导数给任意小别名；
至少两素数时 \(\sum_{\epsilon\mid c}w(c/C)\ll(C/\epsilon)^3\)
（用远尾），离散和与 \(C/\epsilon\) 的差仅需 \(O(C/\epsilon)\)。
这是原离散正权的实际零点贡献。

相减后 \(\epsilon=1\) 项
\(C[R(\lambda)-1]F({\bf a})\le0\)；不取它的绝对值。
单素数项总上误差 \(\ll C\min(1/S,S/\lambda^2)F({\bf a})\)，
其余 \(\epsilon\) 支 \(\ll (C/S^2)F({\bf a})\)。
固定四素数、三枚短频率之后，第四项分子步长 \(\asymp S^3\)；
故
\[
       \#\{{\bf a}: |b|\le CT,\ |a_v|\ll H\}
                 \ll H^3(1+CT/S^3).
\]
对 \(\lambda\le S\) 直接做一次此计数，对 \(\lambda>S\) 按
倍区间用衰减，得到每组单素数误差
\(\ll (C/S) H^3(1+C/S^2)\ll C H^3/S\)。
合四素数组，另用 \(O(H^4)\) 吸收高包含排除别名，总上误差
\[
          \lesssim C S^3 H^3+C S^2 H^4 .
\]
相对 \(N^2 S^5\) 的指数 \(\le-.13203,-.27948\)。
因此在完整物理**四异**协方差与其对应真正物理 \(z=0\) 的
差中，只剩联合有号的
\[
         X/K\notin\mathbb Z,\qquad p'\mid X,\quad (K,Q)=1
\]
及可付上误差。没有返回在短壳切 \(d,e\) 后仍用完整 Poisson。
这里同乘积的真正对角不在四异协方差内，也不会被这一比较杀掉；
其完全 Frobenius 量级 \(C^2(SH)^2\) 仍可有正的临界指数。
所以只控制所列非整数支也并非直接闭合整个原线性目标。

`check_first_box_integer_slope_scalar.py` 核实显式权的包含排除、
真正频率有理分子步长、本原性和所有角端点。

