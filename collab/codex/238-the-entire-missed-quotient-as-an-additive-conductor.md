# 在第 232 篇的原配对上以整个未命中商作导子

直接使用 [232 式 (6)](232-translates-along-the-actual-pair-displacement.md) 的 \(\mathcal E_*,b_E,\sigma_E\)，保留原 Dirichlet GRH。这里 \(Q=v'=v+j\) 表示**整个未命中左商**。它平方自由、至少有三枚不同的素因子，每枚都大于固定的 \(A^\theta\)。由 [231 式 (1)](231-single-hits-with-two-marked-factors-at-the-other-end.md)，对充分大的 \(A\)
\[
 |j|\ge J_0=A^{.0745},\qquad Q,v\in I_a=[A/(3a),2A/(3a)],
 \qquad Q\le A^{.927}.
\]
只在平移检验上把 229 的指标再交上 \(I_a\)，记作 \(V_a\)。原位置有 \(V_a(v)=V(v)\)。对 \(h\bmod Q\) 取中心代表 \(\tilde h\)，置 \(F_E(h)=V_a(v+\tilde h j)\)。这张有限表满足
\[
 F_E(h)=0\text{ 若 }|\tilde h|>Q/|j|,\qquad
 F_E(0)=V(v),\qquad F_E(h)=0\text{ 若 }0<|\tilde h|\le M,          \tag{1}
\]
其中 \(M=\lfloor L/\ell^{2J+12}\rfloor\)。第一个零来自中央区间的长度 \(A/(3a)\le Q\)，最后一个零来自 232 的孤立性。

## 只在整个 \(Q\) 的满导子上写出精确恒等式

若两个不同素数 \(r,s\mid Q\) 同时满足 \(h\equiv1\bmod r,s\)，则 \(rs\mid v+\tilde h j\)。一旦该处命中，左商恰为两枚素数的乘积，只能等于 \(rs\)。但 \(Q\) 至少还有第三枚素因子，故 \(rs\le Q/3<A/(3a)\)。于是这个位置严格为零。单个 \(t\mid Q\) 也能给零，唯一须进一步处理的是可能本身成为命中因子的
\[
                  D_0=A^{.4445}<t\le T_a={2A\over3aD_0}.
\]
在这些素数上，再舍去总非负权 \(O(A^{.97})\) 的原配对，就足以作下列**同时**替换。给定任一 \(|h_0|\le M\)，在其模 \(Q\) 坐标中把任意非空一组素数坐标改为 1，所得位置 \(h\) 都满足 \(F_E(h)=0\)。

证明只须考虑仅替换一枚上述 \(t\) 且 \(h_0\ne1\)。写 \(d=Q/t\)，则 \(\tilde h=h_0+kd,\ kd\equiv1-h_0\bmod t\)。若 \(F_E(h)\ne0\)，由 (1) 得
\[
       0<|k|\le (Q/J_0+M)/d\le 2t/J_0 .
\]
这里 \(1-h_0\ne0\bmod t\)。固定 \(a,t,h_0\)，每个 \(k\) 只给 \(d\) 的一个模 \(t\) 剩余类，而 \(d\le2A/(3at)\)。故对所有 \(|h_0|\le M\)，可能的 \((a,Q)\) 个数至多
\[
 \ll {M\over J_0}\sum_a\sum_{t\le T_a}
                   t\left(1+{A\over a t^2}\right)
 \ll {M\over J_0}\left(A^{.074+.965}+AL\sum_a1/a\right).
\]
最后一步可对所有整数 \(t\) 求和，且 \(T_a\le A^{.4825}\)。每个 \((a,Q)\) 确定接收端右整数 \(A-aQ\) 和所属格，所有入边的总权至多 \(L^2\)，这是 231 式 (2) 的接收端边际。相乘后小于 \(O(A^{.97})\)。对 \(h_0=1\) 替换仍返回未命中端。记舍项后边集为 \(\mathcal E^\circ\)。

写 \({\rm e}(x)=\exp(2\pi i x)\)，\(u_t=(Q/t)\overline{Q/t}\bmod Q\)，逆元按模 \(t\) 取，\(\widehat F_E(k)=\sum_{h\bmod Q}F_E(h){\rm e}(-kh/Q)\)。把上段的坐标替换作容斥，逐边得到
\[
 F_E(h_0)=\frac1Q\sum_{\substack{k\bmod Q\\(k,Q)=1}}
    \widehat F_E(k){\rm e}(kh_0/Q)
       \prod_{t\mid Q,\ t\ {\rm prime}}
             \big(1-{\rm e}(k(1-h_0)u_t/Q)\big),\quad |h_0|\le M.  \tag{2}
\]
若 \(t\mid k\)，相应乘子恰为零。若 \(0<|h_0|\le M\)，左端严格为零。式 (2) 在 \(h_0=0\) 给出原命中位置的满导子表示，模数包含未命中商的全部素因子。

在缩小窗口的左侧整数上可以看到为何要处理单个坐标。取 \(A=30014,\ a=17\)，把大素因子下界暂取 11。此时 \(v=589=19\cdot31,\ j=6,\ Q=595=5\cdot7\cdot17\)。在 \(-2\le h\le2\) 只有 \(h=0\) 命中。只把模 17 的坐标改为 1 给 \(h=35\)，而 \(v+35j=799=17\cdot47\) 仍在中央区间。此处恰有 \(d=35,\ k=1,\ kd\equiv1\bmod17\)，属于上面计数的例外。这个有限例子检验了舍项条件。

## 在全部原配对上任选一段短的满导子频率

下一个近似式无需删去上节的配对。令 \(\Pi_Q\) 为模 \(Q\) 的有限傅里叶变换中仅留 \((k,Q)=1\) 的正交投影。对每个 \(d\mid Q,\ d>1\)，在 \(h\bmod Q/d\) 的同一类上有 \(d\) 个位置。(1) 给出一致界
\[
 \frac1d\sum_{h'\equiv h\bmod Q/d} F_E(h')
       \le \frac1d+\frac{2}{|j|}.
\]
对这些均值用 Möbius 容斥得到 \(\Pi_Q\)。因为 \(\omega(Q)\le1/\theta\)，所以
\[
 \|F_E-\Pi_Q F_E\|_\infty
            \ll_\theta A^{-\theta}+A^{-.0745}.                      \tag{3}
\]
这是对低导子投影整体的界。它使用了实际步长和中央支撑。

固定 \(0<\epsilon<1\) 和所需精度 \(C>0\)。取 \(w=M^{1-\epsilon},\ H=\lfloor Q/w\rfloor\)，再取仅依赖 \(\epsilon,C\) 的整数 \(m\)，使 \(2m\epsilon>C+3\)。每条边可独立任选中心 \(c_E\bmod Q\)。取
\[
 K_E(h)={\rm e}(c_E h/Q)
           \left|H^{-1}\sum_{l=0}^{H-1}{\rm e}(lh/Q)\right|^{2m},
 \qquad \widehat K_E(k)=\sum_{h\bmod Q}K_E(h){\rm e}(-kh/Q).
\]
有 \(K_E(0)=1,\ \sum|K_E|\ll_m w\)。核变换只支撑在 \(|k-c_E|_Q\le m(H-1)\)，\(\widehat K_E(k)\ge0\)，且 \(Q^{-1}\sum_k\widehat K_E(k)=1\)。几何和界给
\[
 \sum_{|\tilde h|>M}|K_E(h)|\ll_m w^{2m}M^{1-2m}
                              = M^{1-2m\epsilon}\ll_{\epsilon,C,J} L^{-C}.
\]
这用到了 \(M=L^{1-o(1)}\)。由 (1)，\(\sum_h K_E(h)F_E(-h)\) 与 \(V(v)\) 的差仅来自上述尾部。再用 (3) 和核的绝对值和换成 \(\Pi_Q F_E\)，固定幂节省足以支付 \(w\)。故对**每一条**原配对都有
\[
 V(v)=\frac1Q\!
       \sum_{\substack{(k,Q)=1\\ |k-c_E|_Q\le m(H-1)}}
              \widehat K_E(k)\widehat F_E(k)
                   +O_{\epsilon,C,J,B}(L^{-C}).                     \tag{4}
\]
频率窗占比 \(O_{\epsilon,C}(M^{-1+\epsilon})\)。例如 \(\epsilon=1/2\) 时只需 \(O(Q/\sqrt M)\) 个频率。所有频率的加性导子都等于真实 \(Q=v+j\)。另外，\(|\widehat F_E(k)|/Q\le 1/Q+2/|j|\)，\(\widehat K_E(k)\ll_m w\)。所以在 (4) 内每条边还能任意删去至多 \(A^{.073}\) 个指定频率，绝对误差为 \(O_m(wA^{-.0015})\)。

把 (4) 内的显式频率和（含 \(1/Q\)）记为 \(T_E\)。原配对总权 \(\ll AL^2\)，由源端边际及每个 \(A-x\) 至多有 14 枚 \(a\) 标记即得。令 \(S(A)\) 专指 232 式 (6) 的两份显式孤立命中质量之差，则对每个原偶数，一致于上述所有中心及删频选择，
\[
     \boxed{\displaystyle
       S(A)=\sum_{E\in\mathcal E_*}\sigma_E b_E\,T_E
                     +O_{\epsilon,C,J,B}(AL^{2-C}).}                \tag{5}
\]
可任取 \(C>3\)。固定 \(A,a,Q\) 时，接收端 \(A-aQ\) 的真实标记决定其符号，所有入边的源端都取相反符号。要在 (5) 中证明 \(o(A)\)，仍须在这些真实符号间作比较。局部表 \(F(h)={\bf1}_{h=0}\) 满足 (1) 且 \(\widehat F(k)=1\) 遍及所有频率，(4) 的归一化会保留它的中心值。频率窗缩短本身尚未给出两族总差的小量。[有限复算](check_233_238.py)
