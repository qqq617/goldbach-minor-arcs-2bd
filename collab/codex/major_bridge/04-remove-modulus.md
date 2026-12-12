# 从普通 Möbius 和去掉互素限制

## 已验证的目标

令 \(\ell(t)=1+\log(t+2)\)，\(B(t)=\sum_{1\le j\le t}\mu(j)/j\)。只保留以下一元估计作为显式输入
\[
 \exists K\ge0\ \forall t\in\mathbb N,\ t\ge1\quad
 |B(t)|\,\ell(t)^{100}\le K.                                      \tag{11}
\]
Lean 已推出对所有充分大的 \(n\)，所有整数 \(1\le D\le n,\ n^{1/40}\le y\le n\) 同时有
\[
 \left|\sum_{\substack{s\le y\\(s,D)=1}}\mu(s)/s\right|\le \ell(n)^{-48}.
                                                                    \tag{12}
\]
这一命题在 [CentreDefs.lean](CentreDefs.lean) 中的名称是 `HarmonicMu`。式 (11) 由[第二篇](02-short-centre.md) 公式 (7) 中 \(D=1\) 的情形推出。

## 方法

取 \(r=\lfloor\log_2 n\rfloor+1,\ F=D^r\)。因 \(2^r>n\)，每个 \(m\le n\) 都能分解为 \(m=u q,\ u\mid F,\ (q,D)=1\)，每次除去 \((m,D)>1\) 就把余下的数至少减半。故
\[
 \sum_{h\mid(m,F)}\mu(m/h)=\mu(q)\sum_{d\mid u}\mu(d)=
 \mathbf1_{(m,D)=1}\mu(m).
\]
据此把 (12) 的和改写为 \(\sum_{h\le y,\, h\mid F} B(\lfloor y/h\rfloor)/h\)。

对固定整数 \(j\ge0\) 有
\[
 \sum_{h\mid F,\,h\le n}\frac{(\log h)^j}{h}
 \ll_j \ell(n)^{1+j/2}.
\]
利用 \(\sum_{d\mid h}\Lambda(d)=\log h\) 作归纳。所需的 \(\Lambda(d)(\log d)^i/d\) 之和在 \(d\le\ell(n)^4\) 用调和界，在大 \(d\) 用 \(\sum_{d\mid F}\Lambda(d)=\log F\ll\ell(n)^2\)。最后由 \(\ell(n)\ll\log h+\ell(\lfloor y/h\rfloor)\) 把 (11) 乘回，得到 \(O(\ell(n)^{-49})\)，足以推出 (12)。

## 再降到普通 Mertens 函数

[MuMertens.lean](MuMertens.lean) 已把 (11) 进一步降到不含倒数权重的输入
\[
 \exists C\ge0\ \forall x\in\mathbb N,\ x\ge1\quad
 |M(x)|\ell(x)^{101}\le Cx,\qquad M(x)=\sum_{j\le x}\mu(j).          \tag{13}
\]
取 \(T=x^2\)。对 \(jk\le T\) 的点用 \(j\le x\) 或 \(k\le x\) 做容斥，得到
\[
 \sum_{j\le x}\mu(j)\lfloor T/j\rfloor+\sum_{k\le x} M(\lfloor T/k\rfloor)
 =1+xM(x).
\]
第一项与 \(TB(x)\) 的误差至多 \(x\)。第二项中 \(\lfloor T/k\rfloor\ge x\)，故乘 \(\ell(x)^{100}\) 后绝对值至多 \(CT\)，利用 \(\sum_{k\le x}1/k\le\ell(x)\) 即可。再用 \(\ell(x)^{100}\ll x\) 即得 (11)。

[第五篇](05-ordinary-target.md) 已在 Lean 中独立证明 (13)。将三个引理合并，[BridgeFinal.lean](BridgeFinal.lean) 的 `harmonic_mu` 无条件给出 (12)。
