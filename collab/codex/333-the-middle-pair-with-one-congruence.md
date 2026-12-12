# 四素数中间一对保留一条同余

## 1. 余项进一步缩小

在 [322](322-the-four-prime-intervals.md) 的 $\mathcal C_4$ 使用指定的四枚真素数 $\mathfrak p,p_1,p_2,p_3$，第一枚用 $\mathfrak p$ 避免与辅助素数混淆。保持 $n=\mathfrak p p_1p_2p_3,\ v=p_1p_2p_3$、排序、取整、端点、右素数 $b$、$e\le\lfloor A^{1/16}\rfloor$ 及全部互素条件。取该文的剩余整格，已去掉 $\min(n,A-n)<A/L^{C_0}$、重复及穿格。用格中代表的 $\log n$ 将四个左指数归一为 $x\le y\le z\le w,\ x+y+z+w=1$，右侧 $q=\log_A(be)$。换回 $\log A$ 允许一致 $o(1)$。令
$$
 \nu=y+z,\qquad \sigma=y,\qquad f=\nu-q,\quad h=\nu+q-1,\qquad
                   B(q)=.0103+\frac7{16}(q-.5625).
$$
以下证明在
$$
 \boxed{\quad .5705\le\nu\le.5776,\quad .281\le\sigma\le\nu/2,\quad
       .545\le q\le .5625,\quad 2\nu+3\sigma-2\le B(q)\quad}          \tag{1}
$$
的任何整格都有
$$
       \sum_{\rm grid} (\log v)(\log b)\mu(e)D_{be}(n)
                        \ll_J A L^{-J}\quad(J>0).                    \tag{2}
$$
这是一个逐充分大偶数的书面结论，使用 314–318 的解析规约、[330](330-a-matrix-form-of-the-spectral-sieve.md) 至 [332](332-the-translation-sum-at-the-second-cusp.md)。没有采用 GRH。四枚左素数的排序给
$$
                 2\nu+3\sigma-2\le (1-7x)/3 .
$$
在 $q=.5625$ 上，$x\ge .1385$ 即足够。例取 $x=.1385,\ y=.2871,\ z=.2872,\ w=.2872$ 的尺度极限。322 式 (3) 中第一部分为 $.00495$，新条件左边为 $.0099$。右端点只用作尺度极限，不要求存在精确达到端点的素数。

## 2. 辅助素数的范围

置
$$
  \alpha=\max(.0002,2\nu+3\sigma-2+.0001),\qquad
            r=\sigma-h,\qquad \theta=7/64.
$$
可按每个格中代表选 $\alpha$，所有使用余量之处亦可将它向上取至 $10^{-6}$ 的网格，再略缩余量。以下按实际值写。由 (1)
$$
\begin{gathered}
 .0002\le\alpha\le B(q)+.0001,\qquad
  \alpha+.001\le f,\qquad
  \nu+1.5\sigma-1-\alpha/2\le-.00005,\\
 .4\sigma\le r\le.6\sigma,\quad
 \alpha\le .06\sigma,\quad 7\alpha-.4\sigma\le-.039,\\
 \alpha+2\theta(h+\sigma)-h\le-.016,\quad
 3\alpha+2\theta\sigma-(1-2\theta)r\le-.017,\quad
 \alpha+(1+f)/2-2\sigma\le-.035,\quad
 \alpha-(1-2\theta)h\le-.079.
\end{gathered}                                                       \tag{3}
$$
最后要用的另一条线性不等式是
$$
  \theta(\alpha+h)+(1-\theta)\big((17/4+\theta)\alpha+\sigma/4-h\big)
                   +(1-3\theta)(f-\alpha)\le-.00046.                \tag{4}
$$
将 $\alpha$ 换到上端，$\sigma$ 换到 $\nu/2$，剩下关于 $\nu$ 递增、关于 $q$ 递减，代入 $.5776,.545$ 即得。上述范围也在 [PrimeResidue.lean](PrimeResidue.lean) 中按实数验证。

用 $s,d$ 表示指数为 $y,z$ 的素数，其他两枚的乘积为 $m$，置 $N=DS,\ MN\asymp_{\log} A,\ Q\asymp be,\ F=N/Q,\ H=L^4 Q/M,\ R=S/H$。这里 $D,S,M$ 为 $d,s,m$ 的尺度。辅助奇素数 $a\asymp A^\alpha,\ a\nmid A$。先证 [317 式 (2)](317-the-paired-column.md) 在**互异素数** $s,t\asymp S$ 及 (3)–(4) 下的版本。具体说，取 $a_0\in\{1,a\}$，$g\asymp G\lesssim F/a,\ (g,a)=1,\ ag\mid s-t$，$s,t\nmid A$，$K_0=C_0 H S,\ K\le K_0,\ J\ll_{\log} aS$。对 317 第 1 节的 $\mathcal K$ 及任意位置子集证明
$$
             \sum_{(g,s,t)}|\mathcal K|
                  \lesssim \frac{S^2}a\sqrt{aS}\,H
                           \left(\frac F{aG}\right)^\theta.          \tag{5}
$$
$k$ 列为两非零频率 $h_1t-h_2s=\pm k$ 的光滑计数，$j$ 列含加性相位 $\mathrm e_a(\pm j\bar s)$。为避免重名，下文至第 4 节末用 $D'=K_0/K$ 代替 317 的 $D$，用 $b'$ 代替其谱分解中的 $b$。谱层记为 $Q'=a_0st$。

## 3. 逐位置及短对偶块

照 317 第 2 节，$v'\mid A g$ 是 Hecke 反演的除数，$j=b'j_1,\ b'\mid(Q')^\infty,\ (j_1,Q')=1$。令 $J_1=J/b',\ \beta=D'v'$。每个 $s,t$ 只有 $\lesssim1$ 种 $g$，故总位置数 $\lesssim S^2/a$。只须对 317 式 (4) 的第二列平方费用 $E$，在除以 $S^2/a$ 后估计 $(D')^{2\theta}E$ 的总和 $\lesssim1$。遇到 $(b',st)>1$ 或本原层漏掉 $s,t$ 中任何一个时，另有乘数
$$
            \Delta=S^{-1}+\sqrt{AF}/S^2,\qquad a\Delta\lesssim1 .
$$
固定指标界用 $\sqrt{A g}$ 放宽至 $\sqrt{AF}$，旧子空间的 $1/p$ 因子同 317。全纯和连续谱的外层系数用除数界，$J,K\ll Q'$，按一般大筛及 (3) 即够。

若 $K/v'\le S$，逐位置直接估计 $E\lesssim a/H$，因 $D'\ll HS$ 由 (3) 足够。否则 $\beta\ll H$，
$$
                  E\lesssim\beta^{-1}+a H/(b'\beta^2).              \tag{6}
$$
补入坐标轴时逐条费用 $\lesssim 1/(H\beta)+a/(b'\beta^2)$。在前两种情况用 $\Delta$，本原层含 $s,t$ 且 $(b',st)=1$ 时用一次整除的本原关系，第二列指标 $s n'$ 或 $t n'$ 另付平方因子 $1/s$ 或 $1/t$，再用一般大筛，均足够。

按 317 第 4 节，Poisson 后非零模式有 $0<|r'|\lesssim R<s$，全部与 $s$ 互素。双变换后的尺度为 $M_*\asymp a_0 S R\beta$，非零模式的外因子除以 $H$ 后为 $\asymp\sqrt{a_0 S}/M_*$。零模式改用长度 $M_*/S$ 和外因子 $\asymp\sqrt{a_0}\,S/M_*$。以 317 式 (5) 估零模式，所有二进块合计至多
$$
                    \lesssim (1+a\beta/H)/(R\beta).
$$
乘 $(D')^{2\theta}$ 后仍有余量。非零模式在 $T\le a S$ 的短块，用加性正交得范数平方 $\lesssim a SR$，谱大筛长度因子至多 $1+J_1T/Q'\lesssim a^2/a_0$。由 $T\gg1$ 得
$$
 (D')^{2\theta}\frac{a_0 S}{M_*^2}
       (M_*/T)^{2\theta}\frac{a^2}{a_0}\,a SR
       \lesssim a^3 S^{2\theta} R^{-1+2\theta}.
$$
已用 $D'\le\beta,\ 4\theta<2$。这由 (3) 支付。只有这些逐位置费用可以先合计每个 $A g$ 的全部除数。

## 4. 长块的平均和实际出现的除数

设 $T>a S,\ u=T/M_*\lesssim1$。采用 317 式 (7)，其归一化平方费用尚须乘 $u^{1-2\theta}/\beta$。仅用一般谱大筛时，得到该文式 (8)，即 $E$ 的相应费用
$\lesssim1/\beta+aR/b'$。因此 $(b',st)>1$ 时 $b'\gg S$ 即够。其余 $b'$ 只能为 1 或 $a$ 幂。按 317 第 5 节合并两列，对 $d'\mid(j_1,m')$ 抽公因子。$d'\ge\sqrt{J_1 T}/S$ 的合并指标至多 $\ll S^2$，按一般大筛和提取公因子后的 $1/d'$ 求和足够。其余
$$
        X_1=J_1/d'\lesssim aS,\qquad
        Y_1=T/d'>S\sqrt{T/J_1}\gtrsim S,\qquad Y_1\lesssim a S^2.
$$
去掉合并指标第一因子与 $st$ 互素的限制，新增费用至多
$\lesssim S^{-1}(1/\beta+aR)$，因为每个 $p\mid st$ 的大小均为 $\asymp S$。由 $a H^{2\theta-1}\lesssim1$，即使不另用 $\Delta$ 也够。条件 $(j_1,a_0)=1$ 仍可保留，乘入加性相位后 Fourier 系数的绝对值和至多为 2。

固定 $s,b',v',d'$，分离光滑权后两列共用，余下 $t\equiv s\bmod a$。仅在已合并且延长的线性式上扩充位置。用 332 式 (1)，除以 $S/a$，前两项由 $a^7 S^{-.4}\lesssim1$ 合为 $\lesssim1$。最后一项至多
$$
 \begin{aligned}
  &a^{9/4+\theta}\frac{a S^{1/4}}{a_0 S^3}(X_1+S)(Y_1+SR)\\
  &\hspace{15mm}\lesssim
       a^{17/4+\theta}\, S^{1/4}\frac{\beta}H ,
 \end{aligned}
$$
因为 $T\lesssim a_0 S R\beta,\ R=S/H$。这说明为何要保留 $a_0$ 分母。合计 $s,d'$ 及各块，每个固定 $v'$ 的费用除以 $S^2/a$ 后至多
$$
                       \lesssim \beta^{-1}+C_*,\qquad
           C_*=\frac{a^{17/4+\theta}S^{1/4}}H.                        \tag{7}
$$
所有涉及 $b'$ 的和在固定类中至多付对数幂。

在 $v'\asymp V$ 上，按 $v'\mid A g$，实际出现的不同 $v'$ 只有 $\lesssim\min(G,V)$ 种。于是 (7) 的第一项合计 $\lesssim1/D'$。在同一组上 (6) 按**位置**合计，每个位置只有除数个 $v'$，第二项至多 $\lesssim aH/((D')^2V^2)$。在实际的 $E$ 合计上取较小者，分出两边的 $1/\beta$ 及已受控的和，余下
$$
 \begin{aligned}
 &(D')^{2\theta}\min\left(\frac{aH}{(D')^2 V^2},C_*\min(G,V)\right)\\
 &\quad\le (aH)^\theta C_*^{1-\theta}
                V^{-2\theta}\min(G,V)^{1-\theta}
 \le(aH)^\theta C_*^{1-\theta}(F/a)^{1-3\theta}.
 \end{aligned}                                                       \tag{8}
$$
这一步用 $V\ge1,\ G\lesssim F/a$，最后一个比较允许固定常数。(4) 给出固定幂节省。没有把 (6) 用到单个经过分离的对偶块上。保留 $J(aS/J)^{2\theta}\lesssim a S$，如 317 第 2 节用 Cauchy 合计，得到 (5)。

## 5. 回到四素数

照 [318 第 3–5 节](318-removing-the-upper-six-prime-range.md) 用 $u=ds$，现在恰有两枚素数。保留 $m,be$ 联合外权，对辅助素数 $a$ 作平均，再按 $u\bmod a$ 分组，才作第一次 Cauchy。完整周期以 $Q A^\alpha/N\le A^{-.001+o(1)}$ 和 277 的两素数大筛处理。混合项与相同 $u$ 分别有 $\sqrt N/M$ 和 $A^\alpha/F$ 的相对费用。令两份为 $c,ds$，差指标 $c-ds=l f_0\ne0,\ l=be$。由 $F$ 小于所有内侧素因子，原格点要求 $(l,cds)=1$，故 $(c,ds)=1$。除去 $a^2\mid f_0$ 再撤 $a\nmid l$，按真项和周期项分别数，费用 $\lesssim A^\alpha/F+A^{-\alpha}+1/F$。留 $f_0=\pm ag$。同 318 保留 $\delta\mid(l,A)$ 的全部容斥。

第二次 Cauchy 用该文式 (5)。对 $g\delta$ 放到全部类的平方和，保留模 $a$ 的指定类，$d$ 是模 $ag\delta$ 的单位。对角、补全零频和 $s=t$ 的非零模式，分别有以下指数上界，最后一项是相对 318 式 (7) 另付的指数，
$$
 2f+h-\sigma-\alpha\le-.09,\quad 2h-q\le-.28,\qquad
                f+\theta+h/2-\sigma\le-.07 .
$$
这里只会有同一素数或互素两种情形。$s=t$ 用 277 式 (11)，$g|k|\ll FHS\ll S^2$，小频率有 (3)。其余 $s\ne t$ 在 318 式 (6) 之后保持 $ag\mid s-t$，按 $a_0\mid c$ 容斥分两项。用 (5) 得相对该文第二次平方目标的费用
$$
 \lesssim
  \frac{(D S/a)(S^2/a)\sqrt{a S}\,H}{D^2 S^3/(G a^2)}
      (F/(aG))^\theta
 \lesssim \frac{F H\sqrt S}{D\sqrt a}
 \le A^{-.00005+o(1)} .
$$
这证明 (2)。首次平方中的对数精度在给定 $J$ 后选择。右侧 $b,e$ 的所有比较仍在首次 Cauchy 之前，不要求外权继续作独立分离。

## 6. 对余项的意义

从 [325](325-two-rectangles-and-one-half-weight.md) 的四枚真素数出发，对 $y\le.2774$ 保留 $\mathcal H_4$，对 $y>.2774$ 在展开为整数以前用 322 第 3 节去掉 $\mathcal C_4$ 外的整格。用 303 式 (2) 的短素数判据，再用本文 (1)。令 $\mathcal C'_4$ 取原 $\mathcal C_4$ 权和端点，只保留
$$
 \begin{gathered}
       2q+6x+7/96\ge 2-.0003,\\
       q<.545\qquad\text{或}\qquad 2\nu+3\sigma-2>B(q)
 \end{gathered}
$$
的整格。两行同时要求。按 322 对稠密格的约定，可以在 $\mathcal C_4$ 的 $\log_A$ 端点先切格，再用 $\log n$ 取代表，有余量的判据允许 $o(1)$ 变化。327–329 的六枚部分仍取真素数。得到
$$
       I(A)=2\mathcal H_4(A)+2\mathcal C'_4(A)
                    +\mathcal V_6(A)/60+O(A L^{-1/2}).              \tag{9}
$$
所有消去均在可分别估计的整格上作，未从整数矩形的合计值推断其中任意子集。例 $x=.134,\ y=.288,\ z=.2885,\ w=.2895,\ q=.5625$ 仍未覆盖。式 (9) 不能断言目标已证。

## 7. 复验

运行 `python -B -X utf8 collab/codex/check_333.py`。矩阵合并按整数检验 40,444 个指标位置与 1,906 层，含 33,521 个非单位位置。另核对 294,868 个正合因子矩阵相位、17,838 个下三角共轭、256,968 个偶特征关系、236 个 Gauss 和相关式。尺度抽查中 909,697 组满足 (1)，其中 315,427 组有 $2\nu+3\sigma>2$。这表示参数范围的变化，不是实际素数标签数。

[MatrixSieve.lean](MatrixSieve.lean) 和 [PrimeResidue.lean](PrimeResidue.lean) 合计 16 条局部声明通过锁定的 Lean 及 Mathlib 复编。前者包括 `matrix_sieve_separated`、`matrix_scaled_dual_pair` 及阈值恒等式，后者包括 `residue_gauss_product`、`prime_residue_choice`、`prime_residue_error` 和 `prime_residue_sorted`。均无警告，只用三项标准公理的子集。330–332 的无穷谱论以及 (2)、(9) 尚未形式化。
