# #478 smooth j localization: the uncut Weber sign does not survive an ordinary B dyad

This is a real-arch diagnostic for the clean \(e=1\) [relative j-Poisson row](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/139a6b3e), with the actual [small-B normalization](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/36464d5c). **It gives no power saving or transfer for a bounded-B relative sheet.** In particular it does not remove its genuine high-\(\nu\) Maaß term. No arithmetic index, center, old piece or geometric sector is restored by this observation.

## Signed kernel and Abel limit

Use \(e(x)=e^{2\pi i x}\), \(\widehat f(\beta)=\int f(j)e(-\beta j)\,dj\), \(L>0\), and both true signed j branches. With \(n>0\) the original physical right variable, \(D>0\) the left one, and signed \(k\ne0\), substitution \(\lambda=(L-\epsilon j)/k\) in the full original real phase gives
\[
 \frac{\lambda n}{jP'}+\frac{ADk}{NjL}
   =s\,\frac{u+v}{j}-\frac{\epsilon n}{kP'},
 \quad s=\operatorname{sgn}(k),\quad
 u=\frac{L n}{|k|P'},\quad v=\frac{AD|k|}{N L}.
\]
Keep the actual Poisson frequency \(\beta=\nu/(|k|R'L)\), with shifted real Fourier phase \(e(-\beta(j-\epsilon L))\) if centering at \(j=\epsilon L\). All displayed exterior phases independent of j (including that translation) can be left outside this calculation. The original real j factor on the signed extension, modulo constants independent of j, is
\[
 K_s(j)=|j|^{-1}J_{\kappa-1}(4\pi\sqrt{uv}/|j|)\,e(s(u+v)/j),
\]
where \(\kappa\ge2\) is the original even holomorphic weight; \(\sqrt{uv}=\sqrt{ADn}/(P'\sqrt{R'})\). This uses the whole Bessel factor, not a leading monomial. Both reflected signs are necessary for the full-line identity.

Write \(P(t)=J_{\kappa-1}(4\pi\sqrt{ut})J_{\kappa-1}(4\pi\sqrt{vt})\) for \(t>0\). By [Weber's integral, DLMF 10.22.67](https://dlmf.nist.gov/10.22.E67), with \(y^2=t,\ a=4\pi\sqrt u,\ b_0=4\pi\sqrt v,\ z=\eta+2\pi i s j\) for \(\eta>0\),
\[
 \int_0^\infty e^{-z t}P(t)\,dt
 =z^{-1}\exp(-4\pi^2(u+v)/z)
         I_{\kappa-1}(8\pi^2\sqrt{uv}/z).
\]
For fixed nonzero j, letting \(\eta\downarrow0\) gives \(i^{-\kappa}K_s(j)/(2\pi)\); \(J_{\kappa-1}\) is odd on the real line and supplies the sign changing \(j^{-1}\) to \(|j|^{-1}\). There is no point mass at j=0. Indeed for fixed order \(m\) the [integer-order I integral](https://dlmf.nist.gov/10.32.E3), with absolute integration if \(\operatorname{Re}z_1\ge |z_1|/2\) and van der Corput otherwise on its cosine phase, yields \(|I_m(z_1)|\ll_m e^{\operatorname{Re}z_1}(1+|z_1|)^{-1/2}\) in the closed right half-plane. In the oscillatory case the amplitude \(e^{\operatorname{Re}z_1(\cos\vartheta-1)}\cos(m\vartheta)\) has bounded total variation (for fixed m); near the endpoints use the cosine phase's second derivative, and in the middle its first derivative. Thus \((u+v)-2\sqrt{uv}\ge0\) bounds the exponential even at \(u=v\), and the Abel kernels on \(|j|\ll1\) are majorized by \(O_{\kappa,u,v}((\eta+|j|)^{-1/2})\). At infinity the small-argument I series gives integrable \(O_{\kappa,u,v}(|j|^{-\kappa})\). The limit is in \(L^1(dj)\). Fourier transformation (or tempered convergence of the exponentially damped \(P(t)\)) therefore gives
\[
 \widehat K_s(\beta)=2\pi i^\kappa\,1_{s\beta<0}\,P(|\beta|),
\]
with no zero-frequency point mass, since \(P(t)=O(t^{\kappa-1})\) at zero. This selects only \(\operatorname{sgn}(k)\nu<0\) in the *uncut* j integral, the same-sign orientation with the other trace index \(-AD\).

## The actual localized opposite orientation

On a smooth original B dyad use \(W_B(j)=\chi(j/J_B)\), \(J_B\asymp\sqrt{AMV}/(S^3 B)\), with inherited smooth normalized support away from 0. At fixed exterior labels any smooth real-mode factor on that j dyad can be included in \(\chi\) provided its actual normalized derivatives are charged. The literal convolution, with \(\xi=sJ_B\beta>0\) on the opposite-sign orientation, is
\[
 \widehat{W_B K_s}(\beta)=
 2\pi i^\kappa \int_0^\infty
 \widehat\chi\big(s(\xi+w)\big)
 J_{\kappa-1}\!\left(4\pi\sqrt{u w/J_B}\right)
 J_{\kappa-1}\!\left(4\pi\sqrt{v w/J_B}\right)\,dw .
\]
The \(J_B\) from \(\widehat W_B\) cancels the change \(w=J_B t\), not any arithmetic modulus. Since \(\sqrt{uv}/J_B\asymp B\) on the actual D,n dyads, the product is \(\ll\min(1,Bw)\) uniformly in integer \(\kappa\ge2\): use \(|J_m(x)|\ll\min(1,x)\) for \(m\ge1,x\ge0\) and multiply the two bounds. Schwartz decay of \(\widehat\chi\) gives
\[
 |\widehat{W_B K_s}(\beta)|
 \ll_{J,\chi}\min(1,B)(1+\xi)^{-J}.
\]
For fixed integer \(\kappa\), one can similarly use the factor \(B^{\kappa-1}\) at small B. But this is just the existing small-B Bessel scale at weight two, not an extra saving. In the near-top ordinary source, \(|\nu|\asymp V,\ |k|\asymp G,\ L\asymp J_B,\ R'\asymp S^2,\ V\asymp G S^2\) give \(\xi\asymp1\), not a polynomially large tail parameter. With fixed allowed normalized ratios \(u/J_B,v/J_B>0\), the rescaled compact function \(\chi(j/J_B)K_s(j)\) is nonzero; its Fourier transform is entire and cannot vanish on an open opposite-sign interval. This is an arch-level nonvanishing diagnostic, not a lower bound for an arithmetic trace. Also on the same-sign side the convolution mixes \(t/|\beta|\) over a range of order one there; the file's fixed \(J_{\kappa-1}\) cannot be used as a pure holomorphic projection after localization.

At the arch level the exact complement \(1-W_B\) cancels the opposite sign at the **same fixed** \(L,k,D,n\) by the uncut identity. This is not a claim that the far ends alone cancel it: for ordinary B and fixed \(\kappa\) the raw j tails \(|j|\ge J_B T\) and \(|j|\le J_B \tau\) have respective absolute integral bounds \(O_\kappa(B/T)\) and \(O_\kappa((\tau/B)^{1/2})\) when \(T\gg1\), \(\tau\ll B\); use small and large real argument J estimates, respectively. Thus deleting only polynomially far ends cannot remove generic moderate-dyad Fourier leakage. The published [large switched geometry](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/28bb1e0d) and [deep clean trace](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/0513c44a) bounds concern their own complete restored signed sources, not the matched complement to an individual \(w,e,d_1\), arithmetic Fourier projection, or relative spectral component. **No localization power saving, no suppression of the ordinary opposite orientation, and no transfer of an earlier paid comparator follows.**
