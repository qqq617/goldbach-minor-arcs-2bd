# 同时保留两份右因子和最小左素数

## 1. 六素数项的一次细分

取 [340 式 (10)](340-the-short-prime-and-the-upper-four-prime-range.md) 中的 $\mathcal V_6^{(340)}$，依次沿用 [329 式 (1)–(3)](329-the-entire-low-end-of-the-six-prime-range.md) 的整数窗、排序和真素数权、[319 第 1 节](319-the-right-divisor-in-the-lower-six-prime-range.md) 的第一种分解。仍以 $L=\log(2A)$，$A$ 逐个取充分大的偶数。要求
$$
 \begin{gathered}
 n=P_xP_yP_zP_tP_uP_w\in(\lfloor A^{63/64}\rfloor,A-\lfloor A^{63/64}\rfloor),
 \quad \lfloor A^{111/256}\rfloor<b\le\lfloor\sqrt A\rfloor,\qquad
 1\le e\le\lfloor A^{1/16}\rfloor,\\
 b\ \text{为素数},\quad (nbe,A)=1,\qquad be>A^{.5495},\qquad
 D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be).
 \end{gathered}
$$
在已处理薄段后的物理格上取代表，左指数用 $\log n$ 归一，$\pi,\eta$ 分别为 $b,e$ 以 $A$ 为底的指数。本篇只需
$$
 \begin{gathered}
 .13835\le x\le y\le z\le t\le u\le w,\quad x+y+z+t+u+w=1,\quad
 .2495\le w\le .27118,\quad
 .52\le \nu=x+y+w\le q+.00021,\\
 .5495\le q=\pi+\eta\le .5625,\qquad \pi\le .5,\qquad \eta\le .0625 .
 \end{gathered}                                                       \tag{1}
$$
用原先 319 的 $T,B,C,Z$ 和精确整数端点，不因 (1) 放宽而向外移动边界。删去 $B\le0$ 的格及存在 $A^B\le j\le A^C,\ j\mid e$ 的部分。先完成这些整段估计。保留 $\mu(e)$ 在平方自由整数上的值，称大于 $Z=A^{.0305}$ 的素因子为大素因子。若仅有一枚，记为 $r$。若有两枚，取**较小**的一枚为 $r$。两种情形都令 $j=e/r$。有
$$
     j<A^B,\qquad r>Z,\qquad
     r\le A^{.03125}\quad\text{在两枚的情形}.                        \tag{2}
$$
确实两枚同时大于 $A^C$ 要求 $w<.21935$，已由 (1) 排除。两枚都小于 $A^B$ 时，319 第 5 节已证明不含这两枚乘积的每个除数都小于 $A^B$。

在 $j,r$ 上再取倍区间，只留有实际标签的格。记 $\xi=\log_A j,\ \rho=\eta-\xi$，以同一实际标签为代表，(1)、(2) 中的尺度允许一致 $o(1)$ 扰动。比较 $r$ 与 $j$ 中唯一的大素因子以及 $rj$ 的区间时按 319 第 3 节分离，保留 $r$ 的素性和 $(r,A)=1$。单枚时 $r>A^C$ 且 $j<A^B$ 即能保证无合格除数。两枚时检查 $j<A^B,\ r< P^+(j)$ 以及 $r P^+(j)>A^C$ 即可，这里 $P^+(j)$ 是最大素因子，余下的素因子都 $\le Z$。这是因为不同时含两枚的除数都 $\le j$，同时含两枚的除数都 $\ge rP^+(j)>A^B$。原右权用 $\mu(e)=-\mu(j)$。

**结论。** 在以下书面估计下，$\rho\le.037$ 的所有细格，包括两枚的全部情形，对每个固定 $J>0$ 有
$$
       \sum H_<(n,P_w)(\log b)\mu(e) D_{be}(n)\ll_J A L^{-J}.        \tag{3}
$$
对其余格，亦能在下述第二次平方后除去有任何相同素数标签的项。两次平方之间安排变量的启发来自 [Li 预印本第 2 节](https://arxiv.org/pdf/2611.29075#page=5) 所述双线性权做法。这里用随规模变动的平移 $A$，另把一枚左素数放到内列，并在第二次平方保留差商的同余。下面给出所需的估计，不调用该文固定余类的结论。

## 2. 差商与平方

取 $p=P_x,\ d=P_y P_w,\ m=n/(dp),\ l=bj$，各自的尺度记为 $B_1,D,M,P$，$R$ 为 $r$ 的尺度。置
$$
 \begin{gathered}
 N=DB_1,\qquad S=B_1 R^2,\qquad F=N/P,\qquad H=L^{C_0}PR^2/M,\\
 \sigma=x+2\rho,\qquad f=\nu-\pi-\xi=\nu-q+\rho,\qquad h=f+2q-1 .
 \end{gathered}                                                       \tag{4}
$$
$S,F,H$ 的指数分别为 $\sigma,f,h$。由 $j<A^B$ 及 319 式 (8)，有
$$
 .0305\le\rho\le.0625,\quad .0303\le f\le\rho+.00021,\quad
 .1293\le h\le.18771,\quad 1.5(\nu+\rho)-1<-.062 .                  \tag{5}
$$
左积 $N$ 中的素数均大于 $F,R$ 固定幂。

以 $l,m$ 为外列作 Cauchy，$l$ 中的 $b$ 唯一。与 [329 式 (7)](329-the-entire-low-end-of-the-six-prime-range.md) 相同，但去掉辅助素数和相应的余类分组。需要的方差上界为 $MN^2 L^{-J}/P$，$J$ 可任意加大。$l,m$ 放宽至非负光滑大权，仍有 $(l,A)=1$。写两份左积为 $c,dp$，右因子为 $r_1,r_2$，以下简写 $u_1=r_1,\ v=r_2$。

* [009 第 2 节](moments/009-including-the-mobius-divisor-in-the-inner-sum.md) 的完整周期分解及 329 第 4 节适用。两右因子不同时用 $P/N\lesssim A^{-.0303}$ 及 $P_w$ 上的 Siegel–Walfisz。相同时，真计数和周期相容对只需数 $dp\equiv c\bmod l r_1$，相对费用 $\lesssim R^{-1}+F^{-1}$。双中心和混合项减均值的费用分别 $\lesssim 1/M,\ R\sqrt{NR}/M$，后者正由 (5) 控制。这里及下文 $\lesssim$ 容许任意小固定幂。完整周期的小导子估计另按所需的对数精度使用。
* 真乘积减真周期可要求 $(c,dp)=1$。有共同素数时同余 $dp\equiv c\bmod l$ 另带该素数的整除条件，且它与 $l$ 互素。相对费用 $\lesssim F^{-1}+A^{-.13835}$。所以 $c-dp\ne0$。令
$$
          c-dp=\pm l\delta g,\qquad
          \delta\mid A^\infty,\quad (g,A)=1,\quad g>0 .
$$
可去掉 $\delta>A^{.0001}$ 及 $(g,u_1v)>1$，相对费用 $\lesssim F^{-1}+A^{-.0001}+R^{-1}$。真项先固定 $m,c$，从非零的 $A-mc$ 选除数 $l,u_1$，然后分别数模 $l\delta$ 或模 $l u_1$ 的第二左积，再从非零的 $A-mdp$ 选 $v$。$v\mid g$ 时交换两份。周期中同样计数，乘 $M/(l u_1 v)$ 后按倒数合计。$\delta$ 的选择数为 $A^{o(1)}$，见 [277 第 3 节](277-the-full-modulus-and-a-left-prime-in-the-second-square.md)。
* 展开 $(l,A)=1$ 为 $\sum_{t'\mid(l,A)}\mu(t')$。对 $\delta,t'$、符号和 $g\asymp G\ll F/\delta$ 分别估计。对两个不同的右素数，可对全体素数独立二染色，要求 $u_1$ 为第一色、$v$ 为第二色，取期望并乘 4 即还原。单位条件由 $(c,dp)=1$、左右素数大小和染色保证。$m$ 上 Poisson 的有理相位由 [284 式 (5)](284-the-balanced-three-prime-window.md) 给出，取一符号为
$$
             {\rm e}_{cv}(A\delta g h_1\overline{dp u_1}).
$$
另一符号作共轭。提出 $M/(PR^2)$，剩余非零频之和的目标为 $N^2 R^2 L^{-J}$。先分离 $h_1/H$ 得光滑帽，再在 $p,u_1,v$ 上分部求和及有限 Fourier 分离。$l/P$ 关于 $p$ 单调，归一化的 $u_1/R,v/R$ 在固定紧区间，实相位参数 $AH/(NPR^2)$ 只为对数幂。于是各混合总变差与分离代价如 284 第 4 节，不需 $F/G$ 因子。保留的权 $\lambda_{p,u_1,v}$ 不含 $c,d,g$。

在 $g,c,d$ 上 Cauchy，位置数 $O(GND)$。原本 $d$ 是模 $g\delta t'$ 的单位。以全部余类的平方和覆盖指定的 $p$ 类，**仍保留 $dp\equiv c\bmod g$**。用非负光滑大权放宽 $c,d$，得到
$$
 \begin{aligned}
 \mathcal W_G={}&\sum_{\substack{g\asymp G\\(g,A)=1}}
 \sum_{(c,dg)=1} w_1(c/N)w_2(d/D)
 \sum_{i\bmod g\delta t'}
 \left|\sum_{\substack{p,u_1,v;\ (pu_1,c)=(v,d)=(u_1v,g)=1\\
                    p\equiv i\bmod g\delta t',\ dp\equiv c\bmod g}}
    \lambda_{p,u_1,v}\sum_{h_1\ne0}\psi(h_1/H)
          {\rm e}_{cv}(A\delta g h_1\overline{dpu_1})\right|^2,\\
 \mathcal D_G={}&\frac{N^4R^4}{GND}=\frac{D^2 B_1 S^2}{G}.
 \end{aligned}                                                        \tag{6}
$$
要估 $\mathcal W_G/\mathcal D_G$。$\lambda$ 可按有界权处理。其支撑保留素数、染色和与 $A$ 互素的条件。允许 $c$ 是 $v$ 的倍数，亦允许 $d$ 是 $u_1$ 的倍数。

## 3. 依两侧重合程度选择补全方向

写 $s=pu_1v,\ s'=p'u'_1v'$，以 $h_1,h_2$ 为两频率，记
$$
 \begin{gathered}
 m_1=(p u_1,p'u'_1),\quad m_2=(v,v'),\quad m_0=m_1m_2=(s,s'),\\
 Z_1=[p u_1,p'u'_1],\qquad W=[v,v'],\quad
 (Z_1,W)=1,\quad Z_1 W=ss'/m_0,\qquad
                 k=(h_1 s'-h_2 s)/m_0 .
 \end{gathered}
$$
中括号为最小公倍数。展开 (6) 后 $g\delta t'\mid p-p'$，且 $(g,Z_1W)=1$。相位合为
$$
            {\rm e}_{cW}(A\delta g k\overline{d Z_1}),\qquad
                (dZ_1,cW)=1,\quad (c,g)=1,\quad dp\equiv c\bmod g . \tag{7}
$$
$k=0$ 时每对 $s,s'$ 至多 $O(Hm_0/S)$ 组，因非零解是 $(s/m_0,s'/m_0)$ 的非零倍数。用 $\sum_{s,s'\ll S}(s,s')\lesssim S^2$、表示数有界以及每个 $c$ 的 $d$ 至多 $O(D/G)$ 个，除以 $\mathcal D_G$ 得
$$
        \lesssim GH/S,\qquad
       f+h-\sigma=2\nu-1-x=y+w-z-t-u\le-.02034.                     \tag{8}
$$
最后用 $t+u\ge 2(1-w)/5$。

设 $k\ne0$。记 $S(a,b;l)=\sum_{y\bmod l}^*{\rm e}_l(a\bar y+by)$。

* $m_2\ge m_1$ 时固定 $c$，数 $d\equiv c\bar p\bmod g$，模 $cW$ 上令 $d\equiv g b_0$。Poisson 给
$$
 \frac{D}{g cW}\sum_{j_1\in\mathbb Z}
  \widehat w_2\left(\frac{j_1 D}{g cW}\right)
  {\rm e}_g(j_1\overline{p W})\, S(A\delta k\overline{Z_1},j_1;cW).
                                                                         \tag{9}
$$
这是因为 $d/(gcW)\equiv b_0/(cW)+\overline{pW}/g\bmod1$。
* $m_1>m_2$ 时先互反，取出 $\mathrm e(A\delta g k/(d Z_1 cW))$，留下 $\mathrm e_{dZ_1}(-A\delta g k\overline{cW})$。固定 $(d,gW)=1$，在 $c\equiv dp\bmod g,\ c\equiv g b_0\bmod dZ_1$ 上补全。结果为
$$
 \frac{N}{g dZ_1}\sum_{j_1\in\mathbb Z}
  \widehat w_{1,*}\left(\frac{j_1 N}{g dZ_1}\right)
  {\rm e}_g(j_1 p\overline{Z_1})\, S(-A\delta k\overline W,j_1;dZ_1).
                                                                        \tag{10}
$$
其中 $w_{1,*}(v_0)=w_1(v_0){\rm e}(A\delta g k/(d Z_1 N v_0 W))$。实相位参数 $\ll A\delta G H/(N^2R^2)\ll_{\log}1$，各归一化变量上的有限阶导数只费对数幂。两式中模 1 的相位均取 1。

固定重合模式，$p=p'$ 记为 $i_0=1$，否则 $i_0=0$。位置 $(g,s,s')$ 总数
$$
                  \lesssim G^{i_0} S^2/m_0                            \tag{11}
$$
用 $p\ne p'$ 时 $g\mid p-p'$ 即得。因 $G\ll F\ll B_1$，总是 $\lesssim S^2$。$j_1=0$ 时取 Ramanujan 和界，按 $c$ 求和用 $\sum_{c\asymp N}(A\delta k,cW)/(cW)\lesssim1$，按 $d$ 求和同理。相对费用 $\lesssim H^2/D$，指数 $2h-\nu+x\le-.0415$。

## 4. 指标重合与小右素数

令 $m_+=\max(m_1,m_2),\ m_-=\min(m_1,m_2)$。现在 $k j_1\ne0$，分开符号及二进尺度 $|j_1|\asymp J_1,\ |k|\asymp K$，有
$$
        J_1\lesssim J_*=GS/m_+,\qquad K\ll K_*=HS/m_0 .
$$
$J_1$ 超出常数倍时沿用快速衰减。合并 $k$ 上的两频权成 $b_{\delta |k|}$，其余指标补零。则
$$
          \|b\|_2^2\ll H^2(1+Hm_0/S)(1/H+K/K_*) .                    \tag{12}
$$
固定 $h_1$ 后有 $O(1+K m_0/S)$ 个 $h_2$，固定 $k$ 的解沿 $(s/m_0,s'/m_0)$ 前进。这同时包括 $s=s'$。

对 (9) 用 $a_0\mid g$ 容斥 $(c,g)=1$，令 $c=a_0 c'$，对 (10) 以同法展开 $(d,g)=1$。所得层 $Q=a_0 Z_1 W$ 素于 $A$，两尖点参数在 (9) 为 $(Z_1,a_0 W)$，在 (10) 为 $(W,a_0 Z_1)$，各对互素。相应的外因子是 $D\sqrt{Z_1}/g$ 或 $N\sqrt W/g$，皆为
$$
          \asymp NR/(G\sqrt{m_-}) .
$$
在每个块按 [277 式 (11)–(12)](277-the-full-modulus-and-a-left-prime-in-the-second-square.md) 分离光滑变量。Bessel 参数 $X$ 满足
$$
   X^2\asymp_{\log} (\delta G/F)(J_1/J_*)(K/K_*).
$$
例如 (9) 直接用 $A\delta J_1 K/(Z_1 N^2 W^2)$。由 (5)、(8) 得
$$
 J_*/Q\ll Gm_-/S,\qquad \delta K_*/Q\ll\delta H/S,\qquad
          (HS)^{2\theta}\lesssim H,\qquad \theta=7/64 .
$$
前两个比值均有幂节省。用 277 式 (11) 及 [001 式 (1)](moments/001-a-fixed-index-and-the-fourth-moment-of-the-short-sum.md) 中较好的界，$j_1$ 的系数允许单位相位。小 $J_1$ 的 $(J_*/J_1)^\theta$ 用 $\sqrt{J_1}$ 支付，小 $K$ 的 $(K_*/K)^\theta$ 用 (12) 及 $K_*^{2\theta}\lesssim H$ 支付。再以 (11) 计数并除以 $\mathcal D_G$。$G^{i_0+1/2}(F/(\delta G))^\theta\lesssim F^{i_0+1/2}$，所以每个模式的相对费用至多
$$
 \boxed{\displaystyle
 \lesssim A^{E_0}\frac{F^{i_0}}{m_0^{3/2}}\sqrt{1+Hm_0/S}
 \min\left\{ A^\theta,\
   A^{\theta/2}(1+\sqrt A\,m_0/S^2)^{1/4}
     (1+F^2 m_-/m_+)^{1/4}\right\},\qquad
 E_0=q+f/2+3\sigma/2-1 .}                                           \tag{13}
$$
确实归一化后的首因子在 $m_0=1$ 处为 $RH\sqrt{FS}/D$。这里的 $A^\varepsilon$ 损失可任意小，但在临界点不可直接忽略。

注意到
$$
 -2E_0=(z+t+u-3x)+(.5-\pi)+8(.0625-\eta)+7\xi
      \ge \tfrac34(1-w-5x)+7(.0625-\rho)\ge0.                               \tag{14}
$$
这里用 $3(y-x)\le z+t+u-3x$。将 (13) 写成指数，$a=\log_A m_0$，$b_0=|\log_A m_1-\log_A m_2|$。下表的数值有统一余量。

| 位置 | 在 $E_0$ 上增加的指数 | 合计上界 |
| --- | --- | --- |
| $p=p'$ | $f-3a/2+(h-\sigma+a)_+/2+\theta$，$a\ge x$ | $-.004$ |
| 只共有两枚右素数 | $-3\rho+(h-\sigma+2\rho)_+/2+\theta$ | $-.04$ |
| 只共有一枚右素数 | $-3\rho/2+\theta/2+(.5-2\sigma+\rho)_+/4+(2f-\rho)_+/4$ | $-.014$ |
| 无共有且 $\rho\le.037$ | $\theta/2+(.5-2\sigma)_+/4+f/2$ | $-.0008$ |

前两行代入 $h\le\rho+.12521$，第一行的 $a$ 取 $x$ 已足够。第三行有 $h-\sigma+\rho\le-.01314,\ b_0=\rho$。末行用 (14) 和 $f\le\rho+.00021$，所得上界在 $\rho=.037,\ x=(1-w)/5,\ w=.27118$ 达到最大。这样 (8)–(13) 在表内均省固定幂，按 (6) 及第一次平方还原便得 (3)。

## 5. 尚需处理的位置

仍按 340 式 (10) 的顺序，保留 (2) 中仅有一枚大素因子的格且 $\rho>.037$，所得记为 $\mathcal V_6^{(341)}$。仍取 319 的原 $5!$ 重数。书面规约为
$$
       I(A)=2\mathcal H_4^{(340)}(A)+
                  \mathcal V_6^{(341)}(A)/60+O(A L^{-1/2}).          \tag{15}
$$
过渡到 (6) 后只须估 $m_1=m_2=1$ 且 $j_1 k\ne0$ 的 (9)，有 $s,s'$ 互素，$W=vv'$，$g\mid p-p'$。目标为 (6) 中 $\mathcal D_G L^{-J}$，任意固定 $J$。例如 $x=y=z=t=u=.146,\ w=.27,\ \pi=.5,\ \eta=.0625,\ \xi=0$ 的形式尺度在 (14) 给等号。即使只保留 (13) 的首因子，在这样的边界还须另得节省。式 (15) 仍没有完成冻结命题。

## 6. 复验

在根目录运行 `python -B -X utf8 collab/codex/check_341.py`。[脚本](check_341.py) 以整数同余核对 186,880 组 (7) 和 747,520 组双向补全，含 133,968 组 $(c,W)(d,Z_1)>1$ 的原相位以及 39,424 组 $g>1$ 的原相位。另以小整数模型核对 4,212 个平方自由整数的选择规则及 825 组尺度的八种重合模式，其中 5,934 个位置落在第 4 节的表内。

[TwoRight.lean](TwoRight.lean) 在锁定的 Lean 4.36.0 和 Mathlib 上复编通过，8 条局部定理只用 `propext`、`Classical.choice`、`Quot.sound` 的子集。`two_right_main` 用排序所得的 $3/4$ 下界，只有 $x=y$ 时才可把 $z+t+u-3x$ 换为 $1-w-5x$。四个模式的连续实数界不依赖有限采样。完整周期、谱界和 (15) 仍属书面推导。
