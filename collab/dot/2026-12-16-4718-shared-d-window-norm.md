# 47.18：用短帽交格改进共同 d 算子的端点范数

接[共同 d 的 Fourier 算子](2026-12-16-4718-shared-d-fourier-operator.md)。原共轭、不同 \(u,u'\) 的真素数、标记 \(j=uh\)、\(d\nmid h\)、人工延拓仅为异质掩码容斥等范围完全不动。此补充只改进该稿 §3 的端点范数；仍未支付非匹配主块或全部 Gram。

## 1. 先 Fourier，再打开独有右 Kloosterman

令 \(Q=st\)。保留该稿的二维单位化 Fourier \(\widehat W_Q(k,l)=d^{-1}\sum W_Q(\alpha,\delta)e_d(k\alpha+l\delta)\)。将独有右因子的 \(S_Q(b/d,A(\kappa/u-\kappa'/u')/d)\) 打开。对同一个单位 \(x\bmod Q\)，以 CRT 取
\[
 \begin{array}{ll}
 Y\equiv A/(ux)\pmod Q, &Y\equiv A(k+l)/u\pmod d,\\
 Y'\equiv A/(u'x)\pmod Q, &Y'\equiv Al/u'\pmod d .
 \end{array}
\]
则精确为
\[
  \widehat W_Q(k,l)=\frac1d\sum_{x\bmod Q}^{*}e_Q(bx/d)
       \left(\sum_{\kappa}\beta_{\kappa} e_{dQ}(\kappa Y)\right)
       \overline{\left(\sum_{\kappa'}\beta'_{\kappa'}
                                      e_{dQ}(\kappa'Y')\right)}.  \tag{1}
\]
核对：模 Q 分支是 \(A\bar d(\kappa/u-\kappa'/u')\bar x\)，模 d 分支是 \(A\bar Q(\kappa(k+l)/u-\kappa'l/u')\)；因此没有遗失 d 或 Q 的 CRT 逆元。另一侧帽共轭反过来，不改变范数估计。\(Y,Y'\) 的 d 坐标可以是零，此处不将它们丢掉。

各分子为 \(\kappa=at-a's\)；一份中的两个线性帽经 Poisson 给 \(Y\) 在模 \(ds,dt\) 的有符号短代表 \(y_s,y_t\)，另一份给 \(y_s',y_t'\)。均截在 \(O(dB A^\epsilon)\)，\(B=S/H_0\)；每份振幅仍 \(O(H^2 A^\epsilon)\)。截尾可作任意负幂，因为原高帽 Fourier 的半范数统一且其余总长度为多项式。两个代表在模 d 的共同值已经指定，成对代表唯一确定 \(Y,Y'\bmod dQ\)，已知 \(Y\) 的模 Q 单位值就确定 \(x\)。因此可以用满足两槽条件的代表位置数上界 (1) 的 x 数；不存在从多个 x 逆映回同一对代表的额外重数。

## 2. 短交格及实得含帽范数

由共同的 \(x\)，\(u y_i\equiv u'y_i'\pmod i\)，\(i=s,t\)。写每个短代表为其指定的居中 d 类加 \(d n\)，每个 \(n\) 长 \(O(B A^\epsilon)\)。两个 \(n,n'\) 落在指数 i 的一个仿射格
\[
     u n-u'n'\equiv c_i\bmod i
\]
的短矩形中。记 \(\lambda_i\) 是其齐次格最短非零向量在长 B 两轴归一后的长度。平行线间距为其缩放后的余体积除以 \(\lambda_i\)，在线点距至少 \(\lambda_i\)，故点数
\[
 L_i\ll(1+B^2/S+1/\lambda_i) A^\epsilon .
\]
这是任意平移或相位的计数，包含仅见一条平行线的情况。若 \(1/\lambda_i\ge X\)，有非零 \((n,n')\) 长 \(O(B/X)\) 使 \(i\mid un-u'n'\)。整数右侧非零：否则不同真素数 \(u,u'\) 迫使 \(u\mid n'\)、\(u'\mid n\)，但 \(B\ll N\)。由非零整数除数计数，此类 \(i\) 至多 \(O(B^2 A^\epsilon/X^2)\)；有非零向量才计这档。平方逐档求和，
\[
         \sum_{i\asymp S}L_i^2
                    \ll S(1+B^2/S)^2 A^\epsilon.           \tag{2}
\]
无须 i 是真素数；右内列是固定分拆的真素数乘积仍可用。

每一 \((Q,k,l)\) 的两槽位置总数至多 \(L_s L_t\)，(1) 给
\[
 |\widehat W_Q(k,l)|\ll H^4 L_s L_t/d,\qquad
 \sum_Q\|W_Q\|^2
    =\sum_Q\|\widehat W_Q\|^2
       \ll S^2H^8(1+B^2/S)^4 A^\epsilon .                  \tag{3}
\]
有限分拆以 Cauchy 合入。关键是两个 d 频率下共用一个右 x，使两短帽之间有真交格；若将 \(x,x'\) 放成独立右位置，就失去 (3)。此界对每个完成频率 b 一致，不借 \((b,Q)\) 或 b 的完整周期。

## 3. 同一全局掩码与原预算

设 \(\mu=\max(1,B^2/S)\)。原人工延拓仍只用于实现 \((Q,P)=1\)：对每个共同因子 \(g\) 分别将两边限制 \(g\mid Q,P\)，汇到 \(Q\bmod d\) 之前至多 \(O(1+S^2/(gd))\) 个标签/类。对这些 g 上的范数乘积用 Cauchy，两侧平方范数的 \(\sum_{g\mid Q}\) 每列只有除数级次数。由 (3) 合计至多 \(S^4H^8\mu^4/d\cdot A^\epsilon\)，没有把真实共享项算成人工值。乘共同 d 算子，按 \(d\nmid b,\ d\mid b\) 分别用 \(d^3,d^4\)；完成因子 \(1/K\) 下的两类档数分别 \(O(KA^\epsilon),O((1+K/d)A^\epsilon)\)，第二类可以**包含 b=0**，因 (3) 在该点无例外，且 \(K\gg d\)。终得每固定 \(d,u\ne u'\) 的同一完成相关总量
\[
                   \ll d^2 S^4 H^8\mu^4\,A^\epsilon .
\]
相对此范围先前 \(S^6H^8\)，进一步的真改进是 \((d/S)^2\mu^4\)，独立外框最坏 \(-.096690\)。乘回原 Cauchy \(L_*/K\)、\(K^2\) 和外标签数后，相比原相同随机尺度账本**仍损** \(N^2 H^4\mu^4\)，最坏 \(+1.266154\)，不能宣称实际主项已付。这个补充不估权中心的背景部分、\(d\mid h\) 或同一 \(u\)，更不能移到未展开的真实行正方差中。核[两侧 CRT 与顶点](check_4718_shared_d_window_norm.py)。
