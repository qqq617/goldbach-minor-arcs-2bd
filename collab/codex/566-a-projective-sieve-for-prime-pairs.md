# 素数对的射影大筛

## 1. 任意系数矩阵

取 [564](564-weighted-rows-on-primitive-directions.md) 的 $S,H,V,z_s,y_t$ 和 $\sum^*$，正权 $P$ 取 [520](520-a-fourier-sign-with-positive-ray-sums.md)。两张素数表现在可以相交。若 $S H\le C\le S^2$，则对任何与 $(c,x)$ 无关的复系数矩阵有
$$
 \boxed{\displaystyle
     \sum_{c,x}^* P(R_C)
         \left|\sum_{s\ne t} a_{st}z_s(c,x)y_t(c,x)\right|^2
         \lesssim (C^2 V+S^4) H^2 \sum_{s\ne t}|a_{st}|^2 .}        \tag{1}
$$
特别地，若只保留某种素数对，右边只按保留的系数计。对角 $s=t$ 不在本式中，其有限斜率均值可以非零。

独立均匀地给所有素数染两色。保留 $s$ 在第一色、$t$ 在第二色的项，其和的期望是原和的 $1/4$。由 Cauchy，证明两张表不交时的 (1) 即够。再按 $s t$ 切成 $O(1/\delta)$ 个区间，各有
$$
                    R\le s t\le e^\delta R,\qquad S^2\le R\le4S^2
$$
其中 $\delta\in(0,.1]$ 稍后固定。用二次范数的三角不等式合计，各端点只分给一块。以下在一块内按齐次性取 $\|a\|_2\le1$。令
$$
      D=\frac{R^2}{C V},\qquad Q_T(a)=
      \sum^*P(R_T)\left|\sum a_{st}z_s y_t\right|^2,\qquad
                    Q_T^*=\sup_{\|a\|_2\le1}Q_T(a)
$$
上确界也仅过该块。$T=C,D$ 均在 $[S H,16 S^2]$，设 $\mathcal B_T=(T^2 V+S^4)H^2$，则
$$
                 \frac C D\mathcal B_D\ll \mathcal B_C.              \tag{2}
$$
确实 $C D V=R^2$，故 $(C/D)(D^2 V+R^2)=C^2 V+R^2$。

## 2. 重合与容斥

对两个矩阵 $a,b$ 写
$$
     \mathscr D(a,b)=
        \sum_{s\ne s',\ t\ne t'} a_{st}\overline{b_{s't'}}
                         z_s y_t \overline{z_{s'}y_{t'}} .
$$
这是逐个方向的函数。对 $\|a\|_2,\|b\|_2\le1$ 有
$$
 \begin{aligned}
    \left|Q_T(a)-\sum^*P(R_T)\mathscr D(a,a)\right|
                                 &\lesssim\mathcal B_T,\\
    \sum^*P(R_T)|\mathscr D(a,b)|&\le Q_T^*+O_\epsilon(S^\epsilon\mathcal B_T).
 \end{aligned}                                                       \tag{3}
$$
完整乘积减去共用 $s$ 的各行、减去共用 $t$ 的各列、加回完全相同的位置，即得到 $\mathscr D$。各行和列在取绝对值以后用 Cauchy 和 [565 式 (1)](565-a-repeated-prime-at-the-triple-scale.md)，完全相同位置用 564 式 (2)。完整乘积的绝对值合计用 Cauchy 得 $Q_T(a)^{1/2}Q_T(b)^{1/2}\le Q_T^*$，这里系数为 1，不含 $S^\epsilon$。

在 $\mathscr D(a,a)$ 的每一项，四枚素数都互异。令 $m=s t s't',\ v=m/R^2,\ D_m=vD$。将 520 式 (3) 用于四个有限斜率函数的乘积。原侧、对偶侧分别以 $P$ 替换 $P_m$，绝对误差的权至多是 $O(B_{C/S})$ 与 $O((C/D)B_{D/S})$。在两个 $T$ 上，564 式 (1) 次行给出的费用为
$$
           (T/S)^2 V S^2 H^2+V S^2 H^4\ll T^2 V H^2.
$$
这里 $T/S\ge H$。按 (2) 计入对偶前因子后，全部替换误差 $\lesssim\mathcal B_C$。

## 3. 比较同一块内的对偶长度

换长后，对偶侧提出 $C/D$，逐项权为 $v^{-1}P(R_D/v)$。因 $0\le\log v\le2\delta$，可用 [521 第 4 节](521-the-fourth-moment-on-primitive-directions.md) 的实变换。具体取固定光滑紧支 $\chi$ 在 $[0,2]$ 上恒为 1，令
$$
       G_z(t)=\chi(t)\left(\frac{e^{-\delta t}P(z e^{-\delta t})}{P(z)}-1\right).
$$
由 520 式 (2) 的导数界和两次分部积分，
$|\widehat G_z(\xi)|\le K\delta(1+|\xi|)^{-2}$，$K$ 为绝对常数。只在这里用实 Fourier 变量 $\xi$。把变换反演到 $t=(\log v)/\delta$，令
$$
        a^\pm_{st}=a_{st} e\!\left(\pm\xi\frac{\log(st/R)}{\delta}\right).
$$
则两张矩阵都仍在同一单位球内。用共同权 $P(R_D)$ 替代逐项权，提出 $C/D$ 以后的差恰为
$$
       \int_{\mathbb R}\sum^* P(R_D)\widehat G_{R_D}(\xi)
                                 \mathscr D(a^+,a^-)\,d\xi .
$$
因为第二个矩阵取共轭，两个实相位相加。由 (3) 右端的精确首项，差的绝对值至多 $K_1\delta Q_D^*+O_\epsilon(S^\epsilon\mathcal B_D)$，$K_1$ 与帽、矩阵、$\delta$ 和 $S$ 都无关。

换长等式中两个方向和相加为零。由 (2)、(3) 得
$$
          Q_C(a)+\frac C D Q_D(a)
            \le \frac C D K_1\delta Q_D^*+
                          O_\epsilon(S^\epsilon\mathcal B_C).
$$
取 $K_1\delta\le1/2$。在左边保持同一张矩阵取上确界，至少得到 $(C/D)Q_D^*$，也至少得到 $Q_C^*$。先吸收对偶项，再代回原式，便有 $Q_C^*\lesssim\mathcal B_C$。第 1 节的分块数现在是固定常数，证明 (1)。所有上确界均有限，因素数表有限且 $P$ 有可求和的尾部。

## 4. 复验

[程序](check_566.py) 用含非零二阶子式的矩阵核 465 个方向的行列分解。再用单项高斯射线权在 152,456 个方向上核变长、容斥修正及同一参考尺度的合计。最大绝对残差小于 $2\cdot10^{-12}$。[AProjectiveSieveForPrimePairs.lean](AProjectiveSieveForPrimePairs.lean) 的 8 条局部定理核尺度、颜色和吸收代数。运行 `python -B -X utf8 collab/codex/check_566.py`。射影换长、正权和 (1) 仍是书面证明。
