# 第一盒矩形：七素数项由已付低重数 Gram 吸收

延 [原矩形](2026-12-16-first-box-physical-schatten-rectangle.md)、[公共素数带](2026-12-16-first-box-physical-schatten-bands.md)、
[本原斜率格](2026-12-16-first-box-physical-schatten-lattice.md)、
[三重星](2026-12-16-first-box-physical-schatten-triple-star.md) 与 [六素数两单边](2026-12-16-first-box-physical-schatten-six-edges.md)。
这些已付所有 \(j\le6\)，总预算记 \(L=A^{o(1)}\mathcal V_4(1+H^2/S)\)。
这里吸收恰七枚右素数的两种布局（唯一重复素数位于相邻或相对两个角）。
充分条件只剩**八枚不同右素数的完整有号中心迹**。不是对八素数迹的估计，
也不是把七素数项独立界成 \(O(L)\)。

## 1. 同一包络与颜色

保留既定共同帽 \(T_s(c,x)\)。允许每个右素数乘一个模长 \(\le1\)
的复权（与 \(c\) 或物理位置无关），并固定原 \(s\nmid c\)。
对两组这样的权 \(\alpha,\beta\)，置
\[
   U_{\alpha,\beta}
       =\Pi_u\left[\sum_{s\ne t}\alpha_s\overline{\beta_t}
                           T_s\odot\overline{T_t}\right]\Pi_r
\]
在物理单位坐标取值；\(\Pi_v\) 为单位常数的补正交投影。
允许权在右素数子集上为零，故互异色类两表的逐元积和投影是其子类。
对所有 \(c\) 的矩阵族，记
\[
     \mathscr M=\sup_{\alpha,\beta}\sum_c\|U_{\alpha,\beta,c}\|_{S_4}^4,
     \qquad
     \mathscr D_8=\sup_{\alpha,\beta}|\text{这族矩阵的八素数有号迹项}|.
                                                                    \tag{1}
\]
两者有限；不在 \(\alpha,\beta\) 上引入独立位置权或人为挑选频率。
如需原帽的有限尾截断，可先按全有限频率写，尾再以任意高阶小量传递。

已付各布局的界可用于四角不同的此类有界色权：
频率桶、格、带和物理 Frobenius 计算只用统一帽与权包络。
有理重复时，原矩形 §2 的同一表平方收缩对混合权换为
两个不同投影谱行、列或单格的积，再用 Cauchy。
例如邻边相等固定 \(z\) 得 \(c^2\|P_1(z_u,:)\|_2\|P_2(z_u,:)\|_2\)，
对角相等得 \(c^2|P_1(z_u,z_r)P_2(z_u,z_r)|\)；
三标签合一及两边合一仍用相同桶与全能量。
任意交项以固定次数包含排除，既不假定正，也不要求不同角标签系数相等。

七素数型唯一重复的 \(p\) 用指定颜色，六单现角色用另外六个互异颜色；
取同一染色的迹再期望乘 \(7^7\)，恢复该布局。每角的频谱分母都不同，
且单现素数保证 \(\Delta\ne0\)，所以不把额外有理掩码插在矩阵中。
记重复 \(p\) 两角为 \(A_p,B_p\)，其各为 \(T_p\) 与另一个固定色类
聚合表的逐元积再投影，可含共轭与 \(p\) 权。余两角 \(C,D\)
各为两个不同色类的投影积，属于 (1) 的包络。

以下出现的堆叠二次能量，展开后最多六枚不同右素数：
两份 \(p,q\) 变量各在两个角出现；若 \(p=q\) 则同一素数出现四次。
其他四次出现都是单现色类的聚合，可有组内重复。
正式分割它们的精确相等型：若槽需相同素数，就共用素数变量；若需不同，
用额外独立染色精确恢复。有限个相等型和方向由各已付布局分别控制。
所有这类堆叠能量（含真正相等交项）因此 \(\lesssim L\)。
注意它们是堆叠后的完整投影矩阵二次能量，不是把 j≤6 每个同余模式
单独绝对相加。

## 2. 相邻七素数

适当循环/共轭后迹为 \(\sum_{c,p}\operatorname{Tr}(A_p B_p^* C D^*)\)
（共用的是列；共用行时转置）。设 \(Q_c=\sum_p A_p B_p^*\)。
由 Frobenius Cauchy 和 \(\|CD^*\|_F\le\|C\|_{S_4}\|D\|_{S_4}\)，
\[
  |\text{相邻型}|
       \le (\sum_c\|Q_c\|_F^2)^{1/2}
                 (\sum_c\|C\|_{S_4}^2\|D\|_{S_4}^2)^{1/2}
       \lesssim \sqrt{L\mathscr M}.
\]
第一能量就是 \(\sum_{c,p,q}\operatorname{Tr}(A_p B_p^* B_q A_q^*)\)
的循环表示，含至多六枚右素数（其四个单现槽可进一步相等）。

## 3. 对角七素数

迹写成 \(\sum_{c,p}\operatorname{Tr}(A_p C^* B_p D^*)\)。
先在 \(c,p\) 作 Frobenius Cauchy，得到
\[
 |\text{对角型}|\le
 \left(\sum_{c,p}\|A_p C^*\|_F^2\right)^{1/2}
 \left(\sum_{c,p}\|B_p D^*\|_F^2\right)^{1/2}.
\]
第一平方内和为
\[
 \sum_c \operatorname{Tr}\big((\sum_p A_p^*A_p) C^* C\big)
  \le \left(\sum_c\|\sum_p A_p^*A_p\|_F^2\right)^{1/2}
       \left(\sum_c\|C\|_{S_4}^4\right)^{1/2}
  \lesssim \sqrt{L\mathscr M}.
\]
另一平方同理。正堆叠的 Frobenius 能量展开仍为四角、有至多六素数，
域及投影都未改变。因此此型也 \(\lesssim\sqrt{L\mathscr M}\)。

## 4. 吸收

对 (1) 中任意权，完整迹分成 \(j\le6\)、\(j=7\)、\(j=8\)，
每项有理相等或 \(\Delta=0\) 的既付交项按原分割处理。合计有限布局并取上确界，
\[
                \mathscr M\le \mathscr D_8+ O(L+\sqrt{L\mathscr M})
                    \ll \mathscr D_8+L+\tfrac12\mathscr M ,
\]
末式中通过 Young 使 \(\mathscr M\) 的实际吸收系数不超过 \(1/2\)。
所以 \(\mathscr M\ll \mathscr D_8+L\)。同样由原分割可得反向
\(\mathscr D_8\ll\mathscr M+L\)（可不再吸收）。
八素数中的四个有理标签当然两两不同，且由单现右素数 \(\Delta\ne0\)；
不丢中心核的任何非同余部分。
若对 (1) 这个有界色权包络证明
\(\mathscr D_8\lesssim A^{.016}\mathcal V_4\)，则原矩形的 Schatten 充分条件成立。
目前没有此上界；不能从七素数吸收直接推出第一盒节省。


有限核查 `check_first_box_physical_schatten_seven_absorption.py`：
核随机小复矩阵的两种 Frobenius 堆叠恒等式与精确素数位置数。
