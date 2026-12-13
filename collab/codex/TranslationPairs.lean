import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/-! The two congruences and quantitative normalizations in 424. -/

theorem trpair_second (s t c d a y z k m : ℤ)
    (h₁ : s*y=t*z+k*c) (h₂ : d*s*y+a=c*m) :
    d*t*z+a=c*(m-d*k) := by
  linear_combination h₂ - d*h₁

theorem trpair_converse (s t c y z k u j : ℤ)
    (hi : s*u=1+t*j) (hk : s*y=t*z+k*c) :
    y-k*c*u=t*(u*z-j*y) := by
  linear_combination u*hk - y*hi

theorem trpair_param (s t c k u j n : ℤ)
    (hi : s*u=1+t*j) :
    s*(k*c*u+t*n)-k*c=t*(s*n+k*c*j) := by
  linear_combination k*c*hi

theorem trpair_block (s t c d a k u n m : ℤ)
    (hn : d*s*t*n+a=c*m) :
    d*s*(k*c*u+t*n)+a=c*(m+d*s*k*u) := by
  linear_combination hn

theorem trpair_inverse (s t k b u j v l : ℤ)
    (hu : s*u=1+t*j) (hv : b*k*v=1+t*l) :
    ((b*k*u)*s)*v=1+t*(j+l+t*j*l) := by
  linear_combination b*k*v*hu + (1+t*j)*hv

theorem trpair_poisson (c t X D : ℝ) (hc : 0<c) (ht : 0<t) (hx : 0<X) :
    c^2/X^2 * (X/(t*c)) * (D/c) = D/(t*X) := by field_simp

theorem trpair_phase (c t k u n m X : ℝ) (hc : 0<c) (ht : 0<t) :
    X*(k*c*u+t*(n+c*m))/(t*c) = X*(k*u/t+n/c+m) := by
  field_simp
  ring

theorem trpair_dual (b S H V B : ℝ) (hb : 0<b) (hs : 0<S)
    (_hh : 0<H) (he : H*V=S) :
    (B*(b*S*V)) * ((H*S)/b)^2 / (S^3*(H*S)) = B/b := by
  field_simp
  linear_combination B*he

theorem trpair_large (m b S V : ℝ) (hb : 0<b) (hs : 0<S) (hm : 0≤m)
    (h : m≤b*S*V) :
    (1+m^2/S^2)/b^2 ≤ 1/b^2+V^2 := by
  have hh : m^2 ≤ (b*S*V)^2 := pow_le_pow_left₀ hm h 2
  rw [add_div, add_le_add_iff_left, div_le_iff₀ (by positivity),
    div_le_iff₀ (by positivity)]
  exact hh.trans_eq (by ring)

theorem trpair_total (x h v q f : ℝ) (hv : v=x-h) :
    x-(q+f) + (x+(x+h))/2 + (1/4-x) + v/2 + 7/64*f =
    1/4 + 3*x/2 - (q+f) + 7/64*f := by rw [hv]; ring

theorem trpair_sparse (x f v e t r : ℝ) (ht : t=x-f) :
    -v+e+(x+t+(x+t+v-f-r))/2-2*t=e+(f-v-r)/2 := by
  rw [ht]
  ring

theorem trpair_box (x y z p e g : ℝ)
    (hx : x ≤ 0.23001) (hy : y ≤ 0.23001) (hz : z ≤ 0.23001)
    (hxy : x ≤ y) (hyz : y ≤ z) (hg' : 0 ≤ g)
    (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (hg : g ≤ 0.0051) :
    let f := 1-y-z-p-g
    let h := 2*(p+e)+f-1
    let E := 1/4 + 3*x/2 - (p+e+f) + 7/64*f
    E ≤ 0.001462 ∧ E-(x-h)/2 ≤ -0.033615 ∧
      E+(f-x+h)/2 ≤ -0.015616 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
