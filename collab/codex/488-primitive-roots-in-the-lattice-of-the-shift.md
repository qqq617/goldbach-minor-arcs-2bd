# 平移量作格行列式时的原始根计数

## 1. 要比较的两个行列式

任务是 [第 400 篇所列的逐偶数余式](400-analytic-inputs-for-the-four-prime-remainder.md)。本篇起研究一项带额外条件的估计。设 $A$ 是逐个取定的充分大整数，$L=\log(2A)$，$P^-(1)=\infty$，$Z=\exp(L^{.24})$，$C$ 固定。设
$$
 A^{.12}\le M\le A^{.27},\qquad A/L^C\le X=MN\le A,\qquad
 F(x)=\sum_{mn=x}\alpha_m\beta_n ,
$$
两列分别支在 $[M,2M],[N,2N]$，只取 $(mn,A)=1,\ P^-(mn)>Z$，绝对值至多 $L^C$，所有非零配对都满足 $0<mn<A$。例如原窗中 $m$ 可以是指定的一枚左素数，$n$ 是其余左素数的积。

设 $\mathcal P_i$ 是 $K$ 个分开的小素数段，素数都小于 $Z$ 且不整除 $A$。$a$ 由每段选一枚相乘而得，$Y\le a\le4Y$，$e^{c L^{.1}}\le Y\le e^{C_K L^{.2}}$，$w_a$ 为有界权。希望对
$$
 C_F(h)=\sum_a w_a F(A-ah),\qquad
 G(h)=\sum_{\substack{jk\le A^{.60}\\(jk,A)=1}}\lambda_{j,k}
           \left(\mathbf1_{jk\mid h}-\frac{\mathbf1_{j\mid h}}{k}\right)
$$
证明对任意固定 $J$，段数 $K$ 充分大时有
$$
               \sum_{h\ge1} C_F(h) G(h) R(h)\ll_J A L^{-J}.           \tag{1}
$$
这里 $|\lambda_{j,k}|\le L^C\tau(jk)^C$，$k$ 的素因子都大于 $Z$，$R$ 是有界的小素数整除记录函数。以下各篇再给出段宽与记录范围。需注意 $a\mid A-x$ 是实质条件，(1) 对没有这些因子的 $A-x$ 暂无结论。本文只证下述根计数。

参照 [OpenAI, *The Poisson–Dirichlet Law for Prime Predecessors*, 第 3–4 节](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/paper.pdf)，后记作 P，版本为 `1581d4c` 中的 PDF，文件 Git 对象 `c46ae43eabf76a9c1cc53655414567ba4e5b60ae`。在 $\sum_h |C_F(h)|^2$ 中，若 $(a,b)=1$，令 $x=mn,\ z=rs$，则
$$
 x=A-ah,\quad z=A-bh
   \quad\Longleftrightarrow\quad bmn-ars=A(b-a).                    \tag{2}
$$
由右向左时 $a\mid A-x,\ b\mid A-z$，$h$ 是唯一的正整数。取与 $A$ 互素的辅助积 $D\asymp d_0$。坐标 $P=(Dbm,s),\ Q=(Dar,n)$ 的行列式是 $AD(b-a)$。想把 $\det(P,Q)/(AD)$ 当小整数来用，必须保留 $A\mid\det(P,Q)$。P 的平移为 1，本文不直接套用其定理 3.1。

## 2. 只在根上限制普通原始性

对 $\lambda\bmod A$ 取定向格
$$
       \Lambda_\lambda=\{(u,v)\in\mathbb Z^2:v\equiv\lambda u\bmod A\}.
$$
其余体积为 $A$。称一个向量在格中原始，若它在该格的一组整基下的两坐标互素。根 $P=(u,v)$ 另要求 $(u,v)=1,\ (u,A)=1$。这时 $\lambda=v\bar u\bmod A$ 唯一，$A\mid\det(P,Q)$ 等价于 $Q\in\Lambda_\lambda$。令
$$
      c\equiv-A\bar v\bmod u,\qquad 0\le c<u,\qquad d=(A+cv)/u,
      \qquad g=\begin{pmatrix}u&c\\v&d\end{pmatrix},\qquad r=c/u.    \tag{3}
$$
第二列属于 $\Lambda_\lambda$。两列行列式为 $A$，故给出整基。任意 $Q=(w,z)\in\Lambda_\lambda$ 的坐标为 $((dw-cz)/A,(uz-vw)/A)$。这也证明在整基变换下两点的行列式正好除以 $A$。

同一格内后续位置只要求**格中原始**。例如 $\lambda=0$ 时 $(2,A)$ 在 $\Lambda_0$ 中原始，偶数 $A$ 时它在 $\mathbb Z^2$ 中不原始。若位置第一坐标与 $A$ 互素，则两种原始性相同。所有中间位置都强加第一坐标与 $A$ 互素会增加一组没有计入模型的局部条件。以后的端点系数在不满足附加条件处取零。

## 3. 根的分布

设 $H=d_0Y,\ U=HM,\ V=N,\ 1\le H\le\exp(L^{.22})$。令 $S\le\exp(L^{.99})$ 平方自由且 $(S,A)=1$，$S=1$ 也允许。取任意区间 $I_1\subset[1,16], I_2\subset[1,2], I_3\subset[0,1]$，端点任意开闭。固定一对剩余类 $u_0,c_0\bmod S$，满足 $(u_0,c_0,S)=1$。对所有 $\lambda$ 合计，满足
$$
  (u/U,v/V,r)\in I_1\times I_2\times I_3,\qquad
               (u,c)\equiv(u_0,c_0)\pmod S
$$
的根数是
$$
 \boxed{\displaystyle
   \frac{C_A UV |I_1||I_2||I_3|}{S^2\prod_{p\mid S}(1-p^{-2})}
       +O(UV A^{-.10}),\qquad
      C_A=\frac1{\zeta(2)}\prod_{p\mid A}\frac p{p+1}.}               \tag{4}
$$
若剩余对不原始则计数为零。

**证明。** 固定 $u\in U I_1,\ u\equiv u_0\bmod S,\ (u,A)=1$。由 (3)，单位类 $v\bmod u$ 到 $c\bmod u$ 是双射，每个可用 $c$ 给出 $V|I_2|/u+O(1)$ 个 $v$。$c$ 须在 $u I_3\cap[0,u)$，满足 $(c,u)=1,\ c\equiv c_0\bmod S$。同时整除 $u,S$ 的素数不能整除 $c_0$，故容斥给出可用 $c$ 数
$$
      \frac{u|I_3|}{S} \sum_{\substack{l\mid u\\(l,S)=1}}
                  \frac{\mu(l)}l+O(\tau(u)).
$$
以上舍入合计 $O(U^2+V\log(2U))$。对 $u$ 的和用 $t\mid A,\ t\mid u$ 容斥 $(u,A)=1$。因 $([t,l],S)=1$，在 $U I_1$ 内数其倍数的一个固定类，得主项
$$
 \frac{UV |I_1||I_2||I_3|}{S^2}
       \sum_{t\mid A}\sum_{(l,S)=1}\frac{\mu(t)\mu(l)}{l[t,l]} .     \tag{5}
$$
计类误差 $O(V\tau(A)\log(2U))$，将 $l\le16U$ 延至无穷的误差 $O(V\tau(A))$，用了 $[t,l]\ge l$。局部因子在 $p\nmid AS$ 时为 $1-1/p^2$，在 $p\mid S$ 时为 1，在 $p\mid A$ 时为 $1-1/p-1/p^2+1/p^2=1-1/p$。这给出 (4)。确实 $A^{.12}\le U\le A^{.29}, V\ge A^{.70}$ 且 $\tau(A)=A^{o(1)}$。证毕。

所以在除以 $UV$ 后，用密度 $C_A$ 乘实盒体积，再对每个 $p\mid S$ 各自均匀抽取一条 $\mathbb P^1(\mathbb F_p)$ 的直线，就能计算以第一行核线为条件的根平均，绝对误差 $O(S^2 A^{-.10})$。这是因为每条核线对应 $p-1$ 个非零行向量，且不同素数的选择由中国剩余定理相乘。没有对 $\lambda$ 逐类要求均匀性。

## 4. 实坐标和分母

对 $z=(z_1,z_2)$ 写 $\tau_r(z)=z_1+r z_2$。格中位置 $g z$ 和它的补列比为
$$
     gz=\left(u\tau_r(z),\ v\tau_r(z)+\frac{A z_2}{u}\right),\qquad
     r_{gz}=\frac{\tau_r(w)}{\tau_r(z)}\pmod1,\quad \det(z,w)=1.      \tag{6}
$$
补列相差整数倍 $z$，故比值模 1 有定义。第二式对 $r$ 的导数是 $\tau_r(z)^{-2}$。在归一盒内 $1/16\le\tau_r(z)\le16$，并且
$$
  \frac{z'_2}{\tau_r(z')}-\frac{z_2}{\tau_r(z)}
          =\frac{\det(z,z')}{\tau_r(z)\tau_r(z')},\qquad
     |z_2|=\frac{|\det(P,gz)|}{A}\ll\frac{UV}{A}\le H .              \tag{7}
$$
于是 $|z_1|\ll H$。特别是 (6) 中 $A z_2/u$ 不能忽略。除以 $V$ 后该项的系数为 $A/(UV)\le L^C/H$，对 $v/V$ 的偏导仍为零，整个第二坐标对 $v/V$ 的偏导仍为 $\tau_r(z)$。第一坐标对 $u/U$ 也有同一下界。这给出后续切实盒所需的边界控制。

同一 $\Lambda_\lambda$ 在盒内至多有 $O(H)$ 个格中原始位置。若非空，取其中任一位置作基的第一列。第二个位置与之的行列式除以 $A$ 是 $O(H)$ 的整数，固定此数后解之间相差第一列的整数倍。第一坐标的范围只容许 $O(1)$ 个倍数。这里可以整格代替 P 第 3.3 节的一条斜率区间。

## 5. 复验

`python -B -X utf8 collab/codex/check_488.py`。[有限复算](check_488.py) 查 64,620 个坐标还原、24,722 个核线条件、17,559 个带端点的类计数和 19,188 个模平方自由数的非零行。[ShiftLatticeRoots.lean](ShiftLatticeRoots.lean) 的 10 条局部定理检查同余、行列式、实坐标变化、密度和指数，锁定 Lean 4.36.0 与 Mathlib 复编通过，公理限于 `propext`、`Classical.choice`、`Quot.sound`。计数误差的全称估计未形式化。(1) 仍需分别处理带符号路径和主弧。
