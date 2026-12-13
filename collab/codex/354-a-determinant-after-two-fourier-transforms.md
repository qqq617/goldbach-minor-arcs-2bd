# 将周期列的第四矩写成行列式和

## 1. 方向与待证估计

在 [353 式 (5)、(15)](353-the-six-prime-range-after-the-signed-transform.md) 中，第一列的第四矩费用仍为 $G$，来源是在不同的 $g\mid p-p'$ 下分开求和。本篇开始尝试逐层估计。取 $Q\asymp S^2$ 平方自由，$Q$ 与 $g$ 互素，$(\lambda,g)=1$，$1\le g\lesssim Q^{1/8}$，$1\lesssim X\lesssim g\sqrt Q$。记 $\mathrm e(x)=e^{2\pi i x}$，$\mathrm e_m(y)=\mathrm e(y/m)$，$F_1,F_2$ 为正半轴固定紧区间的光滑帽，沿用 [348](348-fourth-moment-of-the-periodic-column.md) 的谱高、导数及 $\lesssim$ 约定。希望证明
$$
 \begin{gathered}
 c_N=\frac1X\sum_{ij=N} F_1(i/X)F_2(j/X)\,\mathrm e_g(\lambda(i+j)),\\
 \boxed{\displaystyle
       \sum_{f\ {\text{Maaß 尖点}},\ {\rm level}\ Q}
          \left|\sum_N c_N R_f^{(Q)}(N)\right|^2\lesssim1 .}         \tag{T}
 \end{gathered}
$$
这是目标。以下只证明变换恒等式及光滑性，单凭这些不推断 (T)。即使用 (T) 解决无缩放的第一列，还要处理第二列、接近临界等号的格及四素数项。

取 [005c 式 (1)](moments/005c-a-test-function-for-switching.md) 的同号几何核 $\Phi$，记本段的正模数为 $c\equiv0\bmod Q$，$Z=X^2/c$，此处可用 $Z\ge1$ 或 $Z$ 在 1 附近的固定紧区间。令 $W(x,j,y,l)$ 在四个正紧区间光滑，允许包括共轭和 Mellin 帽。研究的几何项是
$$
 \mathcal G_c=\frac1{X^2 c}
   \sum_{i,j,k,l\ge1} W(i/X,j/X,k/X,l/X)
      \mathrm e_g(\lambda(i+j-k-l))
      \Phi(4\pi\sqrt{i j k l}/c)\,S(ij,kl;c) .                     \tag{1}
$$
写 $S(B,C;c)=\sum_{\alpha\bmod c}^*\mathrm e_c(B\alpha+C\bar\alpha)$。$W$ 中允许有对 Bessel 自变量相对大小的光滑截断。

## 2. 整数行列式

对 $j,l$ 同时用 Poisson。给定 $\alpha$，两个新整数记作 $u\equiv\alpha i,\ v\equiv\bar\alpha k\bmod c$，定义
$$
 r=g u+\lambda c,\qquad s=g v-\lambda c,\qquad
 m=(rs-g^2 i k)/c
      =g^2(uv-ik)/c+\lambda g(v-u)-\lambda^2 c .                   \tag{2}
$$
特别有 $m\equiv-\lambda^2 c\bmod g$。设
$$
 x=i/X,\quad R=r/(gX),\quad S_1=s/(gX),\quad \mu=m/g^2,\qquad
                 y=(R S_1-\mu/Z)/x .
$$
在 (2) 中 $y=k/X$。记
$$
 \mathcal W_{Z,\mu,x}(R,S_1)=
 Z\int_{\mathbb R^2} W(x,J,y,L)\,
       \Phi(4\pi Z\sqrt{x y J L})\,
                     \mathrm e(Z(R J+S_1 L))\,dJ\,dL .             \tag{3}
$$
支撑外一律按零延拓，特别在 $y\le0$ 时为零。精确地，
$$
 \boxed{\displaystyle
 \mathcal G_c=X^{-2}\sum_{\alpha\bmod c}^{*}
   \sum_{\substack{i,k>0,\ u,v\in\mathbb Z\\
                    u\equiv\alpha i,\ v\equiv\bar\alpha k\bmod c}}
          \mathrm e_g(\lambda(i-k))\,
                      \mathcal W_{Z,\mu,x}(R,S_1).}                \tag{4}
$$
Poisson 的两个 $X$ 抵消 (1) 的 $X^2$，再用 $c Z=X^2$。将 $r,s$ 当作变量时，(3) 中 $y$ 必须随之变化。行列式为零的含义是 $rs=g^2 i k$，不同于 $uv=ik$。

## 3. 大 $Z$ 上只剩一个二次驻点

用 [005c 第 2 节](moments/005c-a-test-function-for-switching.md) 的渐近形式，对 $Z\ge1$ 给出
$$
 \left| (Z\partial_Z)^a\partial_\mu^b\partial_x^d
        \partial_R^e\partial_{S_1}^h
          \mathcal W_{Z,\mu,x}(R,S_1)\right|
    \lesssim_{a,b,d,e,h,D}(1+|R|+|S_1|+|\mu|)^{-D}.                \tag{5}
$$
所有阶都是固定的。特别是 $m$ 的自然长度是 $g^2$，并不随 $Z$ 放大。说明如下。

写两支相位为 $Z(R J+S_1 L\pm2\sqrt{x y J L})$，以 $\mathrm e$ 为单位，振幅上界 $Z^{1/2}$。$x,y,J,L$ 均在正紧区间内。当 $R,S_1$ 不同时在同号、远离零的固定紧区间中，或符号与所取支不匹配时，至少一个偏导数有下界 $\gg Z(1+|R|+|S_1|)$，可用光滑分区和任意多次分部积分。此处 $|\mu|=Z|R S_1-xy|$ 至多 $O(Z(1+|R|+|S_1|)^2)$，所有参数导数的多项式损失可吸收。

其余部分换 $a_1=|R|J,\ b_1=|S_1|L$，再以 $v_1=\sqrt{a_1/b_1}$ 代替 $a_1$。令
$$
         \kappa=\sqrt{1-\mu/(Z R S_1)}
                       =\sqrt{x y/(R S_1)}.
$$
它在正紧区间中。相位除去共同符号后成为
$$
 Z b_1(v_1^2+1-2\kappa v_1)
      =Z b_1(v_1-\kappa)^2+\frac{\mu b_1}{R S_1} .                 \tag{6}
$$
最后用 $w=\sqrt{b_1}(v_1-\kappa)$。此时振幅除去 $Z^{1/2}$，在 $w,b_1$ 和所列各参数上的导数至多 $\lesssim1$，因为 $|\mu|/Z$ 有界。参数导数打在第二相位上只多固定次 $1+|\mu|$；打在 $Z w^2$ 上可用 $w\partial_w/2$ 转移到振幅。先以 $b_1$ 分部积分取得任意次 $(1+|\mu|)^{-1}$ 衰减，再以 $w$ 的二阶导数判别法取得 $Z^{-1/2}$，证明 (5)。因此 (3) 对 $R,S_1$ 的二维 Fourier 变换也有同样的 Schwartz 估计，频率可按任意固定阶归一化求导。

这一做法在 (2) 的约束上求导。如果先对 $k/X$ 和两个 Fourier 变量分别粗略求导，既会失去 $m$ 的长度，也会使下一次 Poisson 所得频率长出 $Z$ 的幂。


## 4. 先数可逆比例，再约去公因子

对 (4) 固定 $i,k,u,v$。所求为模 $c$ 的单位 $\alpha$ 使
$$
             (u,k)\equiv\alpha(i,v)\pmod c .
$$
置 $D=(i,v,u,k,c),\ C=c/D$。将四个坐标均除以 $D$ 得两向量。若在模 $C$ 下它们都本原（即各向量的两个坐标与 $C$ 的最大公因数是 1），则有可逆比例当且仅当 $cD\mid uv-ik$，此时比例模 $C$ 唯一。证明是对每个 $\ell^j\Vert C$ 选第一向量的一个单位坐标解比例，再用行列式为零和第二向量本原。若有一向量不本原，因四坐标共同本原，比例不存在。每个单位比例从 $C$ 提升至 $c$ 恰有 $\varphi(c)/\varphi(C)$ 种。反过来，两向量除以 $D$ 后模 $C$ 都本原就已保证 $D$ 恰为公因数。

因而可对 $D\mid c$ 求和，再对两份本原条件分别作 Möbius 反演。用 $b,d\mid C$，写
$$
 \begin{gathered}
  i=D b I,\quad v=D b V,\quad u=D d U,\quad k=D d K,\\
  L_*=(C,bd),\qquad C_*=C/L_*,\qquad \Delta=D b d/L_* .
 \end{gathered}
$$
总权为 $\mu(b)\mu(d)\varphi(c)/\varphi(C)$，唯一剩下的模条件是 $UV\equiv IK\bmod C_*$。此步包括 $c$ 为高素数幂以及 $b,d$ 不互素的情况。约去的 $D$ 只取一次。设
$$
  r'=g U+\lambda C/d,\qquad s'=g V-\lambda C/b,\qquad
  M=(r's'-g^2 I K)/C_* .
$$
则 $r=D d r',\ s=D b s',\ m=\Delta M$，且 $M$ 是整数。更一般地，$M$ 整数时要保留
$$
 M=\frac{g^2(UV-IK)}{C_*}+
  \lambda g\left(\frac{L_*}d V-\frac{L_*}b U\right)
             -\frac{\lambda^2 C L_*}{bd}.                            \tag{7}
$$
$L_*$ 同时是 $b,d$ 的倍数。若 $(c,g)>1$，只有 $M$ 为整数未必能保证 $C_*\mid UV-IK$，必须要求第一项是 $g^2$ 的倍数。

## 5. 与 $g$ 互素的补全模数

本节要求 $(c,g)=1$，可先取 $g>1$。此时 $M$ 为整数已给出 (7) 的全部要求，$M\equiv-\lambda^2 c\bar\Delta\bmod g$。令
$$
      a=(r',I),\qquad a_0=(a,C_*),\quad a_1=a/a_0,\qquad
      c_0=C_*/a_0 .
$$
则 $a_1\mid M,\ (a_1,c_0)=1$，写 $M=a_1 m_1,\ I=a I_0,\ r'=a r_1$。当 $(c,g)=1$ 时 $r',s',a,M$ 都是模 $g$ 的单位，因而 $r',s',M$ 非零。换元后余下
$$
 \begin{gathered}
   r_1 s'-g^2 I_0 K=m_1 c_0,\quad (r_1,I_0)=1,\quad
   r_1\equiv r_*=\lambda C\overline{d a}\pmod g,\\
   m_1\equiv-\lambda^2 c\overline{\Delta a_1}\pmod g .
 \end{gathered}                                                       \tag{8}
$$
给定 $I_0>0,r_1,m_1$ 后，$s'\equiv m_1 c_0\overline{r_1}\bmod g^2 I_0$，此式已蕴含 $s'\equiv-\lambda C/b\bmod g$。反推得到 $U,V,K$ 且 (7) 满足。$K>0$ 由光滑权 $y>0$ 自动保证。这里不需要 $(I_0,g)=1$。

取 $\widehat{\mathcal W}(\xi,\eta)=\int_{\mathbb R^2}\mathcal W(R,S_1)\mathrm e(-\xi R-\eta S_1)\,dR\,dS_1$，令
$$
   L_1=g^3 I_0,\qquad
   \mathcal S_{r_*}(l,n m_1 c_0;L_1)=
        \sum_{\substack{j\bmod L_1\\(j,L_1)=1\\j\equiv r_*\bmod g}}
                  \mathrm e_{L_1}(l j+n m_1 c_0\bar j).
$$
式 (4) 中已提 $D,b,d$ 的权以后，对固定 $a,I_0,m_1$，原来包含 $X^{-2}$ 的 $r_1,s'$ 和等于
$$
 \boxed{\begin{aligned}
 &\frac{\mathrm e_g(\lambda D b a I_0)}{D^2 b d a\,g^3 I_0^2}
   \sum_{\substack{l,n\in\mathbb Z\\
      n\equiv\lambda^2 c\bar a\bmod g\\
      l\equiv-\lambda^2 c d\bar b\bmod g}}
       \mathcal S_{r_*}(l,n m_1 c_0;L_1)\,
      \widehat{\mathcal W}_{Z,\Delta a_1 m_1/g^2,D b a I_0/X}
          \left(\frac{l gX}{D d a L_1},\frac{n gX}{D b L_1}\right).
 \end{aligned}}                                                     \tag{9}
$$
对 $a$ 的求和只需原来可能的 $a$，亦可放宽至满足 $a\mid I,\ (a,g)=1$ 且 $a_1\mid M$ 的全部值，(8) 的本原条件强制 $a$ 为准确公因子。

**核对有限和。** 先固定 $r_1=j\bmod L_1$。$s'$ 在模 $L_1$ 有 $g$ 个候选，$K$ 由 (8) 给出。对 $s'$ 作 Poisson 后，第 $n$ 个 Fourier 模式在这些类上的和为
$$
 \sum_{s'\equiv m_1 c_0\bar j\bmod g^2 I_0}^{(\bmod L_1)}
   \mathrm e_{L_1}((n-\lambda D d j)s'+\lambda D d m_1 c_0).
$$
非零时 $n\equiv\lambda D d j\equiv\lambda^2 c\bar a\bmod g$。此时可把 $s'$ 换成模 $L_1$ 的 $m_1 c_0\bar j$，和恰为 $g\,\mathrm e_{L_1}(n m_1 c_0\bar j)$。再在 $r_1$ 上作 Poisson，得到所示 $\mathcal S$。以 $L_1/g$ 平移 $j$ 不改其单位性及模 $g$ 的类，逆元增量为 $-(L_1/g)\bar j^2\bmod L_1$。所以 $l\equiv n m_1 c_0\bar r_*^2\equiv-\lambda^2 c d\bar b\bmod g$。这一步已经给出完整的局部限制，不必另外选择平方根。前因子来自
$$
       \frac g{X^2 L_1^2}\,\frac{gX}{D d a}\,\frac{gX}{D b}.
$$
所有 Poisson 都在光滑且快速衰减的函数上进行，整数重排可先在 (4) 固定 $i,k$ 再取足够大的幂截断，由 (5) 控制尾部。

由 (5)，三个频率的长度为
$$
      |m_1|\lesssim \frac{g^2}{\Delta a_1},\qquad
      |n|\lesssim\frac{g^2}a,\qquad
      |l|\lesssim \frac{g^2 d}b .                                  \tag{10}
$$
它们均有固定单位余类。在 $D=b=d=a=1$ 的例子，$l,m_1$ 同属 $-\lambda^2 c\bmod g$，$n$ 属相反的类。每个指标只有 $O(g)$ 量级的候选。对 $I_0$ 求和仍有相位 $\mathrm e_g(\lambda D b a I_0)$，不能把 $\mathcal S$ 直接当成无约束的 Kloosterman 和。


## 6. 有限恒等式的检验

从根目录运行 `python -B -X utf8 collab/codex/check_354.py`。[脚本](check_354.py) 对 322,906 组坐标和模数比较了直接计数与第 4 节的两次容斥。有 1,256 组比例重数大于 1，43,010 组在仅检查行列式时会被错误计入。又对 (9) 的原有限和枚举 1,237,632 项，核对 1,344 组允许类的相位重数及 1,344 组其余类的完整消去，其中 288 组有 $g\mid I_0$。允许类按模整数直方图精确比较，消去类检查整周期平移。有限比较没有验证 (T)，也没有把 $(c,g)>1$ 的 (7) 当成已经处理。
