# 第一盒中右侧的三个截点可以独立选择

## 1. 一个有位置的整数和

取 [531 第 1 节](531-only-one-right-pair-in-the-first-box.md) 的 I 型，沿用 $A,L,\pi,\eta,q,x,y,z,t$。本节的原和 $\mathcal T$ 先取四枚左真素数。定义
$$
   M_E(n)=\sum_{u\mid n,\ u\le E}\mu(u),\qquad
   B_E(n)=\sum_{u\mid n,\ u\le E}(\mu*\mu)(u) .
$$
三个实数截点可以分别选在
$$
 \boxed{\qquad A^{.00025}\le E_D,E_V\le A^{.01},\qquad
                A^{.00263}\le E_e\le A^{.01}.\qquad}                 \tag{1}
$$
在原格中将右素数 $b$ 和原 $\mu(e)$ 换成正整数 $D,V,e$，
$$
 \begin{gathered}
 b=D V,\quad .19720\le\log_A D\le.20030,\quad
                      .29965\le\log_A V\le.30280,\\
        \boxed{\qquad M_{E_D}(D) M_{E_V}(V) B_{E_e}(e).\qquad}        \tag{2}
 \end{gathered}
$$
保持原 $b,e$ 的整数区间及 $(be,A)=1$，不要求三列彼此互素。保留原积 $n$、$(\log v_{\rm left})(\log b)$ 和
$D_{be}(n)=\mathbf1_{be\mid A-n}-\mathbf1_{(n,be)=1}/\varphi(be)$，其中 $v_{\rm left}$ 按原槽复原。

右侧取 (2)，左侧每槽 $W$ 独立地取
$$
 \begin{aligned}
    W=\lambda u,\qquad
    H_0(\lambda)&=\mu(\lambda)
       \mathbf1_{P^+(\lambda)\le z_0,\ \omega(\lambda)<K},\qquad
         H_0(1)=1,\\
   z_0&=\exp(L/\log^2(2L)),\qquad K=\lceil C_*\log(2L)\rceil .
 \end{aligned}                                                       \tag{3}
$$
$\omega$ 计不同素因子，$u$ 为自由正整数，$C_*$ 随所需精度选足。去掉 $(n,A)=1$。用 $I_4$ 记四槽和，$I_5$ 记把 $T$ 改成带位置的两槽 $T_1,T_2>A^{.1484}$ 后的和，仍按 $T=T_1T_2$ 取原区间。对任意固定 $J>0$，在 [447](447-ordered-integer-slots-with-one-joint-cutoff.md)、[448](448-integer-rectangles-on-both-sides-of-the-two-boxes.md)、[484](484-the-short-prime-with-an-arbitrary-right-weight.md)、531 和下文所用书面输入下，逐个充分大的偶数 $A$ 有
$$
       \boxed{\quad\mathcal T=I_4-\tfrac12 I_5+O_J(A L^{-J}).\quad} \tag{4}
$$
特别是 (2) 前的符号为正。这里没有保留 $036,445$，没有对 $D V$ 加粗糙条件。若左边仍为真素数，则直接用 (2) 换右权已经足够，不需 (3) 和五槽修正。

## 2. 先合回一项

暂时仍取左真素数。允许 $Z,T$ 各为一枚或两枚指数至少 $.1336$ 的真素数，组指数不变。取 447 第 2 节中正号定义的 $P_{56},P_{036},P_{445}$。此时 $e$ 权是 $\beta_\omega=B_{A^{.003}}$。[530 第 4 节](530-a-left-prime-with-one-right-factor-removes-036.md) 只在 $X,T$ 上取短积，[531 第 2 节](531-only-one-right-pair-in-the-first-box.md) 只在 $Y$ 上取短积，因此两者都允许这些拆法和该 $e$ 权。特别是 $T$ 拆开时 530 的 $U$ 有三枚，$f<.011<.1336$。所以
$$
                       P_{036},P_{445}\ll_J A L^{-J}.
$$
由 447 式 (3)、(5) 和该文末项截断比较，
$$
      \mathcal T=P_{56}+O_J(A L^{-J})
                =\mathcal R_{56}+O_J(A L^{-J}).                    \tag{5}
$$
实际 $\mathcal R_{56}$ 由第一行 $P_{56}+P_{036}+P_{445}$ 得到。用 531 式 (2) 直接得到的负号对应 $\mu(e)$ 及 $e=jP$，这里用的是 $B_{A^{.003}}$。

具体写 $\mathcal R_{56}$ 的三组整数为
$$
 D=d_0D',\quad V=v_0V',\quad e=j i,\qquad
   \mu(d_0)\mu(v_0)(\mu*\mu)(j),\qquad d_0 v_0 j\le A^{.003}.
$$
短因子可能和自己槽内的长因子有公因子。以下先在这组联合截断内确定可保留的支集。

## 3. 三种移动

记 $(d,v,a,r,c)=\log_A(D,V,d_0,v_0,j)$ 为格代表，$v=\pi-d$。取 $\epsilon=.00001$。下列三个条件可以同时保留，
$$
 \boxed{\quad
    1-x-5y/2-\epsilon<d-a,\qquad
    d+r<\pi-t+\epsilon,\qquad
    y+v+a+c<q+\epsilon .\quad}                                     \tag{6}
$$
这些是整格条件。每次移动之前都先按 [306 第 4 节](306-three-right-groups-in-the-high-range.md) 分离原乘积窗和短因子的整数比较。选定的三组分列中，任一组内部的表示重数均为固定除数幂。证明对额外加上或去掉 (1) 中每个短因子的区间截断一样成立。

* 让 $d_0$ 到公共模数，取 $U=XY$，标记 $Y$，$l=d_0Ve$，内列 $D'$。此时 $.0416\le f=x+y+d-a-q\le.048,\ .1664\le h\le.173$。[471 式 (1)](471-two-restricted-projections-for-a-long-right-column.md) 与 [470 式 (1)](470-the-refined-dilation-window-for-four-prime-cells.md) 仍取 $\alpha=.018$，第一范围给 $2\alpha<f$、$q+f+\alpha<2/3$，第二范围代入 $4\alpha<h,\ 7y/25+\alpha<h$。其余上界按 531 第 3 节，唯一未定的 $q+f+3y/2$ 即 $x+5y/2+d-a$。若第一条件失败，这项至多 $1-\epsilon$。
* 把 $v_0$ 从公共模数拿出。取 $U=T,\ l=V',\ r_0=e,\ s_0=D v_0$，$\beta=t+\eta,\ \sigma=d+r\le.2033$。[307 式 (3)](307-triples-through-17-over-32.md) 对合数内除数适用。此处不需 389 的平方自由谱界。具体地按 417 的单位解放大，右内列先合为 $r_0s_0$，$f_*=\beta+\sigma-q=t-v+r$，若第二条件失败则 $f_*\ge\epsilon$。混合项用 $1.5(\beta+\sigma)-1<0$，完整周期只需 $V'/A^t\lesssim A^{-\epsilon}$ 和 $T$ 中一枚真素数。$\delta$ 为两份内列的公因子，保留 $\delta\le L^{O(1)}$。若 $s_0$ 与 $r_0$ 有小公因子，按固定分配 $d_i=(s_{0,i},\delta)$，$\delta/d_i\mid r_{0,i}$，把两列分别除以 $d_i,\delta/d_i$，仍在内权保留 $(s_{0,i}/d_i,\delta/d_i)=1$。两份约去 $\delta$ 后的互素条件由新模数和被取逆列的互素条件保留。由此得到 [389 第 2 节](389-a-squarefree-inner-group-without-the-fixed-moment-loss.md) 的第二平方，所有尺度扰动至多为对数幂。用 307 式 (2) 的一般合数重数界。此时 $t+q<1,\ 2\beta+\sigma<1,\ 2\beta+q+2\sigma<2$，并且
$$
             \beta+q+4\sigma+7/96+4(.25-\sigma)/3<1.88 .
$$
* 同时把 $d_0,j$ 放入内列。取 $U=Y,\ l=D'i$，内列为 $Vd_0 j$。由 $v+a+c\le.30580$，[528 式 (1)](528-the-integer-right-column-and-a-continuous-four-slot-region.md) 的后两条有固定余量。第三条件失败恰给 $f\ge\epsilon$。

将 (6) 的第一、二式以及第二、三式分别相加可得
$$
 \boxed{\begin{aligned}
 a+r&<x+5y/2+\pi-t-1+2\epsilon\le .000245,\\
 a+r+c&<q-y-t+2\epsilon\le .00262,\qquad
           q-a-r-c>y+t-2\epsilon\ge.55988 .
 \end{aligned}}                                                       \tag{7}
$$
因此可先在联合截断中再加 $d_0\le E_D,\ v_0\le E_V,\ j\le E_e$，误差任意对数精度。各端固定的正间距容纳格代表的 $o(1)$ 扰动。

## 4. 去掉联合截断，再换左列

在三个单独截点内，还有 $A^{.003}<d_0v_0 j\le A^{.03}$。把该乘积整体选作右内列，取 $U=YT$，标记 $Y$，$l=D'V'i$。如 447 第 4 节，
$$
          .00040\le f=y+t+a+r+c-q\le.02770 .
$$
因而 $3f+2q-y\le.94815,\ q+5f/4+y/2\le.72715,\ q+f+3y/2\le.980275$。用 [417 式 (2)](417-a-marked-prime-in-any-short-product.md) 即可。这也解释了为何三个上端均可取 $.01$。合回后得到 (2)。若保留展开的整数标签，也可只取 (6) 的格。

最后按 448 第 2 节先在原右素数上以 $A^{.1336}$ 为粗糙阈值展开左槽，删除 $Z$ 的全部双素数修正及 $T$ 中较小因子不超过 $A^{.1484}$ 的双素数修正。此步仍使用 448 原来的整段及端带约定。对余下两项，将粗糙槽写回一枚或两枚真素数，用 (5) 及第 3–4 节，恢复粗糙槽。保留 $T_1,T_2$ 的有序位置和系数 $-1/2$。此时右边已有 (2)。如只保留 (6)，其中的左指数均指原槽或组的代表，先在原物理格选定，不按拆法改变。

在 448 第 3 节把左粗糙阈值降到 $z_0$ 时，改用 484 式 (1) 的第一行，因而无需给 $b$ 另加 $P^-(b)>z_0$。每次差额标出一枚 $(z_0,A^{.1336}]$ 中的左素数。$b$ 上两个槽合并为一列，$e$ 独立，各有固定除数幂包络，原比较先分离。若使用 (6)，还可将三个短因子先按格分开，右侧仍有两列。删重复、左槽与 $A$ 的公因子及容斥尾完全按 448，得到 (3)、(4)。这里右槽无须再和容斥因子取最小公倍数。

## 5. 复验

[程序](check_532.py) 核对 256 组右列移动、192 组截断外位置、1,350 组边界投影和 6,561 组符号。[ThreeIndependentRightCutoffs.lean](ThreeIndependentRightCutoffs.lean) 的 8 条定理核各移动的尺度、(7)、额外标签及符号。运行 `python -B -X utf8 collab/codex/check_532.py`。(4) 仍是解析规约，$I_4-\tfrac12 I_5$ 的估计待证。
