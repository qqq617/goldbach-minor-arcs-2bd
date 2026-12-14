# 一侧带标记时的中心除数权

## 1. 带记录的估计

固定 $C,J>0$，沿用 [488 第 1 节](488-primitive-roots-in-the-lattice-of-the-shift.md) 的 $M,N,F,X,L,Z$ 和 [489 第 1 节](489-minor-arcs-with-width-depending-on-both-labels.md) 的标签、$Y,w_a$。仍是每个充分大的整数 $A$。任取一组 $\mathscr R$ 中的素数，均 $\le\exp(L^{.47})$。记 $E(h)=\{p\in\mathscr R:p\mid h\}$，对每个有限子集给定复数 $\lambda_{j,k}(E)$。写
$$
    G_*(h)=\sum_{\substack{j,k\ge1,\ jk\le A^{.60}\\
                  (jk,A)=1,\ P^-(k)> Z,\ p\nmid k\ (p\in\mathscr R)}}
          \lambda_{j,k}(E(h))
       \left(\mathbf1_{jk\mid h}-\frac{\mathbf1_{j\mid h}}k\right),
        \qquad |\lambda_{j,k}(E)|\le L^C\tau(jk)^C .
$$
允许 $j$ 和 $k$ 有公因子，允许 $j$ 含记录中的素数。取 $K$ 充分大，在 [489 式 (1)](489-minor-arcs-with-width-depending-on-both-labels.md) 的书面输入下，
$$
 \boxed{\displaystyle
   \sum_{h\ge1} G_*(h)\sum_a w_a F(A-ah) \ll_{C,J,K} A L^{-J}.}       \tag{1}
$$
常数和起点也可依赖已选的固定段间隔，界对每段允许的素数区间和所列权一致。这给出 [488 式 (1)](488-primitive-roots-in-the-lattice-of-the-shift.md)，还允许记录权在每个 $j,k$ 上不同。$G_*$ 中的两个计数共用完全一样的记录权。

## 2. 先处理平方误差

写 $D=A/Y$，$h$ 只须取 $1\le h\le D$。如 [426 第 2 节](426-a-centered-divisor-sum-on-the-residue-classes-of-the-shift.md)，真项按 $jk\mid h$ 合计，中心按 $j\mid h$ 和 $k$ 的调和和合计，
$$
        |G_*(h)|\ll L^{O_C(1)}\tau(h)^{O_C(1)},\qquad
          \sum_{h\le D}|G_*(h)|^2\ll D L^{C_1}.
$$
$C_1$ 可取为只依赖 $C$ 的常数。令 $J_0>2J+C_1+6$，为这个精度取 489 式 (1) 的 $B,K$。再按 [490 第 3–5 节](490-positive-major-arcs-at-the-full-shift.md) 和 [491 式 (1)](491-the-output-coefficients-at-sparse-shift-characters.md) 选取 $\Phi_*$ 和 $u_\phi$，得到
$$
       \|C_F-H_u\|_2^2\ll AY L^{-J_0},\qquad
       \|C_F\|_2^2+\|H_u\|_2^2\ll_K AY L^{O_C(1)}.                   \tag{2}
$$
第二式用 489 第 2 节对原平方的绝对界。因此由 $D\cdot AY=A^2$，可在 (1) 中将 $C_F$ 换成 $H_u$，误差 $\ll A L^{-J-2}$。以下在 $B,K$ 选完以后截短记录。

对 $S\subseteq\mathscr R$ 定义 $r_S=\prod_{p\in S}p$ 和
$$
     c_{j,k}(S)=\sum_{E\subseteq S}(-1)^{|S|-|E|}\lambda_{j,k}(E).
$$
在 $G_*$ 中将 $\lambda_{j,k}(E(h))$ 换为
$\sum_{|S|\le H,\ r_S\mid h} c_{j,k}(S)$，$H=\lceil C_2\log L\rceil$，得到 $G_H$。若 $|E(h)|\le H$，两函数相同。其余位置个数
$$
       \le 2^{-H}\sum_{h\le D}2^{|E(h)|}\ll 2^{-H}D L .
$$
新系数不超过 $3^{|E(h)|}L^C\tau(jk)^C$，且 $3^{|E(h)|}\le\tau(h)^2$。因此用四次矩及上列个数估计，$\|G_*-G_H\|_2^2\ll 2^{-H/2} D L^{O_C(1)}$。取 $C_2$ 充分大后，由 (2) 在配对时误差 $\ll A L^{-J-2}$。这一步在展开例外特征以前做，不乘 $|\Phi_*|$。截短以后
$$
      r_S\le \exp(H L^{.47})=A^{o(1)},\qquad
      \#\{S:|S|\le H\}=A^{o(1)}
$$
由唯一分解得到。

## 3. 对保留的特征逐个估计

在 $|\xi|\le64T$，$T=L^B$，对 [490 式 (3)](490-positive-major-arcs-at-the-full-shift.md) 中每个 $d\le T,\ g\mid d,\ (g,A)=1,\ Q=Ad/g,\ \chi\bmod Q$，有
$$
     \left|\sum_{1\le h\le D}
         \overline{\phi_{d,g,\chi}(h)}\,\mathrm e(\xi h/D)\,G_H(h)\right|
                          \ll D A^{-.016}.                           \tag{3}
$$
固定 $S,j,k$。按 $h=g m$，写
$$
      W=D/g,\quad j'=j/(j,g),\quad r'=r_S/(r_S,g),\quad l=[r',j'] .
$$
因 $(k,Qg r_S)=1$，有
$$
  r_S\mid h,\ j\mid h\iff l\mid m,\qquad
  r_S\mid h,\ jk\mid h\iff lk\mid m.                                \tag{4}
$$
第二个等价用了 $[r',j'k]=[r',j']k$，故不需 $(r',j')=1$。若 $k$ 包含了记录中的素数，这个等价通常失效，例如 $r'=3,j'=2,k=3$。正是为此在第 1 节排除该情形。

设 $\chi_1=\overline\chi$。除去归一化及系数，内和为
$$
   \chi_1(lk)\sum_{t\le W/(lk)}\chi_1(t)\mathrm e(\xi lkt/W)
     -\frac{\chi_1(l)}k
                 \sum_{t\le W/l}\chi_1(t)\mathrm e(\xi lt/W).          \tag{5}
$$
若 $(l,Q)>1$ 则为零。否则两个长度都 $\ge A^{.39}$，因为 $D=A^{1-o(1)}$，$g\le T$，$lk\le r_S jk\le A^{.60+o(1)}$。

* 若 $\chi_1$ 为主特征，按 $Q$ 的除数容斥，长度 $V$ 的和等于
$$
        \frac{\varphi(Q)}{Q}V\int_0^1\mathrm e(\xi t)\,dt
                  +O((1+|\xi|)\tau(Q)).
$$
   (5) 的两项主部相消。末端取整已包含在误差中。
* 若 $\chi_1$ 非主，用 [Heath-Brown, *Burgess’s Bounds for Character Sums*, 第 1 页式 (1)](https://arxiv.org/pdf/1203.5219v2#page=1)，取 $r=3$，不要求 $Q$ 无立方因子。分部求和给
$$
  \left|\sum_{t\le V}\chi_1(t)\mathrm e(\xi t/V)\right|
       \ll_\epsilon (1+|\xi|) V^{2/3}Q^{1/9+\epsilon}.
$$
   相对 $V$ 的指数至多 $1/9-.39/3+\epsilon+o(1)=-17/900+\epsilon+o(1)$，取 $\epsilon=.001$。

所以 (5) 均 $\ll A^{-.017}W/(lk)$。合计 $S,j,k$ 时，
$$
    \sum_{S,j,k}\frac{|c_{j,k}(S)|}{lk}
       \le A^{o(1)}\sum_{j,k\le A^{.60}}\frac{(j,g)}{jk}
       \le A^{o(1)}.
$$
这里的 $S$ 只取截短项，$g\le T$。计入归一化后得 (3)。

## 4. 配对与适用边界

每个 $\phi\in\Phi_*$ 都是 (3) 的至多 $L^{O_B(1)}$ 项的标准正交变基，且 $|\Phi_*|=A^{o(1)}$。用 [490 第 1 节](490-positive-major-arcs-at-the-full-shift.md) 定义，有 $\sup_{\phi,\xi}|u_\phi(\xi)|\le A L^{O_{B,C}(1)} C_K$，因为 $\sum_a |w_a|/a\ll_K1$。故由 (3)，
$$
      \left|\sum_{h\le D} H_u(h)G_H(h)\right|
          \le D^{-1} A^{1+o(1)}D A^{-.016}
          \ll A^{1-.015}.
$$
结合第 2 节得到 (1)。若要换 $jk$ 的上界为 $A^{2/3-\epsilon_0}$，其中 $\epsilon_0>0$ 固定，只须在 (5) 用长度 $\ge A^{1/3+\epsilon_0/2}$，相对节省改为依赖 $\epsilon_0$ 的固定正幂。没有使用 $A$ 的平均或 GRH。

本篇处理的是 $F(A-a h)$ 与 $G_*(h)$ 的和。要把它放到 [400 第 1 节](400-analytic-inputs-for-the-four-prime-remainder.md)，必须给定 $A-x$ 的小素因子，处理同时整除 $a,e$ 的素数，并在完整 $e$ 和上核对短中心。不能把 $a=1$ 代入 (1)。

## 5. 复验

`python -B -X utf8 collab/codex/check_492.py`。[程序](check_492.py) 查 9,984 个记录截短、3,600 个还原、28,465 个公倍数分支（17,318 个有重叠）、113,860 个整除样本及 500 个主特征周期。[MarkedCharacterCenter.lean](MarkedCharacterCenter.lean) 的 8 条局部定理与 490、491 合计 25 条，通过锁定的 Lean 4.36.0 与 Mathlib，公理仅限 `propext`、`Quot.sound`、`Classical.choice`。没有在 Lean 中证明 Burgess 界、路径估计或本篇的全称渐近式。
