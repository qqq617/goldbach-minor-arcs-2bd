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


theorem pccf_lift (c x a b j : ℤ) (h : a*c+b*x=1) :
    (a-b*j)*c + b*(x+j*c)=1 := by linear_combination h

theorem pccf_lower (c b s r k : ℤ) (h : s*r=1+k*(b*c)) :
    c ∣ s*r-1 := ⟨k*b,by linear_combination h⟩

theorem pccf_phase (r R x b c k : ℤ) (h : R=r+c*k) :
    b*x*R-b*x*r=b*c*(x*k) := by linear_combination b*x*h

theorem pccf_dyadic (c b v s : ℝ) (hb : 0<b) :
    b*((c/b)^2*v+s^4)=c^2*v/b+b*s^4 := by field_simp

theorem pccf_short (t v s : ℝ) (ht : 0≤t) (hv : 0≤v)
    (hc : s^2 ≤ t*v ∨ t ≤ s^2) :
    t*s^2 ≤ t^2*v+s^4 := by
  rcases hc with h|h
  · nlinarith [mul_le_mul_of_nonneg_left h ht,sq_nonneg (s^2)]
  · nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg s),mul_nonneg (sq_nonneg t) hv]

theorem pccf_twin (m c d v : ℝ) (hd : 0<d) (h : c*d*v=m) :
    c/d*(d^2*v+m)=m+c^2*v := by rw [←h]; field_simp

theorem pccf_trade (s h c : ℝ) (hs : 0<s) (hh : 0<h) (hc : 0<c) :
    s^4/(c^2*(s/h))=s^3*h/c^2 := by field_simp

theorem pccf_crossover (s h c : ℝ) (hs : 0<s) (hh : 0<h) (hc : 0<c) :
    s^4/(c^2*(s/h)) ≤ 1 ↔ s^3*h ≤ c^2 := by
  rw [pccf_trade s h c hs hh hc, div_le_iff₀ (by positivity : 0<c^2)]
  simp

end GoldbachCollab.MajorBridge
end
