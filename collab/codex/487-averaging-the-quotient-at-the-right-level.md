# 右因子留层时先合计差商

## 1. 一个不含 $\sqrt F$ 的界

取 [476 式 (2)](476-a-short-right-factor-beyond-the-old-diagonal.md) 的整数、格上代表、权、中心和两侧条件。具体地，$U$ 是一至三枚独立真素数的积，各枚不整除逐个取定的充分大偶数 $A$ 且指数至少 $.1336$。外列为 $m,l$，右内列为 $t$，$(lt,A)=1$。尺度为 $U\asymp N,\ m\asymp M,\ l\asymp P,\ t\asymp S$，$MN\asymp_{\log} A$。写
$$
 \begin{gathered}
   F=N/P,\qquad H=L^{C_1}P S^2/M,\qquad L=\log(2A),\\
   (\nu,\sigma,q)=\log_A(N,S,P S),\qquad
   f=\nu+\sigma-q,\quad h=\nu+\sigma+q-1,\quad
             \theta=7/64,\quad p_*=1-2\theta=25/32 .
 \end{gathered}
$$
$\lesssim$ 仍可损任意小正幂。沿用 [295 第 1 节](295-two-cusp-product.md) 及 [475](475-keeping-the-second-right-factor-in-the-level.md)、476 书面输入，将 476 式 (1) 的最后条件放宽为
$$
 \boxed{\begin{gathered}
   .529\le q\le.5625,\qquad 0<f<.1336,\qquad
      \nu+\sigma<2/3,\qquad 7\sigma/25\le h,\qquad \nu+q<1,\\
    E_1=5\sigma+2q-2+(.5-3\sigma)_++(2\nu+\sigma-1)_+<0 .
 \end{gathered}}                                                       \tag{1}
$$
所有严格处保留固定余量。结论仍为对任意固定 $J>0$，
$$
 \sum_{m,l,U,t}\lambda_{m,l}\alpha_U\beta_t
  \left(\mathbf1_{lt\mid A-mU}
        -\frac{\mathbf1_{(mU,lt)=1}}{\varphi(lt)}\right)\ll_J A L^{-J} .
                                                                        \tag{2}
$$
$\alpha_U$ 是格标签数，允许分部求和。另两列都可带固定次除数和对数幂。因此 (2) 也允许 $t$ 为合数，允许 $l,t$ 有公共因子。

476 的谱项指数是 $(E_1+f)/2$。本篇从中去掉 $f/2$。关键在 [475 式 (3)](475-keeping-the-second-right-factor-in-the-level.md) 的相位 $\mathrm e_w(j\bar v)$，按 $w$ 合并以后，相同的约数要在两条频率列上同时使用。

## 2. 两个尖点的乘积估计保留两份整除

在 295 式 (3) 中，沿用该节临时记号。$q_0=rs,\ (r,s)=(a,q_0)=1$，模数为 $s\mid C,\ (C,r)=1$。设 $m\asymp M_0,\ n\asymp K$，任意权 $\alpha_m,\beta_n$。写 $\alpha_{d\bullet}$ 为只取 $d\mid m$ 的子列，$\beta$ 同理。则对其同一测试函数有
$$
 \begin{aligned}
 &\left|\sum_{m,n}\alpha_m\beta_n\sum_{\substack{s\mid C\\(C,r)=1}}
 \frac{S(a n\bar r,\pm m; C)}{\sqrt r\,C}
 \Phi\!\left(\frac{4\pi\sqrt{amn}}{\sqrt r\,C}\right)\right|\\
 &\quad\lesssim (1+Z+Z^{-2\theta})
          (1+\sqrt a/q_0)^{1/2}(1+M_0K/q_0)^{1/2}
          \max_{\kappa\mid s}
             \sqrt\kappa\,\|\alpha_{\kappa\bullet}\|_2
                             \|\beta_{\kappa\bullet}\|_2 .
 \end{aligned}                                                        \tag{3}
$$
这里所有尺度及其倒数有固定幂界，测试尺度 $Z$ 及归一化光滑性同 295。说明从该证明所需的改动。用两次 Selberg 恒等式后 $d\mid(an,m,C)$，$d_a=(d,a),\ d_0=d/d_a$，有 $d_0\mid n$，降层到 $q_0/\kappa$，$\kappa=(s,d_0)$。合并列 $c_j$ 的范数由该文 (4) 的同一乘积计数给出
$$
          \|c\|_2\lesssim
                \|\alpha_{d_a d_0\bullet}\|_2\,\|\beta_{d_0\bullet}\|_2 .
$$
确实固定 $j$ 及外除数后 $(m/d)(n/d_0)$ 固定，只有除数级的表示。原来的固定指标列多付至多 $\sqrt\kappa$，合并列长度和层的比值没有增加。固定 $d_a,\kappa$ 以及第二次反演的 $a$ 的除数，对 $\kappa\mid d_0$ 用 Cauchy，
$$
 \sum_{\kappa\mid d_0}
  \|\alpha_{d_a d_0\bullet}\|_2\,\|\beta_{d_0\bullet}\|_2
  \lesssim\|\alpha_{\kappa\bullet}\|_2\,\|\beta_{\kappa\bullet}\|_2 .
$$
每项平方在原指标上仅重数除数级。其余三组都是固定整数的除数，得到 (3)。这一步没有要求 $\alpha_m$ 逐点有界，也没有把整除损失只交给一列。

## 3. 补全列上的分数间距

按 476 第 2 节完成第一次平方。固定 $\delta\le L^{C_2}$，以下临时将 $S,F,H$ 分别换成 $S/\delta,F/\delta,H/\delta$，右内标签为 $s,r$。取差商 $g\asymp G_0\ll F$，只在该块上做第二次 Cauchy。原位置满足
$$
             u-d=l\delta g\ne0,\qquad u,d\asymp N,\quad r\asymp S .
$$
给定 $u,l,g$ 已决定 $d$，故外位置数 $\lesssim N^2 S G_0/F$。由 476 的归一化，只须
$$
      (G_0/F)\,\mathcal W_{G_0}/(N^2 S^3)\ll A^{-\epsilon_0}          \tag{4}
$$
对某个固定 $\epsilon_0>0$ 成立，其中 $\mathcal W_{G_0}$ 正是 475 第 1 节只取该块的平方和。$s$ 和频率上的模式要在本次 Cauchy 前分成对整个块共用的权，按 476 的全实轴光滑帽分离，逐模式做 (4)。

取 $b=(g,r),\ w=g/b,\ v=r/b,\ c=u v$，在固定 $b$ 时写 $G=G_0/b,\ V=S/b$。边缘非空块尺度可按常数放宽到至少 1。$w\asymp G,\ v\asymp V,\ (w,v)=1$。照 475 第 2 节在非负平方中先换元再放宽，$k=0$ 与 $j=0$ 的两项仍用该文 (1) 前两项。展开后 $s,t$ 表示内和的两个副本，$m_0=(s,t)\asymp M_0,\ s=m_0s',\ t=m_0t'$，
$$
  Q=[s,t],\quad k=h_1t'-h_2s',\quad
     J_*=G V,\qquad K_*=H S/M_0,\qquad
          |j|\asymp J_1\lesssim J_*,\quad |k|\asymp K\ll K_* .
$$
$jk\ne0$ 时取 $D_1=K_*/K,\ Z_1=J_*/J_1$，以下两者下界按 1 计至任意小幂。补全得到 475 式 (3)，其中 $c$ 是 $v$ 的倍数，$(Q,v)=1$。要先按归一化变量分离所有帽，特别是
$\widehat W_2(jN/(w c))$ 中的 $w/G$。测试变量由 475 第 3 节给出，**没有** $w$，其平方尺度为
$$
                        (G_0/F)/(Z_1D_1) .
$$
在振荡相位外，$w$ 只在 $1/w$ 和光滑帽中，$g\asymp G_0$ 已固定。取足够阶 Fourier 分离，截断与归一化导数只损任意小幂。此时可在谱展开前相加，第一列为
$$
        \alpha_j=\sum_{\substack{w\asymp G\\(w,v)=1}}
                  \frac{a_w}{w}\,\mathrm e_w(j\bar v),\qquad
                      |a_w|\le1 ,
$$
另乘一列模长有界的 $j$ 权。$a_w$ 允许依赖固定的 $s,t,v,b$ 和一个模式，须与 $j$ 无关。

当 $\kappa\mid v$，令 $j=\kappa j'$，相位变为 $\mathrm e_w(j'\overline{v/\kappa})$。这些既约分数的分母各不相同，圆周距离至少为常数乘 $G^{-2}$，包括 $w=1$。所以
$$
         \|\alpha_{\kappa\bullet}\|_2^2\lesssim
           \min\left(\frac{J_1}\kappa,\ \frac{J_1}{G\kappa}+G\right). \tag{5}
$$
第一项直接计数。第二项也可将平方打开。按 $j'$ 作几何和，每个分数所对的绝对行和为 $O(J_1/\kappa+G^2\log(2G))$，按离它第 $i$ 近的分数距离 $\gg i/G^2$ 求和即得。再乘 $\sum|a_w/w|^2\ll 1/G$。若区间内无非零倍数，两项自动成立。

## 4. 合用两列的稀疏性

另一列是 475 第 3 节的 $B_k$。因 $(v,s't')=1$，对 $\kappa\mid v$，固定 $h_1$ 后 $\kappa\mid k$ 强制 $h_2$ 位于模 $\kappa$ 的一类。短差值块又让 $h_2$ 在长 $O(H/D_1)$ 的区间。即使 $M_0$ 大，固定 $k$ 仍至多 $O(1+M_0 H/S)\ll M_0$ 个表示。因此
$$
 \|B_{\kappa\bullet}\|_2^2\lesssim
    H^2 M_0\left(\frac1H+\frac1{\max(\kappa,D_1)}\right),\qquad
                 D_1\lesssim\frac{HS}{M_0\kappa} .                 \tag{6}
$$
末式来自非零的 $\kappa$ 倍数必有 $K\gg\kappa$，只在该列非空时使用。

把 (5) 乘 $\kappa Z_1^{2\theta}/J_*$。由
$Z_1^{2\theta}\min(1/Z_1,\kappa/V)\le(\kappa/V)^{p_*}$
得到上界 $\lesssim G^{-1}+(\kappa/V)^{p_*}$。把 (6) 乘 $D_1^{2\theta}/(H^2 M_0)$。由 $(HS)^{2\theta}\lesssim H$，所得上界 $\lesssim1$，还可写成
$$
               \lesssim H^{-p_*}(S/\kappa)^{2\theta}
                                  +\kappa^{-p_*}.
$$
故两者相乘至多
$$
  \lesssim\frac1G+\frac1{V^{p_*}}+
       H^{-p_*} b^{2\theta}(\kappa/V)^{p_*-2\theta}
                 \lesssim\frac1G .
$$
确实 $F\lesssim H^{p_*}$，因为 $h=f+2q-1$ 且 $7 f\le25(2q-1)$，又有 $G b\ll F,\ H<S,\ \kappa\ll V$。综上，
$$
 \boxed{\displaystyle
     (Z_1 D_1)^\theta\max_{\kappa\mid v}
       \sqrt\kappa\,
       \|\alpha_{\kappa\bullet}\|_2\|B_{\kappa\bullet}\|_2
       \lesssim H\sqrt{M_0 J_*/G}=H\sqrt{M_0 V}.}                    \tag{7}
$$
若把小 $K$ 的截断一开始只上估为 $D_1\ll HS$，会在 $\kappa$ 较大时浪费后一个条件。

## 5. 回到原尺度

对 475 的补全和用 (3)，层为 $Qv$，其固定指标为 $A$，提出 $N\sqrt Q$，$1/w$ 已在 (5) 内。两项费用及位置数分别满足
$$
 \begin{gathered}
       1+\sqrt A/(Qv)\lesssim M_0 b(1+\sqrt A/S^3),\qquad
             1+J_1 K/(Qv)\lesssim1+F H/S ,\\
     \#\{(v,s,t)\}\lesssim S^3/(b M_0) .
 \end{gathered}
$$
因此 (7) 乘回其余因子，在除以 $N^2 S^3$ 后，先不计 $(1+\sqrt A/S^3)^{1/2}(1+F H/S)^{1/2}$，得到
$$
 \lesssim\frac{S^3}{b M_0}\frac{N S}{\sqrt{M_0}}\,
       \frac{H\sqrt{M_0 S/b}\sqrt{M_0 b}}{N^2 S^3}
             (F/G_0)^\theta
    =\frac{H S^{3/2}}{N b\sqrt{M_0}}(F/G_0)^\theta .
$$
$b$ 按整数取调和和，$M_0$ 按倍区间，最后由 (4) 的 $G_0/F$ 支付剩余小参数。于是 (4) 左端
$$
 \lesssim
    H/S + F H^2/(NS)
    +\frac{H S^{3/2}}{N}
       (1+\sqrt A/S^3)^{1/2}(1+F H/S)^{1/2}.                        \tag{8}
$$
第一项的指数为 $\nu+q-1$，第二项为 $2(\nu+\sigma)+q-2$，第三项为 $E_1/2$。小公因子 $\delta$ 带来的对数幂可由严格余量支付，其他首次方差项和大公因子次序同 476，得到 (2)。这里 (8) 估的是带 $G_0/F$ 的平方和，未将该比例用于任意不受原差式限制的系数。

## 6. 例子及复核

固定 $q=.5625$。下表是 (8) 最后一项的指数。

| $\nu$ | $\sigma$ | 476 | 本篇 |
|---:|---:|---:|---:|
| .435 | .160 | .00375 | $-.0125$ |
| .410 | .200 | .09625 | .0725 |
| .423 | .207 | .14025 | .1065 |

后两行对应 [446](446-six-remaining-right-factorizations-in-two-boxes.md) 的两组中心取 $XY$，右内列取近临界的 $D$，仍有正的缺口。本文没有删去这些点。

运行 `python -B -X utf8 collab/codex/check_487.py`。[程序](check_487.py) 核 94,172 个间距与几何行和、29,194 个限制差值块、40,000 对两列费用及表中参数。[AveragingRightQuotients.lean](AveragingRightQuotients.lean) 的 10 条局部定理以锁定的 Lean 4.36.0 和 Mathlib 通过，公理只涉及 `propext`、`Quot.sound`、`Classical.choice`。第 2 节谱输入和 (2) 并未形式化。
